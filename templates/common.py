"""إعدادات ومساعدات مشتركة لكل القوالب.

عدّل الأرقام والاسم من هنا وبس، وكل القوالب هتقرا التعديل.
"""

from __future__ import annotations

import shutil
import subprocess
import sys

# ============================================================
#  الإعدادات — عدّل من هنا
# ============================================================
CONFIG = {
    # الصوت الافتراضي (شوف الأصوات المتاحة: edge-tts --list-voices)
    "voice": "ar-EG-SalmaNeural",
    # لغة التفريغ: "ar" للعربي
    "language": "ar",
    # مقاس الفيديو: 1080×1920 رأسية (ريلز/شورتس)، أو 1920×1080 أفقية
    "width": 1080,
    "height": 1920,
    "fps": 30,
    # كام ثانية تفضل كل صورة على الشاشة
    "seconds_per_image": 4,
    # اسم الخط المستخدم في الترجمة المحروقة
    "subtitle_font": "Arial",
}
# ============================================================


def say(message: str) -> None:
    """رسالة عادية للمستخدم."""
    print(f"• {message}", flush=True)


def ok(message: str) -> None:
    print(f"✓ {message}", flush=True)


def warn(message: str) -> None:
    print(f"! {message}", flush=True)


def fail(message: str) -> None:
    """يوقف القالب برسالة مفهومة."""
    print(f"\n✗ {message}\n", flush=True)
    sys.exit(1)


def need(program: str, hint: str) -> None:
    """يتأكد إن برنامج موجود على الجهاز، ولو مش موجود بيشرح إزاي يتسطّب."""
    if shutil.which(program) is None:
        fail(f"محتاج برنامج «{program}» ومش لاقيه على جهازك.\n  {hint}")


def run(cmd: list[str], cwd: str | None = None) -> None:
    """يشغّل أمر، ولو فشل بيعرض آخر رسائل الخطأ."""
    say("بنشغّل: " + " ".join(cmd))
    result = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd)
    if result.returncode != 0:
        tail = (result.stderr or "").strip().splitlines()[-12:]
        fail("الأمر فشل. آخر رسائل البرنامج:\n  " + "\n  ".join(tail))


def ensure_parent(path: str) -> None:
    """يعمل مجلد المخرجات لو مش موجود."""
    import os

    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)


def images_in(folder: str) -> list[str]:
    """يرجّع صور المجلد مرتبة بالاسم."""
    import os

    if not os.path.isdir(folder):
        fail(f"مجلد الصور «{folder}» مش موجود. اعمل مجلد وحط فيه الصور.")
    allowed = (".png", ".jpg", ".jpeg", ".webp", ".bmp")
    files = sorted(
        os.path.join(folder, name)
        for name in os.listdir(folder)
        if name.lower().endswith(allowed)
    )
    if not files:
        fail(f"مفيش صور في «{folder}». حط صور بصيغة png أو jpg.")
    return files
