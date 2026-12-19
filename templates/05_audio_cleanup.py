#!/usr/bin/env python3
"""قالب ٥: تنضيف الصوت وتوحيد مستواه.

الاستخدام:
    python3 templates/05_audio_cleanup.py input/voice.mp3 output/voice_clean.wav

بيشيل الترددات المنخفضة (دوشة)، وبينضّف الأعلى، وبيوحّد مستوى الصوت لمعيار النشر.
محتاج FFmpeg بس.
"""

from __future__ import annotations

import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ensure_parent, fail, need, ok, run, say  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description="ينضّف الصوت ويوحّد مستواه.")
    parser.add_argument("input", help="ملف الصوت الأصلي")
    parser.add_argument("output", help="ملف الصوت الناتج (wav مستحسن)")
    args = parser.parse_args()

    need("ffmpeg", "نزّل FFmpeg من https://ffmpeg.org/download.html وحط مجلد bin في الـ PATH.")
    if not os.path.isfile(args.input):
        fail(f"مش لاقي الملف: {args.input}")
    ensure_parent(args.output)

    say("بننضّف الصوت ونوحّد مستواه")
    run(
        [
            "ffmpeg",
            "-y",
            "-i",
            os.path.abspath(args.input),
            "-af",
            "highpass=f=80,lowpass=f=13000,loudnorm=I=-16:TP=-1.5:LRA=11",
            "-ar",
            "48000",
            os.path.abspath(args.output),
        ]
    )
    ok(f"الصوت النضيف جاهز: {args.output}")


if __name__ == "__main__":
    main()
