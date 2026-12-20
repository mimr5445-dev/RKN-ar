# دليل الوكيل — RKN-ar

## ابدأ من هنا

هذا المستودع أرشيف معرفة، وليس تطبيقًا واحدًا. الهدف هو العثور على المصدر الصحيح دون قراءة الأرشيف كله.

اتبع هذا الترتيب حسب المهمة:

1. اقرأ هذا الدليل و[`README.md`](README.md) لمعرفة النطاق والقيود.
2. استخدم [`docs/repository-catalog.json`](docs/repository-catalog.json) للبنية والمسارات وأحجام Git وبصماتها.
3. استخدم [`docs/knowledge-index.json`](docs/knowledge-index.json) للبحث عن موضوع أو مشروع وملخص قصير.
4. افتح الملف الأصلي فقط عندما تحتاج إلى نصه الكامل أو إلى التحقق منه.

## خريطة سريعة

| الحاجة | المكان |
| --- | --- |
| نظرة عامة وجرد مصدر Drive | [`README.md`](README.md) و[`docs/archive-index.md`](docs/archive-index.md) |
| مسارات و144 ملف محتوى مع الحجم وSHA-256 | [`docs/archive-manifest.tsv`](docs/archive-manifest.tsv) |
| فهرس Git القياسي لكل ملف ومجلد | [`docs/repository-catalog.json`](docs/repository-catalog.json) |
| بحث نصي وملخصات وقيمة ثقة وحدود الاستخراج | [`docs/knowledge-index.json`](docs/knowledge-index.json) |
| سجل المستودعات والروابط بين المشاريع | [`docs/repository-registry.json`](docs/repository-registry.json) |
| بروتوكول المراجعة الدورية وسجل آخر مراجعة | [`docs/review-protocol.md`](docs/review-protocol.md) |
| أرشيف Drive المنقول | `archive/أرشيف-راكان/الوارد/` |
| شجرة التصنيفات المعرفية | `archive/أرشيف_راكان_المعرفي/` |
| مولّد الفهرس ومحرّك التحديث التدريجي | `tools/repository_catalog.py` و`tools/knowledge_index.py` |
| اختبارات الأدوات | `tests/test_repository_tools.py` |

## أوامر جاهزة

نفّذ الأوامر من جذر المستودع مع Python 3.11 أو أحدث؛ لا يحتاج إلى حزم خارجية.

```bash
# التحقق من أن الفهرس القياسي يطابق لقطة Git المسجلة
python3 -m tools.repository_catalog verify

# إعادة توليد الفهرس بعد commit جديد
python3 -m tools.repository_catalog build

# تحديث الفهرس النصي تدريجيًا بعد commit جديد
python3 -m tools.knowledge_index update

# إعادة بناء كاملة عند الحاجة فقط
python3 -m tools.knowledge_index rebuild

# فحص ZIP عند الطلب فقط (لا يُفك أثناء الفهرسة الروتينية)
python3 -m tools.knowledge_index inspect "archive/مسار/ملف.zip"

# بناء فهرس مستقل وتحديث pointer في السجل
python3 -m tools.repository_registry build --repository RKN-ar

# التحقق من manifest وGit blobs وCRC
python3 -m tools.archive_verification --output /tmp/rkn-archive-verification.json

# التحقق من السجل والفهارس المستقلة
python3 -m tools.repository_registry validate --check-indexes

# البحث عبر الفهارس مع provenance لكل مستودع
python3 -m tools.repository_registry query "الذكاء الاصطناعي"

# البحث عن موضوع
python3 -m tools.knowledge_index search "الذكاء الاصطناعي" --limit 10

# البحث داخل مشروع محدد
python3 -m tools.knowledge_index search "راكان" --project Rakan

# اختبارات الأدوات
python3 -m unittest discover -s tests -v
```

الفهرس يحفظ بيانات وصفية ومقتطفًا قصيرًا فقط، وليس بديلًا عن الملف الأصلي. ملفات ZIP لا تُفك أثناء التحديث الروتيني؛ تُسجّل كعناصر `deferred` وتُفحص عند الطلب بأمر `inspect` مع حدود للحجم وعدد العناصر ونتائج CRC. صيغ SDocx تُعالج بمحاولة مقيدة best-effort؛ إذا لم يوجد نص موثوق تُعلّم `deferred` بدل نشر رموز ثنائية أو ملخصات زائفة.

## قواعد العمل

- لا تعدّل أو تنقل أو تعيد تسمية أي ملف تحت `archive/` لمجرد التنظيم.
- لا تفترض أن ملفًا فُحص لأنه ظهر في الفهرس؛ اقرأ `extraction.status` و`reason` وحدود `confidence`.
- افصل الحقائق الموثقة عن الاستنتاجات. اذكر المسار و`blob_sha` أو commit والمصدر عند كل ادعاء مهم.
- لا تضع مفاتيح أو كلمات مرور أو بيانات شخصية حساسة في الفهارس أو commits أو PRs. المستودع عام.
- قبل إنشاء مهمة جديدة في Linear، ابحث عن المهمة الحالية وحدّثها بدل تكرارها. لا تغلق مهمة إلا بعد دليل قبول وPR أو نتيجة تحقق قابلة للتكرار.
- عند عدم وجود تغيير في المستودع، نفّذ فحصًا خفيفًا ولا تنشئ عملًا مصطنعًا.
- وثّق كل تغيير: ما تغيّر، لماذا، الملفات المتأثرة، الاختبارات والنتائج، المخاطر، رابط commit/PR، والخطوة التالية.
- عند `repository_registry build`، احفظ معًا ملف السجل والفهارس المولدة؛ `latest_indexed_commit` يتطابق مع `snapshot.commit`، واللقطة تصف commit المصدر قبل commit metadata.

## أمثلة على بدء المهام

- «أين دليل الوكلاء؟» → ابدأ من هذا الملف ثم `docs/repository-registry.json`.
- «أين ملفات Prisma3D؟» → ابحث في الفهرس عن `Prisma3D` في حقل `project`، ثم افتح المسار الأصلي.
- «ما الذي تغيّر منذ آخر فهرس؟» → شغّل `python3 -m tools.knowledge_index update` بعد commit جديد وافحص تقريره.
- «ابحث عبر مستودعين؟» → أضف Checkout حقيقيًا وفهرسًا مستقلًا لكل مستودع في السجل، ثم استخدم `tools.repository_registry query`؛ لا تنسخ المحتوى.
