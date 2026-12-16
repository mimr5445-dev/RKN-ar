# دليل Rakan Studios الشامل للوكلاء والمطورين

> مرجع عملي للإنسان وللنماذج اللغوية: ما التطبيق، ما وحداته، كيف تتصل، أين تبدأ القراءة، وكيف تُختبر وتُوسّع بأمان. صيغ هذا الدليل من المستودع في 2026-12-14. الدليل يصف الملفات المتتبعة في Git؛ لا يشمل `node_modules/` أو مخرجات البناء أو ملفات البيئة المحلية.

## 1. تعريف سريع

Rakan Studios مستودع واحد يضم تطبيق ويب عربي متعدد الأجيال:

1. **Rakan Studios 5.0 / Motion Studio**: سبعة استوديوهات واجهة فوق محرك حركة ثلاثي الأبعاد مشترك، مبني بـReact/Next.js وThree.js. السيناريو `rakan.motion` الإصدار 4 بيانات JSON فقط؛ لا ينفذ شيفرة. الواجهة اليدوية والسيناريو النصي/المستورد يكتبان الأحداث إلى نموذج المشروع نفسه.
2. **استوديو اللوحات 3.0 (قديم لكنه قائم)**: خط إنتاج أفلام من لوحات وصور وصوت، مع تصدير في الويب، وحفظ المشاريع.
3. **المسرح الكلاسيكي**: محرك Three.js أبسط محفوظ للتوافق.
4. **غرفة الدستور/المحتوى**: صفحات قراءة وفهرسة وملاحظات ودفتر قرارات، مع تخزين PostgreSQL عند توفره وملفات محتوى محلية.
5. **Android**: تطبيق Java أصلي لصيغة أفلام اللوحات `rakan.film` فقط؛ ليس نسخة Android من Motion Studio.

**الحقيقة التشغيلية المهمة:** وجود معرّف أو إعداد كتالوج لا يثبت وجود ملف أصل. manifest الحالي يحتوي أصل GLTF واحدًا لشخصية أنشأها المستخدم، ولا يسجل ملفات موسيقى أو مؤثرات أو حوار أو أجواء ولا أصول مركبات/بيئات/أجسام. بعض الأنظمة الجديدة مبنية على Asset System ولكن ليس كل المكتبات القديمة مهاجرة.

## 2. تعليمات موجهة لوكيل يواصل العمل

ابدأ بالترتيب التالي:

1. `AGENTS.md` — القيود، نقاط البداية، وبوابات الدمج.
2. `README.md` — خريطة الأجيال والمنتج.
3. هذا الملف `docs/REPOSITORY_GUIDE_AR.md` — المعمارية وفهرس الملفات.
4. `docs/ERRORS.md` — العيوب المفتوحة/المعروفة، لا تغلق بندًا دون دليل قابل لإعادة الاختبار.
5. `docs/ASSETS.md` و`docs/MOTION-EXTENSIONS.md` — الأصول والتوسعة.
6. `CHANGELOG.md` — سجل الأعمال والقيود المعلنة.
7. اقرأ الملفات ذات العلاقة قبل التعديل، وشغّل الفحوص الفعلية وسجل ما لم يُختبر.

لا تخترع تراخيص أو مصادر للأصول، ولا تسجّل ملفًا قبل التحقق منه. لا تولّد صوتًا زائفًا بدل فشل ملف حقيقي في مسار Asset System. لا تغيّر معرفات عامة منشورة. لا توحّد الأجيال القديمة داخل المحرك الجديد بلا طلب واختبارات توافق. المخرجات المولدة مثل `.next/` و`public/assets-preview/` ليست مصدرًا يدويًا؛ تتولد بالبناء.

## 3. بنية المستودع بنظرة واحدة

```text
Next.js App Router (src/app)
├── واجهات المنتج: الصفحات والمكونات وCSS
├── API Routes (src/app/api)
│   ├── motion projects ── validateMotionScenario ── PostgreSQL/Drizzle
│   ├── films/scripts/notes/ledger/checks ───────── PostgreSQL/Drizzle
│   └── assets/apply, export, health
├── Motion Studio (src/motion + src/components/motion)
│   ├── config/catalog/schema/presets/studios
│   ├── MotionEngine (Three.js + legacy MotionAudio)
│   └── Asset System (manifest/cache/loaders/managers)
│       ├── characters/animations
│       ├── scene-assets
│       └── audio → AudioTimeline/AudioManager/Web Audio
├── Studio 3.0 (src/studio) ── اللوحات، التايملاين، الصوت، التصدير
├── Classic renderer (src/engine)
├── Data access (src/db + src/lib)
└── Android Java app (android/) ── rakan.film فقط
```

## 4. مكونات النظام ومسؤولياتها

### 4.1 واجهة الويب

- `src/app/layout.tsx`, `src/app/globals.css`, `src/app/hub.css`: الجذر العام، الخطوط/الأنماط العامة، ومنطقة اختيار الاستوديو.
- `/` صفحة اختيار الاستوديو؛ `/studios/[id]` واجهة الاستوديوهات السبعة المشتركة؛ `/motion` محرك الحركة الحر؛ `/motion/anime` مستورد/مشغل مقاطع Anime.
- `/studio` هو استوديو اللوحات الحديثة؛ `/studio/classic` مدخل المسرح الكلاسيكي.
- بقية الصفحات (brief, ledger, map, read, search) تعرض وحدات المحتوى/الدفتر.
- `src/components/motion/` يضم واجهة محرر الحركة ولوحات الأصول والفيزياء ومشغل المشهد المستورد. `src/components/` يضم عناصر عامة وصفحات المحتوى.
- CSS قريب من كل مساحة واجهة عمدًا؛ لا تفترض أن CSS في `/studio` ينطبق على `/motion`.

### 4.2 محرك الحركة

- `src/motion/engine.ts` مسؤول عن Three.js scene/camera/render loop، الحركات والأحداث، التحريك الفيزيائي التقريبي، الكاميرا، المؤثرات، والربط الصوتي.
- `src/motion/schema.ts` يتحقق من سيناريو `rakan.motion` v4 ويحوّله إلى نموذج typed. لا تستخدم JSON خامًا كتعليمة تنفيذ.
- `src/motion/catalog.ts` يجمع exports من `src/motion/config/`؛ ملفات `config` مصدر تعريف المعرفات/الأسماء والإعدادات، لا ملفات الأصول نفسها.
- `presets.ts` و`studios.ts` يحددان مشاهد البداية وبروفايلات الاستوديوهات. `humanoid.ts`, `vehicles.ts`, `environments.ts`, `vfx.ts` هي تطبيقات المحرك القديم/الأساسي، مع أجزاء إضافية في `*-extra.ts`.
- `src/motion/audio.ts` هو الصوت legacy: بعضه ملفات مستخدم/مستودع وبعضه مولّد لأجل توافق السيناريوهات القديمة. عند وجود `audioTimeline` اختياري في السيناريو، MotionEngine يستخدم Audio System الحقيقي ويعطّل legacy audio لهذا السيناريو حتى لا يكون المولد fallback.

