# البنية التحتية لصناعة المحتوى

مستودع واحد فيه كل الأدوات المجانية اللي بنحتاجها في أي مشروع محتوى: من الفكرة، للسكريبت، للتعليق الصوتي، للصور، للفيديو النهائي.

كل أداة هنا **مفتوحة المصدر** و**مجانية 100%**. مفيش اشتراك، مفيش نسخة مدفوعة، ومفيش أي مفتاح أو باسورد أو بيانات خاصة جوه المستودع.

> **آخر تحقق: 19 ديسمبر 2026.** كل مستودع مذكور هنا اتفتح على GitHub واتأكدنا إنه موجود وشغال ومحدَّث، ورخصته اتقرأت من ملف الترخيص بتاعه. مفيش اسم واحد مكتوب من الذاكرة.

---

## إزاي تستخدم المستودع

1. كل مجلد فيه ملف `README.md` بالعربي بيشرح أدواته: بتعمل إيه، وإزاي تبدأ بيها.
2. لو عايز تشتغل بسرعة من غير ما تقرا كتير، افتح `templates/` — فيها قوالب جاهزة بأوامر بسيطة.
3. مش محتاج تعرف برمجة. كل قالب بيتشغل بأمر واحد، والشرح جنبه.

## خريطة المجلدات

| المجلد | مسؤول عن إيه |
|---|---|
| [`Scripts/`](Scripts/README.md) | توليد الأفكار، البحث، وكتابة السكريبت |
| [`Audio/`](Audio/README.md) | التعليق الصوتي، تنضيف الصوت، وتحويل الصوت لنص |
| [`Visuals/`](Visuals/README.md) | توليد الصور، إزالة الخلفية، وتحسين الصورة |
| [`Video_Automation/`](Video_Automation/README.md) | المونتاج البرمجي، الترجمة، وإنتاج الفيديو |
| [`templates/`](templates/README.md) | قوالب تشغيل جاهزة تشتغل فورًا |

---

## الرحلة: من الفكرة لحد الفيديو

ده الترتيب اللي بنمشي بيه في أي مشروع، والأداة المسؤولة عن كل خطوة:

| # | الخطوة | بنستخدم إيه | الشرح فين |
|---|---|---|---|
| 1 | الفكرة والبحث | Ollama، GPT Researcher، STORM | `Scripts/` |
| 2 | كتابة السكريبت | Ollama + برومبتات جاهزة | `Scripts/` و `templates/prompts/` |
| 3 | التعليق الصوتي | edge-tts (أو Piper لو عايز أوفلاين) | `Audio/` و `templates/01_voiceover.py` |
| 4 | تنضيف الصوت | FFmpeg، Pedalboard، DeepFilterNet | `Audio/` و `templates/05_audio_cleanup.py` |
| 5 | التفريغ والترجمة | faster-whisper، WhisperX | `Audio/` و `templates/02_transcribe.py` |
| 6 | الصور | ComfyUI، Diffusers، InvokeAI | `Visuals/` |
| 7 | إزالة الخلفية وتحسين الصورة | rembg، Upscayl | `Visuals/` |
| 8 | المونتاج والتجميع | FFmpeg، MoviePy، auto-editor | `Video_Automation/` و `templates/06_make_video.py` |
| 9 | الترجمة المحروقة على الفيديو | FFmpeg | `templates/03_burn_subtitles.py` |

النتيجة: تبدأ بملف نص فيه فكرة، وتخلص بفيديو كامل بصوت وترجمة، وكل خطوة مجانية.

---

## إزاي تشغّل أول قالب (خطوة بخطوة)

محتاج حاجتين على جهازك قبل ما تبدأ:

