#!/usr/bin/env python3
"""قالب ١: نص → تعليق صوتي.

الاستخدام:
    python3 templates/01_voiceover.py input/script.txt output/voice.mp3
    python3 templates/01_voiceover.py input/script.txt output/voice.mp3 --voice ar-EG-ShakirNeural

محتاج مكتبة edge-tts (موجودة في requirements.txt) وإنترنت وقت التشغيل.
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import CONFIG, ensure_parent, fail, need, ok, say  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description="يحوّل ملف نصي إلى تعليق صوتي mp3.")
    parser.add_argument("script", help="ملف النص (txt أو md)")
    parser.add_argument("output", help="ملف الصوت الناتج (mp3)")
    parser.add_argument("--voice", default=CONFIG["voice"], help="اسم الصوت")
    args = parser.parse_args()

    if not os.path.isfile(args.script):
        fail(f"مش لاقي ملف النص: {args.script}")

    ensure_parent(args.output)

    if shutil.which("edge-tts"):
        cmd = ["edge-tts"]
    else:
        # لو الأمر مش متسطّب، بنجرّبه كوحدة بايثون
        probe = subprocess.run(
            [sys.executable, "-m", "edge_tts", "--help"], capture_output=True
        )
        if probe.returncode != 0:
            fail("مكتبة edge-tts مش متسطّبة.\n  شغّل: pip install -r templates/requirements.txt")
        cmd = [sys.executable, "-m", "edge_tts"]

    say(f"بنولّد الصوت «{args.voice}» من {args.script}")
    result = subprocess.run(
        cmd + ["--file", args.script, "--voice", args.voice, "--write-media", args.output],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        tail = (result.stderr or "").strip().splitlines()[-10:]
        fail("توليد الصوت فشل. آخر الرسائل:\n  " + "\n  ".join(tail))

    if not os.path.isfile(args.output):
        fail("الأمر خلص من غير ما يطلع ملف صوت. جرّب تشوف الرسائل فوق.")

    size = os.path.getsize(args.output) / 1024
    ok(f"الصوت جاهز: {args.output} ({size:.0f} كيلوبايت)")


if __name__ == "__main__":
    main()
