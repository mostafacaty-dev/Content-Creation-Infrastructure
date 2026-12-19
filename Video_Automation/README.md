# Video_Automation — الفيديو

هنا بيتجمع كل حاجة: الصور + الصوت + الترجمة → فيديو نهائي، وكمان المونتاج البرمجي.

## الأدوات

### 1) FFmpeg — محرك الفيديو الأساسي
- **بتعمل إيه:** بيقص، بيدمج، بيحوّل صيغ، بيحط ترجمة، بيعدّل الصوت، وبيعمل كل حاجة تقريبًا.
- **بنستخدمها في:** كل قالب في مجلد `templates` بيعتمد عليه. هو الأساس اللي كل حاجة بتتبني فوقه.
- **إزاي تبدأ:**
  ```bash
  ffmpeg -version                                  # تأكد إنه متسطّب
  ffmpeg -i in.mp4 -ss 00:00:05 -to 00:00:20 -c copy cut.mp4   # قص مقطع
  ffmpeg -i in.mp4 -vf subtitles=subs.srt out.mp4  # حرق الترجمة على الفيديو
  ```
- **الرخصة:** LGPL-2.1+ · **اللينك:** https://github.com/FFmpeg/FFmpeg

### 2) MoviePy — مونتاج بالكود
- **بتعمل إيه:** بيخليك تجمّع المقاطع وتضيف مؤثرات ونصوص من سكريبت بايثون.
- **بنستخدمها في:** أي مونتاج متكرر (نفس المقدمة كل حلقة مثلًا) بدل ما تعمله بإيدك كل مرة.
- **إزاي تبدأ:** `pip install moviepy` — خد بالك: النسخة ٢ بتستورد `from moviepy import ...` مش `moviepy.editor`.
- **الرخصة:** MIT · **اللينك:** https://github.com/Zulko/moviepy

### 3) WhisperX — توقيت دقيق لكل كلمة
- **بتعمل إيه:** تفريغ صوتي بتوقيت لكل كلمة، وده اللي بيخلي الترجمة تطلع مظبوطة.
- **بنستخدمها في:** ترجمة احترافية على الفيديو، ومزامنة النص مع الكلام.
- **إزاي تبدأ:** `pip install whisperx` (محتاج ffmpeg متسطّب).
- **الرخصة:** BSD-2-Clause · **اللينك:** https://github.com/m-bain/whisperX

### 4) pyVideoTrans — ترجمة ودبلجة
- **بتعمل إيه:** بياخد فيديو بلغة، يترجمه، ويعمل دبلجة بصوت تاني.
- **بنستخدمها في:** نسخة إنجليزية أو نسخة بلغة تانية من نفس الفيديو.
- **إزاي تبدأ:** نزّل النسخة الجاهزة من صفحة Releases في المستودع (فيه نسخة ويندوز).
- **الرخصة:** GPL-3.0 · **اللينك:** https://github.com/jianchang512/pyvideotrans

### 5) auto-editor — قص الصمت أوتوماتيك
- **بتعمل إيه:** بيشيل الأجزاء الساكنة من الفيديو أو الصوت، فالمحتوى يبقى أسرع وأشد.
- **بنستخدمها في:** فيديوهات الشرح الطويلة والتسجيلات اللي فيها وقفات كتير.
- **إزاي تبدأ:** نزّل النسخة الجاهزة من صفحة Releases، أو `pip install auto-editor`.
- **الرخصة:** Unlicense (ملك عام) · **اللينك:** https://github.com/WyattBlue/auto-editor

### 6) OpenShot — مونتاج بواجهة عادية
- **بتعمل إيه:** برنامج مونتاج كامل بواجهة سهلة، مفتوح المصدر ومجاني.
- **بنستخدمها في:** التعديلات اليدوية اللي مش محتاجة كود، زي ترتيب مشهد أو لمسة نهائية.
- **إزاي تبدأ:** نزّله من [openshot.org](https://www.openshot.org/download/).
- **الرخصة:** GPL-3.0 · **اللينك:** https://github.com/OpenShot/openshot-qt

---

## سلسلة العمل المقترحة

1. **الصوت:** من `Audio/` جاهز (`voice.mp3`).
2. **الصور:** من `Visuals/` جاهزة في مجلد واحد.
3. **التجميع:** [`templates/06_make_video.py`](../templates/06_make_video.py) بيحوّل الصور لفيديو ويحط الصوت عليه.
4. **الترجمة:** [`templates/02_transcribe.py`](../templates/02_transcribe.py) بيعمل `.srt`، و[`templates/03_burn_subtitles.py`](../templates/03_burn_subtitles.py) بيحرقها على الفيديو.
5. **اللمسة الأخيرة:** auto-editor يشيل الصمت، أو OpenShot للتعديل بإيدك.

## أوامر FFmpeg اللي هتحتاجها كتير

```bash
# تحويل صور لمقاس موحّد 1080×1920
ffmpeg -i in.jpg -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920" out.jpg

# دمج صوت على فيديو
ffmpeg -i video.mp4 -i voice.mp3 -c:v copy -c:a aac -shortest final.mp4

# استخراج الصوت من فيديو
ffmpeg -i video.mp4 -vn -acodec pcm_s16le audio.wav

# تسريع/إبطاء الصوت
ffmpeg -i voice.mp3 -filter:a "atempo=1.1" faster.mp3
```
