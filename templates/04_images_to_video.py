#!/usr/bin/env python3
"""قالب ٤: صور → فيديو (سلايد شو بمقاس موحّد).

الاستخدام:
    python3 templates/04_images_to_video.py --images input/images --output output/slides.mp4
    python3 templates/04_images_to_video.py --images input/images --output output/slides.mp4 --seconds 3

محتاج FFmpeg بس.
"""

from __future__ import annotations

import argparse
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import CONFIG, ensure_parent, images_in, need, ok, run, say  # noqa: E402


def build_concat_file(images: list[str], seconds: float, path: str) -> None:
    """يكتب ملف القائمة اللي FFmpeg بيقرا منه الصور ومدتها."""
    # بنكتب المسارات كاملة عشان FFmpeg يلاقي الصور مهما كان مكان التشغيل
    absolute = [os.path.abspath(image) for image in images]
    with open(path, "w", encoding="utf-8") as handle:
        for image in absolute:
            handle.write(f"file '{image}'\n")
            handle.write(f"duration {seconds}\n")
        # FFmpeg بيحتاج آخر صورة مكررة عشان يحسب مدتها
        handle.write(f"file '{absolute[-1]}'\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="يحوّل مجلد صور إلى فيديو.")
    parser.add_argument("--images", default="input/images", help="مجلد الصور")
    parser.add_argument("--output", default="output/slides.mp4", help="ملف الفيديو الناتج")
    parser.add_argument("--seconds", type=float, default=CONFIG["seconds_per_image"], help="ثواني كل صورة")
    args = parser.parse_args()

    need("ffmpeg", "نزّل FFmpeg من https://ffmpeg.org/download.html وحط مجلد bin في الـ PATH.")
    images = images_in(args.images)
    ensure_parent(args.output)

    say(f"لاقينا {len(images)} صورة، كل صورة {args.seconds} ثانية")
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as handle:
        list_path = handle.name
    build_concat_file(images, args.seconds, list_path)

    vf = (
        f"scale={CONFIG['width']}:{CONFIG['height']}:force_original_aspect_ratio=increase,"
        f"crop={CONFIG['width']}:{CONFIG['height']},"
        f"fps={CONFIG['fps']},format=yuv420p"
    )
    try:
        run(
            [
                "ffmpeg",
                "-y",
                "-f",
                "concat",
                "-safe",
                "0",
                "-i",
                list_path,
                "-vf",
                vf,
                "-c:v",
                "libx264",
                "-preset",
                "medium",
                "-crf",
                "20",
                os.path.abspath(args.output),
            ]
        )
    finally:
        os.remove(list_path)

    ok(f"الفيديو جاهز: {args.output}")


if __name__ == "__main__":
    main()
