<div align="center">

<img src="assets/banner.png" alt="PAMIR — Persian (Dari) Speech AI" width="100%">

<br>

![Model](https://img.shields.io/badge/Model-PAMIR%20Mini%20v0.12-38D6BE?style=for-the-badge)
![Language](https://img.shields.io/badge/Language-Persian%20(Dari)-1f6feb?style=for-the-badge)
![Task](https://img.shields.io/badge/Task-Text--to--Speech-8957e5?style=for-the-badge)
![Voice Cloning](https://img.shields.io/badge/Voice%20Cloning-Zero--Shot-d29922?style=for-the-badge)
![Audio](https://img.shields.io/badge/Audio-24%20kHz-3fb950?style=for-the-badge)
![Licence](https://img.shields.io/badge/Licence-CC%20BY--NC%204.0-lightgrey?style=for-the-badge)

**Developed by Abdul Razaq Vahidi, Murtaza Akbari & BANFES AI Research & Development Team**

BANFES Limited · 2026

[🎧 Samples](#-audio-samples) ·
[🏔️ Great PAMIR](#️-great-pamir-v014--samples) ·
[📖 Overview](#-overview) ·
[📋 Specifications](#-model-specifications) ·
[🧠 Architecture](#-model-architecture) ·
[🏋️ Training](#️-training-methodology) ·
[📦 Download](#-model-files) ·
[🚀 Usage](#-usage) ·
[📜 Licence](#-licence) ·
[📝 Citation](#-citation)

</div>

---

## 🎧 Audio Samples

Every voice reads the same Persian (Dari) text. Press play to listen.
All three voices were **never heard during training** — each is cloned zero-shot from a 10-second reference clip.
Each sample is a single, unedited model output of about 9 seconds (no trimming, joining or post-processing).

<table>
<tr>
<th width="33%">Voice 1 · Male<br><sub>unseen speaker (zero-shot)</sub></th>
<th width="33%">Voice 2 · Female<br><sub>unseen speaker (zero-shot)</sub></th>
<th width="33%">Voice 3<br><sub>unseen speaker (zero-shot)</sub></th>
</tr>
<tr>
<td>

https://github.com/user-attachments/assets/520e7bc3-1855-4fb6-abef-4fb4b51978af

</td>
<td>

https://github.com/user-attachments/assets/ab705c98-06ff-41aa-83e9-813919587831

</td>
<td>

https://github.com/user-attachments/assets/052ba693-6731-4345-8631-7b0dca846ae4

</td>
</tr>
<tr>
<td align="center"><a href="samples/voice1_male_reference.mp3">🎙️ Reference voice</a> · <a href="samples/pamir_voice1_male.mp3">MP3</a></td>
<td align="center"><a href="samples/voice2_female_reference.mp3">🎙️ Reference voice</a> · <a href="samples/pamir_voice2_female.mp3">MP3</a></td>
<td align="center"><a href="samples/voice3_reference.mp3">🎙️ Reference voice</a> · <a href="samples/pamir_voice3.mp3">MP3</a></td>
</tr>
</table>

<details>
<summary><b>Sample text</b></summary>

<div dir="rtl">

> سلام، به دنیای هوش مصنوعی پامیر خوش آمدید. پامیر برای زبان فارسی دری ساخته شده است، تا صدای مردم افغانستان در دنیای دیجیتال شنیده شود.

</div>
</details>

---

## 🏔️ Great PAMIR v0.14 — Samples

A three-voice introduction to Great PAMIR, generated with Great PAMIR v0.14 (about 2.5 minutes each).

> **Great PAMIR is the commercial edition of PAMIR. Pricing and commercial licensing — coming soon.**

<table>
<tr>
<th width="50%">Three-voice introduction</th>
<th width="50%">Three-voice introduction · together ending</th>
</tr>
<tr>
<td>

https://github.com/user-attachments/assets/49e6d4d8-9142-49be-823c-c5bba9cc350f

</td>
<td>

https://github.com/user-attachments/assets/5de27f0b-6b09-44ea-8363-4d39782e3465

</td>
</tr>
<tr>
<td align="center"><a href="samples/great/great_pamir_intro_3voices.mp3">MP3</a></td>
<td align="center"><a href="samples/great/great_pamir_intro_together_ending.mp3">MP3</a></td>
</tr>
</table>

---

## 📖 Overview

PAMIR is a family of artificial intelligence speech synthesis models developed by Abdul Razaq Vahidi, Murtaza Akbari and the BANFES AI Research & Development Team, specifically designed for Persian (Dari), authentic Afghan pronunciation, natural speech generation, and linguistic preservation.

PAMIR combines deep learning, neural acoustic modelling, computational linguistics, and speaker-conditioned speech synthesis to advance artificial intelligence technologies for Persian (Dari).

The model supports text-to-speech generation and zero-shot voice cloning using short, authorised reference audio recordings.

The PAMIR initiative aims to bridge the technological gap in speech artificial intelligence for underrepresented languages and expand the presence of Persian (Dari) in the global digital ecosystem.

---

## 👥 Development Team

| Role | Name |
|---|---|
| Organisation | BANFES Limited — BANFES AI Research & Development Team |
| Project Lead | Abdul Razaq Vahidi |
| CTO & Lead AI Engineer | Murtaza Akbari — model architecture, data pipeline, deep learning, training and deployment |
| Data Collection | BANFES team members |

---

## 🏔️ PAMIR Model Family

| Model | Version | Declared Dataset Scale | Application |
|---|---|---|---|
| PAMIR Mini | v0.12 | 500 hours | Efficient speech synthesis and research |
| Great PAMIR | v0.14 | Thousands of hours | Commercial edition — advanced speech synthesis and multimedia production (pricing coming soon) |

### PAMIR Mini v0.12

PAMIR Mini is the lightweight and computationally efficient edition of the PAMIR model family, designed for Persian (Dari) speech synthesis, educational applications, accessibility technologies, research, and local deployment.

The declared dataset scale is 500 hours of Persian (Dari) speech.

### Great PAMIR v0.14

Great PAMIR is the advanced edition of the PAMIR model family, designed for professional narration, expressive speech synthesis, and multimedia content production.

With a declared training-data scale of thousands of hours, Great PAMIR v0.14 is used in BANFES video and multimedia productions.

Great PAMIR is the **commercial edition** of the PAMIR family. Commercial licensing and pricing will be released soon.

---

## 📋 Model Specifications

| Specification | Details |
|---|---|
| Model name | PAMIR Mini |
| Version | v0.12 |
| Release year | 2026 |
| Developed by | Abdul Razaq Vahidi, Murtaza Akbari & BANFES AI Research & Development Team |
| Organisation | BANFES Limited |
| Primary language | Persian (Dari) |
| Language codes | prs, fa |
| Primary task | Text-to-Speech |
| Secondary task | Zero-Shot Voice Cloning |
| Base model | Chatterbox (Resemble AI) |
| Architecture | Transformer-based neural speech synthesis |
| Transformer parameters | Approximately 520 million |
| Trainable parameters | Approximately 36 million |
| Reference audio | 5–10 seconds |
| Audio sample rate | 24,000 Hz |
| Audio channels | Mono |
| Output format | WAV |
| Model format | SafeTensors |
| Weight file size | 2.14 GB |
| Declared dataset scale | 500 hours |
| Licence | CC BY-NC 4.0 |

---

## 🧠 Model Architecture

PAMIR Mini employs a neural speech synthesis architecture comprising three principal components.

### Speech Transformer

The speech transformer processes textual input and generates sequential acoustic speech representations. Its responsibilities include:

- Linguistic representation learning
- Contextual text processing
- Pronunciation modelling
- Speech-token prediction
- Acoustic sequence generation
- Speaker-conditioned synthesis

### Voice Encoder

The voice encoder extracts speaker-specific acoustic representations from authorised reference audio recordings. These representations condition the speech synthesis process and enable zero-shot voice cloning.

### Speech Generation Decoder

The speech generation decoder transforms acoustic representations into continuous, high-resolution audio waveforms at a sampling rate of 24 kHz.

### Architecture Pipeline

```
             PAMIR SPEECH AI
                    |
          Persian (Dari) Text
                    |
          Text Normalisation
                    |
                    v
           Speech Transformer <----- Voice Encoder
                    |                      ^
                    |                      |
                    |               Reference Audio
                    v
           Acoustic Speech Tokens
                    |
                    v
         Speech Generation Decoder
                    |
                    v
             24 kHz Audio
```

---

## 🗂️ Training Dataset

The PAMIR dataset framework focuses on authentic Persian (Dari) speech from diverse linguistic, cultural, and regional environments. The dataset categories include:

- Television broadcasts
- News programmes
- Educational content
- Documentaries
- Podcasts
- Public interviews
- Street interviews
- Natural conversations
- Regional speech samples
- Narrative speech
- Cultural and linguistic content

### Dataset Configuration

The following mathematical configuration uses 500 hours of processed audio, a mean segment duration of 10 seconds, and a 97:3 training-validation split.

| Dataset Parameter | Configured Value |
|---|---|
| Audio duration | 500 hours |
| Duration in minutes | 30,000 |
| Duration in seconds | 1,800,000 |
| Mean segment duration | 10 seconds |
| Calculated segments | 180,000 |
| Training segments | 174,600 |
| Validation segments | 5,400 |
| Training duration | 485 hours |
| Validation duration | 15 hours |
| Training split | 97% |
| Validation split | 3% |
| Sampling rate | 24,000 Hz |
| Audio channels | 1 |
| Audio bit depth for PCM storage | 16-bit |

<details>
<summary><b>Show dataset calculations</b></summary>

**Dataset Duration**

```math
T = 500 \times 3600 = 1{,}800{,}000\ \text{s}
```

**Audio Segment Count**

```math
N = \frac{T}{L}
```

where T = total audio duration and L = mean segment duration.

```math
N = \frac{1{,}800{,}000}{10} = 180{,}000\ \text{segments}
```

**Training Dataset**

```math
N_{\text{train}} = N \times 0.97 = 174{,}600
```

**Validation Dataset**

```math
N_{\text{val}} = N \times 0.03 = 5{,}400
```

**Total Audio Samples**

```math
S = T \times F_s
```

where $F_s$ is the sampling frequency.

```math
S = 1{,}800{,}000 \times 24{,}000 = 43{,}200{,}000{,}000\ \text{samples}
```

**Uncompressed Audio Storage**

```math
D = T \times F_s \times C \times \frac{B}{8}
```

where $T$ = audio duration (s), $F_s$ = sampling frequency, $C$ = number of channels, $B$ = bit depth.

```math
D = 1{,}800{,}000 \times 24{,}000 \times 1 \times \frac{16}{8} = 86.4\ \text{GB} \;(\approx 80.47\ \text{GiB})
```

This calculation excludes file headers, metadata, compressed representations, and auxiliary training data.

The calculated segment statistics describe the specified dataset configuration rather than an independently audited dataset manifest.

</details>

---

## ⚙️ Data Processing Pipeline

PAMIR uses a multi-stage acoustic and linguistic data preparation framework.

1. Audio acquisition
2. Audio quality assessment
3. Background noise reduction
4. Music and speech separation
5. Automatic speech recognition
6. Timestamp-based segmentation
7. Speaker embedding extraction
8. Speaker clustering
9. Overlapping speech filtering
10. Loudness normalisation
11. Persian text normalisation
12. Dataset validation
13. Training dataset preparation

Audio is standardised to 24 kHz mono, with loudness normalisation targeting −20 LUFS.

Text processing includes Persian character standardisation, punctuation processing, diacritic handling, and orthographic consistency.

---

## 🏋️ Training Methodology

PAMIR Mini employs parameter-efficient neural adaptation for Persian (Dari) speech synthesis.

### Reference Training Configuration

| Parameter | Configuration |
|---|---|
| Transformer parameters | 520,000,000 |
| Trainable parameters | 36,000,000 |
| Training methodology | Low-Rank Adaptation |
| LoRA rank | 32 |
| LoRA alpha | 64 |
| Optimizer | AdamW |
| Learning rate | 0.0001 |
| Beta 1 | 0.9 |
| Beta 2 | 0.98 |
| Weight decay | 0.01 |
| Micro-batch size | 4 |
| Gradient accumulation | 8 |
| Effective batch size | 32 |
| Numerical precision | BF16 |
| Gradient checkpointing | Enabled |
| Learning rate schedule | Cosine decay |
| Training objective | Combined speech and text token prediction |

<details>
<summary><b>Show batch and step calculations</b></summary>

**Effective Batch Size**

```math
B_{\text{effective}} = B_{\text{micro}} \times G = 4 \times 8 = 32
```

**Optimizer Steps per Epoch**

With the final partial batch retained and gradient accumulation reset at each epoch:

```math
\text{Steps}_{\text{epoch}} = \left\lceil \frac{N_{\text{train}}}{B_{\text{effective}}} \right\rceil = \left\lceil \frac{174{,}600}{32} \right\rceil = 5{,}457
```

</details>

### Training Schedule Calculations

| Epochs | Optimizer Steps | Cumulative Training Audio |
|---|---|---|
| 1 | 5,457 | 485 hours |
| 3 | 16,371 | 1,455 hours |
| 5 | 27,285 | 2,425 hours |
| 10 | 54,570 | 4,850 hours |
| 15 | 81,855 | 7,275 hours |
| 20 | 109,140 | 9,700 hours |

Cumulative training audio represents repeated exposure across epochs, not unique audio recordings.

The table specifies mathematically calculated schedules; completed training steps must be established from training logs.

---

## 🧮 Mathematical Training Framework

### Low-Rank Adaptation

The adapted weight matrix is represented as:

```math
W' = W + \frac{\alpha}{r}\,BA
```

where $W$ = original weight matrix, $W'$ = adapted weight matrix, $A, B$ = low-rank trainable matrices, $\alpha$ = scaling coefficient, $r$ = adaptation rank.

For $\alpha = 64$ and $r = 32$:

```math
\frac{\alpha}{r} = \frac{64}{32} = 2 \quad\Rightarrow\quad W' = W + 2BA
```

### Trainable Parameter Ratio

```math
R = \frac{P_{\text{trainable}}}{P_{\text{transformer}}} \times 100 = \frac{36 \times 10^6}{520 \times 10^6} \times 100 \approx 6.92\%
```

<img src="assets/charts/lora_params_light.png#gh-light-mode-only" alt="36 M of 520 M parameters are trained with LoRA" width="100%">
<img src="assets/charts/lora_params_dark.png#gh-dark-mode-only" alt="36 M of 520 M parameters are trained with LoRA" width="100%">

### Speech Token Loss

```math
\mathcal{L}_{\text{speech}} = -\frac{1}{N_s} \sum_{i=1}^{N_s} \log P\left(s_i \mid s_1, \dots, s_{i-1},\, c\right)
```

where $N_s$ = number of target speech tokens, $s_i$ = target speech token, $c$ = conditioning (text, speaker embedding, reference prompt).

### Text Token Loss

```math
\mathcal{L}_{\text{text}} = -\frac{1}{N_t} \sum_{i=1}^{N_t} \log P\left(t_i \mid t_1, \dots, t_{i-1},\, c\right)
```

where $N_t$ = number of target text tokens, $t_i$ = target text token.

### Combined Training Objective

```math
\mathcal{L}_{\text{total}} = \mathcal{L}_{\text{speech}} + \lambda\,\mathcal{L}_{\text{text}}, \qquad \lambda = 0.1
```

### AdamW Optimisation

```math
m_t = \beta_1 m_{t-1} + (1-\beta_1)\,g_t \qquad v_t = \beta_2 v_{t-1} + (1-\beta_2)\,g_t^2
```

Bias-corrected estimates:

```math
\hat m_t = \frac{m_t}{1-\beta_1^t} \qquad \hat v_t = \frac{v_t}{1-\beta_2^t}
```

Parameter update:

```math
\theta_t = \theta_{t-1} - \eta\left[\frac{\hat m_t}{\sqrt{\hat v_t} + \epsilon} + \lambda_w\,\theta_{t-1}\right]
```

Configured values: $\beta_1 = 0.9$, $\beta_2 = 0.98$, $\eta = 10^{-4}$, $\lambda_w = 0.01$.

### Cosine Learning Rate Decay

```math
\eta_t = \eta_{\min} + \tfrac{1}{2}\left(\eta_{\max} - \eta_{\min}\right)\left[1 + \cos\left(\frac{\pi t}{T}\right)\right]
```

where $\eta_{\max}$ = maximum learning rate, $\eta_{\min}$ = minimum learning rate, $t$ = current decay step, $T$ = total decay steps.

For $\eta_{\max} = 10^{-4}$ and $\eta_{\min} = 0$ (after a 300-step linear warm-up):

```math
\eta_t = 5 \times 10^{-5}\left[1 + \cos\left(\frac{\pi t}{T}\right)\right]
```

<img src="assets/charts/lr_schedule_light.png#gh-light-mode-only" alt="Learning-rate schedule: 300-step warm-up then cosine decay" width="100%">
<img src="assets/charts/lr_schedule_dark.png#gh-dark-mode-only" alt="Learning-rate schedule: 300-step warm-up then cosine decay" width="100%">



---

## ⚡ Computational Efficiency

<details>
<summary><b>Show parameter storage calculations</b></summary>

PAMIR Mini is designed to balance neural speech synthesis capabilities with computational efficiency.

### Transformer Parameter Storage

```math
M = \frac{P \times B}{8}
```

where $P$ = number of parameters and $B$ = bits per parameter.

For 520,000,000 parameters:

| Numerical Precision | Bits | Theoretical Storage |
|---|---|---|
| FP32 | 32 | 2.08 GB |
| FP16 | 16 | 1.04 GB |
| BF16 | 16 | 1.04 GB |
| INT8 | 8 | 520 MB |
| INT4 | 4 | 260 MB |

<img src="assets/charts/storage_light.png#gh-light-mode-only" alt="Transformer weight storage by numerical precision" width="100%">
<img src="assets/charts/storage_dark.png#gh-dark-mode-only" alt="Transformer weight storage by numerical precision" width="100%">

These values represent parameter storage calculations and exclude runtime activations, quantisation metadata, decoder components, and additional tensors.

</details>

---

## ✨ Core Capabilities

- Persian (Dari) text-to-speech synthesis
- Authentic Afghan Persian pronunciation
- Zero-shot voice cloning
- Speaker-conditioned speech generation
- Neural acoustic modelling
- Educational narration
- Multimedia speech generation
- Linguistic preservation
- Resource-efficient inference
- Low-resource language research

---

## 📦 Model Files

| File | Size | Download |
|---|---|---|
| `pamir_t3.safetensors` | 2.14 GB | [⬇️ Download from BANFES CDN](https://cdn.banfes.cloud/media/models/pamir/v0.12/pamir_t3.safetensors) |
| `SHA256SUMS.txt` | — | [Checksum](https://cdn.banfes.cloud/media/models/pamir/v0.12/SHA256SUMS.txt) |

**SHA256:** `e9ceb5c40c12228fe165d3ee629a8517d8678b5998e5b42e8d14953cdd36792a`

```bash
# download and verify
curl -L -o pamir_t3.safetensors https://cdn.banfes.cloud/media/models/pamir/v0.12/pamir_t3.safetensors
sha256sum pamir_t3.safetensors   # must match the SHA256 above
```

Complete speech synthesis requires the compatible runtime, tokenizer, voice encoder, and speech generation decoder.
---

## 🚀 Usage

### Quick Start — make a voice-over in 4 steps

**Requirements:** Python 3.10–3.12 (tested on 3.12) · NVIDIA GPU with 6 GB+ VRAM recommended (CPU works, but slowly) · about 4 GB of free disk space.

**1. Get the code**

```bash
git clone https://github.com/BANFES-LIMITED/PAMIR.git
cd PAMIR
python -m venv .venv
# Windows: .venv\Scripts\activate      Linux / macOS: source .venv/bin/activate
```

**2. Install**

```bash
# GPU (CUDA 12.4) — skip this line for CPU
pip install torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cu124
pip install -r requirements.txt
```

**3. Download the model** — automatic on first run, or manually:

```bash
curl -L -o pamir_models/pamir_t3.safetensors --create-dirs https://cdn.banfes.cloud/media/models/pamir/v0.12/pamir_t3.safetensors
```

> In regions where Hugging Face is blocked, set a mirror before the first run:
> Windows `set HF_ENDPOINT=https://hf-mirror.com` · Linux/macOS `export HF_ENDPOINT=https://hf-mirror.com`

**4. Create speech**

```bash
# one sentence
python pamir_tts.py --ref my_voice.wav --text "سلام، به دنیای هوش مصنوعی پامیر خوش آمدید." --out hello.wav

# a full voice-over script (one sentence per line works best)
python pamir_tts.py --ref my_voice.wav --file example_script.txt --out voiceover.wav
```

`--ref` is a 5–10 second recording of the voice to use. The output is a 24 kHz WAV file.

### Making a good voice-over

| Tip | Why |
|---|---|
| Use a clean 5–10 s reference with one speaker, no music or echo | The voice is copied from this clip — noise is copied too |
| Write numbers as words (e.g. «دو هزار و بیست و شش») | The model reads letters, not digits |
| Keep sentences short (5–15 seconds each) | Long sentences can lose stability; the script splits long text automatically |
| Use punctuation (، . ؟) | Commas and full stops create natural pauses |
| Try another `--seed` if a line sounds wrong | Each seed gives a different take |
| `--exaggeration 0.3` calm · `0.5` normal · `0.8` expressive | Controls how expressive the delivery is |
| `--pause 0.6` | Longer silence between sentences |

**Several speakers (dialogue):** generate each speaker's lines with their own `--ref`, then join the files in any audio editor, or run the script once per speaker and number the outputs.

> ⚠️ Only clone a voice with the speaker's permission, and disclose AI-generated speech in public content.

### Options

| Option | Default | Description |
|---|---|---|
| `--ref` | required | Reference voice recording (WAV/MP3) |
| `--text` / `--file` | — | Dari text, or a UTF-8 text file |
| `--out` | `pamir_output.wav` | Output file |
| `--models` | `pamir_models` | Folder for downloaded model files |
| `--weights` | auto-download | Path to an existing `pamir_t3.safetensors` |
| `--pause` | `0.45` | Silence between sentences (seconds) |
| `--exaggeration` | `0.5` | Expressiveness (0.25–1.0) |
| `--temperature` | `0.8` | Variation in delivery |
| `--seed` | `0` | Random seed |

### Usage notes

PAMIR Mini processes Persian (Dari) textual input and supports speaker-conditioned speech synthesis through authorised reference recordings.

### Example Input

<div dir="rtl">

```
سلام، به دنیای هوش مصنوعی پامیر خوش آمدید.

پامیر با هدف توسعه فناوری‌های هوش مصنوعی برای
زبان فارسی دری و گسترش دسترسی به فناوری‌های
پیشرفته گفتاری توسعه یافته است.
```

</div>

### Input Configuration

| Parameter | Recommended Value |
|---|---|
| Input language | Persian (Dari) |
| Text encoding | UTF-8 |
| Reference audio duration | 5–10 seconds |
| Reference speaker count | 1 |
| Background noise | Minimal |
| Recommended text length | Short sentences |
| Number formatting | Written Persian words |

### Output Configuration

| Parameter | Value |
|---|---|
| Audio format | WAV |
| Sampling rate | 24,000 Hz |
| Channels | Mono |
| Speech language | Persian (Dari) |

---

## 📊 Evaluation Framework

<details>
<summary><b>Show evaluation metrics and formulas</b></summary>

The PAMIR evaluation framework focuses on intelligibility, pronunciation accuracy, acoustic quality, speech naturalness, and speaker similarity.

### Character Error Rate (CER)

```math
\text{CER} = \frac{S_c + D_c + I_c}{N_c} \times 100
```

where $S_c$ = substitutions, $D_c$ = deletions, $I_c$ = insertions, $N_c$ = reference character count.

### Word Error Rate (WER)

```math
\text{WER} = \frac{S_w + D_w + I_w}{N_w} \times 100
```

where $S_w$ = substitutions, $D_w$ = deletions, $I_w$ = insertions, $N_w$ = reference word count.

### Mean Opinion Score (MOS)

```math
\text{MOS} = \frac{1}{n}\sum_{i=1}^{n} R_i
```

where $R_i$ = individual human rating and $n$ = number of ratings. Standard rating scale: 1–5.

### Speaker Similarity

```math
\text{SIM}(A,B) = \frac{A \cdot B}{\lVert A \rVert\,\lVert B \rVert}
```

where $A$ = reference speaker embedding and $B$ = generated speaker embedding. Range: $-1$ to $1$.

### Real-Time Factor (RTF)

```math
\text{RTF} = \frac{T_{\text{generation}}}{T_{\text{audio}}}
```

where $T_{\text{generation}}$ = generation time and $T_{\text{audio}}$ = audio duration. Values below 1 indicate generation faster than real-time playback.

### Evaluation Metrics

| Metric | Measurement Objective |
|---|---|
| CER | Character-level intelligibility |
| WER | Word-level intelligibility |
| MOS | Human-perceived speech quality |
| Speaker similarity | Voice representation consistency |
| Pronunciation accuracy | Persian (Dari) phonetic accuracy |
| Regional accent evaluation | Linguistic consistency |
| RTF | Computational inference efficiency |

Empirical benchmark scores are not specified without corresponding evaluation records.

</details>

---

## 🌍 Applications

PAMIR is designed to advance Persian (Dari) speech artificial intelligence across multiple domains:

- Digital education
- AI-powered learning platforms
- Educational video production
- Audiobooks
- Virtual assistants
- Accessibility technologies
- Multimedia production
- Digital broadcasting
- Computational linguistics
- Cultural preservation
- Human-computer interaction
- Artificial intelligence research

---

## ⚠️ Limitations

PAMIR Mini remains an actively developing speech synthesis model. Current potential limitations include:

- Variability in rare-word pronunciation.
- Inconsistent pronunciation of certain personal names.
- Uneven representation of regional linguistic varieties.
- Reduced stability in extended speech generation.
- Occasional acoustic artefacts.
- Dependence on reference audio quality.
- Limited Latin-script processing.

The BANFES AI Research & Development Team continues to improve model robustness, linguistic accuracy, expressive speech generation, and regional pronunciation coverage.

---

## 🛡️ Responsible Artificial Intelligence

BANFES Limited is committed to responsible artificial intelligence research and development.

PAMIR must not be used for:

- Unauthorised voice cloning
- Identity impersonation
- Fraudulent activities
- Fabricated statements
- Deceptive synthetic media
- False evidence
- Manipulation of public information

Users must obtain informed consent before cloning an individual's voice.

AI-generated speech should be appropriately disclosed when used in public-facing content.

---

## 📜 Licence

PAMIR Mini v0.12 is intended for distribution under the Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0) licence.

Great PAMIR v0.14 is a commercial product of BANFES Limited and is not covered by this licence. Commercial licensing and pricing will be announced soon.

Use, modification, and redistribution are subject to applicable attribution requirements, third-party notices, and intellectual property rights.

Commercial use requires appropriate authorisation.

https://creativecommons.org/licenses/by-nc/4.0/

### Base Model

PAMIR Mini is fine-tuned from [Chatterbox](https://huggingface.co/ResembleAI/chatterbox) by Resemble AI (MIT licence).

---

## 🗺️ Research and Development Roadmap

- Expanded Persian (Dari) speech datasets.
- Increased linguistic and regional diversity.
- Human-verified linguistic annotations.
- Advanced emotional speech generation.
- Improved long-form synthesis.
- Enhanced acoustic consistency.
- Real-time speech generation.
- Multilingual speech technologies.
- Independent scientific benchmarking.
- Continued development of the PAMIR model family.

---

## 🔭 Vision

PAMIR represents BANFES Limited's commitment to advancing artificial intelligence technologies for Persian (Dari).

Our vision is to preserve linguistic identity, expand digital accessibility, support technological innovation, and establish new opportunities for research and education through advanced speech artificial intelligence.

---

## 📝 Citation

```bibtex
@misc{pamir_mini_2026,
  title       = {{PAMIR} Mini: Persian (Dari) Text-to-Speech and Zero-Shot Voice Cloning},
  author      = {Vahidi, Abdul Razaq and Akbari, Murtaza and {BANFES AI Research and Development Team}},
  year        = {2026},
  version     = {0.12},
  institution = {BANFES Limited},
  note        = {PAMIR Speech AI Research Initiative}
}
```

---

<div align="center">

<img src="assets/banner.png" alt="PAMIR" width="60%">

**PAMIR Mini v0.12 (research) · Great PAMIR v0.14 (commercial — pricing coming soon)**

Developed by Abdul Razaq Vahidi, Murtaza Akbari & BANFES AI Research & Development Team

BANFES Limited © 2026

* :heart: Bringing Persian (Dari) to the Future of Artificial Intelligence.*

</div>
