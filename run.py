import argparse
import sys
import wave
from pathlib import Path


DEFAULT_VOICE = "hi_IN-pratham-medium"


def positive_speed(value: str) -> float:
    speed = float(value)
    if speed <= 0:
        raise argparse.ArgumentTypeError("speed must be greater than 0")
    return speed


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    default_models = sorted(script_dir.glob("*.onnx"))

    parser = argparse.ArgumentParser(
        description="Generate speech from text using the local Piper TTS model."
    )
    parser.add_argument("text", nargs="?", help="Text to speak (reads stdin if omitted)")
    parser.add_argument("-f", "--input", type=Path, help="Read UTF-8 text from a file")
    parser.add_argument(
        "-m",
        "--model",
        type=Path,
        default=default_models[0] if default_models else script_dir / f"{DEFAULT_VOICE}.onnx",
    )
    parser.add_argument("-o", "--output", type=Path, default=script_dir / "output.wav")
    parser.add_argument("-s", "--speed", type=positive_speed, default=1.0, help="Speech speed (default: 1.0; 1.5 is faster)")
    parser.add_argument("--noise-scale", type=float, default=None)
    parser.add_argument("--noise-w", type=float, default=None)
    parser.add_argument("--volume", type=float, default=1.0)
    parser.add_argument(
        "--setup",
        nargs="?",
        const=DEFAULT_VOICE,
        metavar="VOICE",
        help=f"Download a Piper voice model into the skill folder (default: {DEFAULT_VOICE})",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify piper-tts and the local model files are ready",
    )
    args = parser.parse_args()
    if args.text is not None and args.input is not None:
        parser.error("pass either text or --input, not both")
    if args.volume < 0:
        parser.error("volume must be zero or greater")

    try:
        from piper.config import SynthesisConfig
        from piper.voice import PiperVoice
    except ImportError:
        parser.exit(
            2,
            "Error: Piper TTS is not installed.\n"
            "Install it with: python -m pip install -r requirements.txt\n",
        )

    if args.setup:
        from piper.download_voices import download_voice

        download_voice(args.setup, script_dir)
        print(f"Downloaded voice '{args.setup}' to {script_dir}")
        return 0

    config_path = Path(f"{args.model}.json")
    if args.check:
        missing = [p for p in (args.model, config_path) if not p.is_file()]
        if missing:
            parser.exit(
                1,
                "Missing model file(s):\n"
                + "\n".join(f"  - {p}" for p in missing)
                + "\nRun: python run.py --setup\n",
            )
        print(f"OK: piper-tts ready, model={args.model}")
        return 0

    if not args.model.is_file() or not config_path.is_file():
        parser.error(
            f"model or config not found: {args.model}\n"
            "Run: python run.py --setup"
        )

    voice = PiperVoice.load(args.model, config_path=config_path)
    syn_config = SynthesisConfig(
        length_scale=1.0 / args.speed,
        noise_scale=args.noise_scale,
        noise_w_scale=args.noise_w,
        volume=args.volume,
    )

    args.output.parent.mkdir(parents=True, exist_ok=True)

    def save_speech(text: str, output_path: Path) -> None:
        with wave.open(str(output_path), "wb") as wav_file:
            voice.synthesize_wav(text, wav_file, syn_config=syn_config)
            duration = wav_file.getnframes() / wav_file.getframerate()
        print(f"Saved: {output_path} ({duration:.2f}s)")

    if args.text is not None:
        text = args.text.strip()
        if not text:
            parser.error("no text supplied")
        save_speech(text, args.output)
    elif args.input is not None:
        if not args.input.is_file():
            parser.error(f"input file not found: {args.input}")
        text = args.input.read_text(encoding="utf-8").strip()
        if not text:
            parser.error("no text supplied")
        save_speech(text, args.output)
    elif not sys.stdin.isatty():
        if hasattr(sys.stdin, "reconfigure"):
            sys.stdin.reconfigure(encoding="utf-8")
        text = sys.stdin.read().strip()
        if not text:
            parser.error("no text supplied")
        save_speech(text, args.output)
    else:
        print("Type text and press Enter to create a WAV. Press Ctrl+C to exit.")
        output_stem = args.output.with_suffix("")
        count = 1
        try:
            while True:
                text = input("> ").strip()
                if not text:
                    continue
                output_path = output_stem.with_name(f"{output_stem.name}_{count:03d}.wav")
                save_speech(text, output_path)
                count += 1
        except (KeyboardInterrupt, EOFError):
            print("\nStopped.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