### 4.3 Asset System

- `public/assets/manifest.json` هو سجل الأصول الجديدة، والملفات داخل `public/assets/` مسارات نسبية له.
- `AssetLoader` يتحقق من manifest ويحمل الأصل عند الطلب ويستخدم `AssetCache`، ثم يحذف المرجع عند `release`.
- `asset-validator.ts` يتحقق من بنية الفهرس وامتدادات/مسارات الأصل، ويستطيع `check:assets` فحص الوجود والحجم والبصمة عند تسجيلها.
- `AssetError` خطأ مهيكل برمز/سبب/معلومات أصل.
- محملو characters/animations وscene-assets/audio طبقات متخصصة فوق التحميل المركزي. لا تسجل أصلًا لمجرد أن الكتالوج يعرف ID.

### 4.4 الصوت الجديد (المرحلة الخامسة)

- `audio-loader.ts`: lease مرجعي لملف صوت محمّل من AssetLoader، مع تحقق النوع وmetadata المصدر/الترخيص والـAudioBuffer.
- `audio-mixer.ts`: master وbuses مستقلة `music`, `sfx`, `voice`, `ambience`، مع مخرج تسجيل اختياري.
- `audio-playback.ts`: مصدر Web Audio فردي؛ التحكم بالحالة والـgain والسرعة والبان والتلاشي والمكاني والتحرير.
- `audio-manager.ts`: إدارة الـAudioContext وحد الأصوات والأولوية والمدراء المختصة. لا يخلق صوتًا بديلًا إذا فشل الملف.
- `audio-timeline.ts`: إسقاط زمن المشهد على ساعة AudioContext وتحديد clips ومزامنتها، seek/stop وإعادة الجدولة عند تغير سرعة المشهد.
- `MotionScenario.audioTimeline` اختياري ومتوافق مع مشاريع v4 التي لا تملكه. المحرك يوصل الـtimeline بالتشغيل/الإيقاف/seek/تبديل السيناريو/نهاية المشهد والتصدير. لا توجد واجهة تحرير timeline جديدة داخل الاستوديو بعد؛ البيانات تدخل ضمن JSON.
- `AudioManager.unlock()` يجب أن يحدث عبر gesture مستخدم لتجاوز سياسة autoplay. الصيغة المقبولة على الورق لا تضمن دعم فك الترميز على كل جهاز.
- لا يوجد في manifest حاليًا أي ملف صوت إنتاجي. ملفات smoke اختبارية فقط؛ لا تدل على جاهزية أو جودة صوت.

### 4.5 استوديو اللوحات 3.0

- `src/studio/model.ts`: نموذج الفيلم/اللوحات والتحقق وتوليد دليل المخرج.
- `workstation.tsx` و`use-transport.ts`: إدارة حالة مساحة العمل والنقل/الزمن.
- `timeline.tsx`, `monitor.tsx`, `panels.tsx`, `dialogs.ts`, `workspaces.tsx`: واجهة التايملاين والمعاينة والخصائص والمكتبة/المحرر.
- `render.ts`, `sound.ts`, `export.ts`: رسم اللوحة، خلط الصوت القديم، تصدير المخرجات.
- `waveforms.json`: بيانات waveform مستهلكة في الواجهة/المونتاج، وليست audio source.

### 4.6 Backend وPostgreSQL

- `src/db/index.ts`: إعداد اتصال Drizzle من متغير بيئة قاعدة البيانات.
- `src/db/schema.ts`: مخطط جداول الدستور والملاحظات والـchecks والـledger والسيناريوهات ومخطوطات الاستوديو.
- `src/lib/*-db.ts` و`src/lib/queries.ts`: إنشاء/ضمان الجداول والاستعلامات والتحقق/التهيئة.
- API Routes داخل `src/app/api/` تستقبل JSON وترد عبر `Response.json`. بعض الجداول تهيأ عند الطلب باستخدام transaction/advisory lock. توجد `/api/health` لفحص اتصال DB.
- لا تصف الخدمة بأنها متعددة الحسابات أو معزولة لكل مستخدم ما لم تضف هوية/ملكية واستعلامات مفصولة؛ المستودع يذكر مساحة عمل واحدة في الوثائق.

### 4.7 Android

- `android/src/studio/rakanws/mobile/FilmModel.java`: نموذج وتحقق فيلم اللوحات.
- `StudioActivity.java`: النشاط والواجهة/التعامل مع الفيلم.
- `MovieWriter.java`: ترميز/دمج فيديو وصوت أصلي عبر Android media APIs.
- `AndroidManifest.xml`, `build-release.sh`, `demo.json`, وworkflow GitHub: بيانات التطبيق والبناء/النشر الآلي.
- لا تستورد محرك Motion Studio إلى Android دون مشروع صريح؛ التطبيق الحالي ليس له.

## 5. لغات وتقنيات

| اللغة/التنسيق | الاستخدام |
|---|---|
| TypeScript (`.ts`) | منطق الخادم، محرك الحركة، الأنواع، المحملون، خدمات البيانات |
| TSX (`.tsx`) | React / Next.js components/pages |
| CSS (`.css`) | أنماط كل مساحة وواجهة |
| Java (`.java`) | تطبيق Android الأصلي |
| JavaScript Node (`.mjs`, `.cjs`) | أدوات البناء، تدقيق الأصول، واختبارات smoke |
| JSON | manifest، بيانات ومشاريع/إعدادات/ملفات demo وwaveforms |
| Markdown (`.md`) | دليل الوكيل والمستخدم، وثائق المشروع والدستور |
| XML | Android manifest |
| Shell (`.sh`) | سكربت بناء Android |
| WebP/PNG/SVG | صور لوحات/أغلفة وأيقونات |
| WAV/GLB/GLTF | صوت/نماذج 3D (بعضها أصل قديم أو ملف مستخدم؛ ليس كل ملف مسجلًا) |

