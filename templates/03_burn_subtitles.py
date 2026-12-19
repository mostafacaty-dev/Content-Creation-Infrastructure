#!/usr/bin/env python3
"""قالب ٣: يحرق الترجمة على الفيديو (الترجمة تبقى جزء من الصورة).

الاستخدام:
    python3 templates/03_burn_subtitles.py input/video.mp4 input/subs.srt output/final.mp4
    python3 templates/03_burn_subtitles.py input/video.mp4 input/subs.srt output/final.mp4 --size 20 --margin 120

محتاج FFmpeg بس.
"""

from __future__ import annotations

import argparse
import os
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import CONFIG, ensure_parent, fail, need, ok, run, say  # noqa: E402


def subtitle_filter(srt_name: str, font: str, size: int, margin: int) -> str:
    """يبني فلتر الترجمة مع ستايل واضح ومقروء."""
    style = (
        f"FontName={font}"
        f"\\,FontSize={size}"
        "\\,PrimaryColour=&H00FFFFFF"
        "\\,OutlineColour=&H00000000"
        "\\,BorderStyle=1"
        "\\,Outline=2"
        "\\,Shadow=0"
        "\\,Alignment=2"
        f"\\,MarginV={margin}"
    )
    return f"subtitles={srt_name}:force_style={style}"


def main() -> None:
    parser = argparse.ArgumentParser(description="يحرق ملف ترجمة على فيديو.")
    parser.add_argument("video", help="ملف الفيديو الأصلي")
    parser.add_argument("subtitle", help="ملف الترجمة (srt أو ass)")
    parser.add_argument("output", help="ملف الفيديو الناتج")
    parser.add_argument("--font", default=CONFIG["subtitle_font"], help="اسم الخط")
    parser.add_argument("--size", type=int, default=18, help="حجم الخط")
    parser.add_argument("--margin", type=int, default=90, help="المسافة من تحت")
    args = parser.parse_args()

    need("ffmpeg", "نزّل FFmpeg من https://ffmpeg.org/download.html وحط مجلد bin في الـ PATH.")
    for path in (args.video, args.subtitle):
        if not os.path.isfile(path):
            fail(f"مش لاقي الملف: {path}")

    ensure_parent(args.output)

    # ننسخ الترجمة باسم بسيط جانب الفيديو، عشان FFmpeg ميتلغبطش في المسارات
    workdir = os.path.dirname(os.path.abspath(args.output)) or "."
    temp_name = "_subs_temp.srt"
    temp_path = os.path.join(workdir, temp_name)
    shutil.copyfile(args.subtitle, temp_path)

    say("بنحرق الترجمة على الفيديو (بياخد وقت على حسب طول الفيديو)")
    try:
        run(
            [
                "ffmpeg",
                "-y",
                "-i",
                os.path.abspath(args.video),
                "-vf",
                subtitle_filter(temp_name, args.font, args.size, args.margin),
                "-c:v",
                "libx264",
                "-preset",
                "medium",
                "-crf",
                "20",
                "-c:a",
                "copy",
                os.path.abspath(args.output),
            ],
            cwd=workdir,
        )
    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)

    if not os.path.isfile(args.output):
        fail("مفيش فيديو اتطلع. شوف رسائل FFmpeg فوق.")
    ok(f"الفيديو بالترجمة جاهز: {args.output}")


if __name__ == "__main__":
    main()
