# بروتوكول المراجعة الدورية والتقارير

## المصادر الثابتة

- مشروع Linear: **RKN-ar**، فريق **Mim5445**.
- المستودع: [mimr5445-dev/RKN-ar](https://github.com/mimr5445-dev/RKN-ar).
- آخر commit تمت مراجعته قبل هذه الجولة: `ee9c2803cae3f60d2b4431cd15f55a54a4782d90` (PR #3).
- نقطة المقارنة التالية: commit السابق المحفوظ هنا، ثم commit الحالي و`tree` الحالي بعد كل جولة.

## قبل بدء العمل

1. ابحث في مشروع Linear عن المهام الحالية وافتحها؛ لا تنشئ تكرارًا لمشكلة موجودة.
2. قارن commit السابق والحالي باستخدام Git diff/tree/blob SHAs. إذا لم يكن هناك تغيير، نفّذ فحصًا خفيفًا للفهرس والمهام فقط.
3. اربط طلب العمل بـ file/line/commit/PR في GitHub وبمعايير القبول القابلة للاختبار.
4. راجع PRs والاختبارات قبل اعتبار المهمة مكتملة. لا تعتمد على ادعاء نجاح غير موثق.

## قالب التقرير

استخدم `tools/review_report.py` لتوليد المسودة من Git، ثم أكمل الحقول التالية:

```markdown
## الملخص
- ما الذي تغيّر؟ ولماذا؟

## المقارنة
- commit السابق:
- commit الحالي وtree:
- الملفات المتأثرة:

## الفهرس والتحقق
- هل أُعيد توليد الفهرس؟
- هل كان التحديث تدريجيًا أم إعادة بناء كاملة؟
- أوامر الاختبارات ونتائجها:

## المخاطر وحدود الفحص
- ما لم يُفحص، خصوصًا ZIP وSDOCX والملفات الثنائية:

## Linear وGitHub
- المهام المحدثة:
- commit/PR:

## الخطوة التالية
- الإجراء أو المراجعة المطلوبة:
```

## سجل المراجعات

آخر جولة موثقة: [`review-report.md`](review-report.md). عند كل مراجعة جديدة، أضف commit وPR ونتائج الاختبارات والمخاطر المتبقية؛ لا تحذف سجل الجولة السابقة.

## قواعد الإغلاق

- سجّل كل جولة في هذا الملف أو في تقرير مراجعة مرتبط بها، مع commit ومرجع PR.
- لا تغلق مهمة Linear إلا بعد دليل قبول وPR أو نتيجة تحقق قابلة للتكرار.
- إذا كان الفهرس تدريجيًا، احتفظ بسجل `reindexed` و`deleted` و`renamed`؛ إذا أعيد البناء كاملًا، اذكر السبب.
- لا تنشئ تقارير أو مهام مصطنعة عند عدم وجود تغييرات.

## أوامر مفيدة

```bash
python3 -m tools.review_report --base ee9c2803cae3f60d2b4431cd15f55a54a4782d90 --head HEAD
python3 -m tools.repository_catalog verify
python3 -m tools.knowledge_index update
python3 -m tools.repository_registry validate --check-indexes
python3 -m tools.archive_verification --output /tmp/rkn-archive-verification.json
python3 -m unittest discover -s tests -v
```