**أهم الحزم:** Next.js 16 + React 19، Three.js 0.187، TypeScript 5.9، Drizzle ORM + PostgreSQL، Tailwind 4، esbuild، ESLint 9. راجع `package.json` و`package-lock.json` كمصدر للحقيقة عند تحديث الإصدارات.

## 6. المسارات والواجهات

| المسار | الغرض/الملف |
|---|---|
| `/` | اختيار الاستوديو — `src/app/page.tsx` |
| `/studios/[id]` | الاستوديوهات السبعة — `src/app/studios/[id]/page.tsx` |
| `/motion` | Motion Studio — `src/app/motion/page.tsx` + MotionStudio |
| `/motion/anime` | مشغل/مستورد Anime — `src/app/motion/anime/page.tsx` |
| `/studio` | استوديو اللوحات — `src/app/studio/page.tsx` |
| `/studio/classic` | عرض/تحرير المسرح القديم — `src/app/studio/classic/page.tsx` |
| `/brief` | موجز/تعريف المشروع |
| `/ledger` | دفتر القرارات |
| `/map` | خريطة/استكشاف المحتوى |
| `/read` و`/read/[slug]` | فصول الدستور |
| `/search` | البحث |

| API | الغرض |
|---|---|
| `/api/motion-projects` و`/[id]` | قائمة/إنشاء/حذف مشاريع الحركة والتحقق من السيناريو |
| `/api/films` | قراءة/حفظ أفلام اللوحات |
| `/api/scripts` و`/[id]` | حفظ/قراءة/حذف المخطوطات |
| `/api/notes` و`/[id]` | إضافة/حذف ملاحظة على فصل |
| `/api/ledger` | إضافة سجل قرار |
| `/api/checks` | تحديث check للدستور |
| `/api/health` | فحص اتصال PostgreSQL |
| `/api/assets/apply` | استقبال ملف مسموح وكتابته في مساحة نماذج/صوت (تحقق مسار وحد حجم) |
| `/api/export` | تنزيل/تصدير حزمة دليل المخرج |

## 7. بيانات الأصول وحدود الجاهزية

1. `public/assets/manifest.json` يسجل حاليًا أصل المستخدم `user_created_prisma_character` من نوع character فقط مع مصدر/إذن كما أكد المستخدم. لا تعمم هذا الترخيص على أصول أخرى.
2. `public/models/` و`public/audio/` و`public/sound/` مخازن legacy/أصول موجودة، لكنها ليست كلها ضمن manifest أو محققة للاستخدام في النظام الجديد.
3. معرفات المكتبة ليست توفرًا: 28 شخصية و32 حركة و12 مركبة و12 بيئة و14 prop، وكذلك معرفات الصوت لا تعني ملفات فعلية.
4. جرد الصوت: Music 0/13 files، SFX 0/12، Voice 0، Ambience 0؛ `silence` استثناء تحكم لا يحتاج ملفًا.
5. جرد scene assets: Vehicles 0/12، environments 0/12، props 0/14.
6. قبل تسجيل أصل: تحقق من الملف الفعلي وامتداده وفك ترميزه/محتواه، المصدر والترخيص، العقد/rig/materials حسب النوع، ثم bytes/SHA-256 عند الملاءمة. لا تنشئ ملفًا فارغًا ولا تضع status verified تخمينًا.

## 8. حفظ السيناريو وتدفق البيانات

```text
واجهة تحكم/JSON
  → validateMotionScenario(raw JSON)
  → MotionScenario typed + version 4
  → MotionEngine.loadScenario / play / seek / tick
  → Three.js objects + event timeline + VFX + audio
  → snapshot للواجهة / MediaRecorder للتصدير
```

الحفظ السحابي يسلك API منفصلًا:

```text
واجهة → /api/motion-projects → validateMotionScenario → Drizzle → motion_projects
```

مشاريع v4 تتضمن `format`, `version`, title, environment, duration, music, cast, events. `audioTimeline` اختياري. لا يُنفذ JSON كـJavaScript. تواريخ ومصادر الأصول الحقيقية لا ينبغي كتابتها إلى السيناريو بدل manifest.

## 9. التشغيل والبناء والفحوص

### متطلبات

- Node.js/NPM بما يتوافق مع Next.js 16.
- `npm ci` لتثبيت lockfile، و`npm run dev` للتطوير، أو `npm run build && npm start` للإنتاج.
- PostgreSQL وبيئة اتصالها لخدمات الحفظ. افحص `src/db/index.ts`; لا تضع الأسرار في Git.
- Node/Java/Android build tools عند بناء نسخة Android؛ انظر `android/build-release.sh` و`docs/RELEASE-3.0.md`.

### أوامر npm

| الأمر | ماذا يغطي |
|---|---|
| `npm run dev` | Next dev server |
| `npm run build` | `scripts/build-engine-bundle.mjs` ثم Next production build |
| `npm run start` | تشغيل build |
| `npm run lint` | ESLint على المستودع |
| `npm run typecheck` | TypeScript بدون emit |
| `npm run build:engine` | بناء حزمة محرك معاينة إلى `public/assets-preview/` |
| `npm run check:assets` | فحص manifest والجرد والمراجع المتوقعة |
| `npm run test:asset-system` | smoke لـAssetLoader/cache/validator/errors |
| `npm run test:character-system` | rig/animation/character manager |
| `npm run test:scene-assets` | مدراء المركبات/البيئات/الأجسام |
| `npm run test:audio-system` | AudioManager/Timeline/WebAudio fixtures + schema compatibility |

الاختبارات المسماة smoke تستخدم أحيانًا ملفات/واجهات وهمية؛ لا تساوي اختبارًا بصريًا أو تشغيل ملف إنتاجي في Chrome/Android. `npm run check:assets` قد يخرج ملاحظات `missing` مقصودة ويظل فحص بنية config ناجحًا. بعد build تنظف المخرجات المهملة فقط إذا لم تكن تحتاج preview: `.next/`, `tsconfig.tsbuildinfo`, `public/assets-preview/`. لا تمسح `node_modules/` ولا الأصول الحقيقية.

## 10. حدود وثغرات معروفة ينبغي التخطيط لها

