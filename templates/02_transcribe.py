#!/usr/bin/env python3
"""قالب ٢: صوت أو فيديو → ملف ترجمة .srt

الاستخدام:
    python3 templates/02_transcribe.py input/voice.mp3 output/subs.srt
    python3 templates/02_transcribe.py input/voice.mp3 output/subs.srt --model small

محتاج مكتبة faster-whisper. أول مرة هيتنزّل الموديل (بيحتاج إنترنت).
"""

from __future__ import annotations

import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import CONFIG, ensure_parent, fail, ok, say  # noqa: E402


def srt_time(seconds: float) -> str:
    """يحوّل الثواني لصيغة التوقيت في SRT."""
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main() -> None:
    parser = argparse.ArgumentParser(description="يحوّل الصوت إلى ملف ترجمة srt.")
    parser.add_argument("input", help="ملف الصوت أو الفيديو")
    parser.add_argument("output", help="ملف الترجمة الناتج (srt)")
    parser.add_argument("--model", default="small", help="حجم الموديل: tiny/base/small/medium/large-v3")
    parser.add_argument("--language", default=CONFIG["language"], help="لغة الكلام، مثل ar")
    args = parser.parse_args()

    if not os.path.isfile(args.input):
        fail(f"مش لاقي الملف: {args.input}")

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        fail("مكتبة faster-whisper مش متسطّبة.\n  شغّل: pip install -r templates/requirements.txt")

    ensure_parent(args.output)

    say(f"بنحمّل الموديل «{args.model}» (أول مرة بس بيتنزّل)")
    model = WhisperModel(args.model, device="cpu", compute_type="int8")

    say("بنفرّغ الكلام...")
    segments, info = model.transcribe(args.input, language=args.language)

    lines: list[str] = []
    count = 0
    for i, seg in enumerate(segments, start=1):
        text = seg.text.strip()
        if not text:
            continue
        lines.append(str(i))
        lines.append(f"{srt_time(seg.start)} --> {srt_time(seg.end)}")
        lines.append(text)
        lines.append("")
        count += 1

    if count == 0:
        fail("مفيش كلام اتفرّغ. اتأكد إن الملف فيه صوت واضح.")

    with open(args.output, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines))

    ok(f"الترجمة جاهزة: {args.output} ({count} مقطع، اللغة: {info.language})")


if __name__ == "__main__":
    main()