**1) Python**
- نزّله من [python.org](https://www.python.org/downloads/) واضغط Next Next.
- مهم جدًا: في أول شاشة علّم على **Add Python to PATH** قبل ما تكمل.

**2) FFmpeg**
- نزّله من [ffmpeg.org/download.html](https://ffmpeg.org/download.html).
- فك الضغط وحط مجلد `bin` جوه المسار في الجهاز (PATH). لو مش عارف تعملها، القالب نفسه هيقولك إن FFmpeg مش موجود وهيديك اللينك.

**بعد كده، من داخل مجلد المستودع:**

```bash
# 1) نزّل المكتبات اللي القوالب محتاجاها (مرة واحدة بس)
pip install -r templates/requirements.txt

# 2) جرّب أول قالب: صور → فيديو
python3 templates/04_images_to_video.py --images input/images --output output/slides.mp4
```

لو ظهرت رسالة خطأ، اقراها: كل القوالب بتقولك بالعربي إيه الناقص بالظبط.

---

## كل الأدوات في جدول واحد

### Scripts — الأفكار والبحث والسكريبت

| الأداة | بتعمل إيه | الرخصة | اللينك |
|---|---|---|---|
| Ollama | تشغّل موديلات ذكاء اصطناعي مجانية على جهازك من غير إنترنت | MIT | [ollama/ollama](https://github.com/ollama/ollama) |
| GPT Researcher | باحث آلي بيجمع مصادر ويكتب تقرير بحثي | Apache-2.0 | [assafelovic/gpt-researcher](https://github.com/assafelovic/gpt-researcher) |
| STORM | يحوّل موضوع لعرض/مقال منظم بمصادر | MIT | [stanford-oval/storm](https://github.com/stanford-oval/storm) |
| AnythingLLM | شات خاص بيك على ملفاتك ومستنداتك | MIT | [Mintplex-Labs/anything-llm](https://github.com/Mintplex-Labs/anything-llm) |
| Browser Use | يخلي الذكاء الاصطناعي يفتح المتصفح ويجمع معلومات بنفسه | MIT | [browser-use/browser-use](https://github.com/browser-use/browser-use) |

### Audio — الصوت

| الأداة | بتعمل إيه | الرخصة | اللينك |
|---|---|---|---|
| edge-tts | تعليق صوتي عربي طبيعي مجانًا (بيحتاج إنترنت) | LGPL-3.0 | [rany2/edge-tts](https://github.com/rany2/edge-tts) |
| Piper | تعليق صوتي على جهازك من غير إنترنت | GPL-3.0 | [OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl) |
| faster-whisper | يحوّل الصوت لنص بسرعة ودقة | MIT | [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) |
| whisper.cpp | نفس فكرة التفريغ بس بيشتغل على أي جهاز ضعيف | MIT | [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp) |
| Pedalboard | تحسين الصوت وتأثيرات عليه بالكود | GPL-3.0 | [spotify/pedalboard](https://github.com/spotify/pedalboard) |
| DeepFilterNet | يشيل ضوضاء الخلفية من التسجيل | Apache-2.0 / MIT | [Rikorose/DeepFilterNet](https://github.com/Rikorose/DeepFilterNet) |

### Visuals — الصور

| الأداة | بتعمل إيه | الرخصة | اللينك |
|---|---|---|---|
| ComfyUI | توليد صور بالذكاء الاصطناعي بواجهة سهلة | GPL-3.0 | [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) |
| Diffusers | مكتبة توليد صور بالكود (للمشاريع الأوتوماتيكية) | Apache-2.0 | [huggingface/diffusers](https://github.com/huggingface/diffusers) |
| InvokeAI | واجهة توليد صور منظمة وسهلة | Apache-2.0 | [invoke-ai/InvokeAI](https://github.com/invoke-ai/InvokeAI) |
| rembg | يشيل خلفية الصورة في ثانية | MIT | [danielgatis/rembg](https://github.com/danielgatis/rembg) |
| Upscayl | يكبّر الصورة ويحسّن جودتها | AGPL-3.0 | [upscayl/upscayl](https://github.com/upscayl/upscayl) |

### Video_Automation — الفيديو

| الأداة | بتعمل إيه | الرخصة | اللينك |
|---|---|---|---|
| FFmpeg | محرك الفيديو الأساسي: قص، دمج، ترجمة، تحويل | LGPL-2.1+ | [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) |
| MoviePy | مونتاج بالكود (قص، تركيب، مؤثرات) | MIT | [Zulko/moviepy](https://github.com/Zulko/moviepy) |
| WhisperX | ترجمة بتوقيت دقيق لكل كلمة | BSD-2-Clause | [m-bain/whisperX](https://github.com/m-bain/whisperX) |
| pyVideoTrans | ترجمة ودبلجة الفيديو من لغة للغة | GPL-3.0 | [jianchang512/pyvideotrans](https://github.com/jianchang512/pyvideotrans) |
| auto-editor | يقص الأجزاء الساكنة من الفيديو أوتوماتيك | Unlicense (ملك عام) | [WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor) |
| OpenShot | مونتاج بواجهة عادية لو حبيت تشتغل بإيدك | GPL-3.0 | [OpenShot/openshot-qt](https://github.com/OpenShot/openshot-qt) |

المجموع: **22 أداة**، كلها مجانية ومفتوحة المصدر.

---

## القواعد اللي المستودع مبني عليها

- **مجاني 100%**: مفيش أداة بتحتاج اشتراك أو كارت.
- **مفتوح المصدر**: كل أداة رخصتها MIT أو Apache-2.0 أو GPL (وفيه أداتين برخصة حرة أكتر: BSD-2 و Unlicense، ومكتوب ده في الجدول).
- **مفيش أسرار**: المستودع مفيهوش أي مفتاح أو توكن أو باسورد، ومفيش ملفات إعدادات خاصة.
- **مفيش أوامر خطرة**: القوالب بتشتغل على ملفاتك في مجلد `input` وبتكتب في `output`. مفيش أي أمر بيمسح أو يبعت حاجة على النت من غير ما تعرف.

## أسئلة شائعة

**أنا مش بكتب كود، أقدر أستخدمه؟**
أيوه. كل قالب بيتشغل بأمر واحد مكتوب في `templates/README.md`، وباقي الشغل بيعمله لوحده.

**محتاج جهاز قوي؟**
مش شرط. الصوت والتفريغ والمونتاج بيشتغلوا على أي لابتوب حديث. توليد الصور بالذكاء الاصطناعي هو اللي بيحب كارت شاشة قوي، ولو مش موجود تقدر تستخدم موديلات أصغر أو تشتغل على موديل أونلاين مجاني.

**الرخصة معناها إيه؟**
معناها إن الأداة مجانية ومفتوحة، وتقدر تستخدمها في شغلك. لو هتوزّع نسخة معدّلة من الأداة نفسها، اقرا شروط الرخصة الأول (GPL و AGPL بيطلبوا إن التعديل يفضل مفتوح).

**الأدوات دي بتتحدث؟**
أيوه، وده سبب وجود المستودع: بنراجع اللينكات والرخص كل فترة، ولو أداة اتوقفت بنستبدلها.

## الترخيص

المستودع نفسه تحت رخصة MIT — شوف ملف [LICENSE](LICENSE).
كل أداة مذكورة محتفظة برخصتها الأصلية.
