"""Turn an owner briefing (markdown) into a natural-sounding MP3.

Usage:
  python tools/briefing.py briefings/2026-01-01-briefing-01.md
  python tools/briefing.py briefings/x.md --voice en-US-AvaMultilingualNeural --rate +0%

Voice, in order of priority:
  1. --voice on the command line
  2. BRIEFING_VOICE environment variable
  3. "voice" in tools/briefing.config.json (copy briefing.config.example.json)
  4. built-in default below
Rate likewise: --rate, BRIEFING_RATE, "rate" in the config file, then "-5%".

Good free Microsoft neural voices (via edge-tts; run `edge-tts --list-voices` for all):
  en-US-AvaMultilingualNeural   en-US-AndrewMultilingualNeural   en-US-JennyNeural
  en-GB-SoniaNeural             en-GB-RyanNeural                 en-AU-NatashaNeural
  en-ZA-LeahNeural              en-IE-EmilyNeural                en-IN-NeerjaNeural

PRIVACY: the briefing text is sent to Microsoft's speech service to be turned into
audio. Never put passwords, learner personal details or other private data in a briefing.

Install: python -m pip install --user edge-tts
Output: same path with .mp3 (or --out).
"""
import argparse
import asyncio
import json
import os
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

BUILTIN_VOICE = "en-US-AvaMultilingualNeural"
BUILTIN_RATE = "-5%"
CONFIG = Path(__file__).resolve().parent / "briefing.config.json"


def load_config() -> dict:
    if CONFIG.exists():
        try:
            return json.loads(CONFIG.read_text(encoding="utf-8"))
        except Exception as e:
            print(f"warning: could not read {CONFIG}: {e}", file=sys.stderr)
    return {}


def to_speech_text(md: str) -> str:
    lines = []
    in_fence = False
    for line in md.splitlines():
        s = line.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or not s or s.startswith("<!--") or s.startswith("|"):
            continue
        s = re.sub(r"^#+\s*", "", s)
        s = re.sub(r"^[-*]\s+", "", s)
        s = re.sub(r"^\d+\.\s+", "", s)
        s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
        s = s.replace("**", "").replace("`", "").replace("_", " ")
        if s and s[-1] not in ".!?:":
            s += "."
        lines.append(s)
    return "\n".join(lines)


async def speak(text: str, out: Path, voice: str, rate: str) -> None:
    import edge_tts
    await edge_tts.Communicate(text, voice, rate=rate).save(str(out))


def main() -> int:
    cfg = load_config()
    ap = argparse.ArgumentParser(description="Markdown briefing to MP3 (edge-tts).")
    ap.add_argument("file")
    ap.add_argument("--voice")
    ap.add_argument("--rate", help="speaking speed, e.g. -5%% or +0%%")
    ap.add_argument("--out")
    a = ap.parse_args()
    voice = a.voice or os.environ.get("BRIEFING_VOICE") or cfg.get("voice") or BUILTIN_VOICE
    rate = a.rate or os.environ.get("BRIEFING_RATE") or cfg.get("rate") or BUILTIN_RATE
    src = Path(a.file)
    out = Path(a.out) if a.out else src.with_suffix(".mp3")
    text = to_speech_text(src.read_text(encoding="utf-8"))
    if not text:
        print("empty briefing", file=sys.stderr)
        return 1
    try:
        asyncio.run(speak(text, out, voice, rate))
    except ImportError:
        print("edge-tts is missing. Run: python -m pip install --user edge-tts", file=sys.stderr)
        return 2
    except Exception as e:
        print(f"speech failed (offline or blocked?): {e}", file=sys.stderr)
        return 3
    words = len(text.split())
    print(f"{out}  ({words} words, about {round(words / 150, 1)} min, voice {voice})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
