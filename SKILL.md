---
name: piper-hindi-tts
description: >-
  Generate fast, 100% offline Hindi speech audio (.wav) locally on CPU using
  Piper TTS with the bundled hi_IN-pratham-medium voice (or any local Piper
  .onnx model). Use when the user asks to generate Hindi audio, voiceovers,
  narration, or text-to-speech locally with Piper TTS without cloud APIs.
---

# Piper Hindi TTS

Generate clean, CPU-friendly, offline Hindi (Devanagari) speech as a mono
22.05 kHz 16-bit PCM `.wav` file using **Piper TTS** with the bundled
`hi_IN-pratham-medium.onnx` model.

No cloud API keys or GPU required.

---

## 1. First-Time Setup

Run these commands from the skill directory (replace `<skill_dir>` with the
actual installed path of this skill):

1. Install Python dependency:
   ```bash
   python -m pip install -r <skill_dir>/requirements.txt
   ```
2. Verify the bundled model (`hi_IN-pratham-medium.onnx` + `.onnx.json`) and
   `piper-tts` are ready:
   ```bash
   python <skill_dir>/run.py --check
   ```
   If the model files are missing or you want to download another Piper voice
   (for example `en_US-lessac-medium`), run:
   ```bash
   python <skill_dir>/run.py --setup
   # or: python <skill_dir>/run.py --setup <voice_name>
   ```

---

## 2. Generate Audio

Entry point: [run.py](./run.py)

### Recommended for Hindi / Multi-line Text (UTF-8 File)

Write the text to a UTF-8 `.txt` file first and pass `-f` / `--input`. This
avoids shell encoding issues with Devanagari on Windows PowerShell/cmd.

```bash
python <skill_dir>/run.py -f script.txt -o output.wav
```

### Direct Text Argument

```bash
python <skill_dir>/run.py "नमस्ते, यह एक लोकल हिंदी वॉइसओवर है।" -o output.wav
```

### Stdin Pipe

```bash
echo "नमस्ते दुनिया।" | python <skill_dir>/run.py -o output.wav
```

### Useful Options

| Flag | Default | Description |
| :--- | :--- | :--- |
| `-f`, `--input` | — | Read UTF-8 text from a file |
| `-o`, `--output` | `<skill_dir>/output.wav` | Output `.wav` path |
| `-m`, `--model` | First `*.onnx` in `<skill_dir>` | Path to a Piper `.onnx` model (requires matching `.onnx.json`) |
| `-s`, `--speed` | `1.0` | Speech speed (`> 1.0` faster, `< 1.0` slower, e.g. `0.9` or `1.2`) |
| `--volume` | `1.0` | Audio volume multiplier (`>= 0`) |
| `--noise-scale` | model default | Generator noise / expressiveness variation |
| `--noise-w` | model default | Phoneme width / duration variation |
| `--setup [VOICE]` | `hi_IN-pratham-medium` | Download a Piper voice into `<skill_dir>` |
| `--check` | — | Check that `piper-tts` and model files are ready |

---

## 3. Hindi Text Tips

- Write Hindi in **Devanagari** script (avoid Roman/Hinglish spellings for best
  pronunciation).
- Use `।` or `.` at sentence ends and `,` for natural pauses. `espeak-ng` (`hi`)
  handles Devanagari danda `।` natively.
- Keep default `--speed 1.0` for natural narration; use `0.9`–`0.95` for
  slower storytelling or `1.1`–`1.25` for faster reels/shorts.

---

## 4. Verification Checklist

Before returning audio to the user:
1. Confirm `python <skill_dir>/run.py --check` exits with code `0`.
2. Verify the output `.wav` file exists, is non-empty, and report its path and
   duration (printed automatically as `Saved: <path> (<duration>s)`).
