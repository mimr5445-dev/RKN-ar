# RKN-ar — أرشيف راكان

يحفظ هذا المستودع الملفات الموجودة في مجلد Google Drive **«أرشيف-راكان»** تحت `الوارد`، إلى جانب شجرة التصنيفات الداخلية. أُعطيت الأولوية لنقل المحتوى الفعلي؛ المجلدات الفارغة وعلامات `.gitkeep` لا تدخل في عدد ملفات المحتوى المستوردة.

## ابدأ من هنا

- [`AGENTS.md`](AGENTS.md) هو مدخل الوكيل وخرائط القراءة والأوامر.
- [`docs/repository-catalog.json`](docs/repository-catalog.json) فهرس قياسي مولّد من شجرة Git، وليس عدّادًا يدويًا.
- [`docs/knowledge-index.json`](docs/knowledge-index.json) للبحث عن موضوع أو مشروع دون قراءة الأرشيف كاملًا.
- [`docs/repository-registry.json`](docs/repository-registry.json) لسجل المستودعات والروابط المستقبلية.
- [`docs/review-protocol.md`](docs/review-protocol.md) لبروتوكول المراجعة الدورية.

```bash
python3 -m tools.repository_catalog verify
python3 -m tools.knowledge_index search "الذكاء الاصطناعي" --limit 10
python3 -m tools.repository_registry query "الذكاء الاصطناعي"
python3 -m tools.archive_verification --output /tmp/rkn-archive-verification.json
python3 -m unittest discover -s tests -v
```

## محتوى الأرشيف

المصدر هو [مجلد «أرشيف-راكان» على Google Drive](https://drive.google.com/drive/folders/18yt9xhOwlGo8tHV6ByXxGSiGOBLVbvQN). الملفات المنقولة موجودة تحت `archive/أرشيف-راكان/الوارد/`.

- جرد `الوارد`: **144 ملفًا فعليًا** بحجم **149,202,114 بايت** (نحو 142.3 MiB)، إضافة إلى 92 علامة `.gitkeep`.
- شجرة التصنيفات الداخلية `archive/أرشيف_راكان_المعرفي/`: 56 علامة `.gitkeep` ولا توجد ملفات محتوى ضمن النسخة المفهرسة.
- [`docs/archive-manifest.tsv`](docs/archive-manifest.tsv) يسرد المسار والحجم وبصمة SHA-256 لكل ملف من الملفات الـ144، دون علامات المجلدات.
- [`docs/archive-index.md`](docs/archive-index.md) يوضح حدود المطابقة ونتائج اختبارات السلامة.
- أعداد المستودع الكلية لا تُكتب يدويًا هنا؛ [`docs/repository-catalog.md`](docs/repository-catalog.md) يعرضها من لقطة Git مع استثناء الملفات المولدة نفسها لمنع التبعية الدائرية.

## تنبيهات التحقق

- تتطابق أعداد ملفات المحتوى مع حصر أقسام Drive الذي أُجري لهذه الجولة. هذه مطابقة جرد حسب القسم، وليست إثباتًا مستقلًا بأن كل بايت من كل ملف محلي يطابق ملف Drive؛ ولا يُعد اختلاف المجلدات الفارغة عائقًا أمام المحتوى.
- سجلت المراجعة السابقة فشل CRC لأربعة مسارات ZIP في PR #2؛ ثم عولج توقيع ZIP الأول في PR #3. وأعاد [`tools/archive_verification.py`](tools/archive_verification.py) التحقق من الـmanifest و64 أرشيف ZIP في هذه الجولة: 144 سجلًا و64 نتيجة CRC سليمة. لم تُحذف ملفات الأرشيف أو تُستبدل.
- فحص النصوص بحثًا عن أنماط مفاتيح وأسرار شائعة لم ينتج مرشحات، وظهر اسم `.env.example` واحد داخل ZIP (ملف مثال). الفحص لا يثبت خلو كل صيغة ثنائية أو كل محتوى مضغوط من البيانات الحساسة.

> **المستودع عام.** لا تضف مفاتيح وصول أو كلمات مرور أو بيانات شخصية حساسة. وافق مالك الأرشيف على نشر محتويات المصدر في المستودع العام.