- لا وجود لأصول إنتاجية في المشهد/الصوت الجديد؛ يلزم توفيرها وفحصها قبل الادعاء بالواقعية/التغطية.
- `audioTimeline` مدعوم بالـJSON والمحرك، لكن لا توجد UI timeline editor للمقاطع ولا تحقق يدوي على متصفح/هاتف أو export حقيقي.
- مسار الصوت legacy ما زال قائمًا للتوافق، وبعض المشاهد القديمة تستخدم توليدًا إجرائيًا. لا تحذفه حتى ترحيل واختبار فعلية؛ لا تسمح بفشل الملف الحقيقي أن يصبح صوتًا وهميًا في النظام الجديد.
- CollisionManager يعتمد AABB تقريبيًا فقط. KTX2 لا يملك transcoder مهيأ. الإضاءة/الكاميرا/المشاهد كأنظمة Asset System ليست المرحلة الحالية.
- لا retargeting شاملًا بين rigs ولا برهان توافق لجميع ملفات GLTF.
- منصة العمل الحالية لم تثبت اختبارًا شاملًا على هاتف حقيقي؛ لا تساوِ نجاح TypeScript بالتحقق المرئي.
- مرجع السجل: `docs/ERRORS.md`. اقرأه قبل إزالة قيود أو إغلاق بند.

## 11. استراتيجيات التوسعة الآمنة

- **إضافة مكتبة Motion**: ابدأ بـ`src/motion/config/<category>.ts` وأبق IDs المنشورة. حدّث التنفيذ إن كان التعريف يحتاج behavior خاصًا، ثم smoke وschema/docs.
- **إضافة أصل حقيقي**: تحقق من ملكية/إذن/ترخيص قبل الملف؛ انقله إلى `public/assets/<kind>/` وسجله في manifest مع حقائق المصدر فقط؛ شغّل validator وloader الخاص ثم اختبار العرض/الأداء على الجهاز.
- **إضافة حقل سيناريو**: اختياري أولًا، تحقق حدود وقيم وأنواع في `schema.ts`، واختبار JSON قديم وجديد، ثم اربطه بالengine وواجهة المستخدم دون كسر version 4.
- **إضافة endpoint**: تحقق حجم/نوع ومدخلات غير موثوقة، استخدم الاستعلامات من `src/lib`, لا تضع منطق أعمال في الواجهة، وأضف اختبار request/error.
- **أصل Android**: صيغة اللوحات، مستقل عن Motion Studio. حافظ على التوافق بين `FilmModel.java` ونموذج الويب مع test fixture.
- **توثيق**: حدّث `CHANGELOG.md`, `docs/ERRORS.md`, ودليل القسم. سجل ما اختبر بالضبط وما لم يختبر.

## 12. مرجع ملف-ملف

القائمة التالية مستخرجة من `git ls-files` وتضم كل الملفات المتتبعة وقت إنشاء هذا الدليل. الوصف لكل ملف يحدد دوره المتوقع/المعروف لتسهيل التصفح؛ الملفات الثنائية مذكورة بوصفها أصولًا وليست شيفرة. استخدم الملف نفسه بوصفه مصدر الحقيقة إذا تغيّر المحتوى لاحقًا.

## 13. فهرس جميع الملفات المتتبعة (من Git)
> كل مسار أدناه ملف مستقل في المستودع. إجمالي الملفات المتتبعة عند الاستخراج: **259**. هذا الدليل نفسه يضاف إلى العدد بعد إدخاله في Git. الوصف المختصر وظيفة/موضع الملف، وليس بديلًا عن قراءة الشيفرة.

### .github

| الملف | الوظيفة |
|---|---|
| `.github/workflows/android-release.yml` | سير CI لبناء/فحص إصدار Android. |

### [الجذر]

| الملف | الوظيفة |
|---|---|
| `.gitignore` | الملفات والمخرجات والأسرار التي لا تدخل Git. |
| `AGENTS.md` | تعليمات الوكيل ونقاط القراءة والقيود وبوابات الدمج. |
| `CHANGELOG.md` | سجل تغييرات المراحل الحالية والقديمة ودليل الاختبارات والقيود. |
| `README.md` | واجهة تعريفية ووصف الإصدار الحالي والإصدارات التاريخية. |
| `REPAIR_REPORT.md` | تقرير الإصلاحات/التشخيص المحفوظ في المشروع. |

### android

| الملف | الوظيفة |
|---|---|
| `android/AndroidManifest.xml` | تعريف تطبيق Android والصلاحيات والأنشطة. |
| `android/build-release.sh` | أوامر بناء/توقيع حزمة Android حسب إعداد الإصدار. |
| `android/demo.json` | مشروع فيلم نموذجي لتطبيق Android. |
| `android/src/studio/rakanws/mobile/FilmModel.java` | نموذج بيانات الفيلم والتحقق/التوافق بصيغة Android. |
| `android/src/studio/rakanws/mobile/MovieWriter.java` | كتابة/ترميز الفيديو والصوت على Android. |
| `android/src/studio/rakanws/mobile/StudioActivity.java` | واجهة ونشاط استوديو Android. |

### content

| الملف | الوظيفة |
|---|---|
| `content/constitution/chapters/01-how-to-read.md` | فصل Markdown من محتوى الدستور. |
| `content/constitution/chapters/02-the-sentence.md` | فصل Markdown من محتوى الدستور. |
| `content/constitution/chapters/03-what-this-is-not.md` | فصل Markdown من محتوى الدستور. |
| `content/constitution/chapters/04-the-wound.md` | فصل Markdown من محتوى الدستور. |
| `content/constitution/chapters/05-two-hands.md` | فصل Markdown من محتوى الدستور. |
| `content/constitution/chapters/06-fixed-world.md` | فصل Markdown من محتوى الدستور. |
| `content/constitution/chapters/07-camera-sound-time.md` | فصل Markdown من محتوى الدستور. |
| `content/constitution/chapters/08-later-voice.md` | فصل Markdown من محتوى الدستور. |
| `content/constitution/chapters/09-governance.md` | فصل Markdown من محتوى الدستور. |
| `content/constitution/chapters/10-skills.md` | فصل Markdown من محتوى الدستور. |
| `content/constitution/chapters/11-departments.md` | فصل Markdown من محتوى الدستور. |
| `content/constitution/chapters/12-additions.md` | فصل Markdown من محتوى الدستور. |
| `content/constitution/chapters/13-repos.md` | فصل Markdown من محتوى الدستور. |
| `content/constitution/chapters/14-phone.md` | فصل Markdown من محتوى الدستور. |
| `content/constitution/chapters/15-letter.md` | فصل Markdown من محتوى الدستور. |
| `content/constitution/chapters/16-acceptance.md` | فصل Markdown من محتوى الدستور. |
| `content/constitution/chapters/17-glossary.md` | فصل Markdown من محتوى الدستور. |
| `content/constitution/checks.json` | قائمة بنود تحقق الدستور. |
| `content/constitution/ledger.json` | سجلات/بيانات دفتر الدستور الابتدائية. |
| `content/constitution/parts.json` | تقسيم أجزاء الدستور وترتيبها. |
| `content/constitution/suggestions.json` | اقتراحات محتوى/تحرير للدستور. |
| `content/constitution/version.txt` | رقم إصدار مجموعة محتوى الدستور. |

