"""
PAMIR — Persian (Dari) text-to-speech with zero-shot voice cloning.
Developed by Abdul Razaq Vahidi, Murtaza Akbari & BANFES AI Research & Development Team.

Make a voice-over from Dari text in the voice of a short reference recording:

    python pamir_tts.py --ref my_voice.wav --text "سلام، به دنیای هوش مصنوعی پامیر خوش آمدید." --out hello.wav
    python pamir_tts.py --ref my_voice.wav --file script.txt --out voiceover.wav

On first run the script downloads the PAMIR weights (2.14 GB) from the BANFES CDN and the
speech decoder, voice encoder and tokenizer (about 1 GB) from Hugging Face.
In regions where Hugging Face is blocked, set:  HF_ENDPOINT=https://hf-mirror.com
"""
import argparse
import hashlib
import os
import re
import sys
import unicodedata
import urllib.request
from pathlib import Path

import librosa
import torch
import torch.nn.functional as F
import torchaudio

PAMIR_URL = "https://cdn.banfes.cloud/media/models/pamir/v0.12/pamir_t3.safetensors"
PAMIR_SHA256 = "e9ceb5c40c12228fe165d3ee629a8517d8678b5998e5b42e8d14953cdd36792a"
RUNTIME_REPO = "ResembleAI/chatterbox"
RUNTIME_FILES = ["ve.pt", "s3gen.pt", "grapheme_mtl_merged_expanded_v1.json", "Cangjie5_TC.json"]
LANGUAGE_ID = "ar"      # language tag PAMIR was trained with
QUIET_TOKEN = 4218      # speech token for silence; padded at the end so the last syllable finishes
SR = 24000


# ----------------------------------------------------------------------------- text
_CHAR_MAP = {"ي": "ی", "ى": "ی", "ك": "ک", "ة": "ه", "ـ": ""}
_DIACRITICS = re.compile("[ً-ْٰ]")


def normalize_dari(text: str) -> str:
    text = unicodedata.normalize("NFC", text)
    for a, b in _CHAR_MAP.items():
        text = text.replace(a, b)
    text = _DIACRITICS.sub("", text)
    text = text.replace("‏", "").replace("‎", "")
    text = re.sub(r"\s*‌\s*", "‌", text)
    return re.sub(r"\s+", " ", text).strip()


def split_sentences(text: str, max_chars: int = 160) -> list:
    """Split a script into short sentences; PAMIR is most stable on 5-15 second lines."""
    parts = re.split(r"(?<=[.!?؟؛\n])\s+", text.strip())
    out = []
    for p in (x.strip() for x in parts):
        while len(p) > max_chars:                       # long sentence: cut at the last comma
            cut = max(p.rfind("،", 0, max_chars), p.rfind(",", 0, max_chars))
            if cut < 40:
                cut = p.rfind(" ", 0, max_chars)
            out.append(p[: cut + 1].strip())
            p = p[cut + 1:].strip()
        if p:
            out.append(p)
    return out


# ----------------------------------------------------------------------------- files
def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def download_pamir(dest: Path) -> Path:
    if dest.exists() and dest.stat().st_size > 2_000_000_000:
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    print(f"Downloading PAMIR weights to {dest} ...")
    tmp = dest.with_suffix(".part")

    def progress(blocks, bs, total):
        done = blocks * bs
        if total > 0:
            sys.stdout.write(f"\r  {min(done, total) / 1e9:.2f} / {total / 1e9:.2f} GB")
            sys.stdout.flush()

    urllib.request.urlretrieve(PAMIR_URL, tmp, progress)
    print("\nVerifying checksum ...")
    if sha256(tmp) != PAMIR_SHA256:
        tmp.unlink()
        sys.exit("Checksum mismatch — the download is damaged, please run again.")
    tmp.rename(dest)
    return dest


def download_runtime(model_dir: Path) -> Path:
    from huggingface_hub import hf_hub_download
    for name in RUNTIME_FILES:
        if not (model_dir / name).exists():
            print(f"Downloading {name} ...")
            hf_hub_download(RUNTIME_REPO, name, local_dir=str(model_dir))
    return model_dir


