#!/usr/bin/env python3
"""قالب ٦: التجميع النهائي — صور + صوت (+ ترجمة) → فيديو واحد.

الاستخدام:
    python3 templates/06_make_video.py --images input/images --voice output/voice.mp3 --output output/final.mp4
    python3 templates/06_make_video.py --images input/images --voice output/voice.mp3 --output output/final.mp4 --subtitles output/subs.srt

محتاج FFmpeg بس. لو مفيش ترجمة، الفيديو بيطلع من غيرها.
"""

from __future__ import annotations

import argparse
import os
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (  # noqa: E402
    CONFIG,
    ensure_parent,
    fail,
    images_in,
    need,
    ok,
    run,
    say,
)


def build_concat_file(images: list[str], seconds: float, path: str) -> None:
    absolute = [os.path.abspath(image) for image in images]
    with open(path, "w", encoding="utf-8") as handle:
        for image in absolute:
            handle.write(f"file '{image}'\n")
            handle.write(f"duration {seconds}\n")
        handle.write(f"file '{absolute[-1]}'\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="يجمع الصور والصوت في فيديو واحد.")
    parser.add_argument("--images", default="input/images", help="مجلد الصور")
    parser.add_argument("--voice", default="output/voice.mp3", help="ملف الصوت")
    parser.add_argument("--output", default="output/final.mp4", help="الفيديو الناتج")
    parser.add_argument("--subtitles", default="", help="ملف ترجمة srt (اختياري)")
    parser.add_argument("--seconds", type=float, default=CONFIG["seconds_per_image"], help="ثواني كل صورة")
    args = parser.parse_args()

    need("ffmpeg", "نزّل FFmpeg من https://ffmpeg.org/download.html وحط مجلد bin في الـ PATH.")
    if not os.path.isfile(args.voice):
        fail(f"مش لاقي ملف الصوت: {args.voice}")
    images = images_in(args.images)
    ensure_parent(args.output)

    out_dir = os.path.dirname(os.path.abspath(args.output)) or "."
    filters = (
        f"scale={CONFIG['width']}:{CONFIG['height']}:force_original_aspect_ratio=increase,"
        f"crop={CONFIG['width']}:{CONFIG['height']},"
        f"fps={CONFIG['fps']},format=yuv420p"
    )

    temp_srt = None
    if args.subtitles:
        if not os.path.isfile(args.subtitles):
            fail(f"مش لاقي ملف الترجمة: {args.subtitles}")
        temp_srt = os.path.join(out_dir, "_subs_temp.srt")
        shutil.copyfile(args.subtitles, temp_srt)
        style = (
            f"FontName={CONFIG['subtitle_font']}"
            "\\,FontSize=18\\,PrimaryColour=&H00FFFFFF\\,OutlineColour=&H00000000"
            "\\,BorderStyle=1\\,Outline=2\\,Shadow=0\\,Alignment=2\\,MarginV=90"
        )
        filters += f",subtitles=_subs_temp.srt:force_style={style}"

    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as handle:
        list_path = handle.name
    build_concat_file(images, args.seconds, list_path)

    say(f"بنجمّع {len(images)} صورة مع الصوت في فيديو واحد")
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
                "-i",
                os.path.abspath(args.voice),
                "-vf",
                filters,
                "-c:v",
                "libx264",
                "-preset",
                "medium",
                "-crf",
                "20",
                "-c:a",
                "aac",
                "-b:a",
                "192k",
                "-shortest",
                os.path.abspath(args.output),
            ],
            cwd=out_dir,
        )
    finally:
        os.remove(list_path)
        if temp_srt and os.path.exists(temp_srt):
            os.remove(temp_srt)

    ok(f"الفيديو النهائي جاهز: {args.output}")


if __name__ == "__main__":
    main()