### docs

| الملف | الوظيفة |
|---|---|
| `docs/ASSETS.md` | دليل مشروع: دليل الملفات: ما هو كل ملف، وما وظيفته، وكيف تحسّنه أو تستبدله. |
| `docs/CHANGELOG-3.0.md` | دليل مشروع: 3.0.0 — الحركة المرئية والمكتبة الموسّعة. |
| `docs/ERRORS.md` | دليل مشروع: سجل الأخطاء والتحقق. |
| `docs/EXTENSIONS.md` | دليل مشروع: عقد توسعة الإصدار 2.0. |
| `docs/MOTION-EXTENSIONS.md` | دليل مشروع: توسعة استوديوهات الحركة. |
| `docs/RELEASE-2.0.md` | دليل مشروع: تسليم الإصدار 3.0.0. |

### [الجذر]

| الملف | الوظيفة |
|---|---|
| `drizzle.config.json` | إعداد Drizzle Kit لاتصال قاعدة البيانات والمخطط. |
| `eslint.config.mjs` | قواعد ESLint. |
| `next.config.ts` | إعداد Next.js ورؤوس تنزيل ملفات release. |
| `package-lock.json` | قفل دقيق لاعتماديات NPM؛ لا تعدله يدويًا. |
| `package.json` | تعريف npm scripts والاعتماديات وإصدار المشروع. |
| `postcss.config.mjs` | إعداد PostCSS/Tailwind. |

### public

| الملف | الوظيفة |
|---|---|
| `public/assets/animations/.gitkeep` | علامة فارغة لإبقاء مجلد الأصول/المخرجات في Git؛ لا تحتوي أصلًا. |
| `public/assets/audio/ambience/.gitkeep` | علامة فارغة لإبقاء مجلد الأصول/المخرجات في Git؛ لا تحتوي أصلًا. |
| `public/assets/audio/music/.gitkeep` | علامة فارغة لإبقاء مجلد الأصول/المخرجات في Git؛ لا تحتوي أصلًا. |
| `public/assets/audio/sfx/.gitkeep` | علامة فارغة لإبقاء مجلد الأصول/المخرجات في Git؛ لا تحتوي أصلًا. |
| `public/assets/audio/voice/.gitkeep` | علامة فارغة لإبقاء مجلد الأصول/المخرجات في Git؛ لا تحتوي أصلًا. |
| `public/assets/cameras/.gitkeep` | علامة فارغة لإبقاء مجلد الأصول/المخرجات في Git؛ لا تحتوي أصلًا. |
| `public/assets/characters/.gitkeep` | علامة فارغة لإبقاء مجلد الأصول/المخرجات في Git؛ لا تحتوي أصلًا. |
| `public/assets/characters/user-created-prisma.gltf` | نموذج GLTF حقيقي مسجل أو مرشح في مكتبة assets؛ راجع manifest وحقائق المصدر. |
| `public/assets/environments/.gitkeep` | علامة فارغة لإبقاء مجلد الأصول/المخرجات في Git؛ لا تحتوي أصلًا. |
| `public/assets/lights/.gitkeep` | علامة فارغة لإبقاء مجلد الأصول/المخرجات في Git؛ لا تحتوي أصلًا. |
| `public/assets/manifest.json` | الفهرس المركزي للأصول الجديدة؛ يحتوي سجل شخصية المستخدم فقط وقت التوثيق. |
| `public/assets/props/.gitkeep` | علامة فارغة لإبقاء مجلد الأصول/المخرجات في Git؛ لا تحتوي أصلًا. |
| `public/assets/scenarios/.gitkeep` | علامة فارغة لإبقاء مجلد الأصول/المخرجات في Git؛ لا تحتوي أصلًا. |
| `public/assets/scenes/.gitkeep` | علامة فارغة لإبقاء مجلد الأصول/المخرجات في Git؛ لا تحتوي أصلًا. |
| `public/assets/vehicles/.gitkeep` | علامة فارغة لإبقاء مجلد الأصول/المخرجات في Git؛ لا تحتوي أصلًا. |
| `public/assets/vfx/.gitkeep` | علامة فارغة لإبقاء مجلد الأصول/المخرجات في Git؛ لا تحتوي أصلًا. |
| `public/audio/README.md` | تعريف مكتبة الصوت القديمة وإرشادات ملفاتها. |
| `public/audio/music/.gitkeep` | علامة فارغة لإبقاء مجلد الأصول/المخرجات في Git؛ لا تحتوي أصلًا. |
| `public/audio/sfx/.gitkeep` | علامة فارغة لإبقاء مجلد الأصول/المخرجات في Git؛ لا تحتوي أصلًا. |
| `public/audio/voice/.gitkeep` | علامة فارغة لإبقاء مجلد الأصول/المخرجات في Git؛ لا تحتوي أصلًا. |
| `public/director-v2.md` | تعليمات/قالب دليل المخرج المرسل لوكيل توليد السيناريو. |
| `public/frames/dunes-poster.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: dunes poster. |
| `public/frames/dunes-thumb.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: dunes thumb. |
| `public/frames/dunes.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: dunes. |
| `public/frames/gate-poster.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: gate poster. |
| `public/frames/gate-thumb.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: gate thumb. |
| `public/frames/gate.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: gate. |
| `public/frames/merchant.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: merchant. |
| `public/frames/night-poster.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: night poster. |
| `public/frames/night-thumb.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: night thumb. |
| `public/frames/night.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: night. |
| `public/frames/oasis-poster.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: oasis poster. |
| `public/frames/oasis-thumb.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: oasis thumb. |
| `public/frames/oasis.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: oasis. |
| `public/frames/roof-poster.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: roof poster. |
| `public/frames/roof-thumb.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: roof thumb. |
| `public/frames/roof.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: roof. |
| `public/frames/ruins-poster.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: ruins poster. |
| `public/frames/ruins-thumb.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: ruins thumb. |
| `public/frames/ruins.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: ruins. |
| `public/frames/souq-poster.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: souq poster. |
| `public/frames/souq-thumb.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: souq thumb. |
| `public/frames/souq.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: souq. |
| `public/frames/traveler.webp` | صورة WebP لأصل/إطار/مصغّر استوديو اللوحات: traveler. |
| `public/icon-192.png` | أيقونة/صورة واجهة. |
| `public/icon-512.png` | أيقونة/صورة واجهة. |
| `public/icon.svg` | أيقونة/صورة واجهة. |
| `public/models/README.md` | دليل نماذج GLB/GLTF القديمة ومساراتها. |
| `public/models/characters/.gitkeep` | علامة فارغة لإبقاء مجلد الأصول/المخرجات في Git؛ لا تحتوي أصلًا. |
| `public/models/characters/rashid.glb` | ملف نموذج GLB/GLTF قديم أو وارد؛ لا يفترض أنه مسجل/معتمد في Asset System. |
| `public/models/environments/.gitkeep` | علامة فارغة لإبقاء مجلد الأصول/المخرجات في Git؛ لا تحتوي أصلًا. |
| `public/models/new-project.gltf` | ملف نموذج GLB/GLTF قديم أو وارد؛ لا يفترض أنه مسجل/معتمد في Asset System. |
| `public/models/props/.gitkeep` | علامة فارغة لإبقاء مجلد الأصول/المخرجات في Git؛ لا تحتوي أصلًا. |
| `public/models/vehicles/.gitkeep` | علامة فارغة لإبقاء مجلد الأصول/المخرجات في Git؛ لا تحتوي أصلًا. |
| `public/releases/RakanWS-3.0.0-preview.apk.sha256` | بيانات تحقق/إصدار لتطبيق اللوحات القديم؛ ليس مصدرًا لبناء Motion Studio. |
| `public/sound/crowd.wav` | ملف WAV صوتي قديم/أصل للمشهد: crowd. لا يعني تسجيله في manifest الجديد. |
| `public/sound/drums.wav` | ملف WAV صوتي قديم/أصل للمشهد: drums. لا يعني تسجيله في manifest الجديد. |
| `public/sound/night.wav` | ملف WAV صوتي قديم/أصل للمشهد: night. لا يعني تسجيله في manifest الجديد. |
| `public/sound/rain.wav` | ملف WAV صوتي قديم/أصل للمشهد: rain. لا يعني تسجيله في manifest الجديد. |
| `public/sound/score.wav` | ملف WAV صوتي قديم/أصل للمشهد: score. لا يعني تسجيله في manifest الجديد. |
| `public/sound/wind.wav` | ملف WAV صوتي قديم/أصل للمشهد: wind. لا يعني تسجيله في manifest الجديد. |