# ----------------------------------------------------------------------------- model
class Pamir:
    def __init__(self, model_dir: Path, weights: Path, device: str):
        from safetensors.torch import load_file
        from chatterbox.models.t3 import T3
        from chatterbox.models.t3.modules.t3_config import T3Config
        from chatterbox.models.s3gen import S3Gen
        from chatterbox.models.tokenizers import MTLTokenizer
        from chatterbox.models.voice_encoder import VoiceEncoder

        self.device = device
        map_loc = None if device.startswith("cuda") else torch.device("cpu")
        self.ve = VoiceEncoder()
        self.ve.load_state_dict(torch.load(model_dir / "ve.pt", map_location=map_loc, weights_only=True))
        self.ve.to(device).eval()
        self.t3 = T3(T3Config.multilingual())
        self.t3.load_state_dict(load_file(str(weights)))
        self.t3.to(device).eval()
        self.s3gen = S3Gen()
        self.s3gen.load_state_dict(torch.load(model_dir / "s3gen.pt", map_location=map_loc, weights_only=True))
        self.s3gen.to(device).eval()
        self.tok = MTLTokenizer(str(model_dir / "grapheme_mtl_merged_expanded_v1.json"))

    def set_voice(self, ref_path: str, exaggeration: float = 0.5):
        from chatterbox.models.t3.modules.cond_enc import T3Cond
        ref24, _ = librosa.load(ref_path, sr=SR, mono=True)
        ref16 = librosa.resample(ref24, orig_sr=SR, target_sr=16000)
        self.ref_dict = self.s3gen.embed_ref(ref24[: 10 * SR], SR, device=self.device)
        ptoks, _ = self.s3gen.tokenizer.forward([ref16[: 6 * 16000]], max_len=self.t3.hp.speech_cond_prompt_len)
        emb = torch.from_numpy(self.ve.embeds_from_wavs([ref16], sample_rate=16000)).mean(0, keepdim=True)
        self.cond = T3Cond(speaker_emb=emb.to(self.device),
                           cond_prompt_speech_tokens=torch.atleast_2d(ptoks).to(self.device),
                           emotion_adv=exaggeration * torch.ones(1, 1, 1)).to(device=self.device)

    @torch.inference_mode()
    def say(self, text: str, temperature=0.8, cfg_weight=0.5, pad=8) -> torch.Tensor:
        from chatterbox.mtl_tts import punc_norm
        from chatterbox.models.s3tokenizer import drop_invalid_tokens
        ids = self.tok.text_to_tokens(punc_norm(normalize_dari(text)), language_id=LANGUAGE_ID)[0].tolist()
        ids = [self.t3.hp.start_text_token] + ids + [self.t3.hp.stop_text_token]
        tt = torch.tensor([ids, ids], device=self.device)   # pair for classifier-free guidance
        sp = self.t3.inference(t3_cond=self.cond, text_tokens=tt, max_new_tokens=1000,
                               temperature=temperature, cfg_weight=cfg_weight,
                               repetition_penalty=2.0, min_p=0.05, top_p=1.0)[0]
        sp = drop_invalid_tokens(sp).to(self.device)
        sp = torch.cat([sp, torch.full((pad,), QUIET_TOKEN, dtype=sp.dtype, device=self.device)])
        wav, _ = self.s3gen.inference(speech_tokens=sp, ref_dict=self.ref_dict)
        return wav.squeeze(0).cpu()


def trim_end(w: torch.Tensor, keep=0.15, fade=0.02) -> torch.Tensor:
    w = w.clone()
    a = w.abs()
    loud = (a > a.max() * 0.02).nonzero()
    if len(loud):
        w = w[: min(len(w), int(loud[-1]) + int(keep * SR))]
    n = min(len(w), int(fade * SR))
    w[-n:] *= torch.linspace(1, 0, n)
    return w


# ----------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description="PAMIR Dari text-to-speech / voice-over")
    ap.add_argument("--ref", required=True, help="5-10 s clean recording of the voice to use (with consent)")
    ap.add_argument("--text", default="", help="Dari text")
    ap.add_argument("--file", default="", help="UTF-8 text file with the script")
    ap.add_argument("--out", default="pamir_output.wav")
    ap.add_argument("--models", default="pamir_models", help="folder for downloaded model files")
    ap.add_argument("--weights", default="", help="path to pamir_t3.safetensors (skip download)")
    ap.add_argument("--pause", type=float, default=0.45, help="silence between sentences (seconds)")
    ap.add_argument("--temperature", type=float, default=0.8)
    ap.add_argument("--exaggeration", type=float, default=0.5, help="expressiveness 0.25-1.0")
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()

    text = a.text or Path(a.file).read_text(encoding="utf-8")
    if not text.strip():
        sys.exit("Give --text or --file")
    device = "cuda" if torch.cuda.is_available() else ("mps" if torch.backends.mps.is_available() else "cpu")
    print("device:", device)

    model_dir = download_runtime(Path(a.models))
    weights = Path(a.weights) if a.weights else download_pamir(model_dir / "pamir_t3.safetensors")

    tts = Pamir(model_dir, weights, device)
    tts.set_voice(a.ref, a.exaggeration)
    torch.manual_seed(a.seed)

    lines = split_sentences(text)
    gap = torch.zeros(int(a.pause * SR))
    pieces = []
    for i, line in enumerate(lines, 1):
        print(f"[{i}/{len(lines)}] {line}")
        pieces += [trim_end(tts.say(line, temperature=a.temperature)), gap]
    audio = torch.cat(pieces[:-1])[None]
    torchaudio.save(a.out, audio, SR)
    print(f"Saved {a.out}  ({audio.shape[1] / SR:.1f} s)")


if __name__ == "__main__":
    main()
