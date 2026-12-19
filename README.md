# Piper Hindi TTS (AI Agent Skill)

A fast, **100% offline** Hindi Text-to-Speech (TTS) tool packaged as an AI Agent
Skill using **[Piper TTS](https://github.com/OHF-voice/piper1-gpl)** and the
bundled **`hi_IN-pratham-medium`** voice model.

Runs locally on CPU with no API keys, no subscriptions, and no cloud uploads.

> **हिंदी सारांश:** यह एक ऑफलाइन हिंदी TTS स्किल है, जिसमें `hi_IN-pratham-medium.onnx`
> मॉडल और `.onnx.json` कॉन्फ़िग पहले से शामिल हैं। किसी भी AI एजेंट को इस रेपो का लिंक
> देकर इसे इंस्टॉल करवा सकते हैं। बस `requirements.txt` इंस्टॉल होने के बाद *"इस स्किल की
> मदद से इस टेक्स्ट का ऑडियो बनाओ"* बोलें और यह `.wav` फाइल जनरेट कर देगा।

---

## Features

- **100% offline & CPU-friendly** — works on Windows, macOS, and Linux without a GPU.
- **Model bundled in repo** — `hi_IN-pratham-medium.onnx` (~63 MB) and `hi_IN-pratham-medium.onnx.json` are included so cloning is ready to use after `pip install`.
- **Natural Hindi voice** — 22.05 kHz, mono, 16-bit PCM WAV.
- **Agent-ready `SKILL.md`** — compatible with Antigravity, Claude Code, Cursor, Codex, and any agent that reads `SKILL.md`.
- **UTF-8 safe** — supports `-f` / `--input` to read Devanagari files cleanly without Windows terminal encoding issues.
- **Multi-voice capable** — pass `-m path/to/voice.onnx` or `--setup <voice_name>` to download and use any other Piper voice.

---

## Repository Structure

```text
universal-tts-skill/
├── SKILL.md                        # Agent skill instructions & frontmatter
├── README.md                       # Documentation & installation guide
├── run.py                          # CLI entry point (setup, check, synthesize)
├── requirements.txt                # Python dependency (piper-tts>=1.3.0)
├── hi_IN-pratham-medium.onnx       # Bundled Hindi Piper voice model (~63 MB)
├── hi_IN-pratham-medium.onnx.json  # Bundled voice config (~5 KB)
└── .gitignore                      # Excludes generated *.wav & Python caches
```

---

## Requirements

- **Python 3.9+** (tested on Python 3.11 on Windows)
- **Internet once** to install `piper-tts` (`pip install -r requirements.txt`). Audio generation is 100% offline afterwards.

---

## Install as an AI Agent Skill

### Option 1: Ask Your AI Agent Directly

Paste this prompt into any AI coding agent:

```text
Download and set up the Piper Hindi TTS skill from
https://github.com/narwalindustries/universal-tts-skill.git
Install its Python dependencies from requirements.txt and verify it with
`python run.py --check`. Then use this skill whenever I ask you to generate
Hindi audio.
```

### Option 2: Manual Install

Clone into your agent's skills directory:

- **Antigravity (Global — all projects):**
  ```bash
  git clone https://github.com/narwalindustries/universal-tts-skill.git ~/.gemini/config/skills/piper-hindi-tts
  ```
- **Antigravity (Single workspace):**
  ```bash
  git clone https://github.com/narwalindustries/universal-tts-skill.git .agents/skills/piper-hindi-tts
  ```
- **Claude Code (Global):**
  ```bash
  git clone https://github.com/narwalindustries/universal-tts-skill.git ~/.claude/skills/piper-hindi-tts
  ```

Then install `piper-tts` and verify:

```bash
cd piper-hindi-tts
python -m pip install -r requirements.txt
python run.py --check
```

Expected output:

```text
OK: piper-tts ready, model=.../hi_IN-pratham-medium.onnx
```

---

## Usage

### 1. From a UTF-8 Text File (Recommended for Hindi)

```bash
python run.py -f story.txt -o output.wav
```

### 2. Direct Text Argument

```bash
python run.py "नमस्ते, यह एक ऑफलाइन हिंदी वॉइसओवर है।" -o output.wav
```

### 3. From Stdin

```bash
echo "नमस्ते दुनिया।" | python run.py -o output.wav
```

### 4. Interactive Mode

Run with no text arguments to type lines one by one (`output_001.wav`, `output_002.wav`, ...):

```bash
python run.py
```

### 5. Adjust Speed, Volume, or Voice

```bash
# Slightly slower narration
python run.py -f story.txt -o story.wav -s 0.9

# Faster speech + slightly louder
python run.py -f story.txt -o reel.wav -s 1.2 --volume 1.15

# Download and use a different Piper voice
python run.py --setup en_US-lessac-medium
python run.py -m en_US-lessac-medium.onnx "Hello world!" -o hello.wav
```

---

## CLI Reference

| Flag | Default | Description |
| :--- | :--- | :--- |
| `text` | — | Text to synthesize (if omitted, reads `--input`, stdin, or starts interactive mode) |
| `-f`, `--input` | — | Read UTF-8 text from a file |
| `-m`, `--model` | First `*.onnx` in repo folder | Path to Piper `.onnx` model (needs matching `.onnx.json`) |
| `-o`, `--output` | `output.wav` | Output `.wav` file path |
| `-s`, `--speed` | `1.0` | Speech speed (`> 1.0` faster, `< 1.0` slower) |
| `--volume` | `1.0` | Output volume multiplier (`>= 0`) |
| `--noise-scale` | model default | Generator noise scale |
| `--noise-w` | model default | Phoneme width noise scale |
| `--setup [VOICE]` | `hi_IN-pratham-medium` | Download a Piper voice model and config into the skill folder (if missing or adding another voice) |
| `--check` | — | Verify `piper-tts` and model files exist and are ready |

---

## Asking Your Agent to Generate Audio

Once installed, simply ask in Hindi or English:

- *"इस टेक्स्ट का हिंदी ऑडियो बना दो: ..."*
- *"Generate a slow Hindi voiceover from `script.txt` using the piper-hindi-tts skill and save it as `voiceover.wav`."*

---

## Troubleshooting

- **`Error: Piper TTS is not installed.`**
  Run `python -m pip install -r requirements.txt`.
- **`model or config not found`**
  Run `python run.py --setup` to re-download `hi_IN-pratham-medium.onnx` and `.onnx.json` (or pass `-m` pointing to an existing pair).
- **Garbled Hindi characters on Windows**
  Save your text as a UTF-8 `.txt` file and pass `-f your_file.txt` instead of piping text through PowerShell.
- **Model download fails (`--setup`)**
  Download manually from Hugging Face and place both files next to `run.py`:
  - `https://huggingface.co/rhasspy/piper-voices/resolve/main/hi/hi_IN/pratham/medium/hi_IN-pratham-medium.onnx`
  - `https://huggingface.co/rhasspy/piper-voices/resolve/main/hi/hi_IN/pratham/medium/hi_IN-pratham-medium.onnx.json`

---

## Credits & License

- TTS engine: [OHF-voice/piper1-gpl](https://github.com/OHF-voice/piper1-gpl) (`piper-tts`, GPL-3.0-or-later).
- Voice model: `hi_IN-pratham-medium` from [rhasspy/piper-voices](https://huggingface.co/rhasspy/piper-voices).