### scripts

| الملف | الوظيفة |
|---|---|
| `scripts/asset-system-smoke.mjs` | اختبار smoke للتحقق من manifest/cache/loader/errors. |
| `scripts/assets-smoke.cjs` | اختبار تكاملي/تشغيلي لمكتبة الأصول القديمة. |
| `scripts/audio-system-smoke.mjs` | اختبار صوت باستخدام WebAudio وملفات fixture؛ يشمل التحقق من سيناريوهات الصوت. |
| `scripts/build-cast.mjs` | أداة بناء/إخراج بيانات طاقم الشخصيات. |
| `scripts/build-engine-bundle.mjs` | يبني حزمة Motion Engine المتصفحية إلى public/assets-preview. |
| `scripts/build-placeholder-frames.cjs` | أداة توليد إطارات/صور placeholder لخط عمل اللوحات؛ ناتجها ليس أصولًا تصويرية حقيقية. |
| `scripts/build-sound.mjs` | أداة بناء صوت استوديو اللوحات/الأصول؛ راجعها قبل أي اعتماد على مخرجاتها. |
| `scripts/character-animation-smoke.mjs` | اختبار شخصيات وRig وحركات ومرجع التحرير. |
| `scripts/check-assets-config.mjs` | فاحص manifest والمراجع المتوقعة والجرد المفقود. |
| `scripts/scene-assets-smoke.mjs` | اختبار مدراء المركبات والبيئات والأجسام على نماذج اختبارية. |
| `scripts/source-release.mjs` | إعداد/إنتاج ملفات المصدر الخاصة بالإصدار. |
| `scripts/studio-smoke.mjs` | اختبار smoke لمساحة استوديو اللوحات. |
| `scripts/studios-smoke.cjs` | اختبار المتصفح للاستوديوهات ومكتبة الحركة. |
| `scripts/sync-release.mjs` | مزامنة ملفات إصدار اللوحات وحزمة المخرج. |
| `scripts/waveforms.mjs` | استخراج/توليد بيانات waveform من ملفات الصوت. |

### src

