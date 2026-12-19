# القوالب الجاهزة

كل قالب هنا بيشتغل بأمر واحد. مش محتاج تكتب كود، بس تفتح Terminal في مجلد المستودع وتكتب الأمر.

> على **ويندوز** اكتب `python` بدل `python3` في كل الأوامر اللي تحت.

## قبل ما تبدأ (مرة واحدة)

```bash
pip install -r templates/requirements.txt
```

وكمان لازم يكون **FFmpeg** متسطّب على جهازك: نزّله من [ffmpeg.org/download.html](https://ffmpeg.org/download.html) وحط مجلد `bin` بتاعه في الـ PATH.
للتأكد إنه متسطّب: اكتب `ffmpeg -version` — لو ظهرت معلومات الإصدار يبقى تمام.

## القوالب

| القالب | بيعمل إيه | الأمر |
|---|---|---|
| `01_voiceover.py` | نص → تعليق صوتي mp3 | `python3 templates/01_voiceover.py input/script.txt output/voice.mp3` |
| `02_transcribe.py` | صوت → ملف ترجمة srt | `python3 templates/02_transcribe.py output/voice.mp3 output/subs.srt` |
| `03_burn_subtitles.py` | يحرق الترجمة على فيديو | `python3 templates/03_burn_subtitles.py input/video.mp4 output/subs.srt output/final.mp4` |
| `04_images_to_video.py` | مجلد صور → فيديو | `python3 templates/04_images_to_video.py --images input/images --output output/slides.mp4` |
| `05_audio_cleanup.py` | تنضيف الصوت وتوحيد مستواه | `python3 templates/05_audio_cleanup.py output/voice.mp3 output/voice_clean.wav` |
| `06_make_video.py` | صور + صوت + ترجمة → فيديو نهائي | `python3 templates/06_make_video.py --images input/images --voice output/voice_clean.wav --output output/final.mp4 --subtitles output/subs.srt` |

## الترتيب الطبيعي للشغل

```text
script.txt
   │  01_voiceover.py
   ▼
voice.mp3 ──05_audio_cleanup.py──► voice_clean.wav
   │                                    │
   │  02_transcribe.py                  │
   ▼                                    ▼
subs.srt ──────────► 06_make_video.py ◄── images/
                          │
                          ▼
                     final.mp4
```

باختصار:
1. `01` يعمل الصوت من السكريبت.
2. `05` ينضّف الصوت.
3. `02` يطلّع الترجمة من الصوت النضيف.
4. `06` يجمّع الصور + الصوت + الترجمة في فيديو واحد.
5. `03` لو عايز تحرق ترجمة على فيديو جاهز عندك.
6. `04` لو عايز سلايد شو سريع من صور بس.

## الإعدادات

كل الأرقام (الصوت الافتراضي، مقاس الفيديو، عدد ثواني الصورة، الخط) موجودة في أول ملف `common.py`.
عدّل من هناك وبس، وكل القوالب هتاخد التعديل.

## ملفاتك

- حطّ مدخلاتك في مجلد `input/`.
- كل النواتج بتطلع في مجلد `output/`.
- المجلدين دول مستثنيين في `.gitignore` — يعني ملفاتك مش هتترفع على GitHub بالغلط.

## لو ظهر خطأ

| الرسالة | معناها | الحل |
|---|---|---|
| `محتاج برنامج «ffmpeg» ومش لاقيه` | FFmpeg مش متسطّب أو مش في الـ PATH | نزّله من ffmpeg.org وأعد تشغيل الـ Terminal |
| `مكتبة edge-tts مش متسطّبة` | مكتبات بايثون ناقصة | `pip install -r templates/requirements.txt` |
| `مش لاقي الملف` | المسار غلط | اتأكد من اسم الملف والمجلد |
| `مفيش صور في المجلد` | مجلد الصور فاضي أو الصيغة مش مدعومة | حط صور png/jpg |