| الملف | الوظيفة |
|---|---|
| `src/app/api/assets/apply/route.ts` | Next.js API route؛ تعالج assets عبر HTTP، مع فحص المدخلات حسب التنفيذ. |
| `src/app/api/checks/route.ts` | Next.js API route؛ تعالج checks عبر HTTP، مع فحص المدخلات حسب التنفيذ. |
| `src/app/api/export/route.ts` | Next.js API route؛ تعالج export عبر HTTP، مع فحص المدخلات حسب التنفيذ. |
| `src/app/api/films/route.ts` | Next.js API route؛ تعالج films عبر HTTP، مع فحص المدخلات حسب التنفيذ. |
| `src/app/api/health/route.ts` | Next.js API route؛ تعالج health عبر HTTP، مع فحص المدخلات حسب التنفيذ. |
| `src/app/api/ledger/route.ts` | Next.js API route؛ تعالج ledger عبر HTTP، مع فحص المدخلات حسب التنفيذ. |
| `src/app/api/motion-projects/[id]/route.ts` | Next.js API route؛ تعالج motion-projects عبر HTTP، مع فحص المدخلات حسب التنفيذ. |
| `src/app/api/motion-projects/route.ts` | Next.js API route؛ تعالج motion-projects عبر HTTP، مع فحص المدخلات حسب التنفيذ. |
| `src/app/api/notes/[id]/route.ts` | Next.js API route؛ تعالج notes عبر HTTP، مع فحص المدخلات حسب التنفيذ. |
| `src/app/api/notes/route.ts` | Next.js API route؛ تعالج notes عبر HTTP، مع فحص المدخلات حسب التنفيذ. |
| `src/app/api/scripts/[id]/route.ts` | Next.js API route؛ تعالج scripts عبر HTTP، مع فحص المدخلات حسب التنفيذ. |
| `src/app/api/scripts/route.ts` | Next.js API route؛ تعالج scripts عبر HTTP، مع فحص المدخلات حسب التنفيذ. |
| `src/app/brief/page.tsx` | صفحة React/Next.js لمسار brief. |
| `src/app/globals.css` | أنماط CSS لمساحة/صفحة globals. |
| `src/app/hub.css` | أنماط CSS لمساحة/صفحة hub. |
| `src/app/layout.tsx` | الجذر العام وتخطيط/metadata صفحات Next.js. |
| `src/app/ledger/page.tsx` | صفحة React/Next.js لمسار ledger. |
| `src/app/manifest.ts` | توليد Web App Manifest للـPWA. |
| `src/app/map/page.tsx` | صفحة React/Next.js لمسار map. |
| `src/app/motion/anime/anime.css` | أنماط CSS لمساحة/صفحة anime. |
| `src/app/motion/anime/page.tsx` | صفحة React/Next.js لمسار motion/anime. |
| `src/app/motion/motion-plus.css` | أنماط CSS لمساحة/صفحة motion-plus. |
| `src/app/motion/motion.css` | أنماط CSS لمساحة/صفحة motion. |
| `src/app/motion/page.tsx` | صفحة React/Next.js لمسار motion. |
| `src/app/not-found.tsx` | صفحة 404 مخصصة. |
| `src/app/page.tsx` | صفحة React/Next.js لمسار /. |
| `src/app/read/[slug]/page.tsx` | صفحة React/Next.js لمسار read/[slug]. |
| `src/app/read/page.tsx` | صفحة React/Next.js لمسار read. |
| `src/app/search/page.tsx` | صفحة React/Next.js لمسار search. |
| `src/app/studio/classic/page.tsx` | صفحة React/Next.js لمسار studio/classic. |
| `src/app/studio/page.tsx` | صفحة React/Next.js لمسار studio. |
| `src/app/studio/refinements.css` | أنماط CSS لمساحة/صفحة refinements. |
| `src/app/studio/release.css` | أنماط CSS لمساحة/صفحة release. |
| `src/app/studio/studio.css` | أنماط CSS لمساحة/صفحة studio. |
| `src/app/studios/[id]/page.tsx` | صفحة React/Next.js لمسار studios/[id]. |
| `src/components/about-view.tsx` | مكوّن React واجهة عام: about view. |
| `src/components/chapter-jump.tsx` | مكوّن React واجهة عام: chapter jump. |
| `src/components/check-list.tsx` | مكوّن React واجهة عام: check list. |
| `src/components/copy-panel.tsx` | مكوّن React واجهة عام: copy panel. |
| `src/components/guide-view.tsx` | مكوّن React واجهة عام: guide view. |
| `src/components/ledger-form.tsx` | مكوّن React واجهة عام: ledger form. |
| `src/components/library-view.tsx` | مكوّن React واجهة عام: library view. |
| `src/components/motion/AssetsPanel.tsx` | واجهة إدارة واستيراد الأصول في Motion Studio. |
| `src/components/motion/ImportedAnimeScene.tsx` | تحميل/عرض مشهد أنيمي مستورد. |
| `src/components/motion/MotionStudio.tsx` | مكوّن واجهة تحرير الحركة وربط المحرك بالتحكمات. |
| `src/components/motion/PhysicsPanel.tsx` | واجهة تعديل خصائص الفيزياء. |
| `src/components/note-form.tsx` | مكوّن React واجهة عام: note form. |
| `src/components/prose.tsx` | مكوّن React واجهة عام: prose. |
| `src/components/script-panel.tsx` | مكوّن React واجهة عام: script panel. |
| `src/components/shell.tsx` | مكوّن React واجهة عام: shell. |
| `src/components/stage-view.tsx` | مكوّن React واجهة عام: stage view. |
| `src/components/studio-shell.tsx` | مكوّن React واجهة عام: studio shell. |
| `src/db/index.ts` | إعداد اتصال Drizzle/PostgreSQL. |
| `src/db/schema.ts` | تعريف جداول PostgreSQL باستخدام Drizzle. |
| `src/engine/assets.ts` | كتالوج أصول المسرح الكلاسيكي. |
| `src/engine/audio.ts` | طبقة صوت المسرح الكلاسيكي. |
| `src/engine/textures.ts` | خامات/مواد المسرح الكلاسيكي. |
| `src/engine/validate.ts` | تحقق سيناريو المسرح القديم. |
| `src/engine/world.ts` | إنشاء/تحديث عالم Three.js القديم. |
| `src/lib/docs.ts` | قراءة/تحميل محتوى Markdown المحلي. |
| `src/lib/ensure.ts` | تهيئة/seed جداول ومحتوى الدستور عند الطلب. |
| `src/lib/labels.ts` | أسماء/تسميات واجهة مشتركة. |
| `src/lib/markdown.ts` | تحويل/تنسيق Markdown للعرض الآمن. |
| `src/lib/motion-db.ts` | استعلامات مشاريع الحركة وضمان جدولها. |
| `src/lib/queries.ts` | استعلامات محتوى الدستور وبياناته. |
| `src/lib/studio-db.ts` | ضمان جداول استوديو اللوحات. |
| `src/lib/studio-queries.ts` | حفظ/جلب أفلام اللوحات. |
| `src/lib/value-store.ts` | تخزين/معالجة قيم مساعدة. |
| `src/motion/asset-system/animations/animation-loader.ts` | تحميل والتحقق من مقاطع حركة GLTF. |
| `src/motion/asset-system/animations/animation-manager.ts` | تشغيل/مزج/توقيت مقاطع AnimationClip. |
| `src/motion/asset-system/animations/registry.ts` | سجل معرفات الحركات والأصول. |
| `src/motion/asset-system/animations/types.ts` | أنواع واجهات الحركة. |
| `src/motion/asset-system/asset-cache.ts` | تخزين مؤقت مشترك مع إدارة تحميل/إزالة المرجع. |
| `src/motion/asset-system/asset-errors.ts` | أكواد وأخطاء أصل موحدة ومهيكلة. |
| `src/motion/asset-system/asset-loader.ts` | المحمل المركزي لـGLTF/audio/JSON والـcache. |
| `src/motion/asset-system/asset-manifest.ts` | قراءة manifest من endpoint والتعامل مع cache للقراءة. |
| `src/motion/asset-system/asset-types.ts` | أنواع AssetRecord/Manifest/LoadedAsset. |
| `src/motion/asset-system/asset-validator.ts` | التحقق البنيوي والملفي للمسارات والأنواع والmetadata. |
| `src/motion/asset-system/audio/audio-loader.ts` | تحويل AssetLoader إلى AudioAssetLease والتحقق من نوع ومحتوى الصوت. |
| `src/motion/asset-system/audio/audio-manager.ts` | AudioManager ومدراء music/SFX/voice/ambience وواجهات playback. |
| `src/motion/asset-system/audio/audio-mixer.ts` | خلط buses مستقلة ومستوى master ومخرج تسجيل. |
| `src/motion/asset-system/audio/audio-playback.ts` | تحكم Web Audio لمصدر فردي وفواصله/تلاشيه/مكانه. |
| `src/motion/asset-system/audio/audio-timeline.ts` | مزامنة clips من ساعة المشهد إلى ساعة Web Audio. |
| `src/motion/asset-system/audio/types.ts` | أنواع buses/options/leases/audio timeline. |
| `src/motion/asset-system/characters/character-loader.ts` | تحميل وفحص أصل الشخصية الحقيقي عبر Asset System. |
| `src/motion/asset-system/characters/character-manager.ts` | إدارة نسخ الشخصية ومراجع التحرير. |
| `src/motion/asset-system/characters/expression-manager.ts` | تطبيق تعابير/مورف targets موثقة. |
| `src/motion/asset-system/characters/registry.ts` | سجل الشخصيات وحالة ملفاتها المتوقعة. |
| `src/motion/asset-system/characters/rig.ts` | فحص بنية العظام والهيكل والتوافق. |
| `src/motion/asset-system/characters/types.ts` | أنواع API للشخصيات وRig. |
| `src/motion/asset-system/index.ts` | واجهة exports العامة لوحدات Asset System. |
| `src/motion/asset-system/scene-assets/managers.ts` | مدراء الآليات والبيئات والأجسام والخامات/التصادم. |
| `src/motion/asset-system/scene-assets/model-pool.ts` | مخزن/مشاركة تحميل النماذج والنسخ ومراجع التحرير. |
| `src/motion/asset-system/scene-assets/types.ts` | أنواع أصول scene والأجزاء/التحكمات. |
| `src/motion/assets3d.ts` | مساعدات نماذج 3D/أصول Motion Studio. |
| `src/motion/audio.ts` | صوت محرك Motion القديم مع دعم ملفات ومولدات للتوافق. |
| `src/motion/catalog.ts` | تجميع exports من إعدادات المكتبة وبناء APIs/دليل المخرج. |
| `src/motion/config/animations.ts` | تعريفات الحركات المسماة/معرفاتها والبيانات الوصفية. |
| `src/motion/config/audio.ts` | تعريف مسارات الموسيقى ومعرفاتها ومعلوماتها. |
| `src/motion/config/cameras.ts` | تعريف أوضاع الكاميرا المتاحة. |
| `src/motion/config/catalog-types.ts` | أنواع TypeScript المشتركة لبنية كتالوج الحركة. |
| `src/motion/config/characters.ts` | سجل الشخصيات ومعرفاتها وخصائص النماذج الإجرائية. |
| `src/motion/config/emotions.ts` | تعريف المشاعر/التعابير. |
| `src/motion/config/environments.ts` | تعريف البيئات والإعداد الافتراضي للطقس والوقت. |
| `src/motion/config/model-clips.ts` | مطابقة أسماء المقاطع في النماذج مع أفعال المحرك. |
| `src/motion/config/overrides.ts` | قراءة/تطبيق تعديلات الإعدادات عبر واجهات التشغيل. |
| `src/motion/config/physics.ts` | القيم الافتراضية للفيزياء والحركة وجودة العرض. |
| `src/motion/config/props.ts` | تعريف الأجسام/العناصر القابلة للتدمير. |
| `src/motion/config/sounds.ts` | روابط ملفات الصوت legacy ومفاتيح المؤثرات. |
| `src/motion/config/util.ts` | دوال مساعدة لإنشاء تعريفات/قيم الكتالوج. |
| `src/motion/config/vehicles.ts` | تعريف المركبات وخصائصها. |
| `src/motion/config/vfx.ts` | تعريف مؤثرات VFX ومعرفاتها. |
| `src/motion/engine.ts` | محرك الحركة Three.js: المسرح، timeline، camera، الأحداث والصوت والتصدير. |
| `src/motion/environments.ts` | إنشاء البيئات الإجرائية القديمة. |
| `src/motion/humanoid-extra.ts` | ملحقات مظهر/حركات خاصة للشخصيات. |
| `src/motion/humanoid.ts` | شخصية/هيكل بشري وتحريك إجرائي. |
| `src/motion/presets.ts` | سيناريوهات جاهزة وأدوات إنشاء الأحداث. |
| `src/motion/schema.ts` | أنواع وفاحص سيناريو rakan.motion v4. |
| `src/motion/studios.ts` | تعريف ملفات/ألوان/مقترحات الاستوديوهات السبعة. |
| `src/motion/textures.ts` | إنشاء خامات مشتركة لمحرك الحركة. |
| `src/motion/user-assets.ts` | حل روابط أصول المستخدم القديمة ومصادر الملفات. |
| `src/motion/vehicles-extra.ts` | أجزاء/نماذج إضافية للمركبات والأجسام. |
| `src/motion/vehicles.ts` | تنفيذ المركبات والأجسام الإجرائي القديم. |
| `src/motion/vfx.ts` | أنظمة توليد وتحديث المؤثرات المرئية. |
| `src/studio/dialogs.tsx` | حوار الخصائص والاستيراد/التصدير. |
| `src/studio/export.ts` | تصدير فيلم اللوحات إلى ملف فيديو. |
| `src/studio/model.ts` | أنواع ونموذج الفيلم والتحقق منه. |
| `src/studio/monitor.tsx` | معاينة إطار/فيلم اللوحات. |
| `src/studio/panels.tsx` | لوحات تحرير الفيلم ومكتبته. |
| `src/studio/render.ts` | تركيب/رسم الإطار من اللوحات. |
| `src/studio/sound.ts` | تشغيل/مزج الصوت في استوديو اللوحات. |
| `src/studio/timeline.tsx` | محرر الخط الزمني للقطات والعلامات. |
| `src/studio/use-transport.ts` | hook للتحكم في زمن التشغيل والنقل. |
| `src/studio/waveforms.json` | بيانات موجات صوتية للاستخدام في الواجهة. |
| `src/studio/workspaces.tsx` | اختيار/قائمة مساحة العمل والمشاريع. |
| `src/studio/workstation.tsx` | منسق حالة مساحة العمل والتراجع/الحفظ. |

### [الجذر]

| الملف | الوظيفة |
|---|---|
| `tsconfig.json` | إعداد المترجم TypeScript ومسارات الاستيراد. |
