# التقرير الموسّع الكامل للمستودع
# God's Eye View — gods-eye-view

**وثيقة فحص معماري تفصيلية من dozens الصفحات: الهوية، الخريطة، الفروع، المجلدات، الملفات، الأحجام، المهام، العلاقات، دورة التشغيل، البيانات، الوسائط، الاختبارات، الأمن، والتغطية.**

| الحقل | القيمة |
| --- | --- |
| المستودع | `bilawalsidhu/gods-eye-view` |
| الرابط | https://github.com/bilawalsidhu/gods-eye-view |
| الفرع المفحوص | `main` |
| الالتزام | `ba0ee94c7e286790c72b596a37c5648d12b4e64f` |
| موضوع الالتزام | `Merge pull request #2052 from bilawalsidhu/german/globe-jump-transition` |
| تاريخ الالتزام | 2026-12-03T00:31:27+04:00 |
| نوع المصدر | استنساخ GitHub للقراءة فقط إلى `/tmp/gev-inspect` |
| تاريخ الفحص | 2026-12-02 UTC |
| الحجم دون `.git` | 131.63 MB (138,026,856 بايت) |
| الملفات | 5,670 |
| المجلدات | 196 |
| الفروع البعيدة | 62 |
| الملفات النصية | 5,459 |
| الملفات الثنائية/الوسائط | 211 |
| ملفات الاختبار | 1,580 |
| طبيعة الوثيقة | تقرير قراءة فقط؛ لا تعديل ولا تشغيل ولا تثبيت اعتماديات |

> **ملاحظة على الحجم:** هذه الوثيقة مقصودة أن تكون مطوّلة. تتضمن في المتن شرحاً معمقاً، وفي الملاحق شجرة كل ملفات المستودع وفهرساً كاملاً لكل مجلد وملف مع الحجم. النص الحرفي الكامل للملفات المصدرية محفوظ separately في `corpus/` (29 جزءاً، 106 MB) ضمن حزمة الفحص؛ لا يُكرَّر هنا لأن المطلوب هنا **الشرح** لا نسخ 108 MB من الشيفرة.

---

## فهرس المحتويات

- 1. بطاقة المصدر ومنهج الفحص
- 2. الملخص التنفيذي
- 3. الخريطة المعمارية العامة
- 4. دورة التشغيل والبناء والنشر
- 5. ملفات الجذر — تفصيل
- 6. المجلدات العليا — مهمة كل مجلد
- 7. `src/` — تشريح الواجهة الأمامية
- 8. `server/` — تشريح الخادم والمزودين
- 9. `src/data/` والبيانات المحلية
- 10. `src/layers/` — كتالوج الطبقات
- 11. `public/` والأصول والنماذج والوسائط
- 12. `scripts/` و`build/` و`config/` و`dev/` و`tools/`
- 13. `docs/` والتدويل
- 14. خريطة العلاقات والاعتماديات
- 15. الاختبارات والجودة والتكامل المستمر
- 16. الأمن والأسرار وحدود الثقة
- 17. تحليل الأحجام وأكبر الملفات
- 18. الفروع
- 19. سجل التغطية وحدود الفحص
- ملحق أ. الشجرة الكاملة لكل الملفات مع الأحجام
- ملحق ب. فهرس كل مجلد وكل ملف مباشر مع الحجم
- ملحق ج. الوسائط والملفات الثنائية
- ملحق د. الفروع كاملة
- ملحق هـ. ملفات مفصلية بنصها الكامل
- ملحق و. مسرد المصطلحات

---
# 1. بطاقة المصدر ومنهج الفحص

## 1.1 كيف حُدد المصدر
الرابط الصريح `https://github.com/bilawalsidhu/gods-eye-view` هو المرجع الأساسي. استُنسخ الفرع `main` إلى مجلد مؤقت مستقل، ولم يُستخدم مستودع جلسة العمل `/home/user/rws2` بديلاً عنه. بعد الاستنساخ ثُبّت الالتزام أعلاه، وفُحصت شجرة Git والملفات المخفية والملفات المتتبعة، ثم جُرد كل مسار على القرص.

## 1.2 منهج القياس والتصنيف
- **الجرد:** كل ملف ومجلد تحت الجذر، باستثناء `.git` فقط. لا روابط رمزية، لا modules فرعية، لا مؤشرات Git LFS، ولا ملفات تنفيذية.
- **الحجم:** `lstat` بالبايت. حجم المجلد تراكمي لكل ما بداخله، وليس حجم بياناته الوصفية.
- **النص/الثنائي:** قراءة كاملة للملف؛ يُعدّ نصاً إذا خلا من بايت NUL وكان UTF-8 صالحاً. لهذا السبب ملفات JSON العربية واليابانية والروسية كلها مصنفة نصاً.
- **الوسائط:** ImageMagick للصور (الصيغة، الأبعاد، القنوات، الإطارات)، و`wave` للصوت، وقراءة ترويسة GLB وJSON chunk للنماذج، وعرض ترويسات PBF، وعدّ بايتات U16.
- **العلاقات:** تحليل 12,871 حافة `import`/`export` نسبية و2,052 هدفاً داخلياً، مع بحث nominal عن أسماء الأصول داخل النصوص.
- **السلامة:** لم تُشغّل سكربتات المستودع، ولم تُثبّت اعتماديات، ولم يُبنَ التطبيق، ولم تُعدّل أي بايتات. `git status` للمصدر فارغ.

## 1.3 ما الذي يعنيه «مكتمل» هنا
كل مسار مكتشف له حالة واحدة على الأقل: نص مقروء كاملاً، أو وسيط/ثنائي محلل البيانات الوصفية. لا توجد ملفات غير مفحوصة أو مستثناة. المعاينة البصرية البشرية للصور والسماع البشري للصوت غير متاحين في هذه البيئة؛ لذلك تُذكر البيانات الفنية والمراجع البرمجية دون اختلاق وصف بصري أو نص منطوق.

---
# 2. الملخص التنفيذي

`gods-eye-view` تطبيق ويب مستقل يعمل كـ«وحدة تحكم استخباراتية لحظية لكوكب الأرض»: globe ثلاثي الأبعاد، طبقات طائرات وسفن وأقمار وكاميرات وزلازل وحرائق وطقس وملاحة، مع تحكم صوتي ووكيل أدوات MCP. تقنياً هو **monorepo أحادي الحزمة** (`package.json` واحد) يجمع واجهة Vite/Vue/Cesium وخادم Node/Vite middleware في عملية تشغيل واحدة، مع فصل صارم عبر `exports` واتجاهات import.

## 2.1 أرقام أساسية
| المؤشر | القيمة | المؤشر | القيمة |
| --- | --- | --- | --- |
| الحجم | 131.6 MB | الملفات | 5,670 |
| المجلدات | 196 | الفروع | 62 |
| النصوص | 5,459 (108.5 MB) | الثنائيات | 211 (29.7 MB) |
| الاختبارات | 1,580 ملف `.test.` | مكونات Vue | 158 |
| اللغات | 13 locale | شظايا changelog | 427 |
| النماذج GLB | 124 | الصور | 51 |
| شبكات U16 | 28 | Vector tiles PBF | 7 |
| ملفات `.mjs` | 1,842 | ملفات `.js` | 1,639 |
| ملفات JSON | 1,173 | ملفات Markdown | 505 |
| أكبر وحدة | `src/data` 61.8 MB | أكبر طبقة | `streetLevel` 983 KB |

## 2.2 القراءة المعمارية في فقرة
المتصفح يحمّل `index.html` ثم `src/main.js`، الذي ينتظر تهيئة اللغة ثم ينشئ `createStandaloneApplication()` ويشغّلها. التطبيق يركّب واجهات Vue/Pinia داخل حاويات `data-gev-view`، ويدير مشهد Cesium عبر عقد renderer قابل للاستبدال (`cesium` أو `stub`)، ويغذي الطبقات من مصادر بيانات محلية ومصادر حية. المصادر الحية الحساسة للمفاتيح تمر عبر خادم Vite نفسه (`server/providers/*`)، بينما تبقى الأسرار في `.env` على الخادم. أدوات الوكيل والصوت معرّفة في `src/tools` و`src/voice` وتُخدم عبر MCP وOpenAI Realtime وGemini Live.

## 2.3 لماذا يهيمن `src/data` على الحجم
نحو 61.8 MB (47% من المستودع) هي بيانات جغرافية مضمّنة: أحياء WOF (16.5 MB)، أماكن census (11.4 MB)، Natural Earth (7.1 MB)، Wikidata places (6.8 MB)، أسماء OSM العسكرية (3.7 MB)، مراكز بيانات (2.4 MB)، ارتفاعات كاميرات (1.9 MB)، مدن Wikidata (1.6 MB)، مقاطعات census (1.5 MB)، وكابلات بحرية (1.0 MB). هذا يجعل البحث الجغرافي يعمل محلياً قبل أي نداء شبكي، ويفسر أيضاً كون 59.3 MB من المستودع JSON.

---
# 3. الخريطة المعمارية العامة

## 3.1 طبقات النظام
```text
┌──────────────────────────────────────────────────────────────────────────┐
│ المتصفح: index.html + style.css + /src/main.js                           │
│   ├─ i18n/page.js  → تحميل catalog اللغة قبل أول render                 │
│   └─ standalone/application.js → createStandaloneApplication().start()   │
├──────────────────────────────────────────────────────────────────────────┤
│ الواجهة: src/ui (Vue 3 + Pinia)                                          │
│   views/ · kit/ · stores/ · rail/ · layerPanel/ · styles/ · credits/     │
├──────────────────────────────────────────────────────────────────────────┤
│ التطبيق: src/app + src/standalone + src/services + src/scenes            │
│   scene · controls · data · tools · startupChrome · openingIntro         │
├──────────────────────────────────────────────────────────────────────────┤
│ النواة المشتركة                                                          │
│   geo/ · time/ · input/ · search/ · maps/ · sources/ · share/ · sky/     │
├──────────────────────────────────────────────────────────────────────────┤
│ التصيير: src/render                                                      │
│   rendererOf → contract/ → cesium/ | stub/ ; camera/ input/ motion/      │
│   occlusion/ conformance/                                                │
├──────────────────────────────────────────────────────────────────────────┤
│ البيانات والطبقات                                                        │
│   src/data (كيانات/كاش/فهارس/بيانات محلية)                               │
│   src/layers/* (36 طبقة) → src/sources/* → fetch أو /api/*                │
├──────────────────────────────────────────────────────────────────────────┤
│ الوكيل والصوت: src/tools + src/agent + src/voice                         │
│   catalog/schemas/queries ↔ MCP ↔ OpenAI Realtime / Gemini Live          │
├──────────────────────────────────────────────────────────────────────────┤
│ الخادم (عملية Vite نفسها): server/standalone/vite.config.js              │
│   /api/* → server/providers/* · key-setup · MCP stdio/plugin             │
├──────────────────────────────────────────────────────────────────────────┤
│ البنية: build/ · scripts/ · config/ · Dockerfile · compose.yaml          │
└──────────────────────────────────────────────────────────────────────────┘
```

## 3.2 الفصل بين العميل والخادم
حزمة `exports` في `package.json` هي宪法 الفصل. المسارات التي تحتوي كائن `{ "node": ... }` (مثل `./server/providers/live` و`./server/providers/places` و`./build/vite`) خاصة ببيئة Node، بينما مسارات `./sources/*` و`./layers/*` و`./ui/*` و`./voice/*` تُستهلك في المتصفح. سكربت `check:boundaries` يشغّل `check-import-directions.mjs` و`check-package-boundaries.mjs` لفرض ذلك، و`docs/CODE-BOUNDARIES.md` (51 KB) يوثقه.

## 3.3 عقد التصيير
`src/render/rendererOf.js` هو أكثر وحدة مستوردة بعد i18n (376 مستورداً). يفصل منطق الطبقات عن Cesium عبر `src/render/contract`، مع تنفيذين: `src/render/cesium` (122 ملفاً/1.8 MB) للإنتاج، و`src/render/stub` (9 ملفات/129 KB) للاختبارات. `src/testSupport` يوفّر `fakeDrawPort` (121 مستورداً)، `fakeCameraPort` (110)، و`fakeCesiumScene` (44) حتى تُختبر الطبقات دون WebGL.

## 3.4 نموذج البيانات
`src/data/entityRecords.js` و`pickRegistry.js` (87 مستورداً) و`followed.js` (67) و`layerState.js` (37) و`entityContext.js` (39) تشكّل سجل الكيانات وحالة الطبقات والاختيار والمتابعة. الطبقات (`src/layers/*`) تُدخل records عبر `ingestion.js` وتحولها إلى primitives/sprites/models عبر `src/render`. البحث الجغرافي يبدأ من `local_data` ثم sources البعيدة (`nominatim`, `photon`, `overpass`).

## 3.5 الصوت والوكيل
`src/voice` (144 ملفاً/2.5 MB) يدير جلسات realtime وأوامر وتكلفة وتفريغاً. `src/tools` (65 ملفاً/469 KB) يعرّف catalog/schemas/queries لـ18 مجالاً (aviation, maritime, space, hazards, environment, mobility, places, surveillance, infrastructure, imagery, media, cables, atmosphere, events, brief...). `src/agent/worldPacket.js` يحزم حالة العالم. `server/mcp/*` يقدم هذه الأدوات عبر MCP، و`server/providers/openai/*` و`gemini/*` يوصلان الصوت والمحادثة.

---
# 4. دورة التشغيل والبناء والنشر

## 4.1 التشغيل
`npm run dev` يشغّل Vite. `vite.config.js` في الجذر (62 بايت) يعيد تصدير `server/standalone/vite.config.js`، الذي يجمع إضافات Vue وCesium ومساعدات `build/` ويسجل API middlewares. المنفذ الافتراضي 4173، والمضيف الافتراضي `localhost`؛ `HOST=0.0.0.0` اختياري مع allowlist للمضيفين (`GEV_ALLOWED_HOSTS`).

## 4.2 البناء
`npm run build` → `vite build`. `build:panel` → `scripts/build-panel.mjs`. هناك أيضاً `build/` كمكتبة Node مُصدَّرة عبر `./build/vite`، وليس كمخرجات build (مجلد `dist` مستبعد في `.gitignore`).

## 4.3 Docker
`Dockerfile` يستخدم `node:24.22.2-slim` مثبتاً بـdigest، يثبّت git للاختبارات، ويتخطى تنزيل Chromium، ويعمل بمستخدم `node` غير root، ويعرّض 4173، ويفحص الصحة بـ`fetch`. `compose.yaml` يbind-mount للمستودع، ويبقي `node_modules` داخل الصورة، وينشر على `127.0.0.1:4173` فقط افتراضياً، ويشغّل `scripts/docker-start.mjs`.

## 4.4 الصيانة
`npm run doctor` (فحص البيئة)، `format`، `i18n`، `library:check/next/docs/probe`، `changelog`، `layer-token:next/check`، `qa:*` (puppeteer)، `test`، `test:perf`، `test:track`، `check:boundaries`، `mcp`. كلها موثقة في `package.json` و`TESTING.md` و`docs/`.

---
# 5. ملفات الجذر — تفصيل

| الملف | بايت | الحجم | النوع | المهمة |
| --- | --- | --- | --- | --- |
| `.dockerignore` | 433 | 433 B | ملف | يستبعد الملفات غير اللازمة/الحساسة من سياق بناء Docker. |
| `.env.example` | 27,831 | 27.2 KB | قالب بيئة | قالب البيئة: 401 سطراً و28 تعييناً. يغطي Google Maps/Cesium/OpenAI/Gemini/Mapillary/OpenSky/AIS/FIRMS/Overpass/OpenAQ والمنافذ والrate limits. القيم السرية فارغة أو placeholders. |
| `.git-blame-ignore-revs` | 148 | 148 B | ملف | إrevisions تنسيق تُتجاهل في git blame. |
| `.gitattributes` | 750 | 750 B | ملف | يفرض LF على كل النصوص ويمنع إعادة كتابة gif/png/glb/wav/pbf/u16؛ سببه اختبارات تقرأ المصدر وتطابق regex على \n. |
| `.gitignore` | 891 | 891 B | ملف | يستبعد node_modules وdist و.env و.gev-logs و.gev-cache وqa-artifacts وscreenshots وoutput و.claude وغيرها. |
| `.prettierignore` | 532 | 532 B | ملف | مسارات لا ينسقها Prettier. |
| `.prettierrc.json` | 197 | 197 B | JSON | إعداد Prettier. |
| `CHANGELOG.md` | 177,030 | 172.9 KB | Markdown | سجل التغييرات المجمّع؛ 2,840 سطراً و177,030 بايت. |
| `CONTRIBUTING.md` | 20,025 | 19.6 KB | Markdown | قواعد المساهمة والمراجعة والاختبار. |
| `DATA_SOURCES.md` | 260,420 | 254.3 KB | Markdown | مرجع مصادر البيانات وشروطها؛ 872 سطراً و260,420 بايت. |
| `Dockerfile` | 2,614 | 2.6 KB | (بلا امتداد) | صورة Node 24.22.2-slim مثبتة بـdigest؛ غير root؛ HEALTHCHECK؛ تشغيل docker-start. |
| `LICENSE` | 3,247 | 3.2 KB | (بلا امتداد) | رخصة MIT. |
| `README.md` | 80,129 | 78.3 KB | Markdown | الوثيقة الرئيسية؛ 731 سطراً و80,129 بايت، وتشمل صوراً من docs/media/site. |
| `SECURITY.md` | 37,035 | 36.2 KB | Markdown | سياسة الأمن والإبلاغ وحدود التشغيل الآمن. |
| `TESTING.md` | 14,248 | 13.9 KB | Markdown | استراتيجية الاختبار والأوامر والبوابات. |
| `THIRD_PARTY_NOTICES.md` | 2,640 | 2.6 KB | Markdown | إشعارات تراخيص طرف ثالث. |
| `compose.yaml` | 1,495 | 1.5 KB | YAML | خدمة gods-eye-view؛ bind mount؛ نشر loopback؛ UID/GID للمستضيف. |
| `index.html` | 4,329 | 4.2 KB | HTML | صفحة الدخول: أيقونات، manifest، خطوط Google، حاويات data-gev-view، شاشة تحميل، و/src/main.js. |
| `package-lock.json` | 140,029 | 136.7 KB | JSON | قفل شجرة الاعتماديات؛ 3,993 سطراً. |
| `package.json` | 16,875 | 16.5 KB | JSON | الاسم god's-eye-view 0.3.0؛ 29 dependency و12 devDependency؛ scripts؛ خريطة exports واسعة. |
| `style.css` | 3,090 | 3.0 KB | CSS | أنماط عامة قبل تحميل حزم الواجهة. |
| `vite.config.js` | 62 | 62 B | JavaScript | سطر واحد يعيد تصدير إعداد الخادم من server/standalone. |

## 5.1 `package.json` — الاعتماديات والسطح العام
الحزمة `"type": "module"` و`"private": true` و`"license": "MIT"`. محرك Node: `>=24.14.0 <25 || >=26 <27`. الاعتماديات الأبرز: `cesium` (globe)، `vue` + `pinia` + `vue-i18n` (واجهة)، `satellite.js` (مدارات)، `h3-js` (فهارس مكانية)، `mapillary-js` (street-level)، `hls.js` (بث كاميرات)، `@mapbox/vector-tile` + `pbf` (tiles)، `hyparquet` (Parquet)، `kdbush` (فهارس نقاط)، `egm96-universal` (geoid)، `mgrs` (إحداثيات)، `fzstd` (ضغط)، `@jtarrio/signals` + `webrtlsdr` (SDR)، `@meri-imperiumi/eccodes-wasm` (طقس)، `opencc-js` (صينية)، `sharp` (صور)، `puppeteer` (QA).

## 5.2 حاويات `index.html`
الصفحة تعرّف عشر حاويات: `scene-chrome`, `cockpit`, `display-controls`, `command-dock`, `layer-panels`, `context`, `welcome`, `provider-settings`, `intel-hud`, `stories`. هذه ليست تطبيقات منفصلة بل نقاط تركيب للـviews. كما تحمّل خطوط JetBrains Mono وInter وNoto Sans Arabic/Hebrew وMaterial Symbols subset، وتربط أيقونات PNG/SVG وmanifest.

---
# 6. المجلدات العليا — مهمة كل مجلد

| المجلد | بايت | الحجم | الملفات | المهمة |
| --- | --- | --- | --- | --- |
| `.agents/` | 1,672 | 1.6 KB | 1 | تعليمات/مهارات للوكلاء العاملين على المستودع. يحتوي حالياً مهارة community-pr فقط. |
| `.github/` | 12,741 | 12.4 KB | 7 | قوالب issues وPR وسير عمل CI وإشعار Discord وCODEOWNERS. |
| `build/` | 33,066 | 32.3 KB | 8 | مكتبة بناء Vite المُصدَّرة للحزمة: المضيفون المسموحون، تأطير embed، تقسيم locales، لوحة، تحميل Vue. |
| `changelog.d/` | 189,204 | 184.8 KB | 427 | 427 fragment مستقلاً لكل تغيير؛ يمنع تعارضات CHANGELOG بين PRs ويُجمّع آلياً. |
| `config/` | 1,534,932 | 1.46 MB | 6 | ملفات تعريف مصادر CCTV وstreet-level؛ أكبرها world-image-cameras (1.36 MB) وtallinn (172 KB). |
| `dev/` | 13,829 | 13.5 KB | 3 | صفحتا تطوير: conformance لاختبار عقد التصيير، وstub-app لتشغيل الخلفية الوهمية. |
| `docs/` | 9,449,109 | 9.01 MB | 57 | التوثيق المعماري والوظيفي والأمني، ترجمات README، ووسائط العرض. |
| `pinokio/` | 8,351 | 8.2 KB | 7 | تعريف مثبت/مشغّل Pinokio للمستخدم غير التقني. |
| `public/` | 19,047,338 | 18.16 MB | 148 | كل ما يُخدم statically: أيقونات، manifest، شعارات، نماذج، sprites، حدث، وبيانات كاميرات. |
| `scripts/` | 4,782,792 | 4.56 MB | 192 | سكربتات الصيانة والبناء وQA وقياسات الأداء وfixtures. |
| `server/` | 2,647,240 | 2.52 MB | 265 | خادم Node: standalone/Vite وMCP وproviders. |
| `src/` | 99,423,499 | 94.82 MB | 4,519 | التطبيق نفسه: 33 وحدة فرعية + ملفات نواة واختباراتها. |
| `tools/` | 89,033 | 86.9 KB | 8 | أدوات CLI/HTML مستقلة للتصيير والكاميرات والبانوراما والأقمار. |

## 6.1 توزيع الحجم
```text
src/               94.82 MB  ███████████████████████████████████████████████
public/            18.16 MB  █████████
docs/               9.01 MB  █████
scripts/            4.56 MB  ██
server/             2.52 MB  █
config/             1.46 MB  █
changelog.d/       184.8 KB  █
tools/              86.9 KB  █
build/              32.3 KB  █
dev/                13.5 KB  █
.github/            12.4 KB  █
pinokio/             8.2 KB  █
.agents/             1.6 KB  █
```

---
# 7. `src/` — تشريح الواجهة الأمامية

| الوحدة | بايت | الحجم | الملفات | المهمة |
| --- | --- | --- | --- | --- |
| `agent/` | 15,789 | 15.4 KB | 2 | حزم حالة العالم للوكيل: worldPacket.js واختباره. |
| `annotations/` | 672,200 | 656.4 KB | 28 | أداة الرسم والتعليق على الخريطة؛ draw tool behaviour. |
| `app/` | 391,412 | 382.2 KB | 75 | تجميع تطبيق المستوى الأعلى: application, scene, controls, data, tools, chrome, opening, homeCountry, sources. |
| `data/` | 64,794,284 | 61.79 MB | 1,562 | أكبر وحدة: سجلات الكيانات، حالة الطبقات، sources، caches، بحث، وبيانات محلية ضخمة. |
| `director/` | 127,080 | 124.1 KB | 27 | إخراج/تشغيل المشاهد: playback, packs, sharing, interactions. |
| `fleet/` | 22,454 | 21.9 KB | 3 | واجهة أنواع وفهرس نماذج الأسطول (index + d.ts). |
| `geo/` | 150,490 | 147.0 KB | 30 | رياضيات ellipsoid/vector/horizon/screenCluster؛ أساس كل حسابات الموقع. |
| `i18n/` | 4,155,448 | 3.96 MB | 35 | التدويل: index (505 مستوردين), page, marker, و13 locale. |
| `input/` | 62,225 | 60.8 KB | 4 | توجيه الإدخال ولوحة المفاتيح/الفأرة والاختبار doubles. |
| `layers/` | 9,784,599 | 9.33 MB | 921 | 36 طبقة بيانات/تصيير مستقلة، لكل منها source وrecords وingestion واختبارات. |
| `library/` | 444,476 | 434.1 KB | 127 | مكتبة البيانات: 96 إدخال JSON + catalog/controller/camera/proxy. |
| `maps/` | 146,963 | 143.5 KB | 23 | كتالوج مصادر الخرائط والتضاريس والصور و3D وdefaults. |
| `overlays/` | 383,909 | 374.9 KB | 13 | تراكبات بصرية فوق المشهد. |
| `queries/` | 18,606 | 18.2 KB | 2 | استعلامات مساعدة صغيرة. |
| `render/` | 3,135,995 | 2.99 MB | 220 | عقد renderer وخلفيات cesium/stub والكاميرا والحركة والحجب وconformance. |
| `scenes/` | 396,984 | 387.7 KB | 31 | مشاهد director والسينمائيات. |
| `sdr/` | 273,897 | 267.5 KB | 18 | راديو معرّف برمجياً (SDR) عبر webrtlsdr وsignals. |
| `search/` | 115,004 | 112.3 KB | 24 | بحث الأماكن وgeocoding وphoton/nominatim. |
| `services/` | 126,021 | 123.1 KB | 13 | خدمات تطبيق مشتركة. |
| `share/` | 156,156 | 152.5 KB | 9 | روابط المشاركة وحالة المشهد. |
| `sky/` | 11,750 | 11.5 KB | 5 | أصولSkyDome/النجوم ومجرة درب التبانة. |
| `sources/` | 417,180 | 407.4 KB | 63 | مصادر البيانات الموحدة والاتصال بالشبكة. |
| `standalone/` | 15,101 | 14.7 KB | 11 | تجميع التطبيق المستقل (نقطة src/main.js). |
| `stories/` | 164,076 | 160.2 KB | 14 | قصص/جولات موجّهة. |
| `styles/` | 40,319 | 39.4 KB | 6 | أنماط مشتركة. |
| `testSupport/` | 228,249 | 222.9 KB | 63 | بدائل اختبار للمنافذ والكاميرا والمشهد والصوت. |
| `time/` | 94,538 | 92.3 KB | 10 | ساعة العالم والـtimeline. |
| `tooling/` | 827,310 | 807.9 KB | 77 | أدوات ومساندات داخلية وبنى QA. |
| `tools/` | 480,215 | 469.0 KB | 65 | كتالوج أدوات الوكيل والاستعلامات وMCP. |
| `ui/` | 7,148,760 | 6.82 MB | 728 | واجهات Vue 3 + Pinia: views, kit, stores, rail, panels, styles. |
| `view/` | 37,165 | 36.3 KB | 2 | تجريدات العرض الصغيرة. |
| `voice/` | 2,606,578 | 2.49 MB | 144 | التحكم الصوتي realtime والجلسات والأوامر والتكلفة. |

## 7.1 ملفات `src/` الجذرية المهمة
إلى جانب المجلدات، يحتوي `src/` على 150 ملفاً تقريباً في جذره، منها `main.js` (1,141 B) نقطة الدخول، و`hud.js` (55 KB)، و`cameraVerbs.js` (100 KB)، و`locations.js` (41 KB)، و`sharelink.js` (36 KB)، و`firstRunExperience.js` (25 KB)، و`keySetup.js` (20.5 KB) مع `keySetupCore.mjs` (24 KB)، و`celestialRing.js` (31 KB)، و`cockpitMath.js` (18.7 KB)، و`cyberSonar.js` (13.5 KB)، و`renderGovernor.js` (16.3 KB)، و`scopeMask.js` (21.9 KB)، و`loadingFeedback.js` (16.9 KB)، و`keylessGeocoder.js` (19.7 KB)، ومئات الاختبارات. هذه الوحدات عابرة للمجلدات: HUD، الكاميرا، المشاركة، الإقلاع الأول، والتصيير governor.

## 7.2 `src/ui` — التركيب
`views/` (129 ملفاً/1.0 MB) تضم شاشات Vue؛ `styles/` (76/858 KB) CSS مقسماً حسب السطح؛ `kit/` (37/162 KB) مكونات مشتركة؛ `stores/` (50/175 KB) حالة Pinia؛ `rail/` (20/42 KB) الشريط الجانبي؛ `layerPanel/` (9/27 KB) لوحات الطبقات؛ و`credits/`, `news/`, `cctv/`, `weather/`, `recentImagery/`, `bhoteKoshi/`. الاختبارات السلوكية ضخمة، ومنها `contextPanel.test.mjs` (503 KB) و`providerSettings.test.mjs` (14 KB).

## 7.3 `src/render` — التركيب
`cesium/` 122 ملفاً/1.8 MB؛ `conformance/` 30/626 KB مع 16 صورة golden 640×360 وmanifest؛ `contract/` 16/154 KB؛ `stub/` 9/129 KB؛ `motion/` 5/31 KB؛ `occlusion/` 3/32 KB؛ `input/` 4/16 KB؛ `camera/` 5/16 KB. ملفات جذر render تشمل `rendererOf.js`, `color.js`, `recession.js`, `weather.js`, `renderGovernor.js`, `renderPace.js`, `modelParts.js`, `iconMotion` وغيرها.

---
# 8. `server/` — تشريح الخادم والمزودين

الخادم ليس خدمة مستقلة عن Vite: التعليق في `Dockerfile` يوضح أن «dev server هو التطبيق كله»، لأنه يخدم العميل ويدير proxies في middleware. هذا يقلل moving parts لكنه يجعل حماية المنفذ والمفاتيح حرجة، ولذلك الافتراضيات loopback-only وrate limits.

## 8.1 `server/standalone` — 47.1 KB / 10 ملفات
`vite.config.js` (قلب الإعداد)، `key-setup.js` و`key-setup-hardening.mjs` (إدارة مفاتيح مع تحصين)، `api-not-found.js`، `conformance-references.js`، `google-token-unavailable.js`، `unwatched-cache.js`، `voiceTools.js`، واختباران لـVite env وkey setup hardening.

## 8.2 `server/mcp` — 16.7 KB / 5 ملفات
`server.js` (تعريف الخادم)، `stdio.js` (نقطة `npm run mcp`)، `plugin.js` (دمج Vite)، `services.js` (خدمات الأدوات)، `panelKey.js` (مفتاح اللوحة). تقابلها `src/tools/mcp/{index,http,protocol}.js` و`src/tools/mcp/mcp.test.mjs`.

## 8.3 `server/providers` — 2.5 MB / 250 ملفاً
| المزود | بايت | الحجم | الملفات | المهمة |
| --- | --- | --- | --- | --- |
| `aircraft/` | 68,640 | 67.0 KB | 5 | OpenSky OAuth/anonymous وADSB.lol والإثراء والمسارات. |
| `cctv/` | 696,069 | 679.8 KB | 51 | أكبر مزود: 51 ملفاً/680 KB؛ كتالوجات mondiale، normalize, media/range/HLS, ground heights, مصادر إقليمية. |
| `common/` | 135,170 | 132.0 KB | 21 | HTTP bounded cache وcompression وgeo/query/request وrate-limit وtext chat. |
| `gemini/` | 56,356 | 55.0 KB | 6 | Gemini Live للصوت وgenerateContent للمحادثة، config/request. |
| `inaturalist/` | 91,444 | 89.3 KB | 11 | مشاهدات الحياة البرية: client/grid/queue/observations. |
| `mapillary/` | 10,680 | 10.4 KB | 2 | Mapillary tiles/trim للـstreet-level. |
| `military-installations/` | 10,920 | 10.7 KB | 3 | Overpass cache/query/constants للمنشآت العسكرية. |
| `news/` | 152,677 | 149.1 KB | 8 | GDELT وأخبار keyed/areas/categorize/upstream. |
| `openai/` | 109,487 | 106.9 KB | 11 | Realtime وchat وCodex OAuth وHUD summary وtools/debug log/rate-limit. |
| `overpass/` | 80,238 | 78.4 KB | 9 | استعلامات OSM وcache وهندسة وtransport وadmission. |
| `places/` | 41,177 | 40.2 KB | 4 | Google Places/Text Search ومفتاح Google والمسارات. |
| `radio/` | 23,110 | 22.6 KB | 4 | كتالوج Radio Browser والمحطات والنقل. |
| `regional/` | 93,727 | 91.5 KB | 10 | موجز regional وplace/weather/news وNominatim cache/gate. |
| `space/` | 47,256 | 46.1 KB | 5 | CelesTrak وLaunch Library 2 وISS telemetry عبر Lightstreamer. |
| `vessels/` | 172,593 | 168.5 KB | 10 | AISstream websocket ومخزن vessels وwatchdog وsubscription. |
| `wind/` | 64,787 | 63.3 KB | 12 | GFS/IFS decoding وgrid/catalog/worker. |

### مزودات ملفات مفردة في `server/providers`
| الملف | بايت | الحجم | النوع |
| --- | --- | --- | --- |
| `acartia.js` | 6,248 | 6.1 KB | JavaScript |
| `airQualityField.js` | 7,093 | 6.9 KB | JavaScript |
| `cctv.js` | 32,430 | 31.7 KB | JavaScript |
| `cyclones.js` | 16,925 | 16.5 KB | JavaScript |
| `droneAirspace.js` | 5,618 | 5.5 KB | JavaScript |
| `firePerimeters.js` | 8,509 | 8.3 KB | JavaScript |
| `firms.js` | 18,157 | 17.7 KB | JavaScript |
| `gbfs.js` | 10,391 | 10.1 KB | JavaScript |
| `gemini.js` | 789 | 789 B | JavaScript |
| `ghostMaps.js` | 13,400 | 13.1 KB | JavaScript |
| `gnssIntegrity.js` | 8,522 | 8.3 KB | JavaScript |
| `jtwc.js` | 16,611 | 16.2 KB | JavaScript |
| `library.js` | 3,383 | 3.3 KB | JavaScript |
| `live.js` | 514 | 514 B | JavaScript |
| `local-receivers.js` | 18,073 | 17.6 KB | JavaScript |
| `local.js` | 4,216 | 4.1 KB | JavaScript |
| `mapillary.js` | 3,747 | 3.7 KB | JavaScript |
| `military-installations.js` | 9,772 | 9.5 KB | JavaScript |
| `news.js` | 6,690 | 6.5 KB | JavaScript |
| `openAq.fixture.mjs` | 1,965 | 1.9 KB | JavaScript (ESM) |
| `openAq.js` | 36,764 | 35.9 KB | JavaScript |
| `openAqBudget.js` | 2,630 | 2.6 KB | JavaScript |
| `openai.js` | 2,210 | 2.2 KB | JavaScript |
| `overpass.js` | 11,493 | 11.2 KB | JavaScript |
| `places.js` | 512 | 512 B | JavaScript |
| `radio.js` | 702 | 702 B | JavaScript |
| `rail.js` | 10,071 | 9.8 KB | JavaScript |
| `regional.js` | 339 | 339 B | JavaScript |
| `shipwrecks.js` | 7,830 | 7.6 KB | JavaScript |
| `space.js` | 248 | 248 B | JavaScript |
| `tapAddress.js` | 2,811 | 2.7 KB | JavaScript |
| `terrain.js` | 15,396 | 15.0 KB | JavaScript |
| `traffic.js` | 10,592 | 10.3 KB | JavaScript |
| `transit.js` | 886 | 886 B | JavaScript |
| `transitHistory.js` | 110 | 110 B | JavaScript |
| `weather.js` | 21,774 | 21.3 KB | JavaScript |
| `wind.js` | 9,049 | 8.8 KB | JavaScript |

هذه الملفات تغطي: acartia, airQualityField, cyclones, droneAirspace, firePerimeters, firms, gbfs, ghostMaps, gnssIntegrity, jtwc, library, live, local/local-receivers, mapillary, military-installations, news, openAq, overpass, radio, rail, regional, shipwrecks, space, tapAddress, terrain, traffic, transit(+History), vessels, weather, wind. لكل منها غالباً `*.test.mjs` ملازم.

---
# 9. `src/data/` والبيانات المحلية

`src/data` تحتوي 1,562 ملفاً (61.8 MB): منطق الكيانات والمصادر والكاش والبحث، وبيانات local_data. فيما يلي تفصيل local_data (الأحجام تراكمية):

| المجلد | بايت | الحجم | الملفات | المحتوى |
| --- | --- | --- | --- | --- |
| `cctv_ground_heights/` | 1,992,896 | 1.90 MB | 2 | ارتفاعات أرضية للكاميرات لتصحيح موضعها؛ cctv_ground_heights.json ~1.99 MB. |
| `dams/` | 735,416 | 718.2 KB | 2 | سدود بصيغة GeoJSONL (~734 KB) مع README. |
| `datacenters/` | 2,563,651 | 2.44 MB | 2 | مراكز بيانات GeoJSONL (~2.56 MB) مع README. |
| `imaging_sensors/` | 42,080 | 41.1 KB | 2 | مستشعرات تصوير/أقمار. |
| `natural_earth/` | 7,468,378 | 7.12 MB | 7 | countries, states_provinces (~3.65 MB), regions (~1.99 MB), marine, disputed_areas, Countries.csv. |
| `neighborhoods/` | 225,034 | 219.8 KB | 2 | أحياء مجمعة. |
| `osm_military_names/` | 3,857,848 | 3.68 MB | 3 | أسماء منشآت عسكرية OSM؛ names.json ~3.86 MB (أكبر ملف في المستودع). |
| `ourairports/` | 549,501 | 536.6 KB | 2 | مطارات OurAirports؛ airports.json ~549 KB. |
| `owner_flags/` | 16,572 | 16.2 KB | 2 | صورة أعلام 672×224 وREADME؛ يولدها build-owner-flags.mjs. |
| `sky/` | 298,111 | 291.1 KB | 8 | ست أوجه مكعب Milky Way + assets/README. |
| `telegeography_submarine_cables/` | 1,090,150 | 1.04 MB | 4 | كابلات بحرية وcable-geo (~728 KB). |
| `ucs_satellites/` | 89,083 | 87.0 KB | 2 | أقمار UCS. |
| `us_census_counties/` | 1,543,857 | 1.47 MB | 2 | مقاطعات أمريكية (~1.54 MB). |
| `us_census_places/` | 11,965,797 | 11.41 MB | 59 | أماكن census لكل ولاية؛ 59 ملفاً/11.4 MB (TX 893 KB, CA 692 KB...). |
| `wikidata_cities/` | 1,645,872 | 1.57 MB | 2 | مدن Wikidata؛ cities.json ~1.64 MB. |
| `wikidata_places/` | 7,172,263 | 6.84 MB | 735 | 735 ملف tiles JSON (~6.8 MB) لأماكن wikidata. |
| `wof_neighborhoods/` | 17,342,423 | 16.54 MB | 223 | 223 ملف tile (~16.5 MB) لأحياء Who’s On First. |

## 9.1 `src/data/fixtures`
سبعة PBF للاختبار: OpenFreeMap austin/camp mabry/outlines، OSM ALPR austin، TomTom flow austin. تُقرأ في اختبارات `src/sources/*` و`src/layers/*/source.test.mjs`.

## 9.2 وحدات بارزة في `src/data`
`aircraftIconLayer.js` (54 KB)، `aircraftModelLayer.js` (71 KB)، `aisLiveVessels.test.mjs` (82.7 KB)، `analystEngine.js` (46 KB) واختباره (63 KB)، `bhoteKoshiEvent.js` (136 KB) واختباره (144 KB)، `cctv.test.mjs` (67 KB)، `alprCameras.test.mjs` (48 KB)، `locations` خارج data في src، و`adminBoundaries.js` (31.8 KB)، و`areaResolver.js` (22.8 KB)، و`entityRecords/pickRegistry/layerState/followed/contextStore` وغيرها. هذه الأرقام تعكس كثافة اختبارات行为 لا مجرد بيانات.

---
# 10. `src/layers/` — كتالوج الطبقات

| الطبقة | بايت | الحجم | الملفات | المهمة |
| --- | --- | --- | --- | --- |
| `airQuality/` | 679,486 | 663.6 KB | 80 | جودة الهواء: OpenAQ ومحطات وحقل U16 تنبؤي global/europe بخطوتين. |
| `aircraft/` | 10,406 | 10.2 KB | 3 | طبقة الطائرات الأساسية/المدخل. |
| `alpr/` | 175,178 | 171.1 KB | 19 | كاميرات قراءة لوحات ALPR من OSM؛ 3 أيقونات marker. |
| `awareness/` | 238,167 | 232.6 KB | 26 | وعي موقفي ومؤشرات. |
| `bikeshare/` | 158,530 | 154.8 KB | 21 | مشاركة الدراجات عبر GBFS. |
| `cctv/` | 521,767 | 509.5 KB | 52 | كاميرات مراقبة: كتالوج، normalize، streams/HLS، viewshed، معايرة. |
| `cyclones/` | 118,967 | 116.2 KB | 9 | الأعاصير والمدارية (مع server/cyclones وjtwc). |
| `directions/` | 68,971 | 67.4 KB | 4 | اتجاهات/مسارات. |
| `droneAirspace/` | 46,589 | 45.5 KB | 9 | قيود المجال الجوي للدرون. |
| `earthquakes/` | 103,594 | 101.2 KB | 7 | الزلازل. |
| `firms/` | 129,038 | 126.0 KB | 22 | حرائق NASA FIRMS active fire. |
| `flights/` | 712,327 | 695.6 KB | 44 | رحلات/ADS-B records وingestion. |
| `ghostMaps/` | 95,415 | 93.2 KB | 8 | خرائط تاريخية/شبحية overlays. |
| `gnss/` | 92,756 | 90.6 KB | 9 | سلامة GNSS والتداخل. |
| `installations/` | 144,991 | 141.6 KB | 26 | منشآت عسكرية وربط الأسماء. |
| `launches/` | 312,596 | 305.3 KB | 35 | إطلاقات فضائية (Launch Library 2). |
| `localAdsb/` | 177,968 | 173.8 KB | 16 | مستقبلات ADS-B محلية. |
| `military/` | 343,450 | 335.4 KB | 26 | طائرات عسكرية. |
| `news/` | 210,516 | 205.6 KB | 10 | أخبار geographically linked وGDELT. |
| `osmPlaces/` | 13,840 | 13.5 KB | 3 | أماكن OSM. |
| `perimeters/` | 242,281 | 236.6 KB | 37 | محيطات الحرائق. |
| `radio/` | 204,997 | 200.2 KB | 30 | محطات راديو. |
| `rail/` | 390,714 | 381.6 KB | 32 | سكك حديدية ومسارات/تغذيات. |
| `recentImagery/` | 293,928 | 287.0 KB | 15 | صور أقمار حديثة. |
| `satellites/` | 786,735 | 768.3 KB | 61 | أقمار وOMM وISS/Tiangong articulation. |
| `shipwrecks/` | 74,744 | 73.0 KB | 12 | حطام سفن. |
| `streetLevel/` | 1,006,485 | 982.9 KB | 83 | تصوير street-level: Mapillary/Google/KartaView/Panoramax. |
| `submarineCables/` | 87,338 | 85.3 KB | 16 | كابلات بحرية TeleGeography. |
| `traffic/` | 464,281 | 453.4 KB | 41 | حركة مرور TomTom flow. |
| `transit/` | 426,600 | 416.6 KB | 26 | نقل عام وGTFS/تغذيات. |
| `vessels/` | 432,557 | 422.4 KB | 47 | سفن AIS records/ingestion. |
| `weather/` | 359,687 | 351.3 KB | 21 | طقس وتأثيراته. |
| `wildlifeSightings/` | 473,523 | 462.4 KB | 42 | مشاهدات iNaturalist. |
| `wind/` | 180,670 | 176.4 KB | 28 | رياح GFS/IFS وstreamlines. |

## 10.1 النمط المتكرر للطبقة
معظم الطبقات تتبع: `index.js` (تسجيل الطبقة)، `source.js` (جلب/تحويل)، `records.js` (تطبيع السجلات)، `ingestion.js` (إدخال إلى السجل)، `policy.js` (تخفيف/ظهور/LOD)، وملفات `*.test.mjs`. حزمة `package.json#exports` تصدّر `./layers/<name>` و`./layers/<name>/source` لكثير منها، ما يثبت أنها وحدات قابلة للاختبار مستقلة عن الواجهة.

## 10.2 طبقات بحجم لافت
`streetLevel` 982.9 KB/83 (أربعة مزودين وsequence cones/lifecycle)، `satellites` 768.3 KB/61 (OMM وiss articulation)، `flights` 695.6 KB/44، `airQuality` 663.6 KB/80 (مع 28 U16)، `cctv` 509.5 KB/52، `wildlifeSightings` 462.4 KB/42، `traffic` 453.4 KB/41، `vessels` 422.4 KB/47، `transit` 416.6 KB/26، `rail` 381.6 KB/32.

---
# 11. `public/` والأصول والنماذج والوسائط

## 11.1 النماذج ثلاثية الأبعاد
124 نموذج GLB في `models/fleet` موزعة: aircraft 35، buoys 24، helicopters 12، other 8، ships 27، transit 15، إضافة إلى `catalog.json`. كل النماذج glTF 2.0 binary، معظمها mesh/material/node واحد ومولّد بـglTF-Transform v4.5.1. `iss.glb` (2.95 MB) استثناء ثري: 134 عقدة، 101 meshes، 41 مادة، Draco + WebP textures. `tiangong.glb` (391 KB): 87 عقدة، 49 meshes، 12 مادة، Blender exporter. `catalog.json` هو المرجع المؤكد لكل أسطول GLB، و`src/data/fleetModels.js` (35 مستورداً) يربطه بالتطبيق.

| المجموعة | الملفات | الحجم | أمثلة |
| --- | --- | --- | --- |
| aircraft | 35 | 798.6 KB | a320, b738, b744, b77w, b789, c172, mq9, generic_plane, glider, v22 |
| buoys | 24 | 133.8 KB | cardinal N/E/S/W, lateral port/starboard, safe_water, isolated_danger |
| helicopters | 12 | 179.7 KB | a139, b407, ec35, h60, h64, r44, generic_heli |
| other | 8 | 81.9 KB | balloon, blimp, car, fire_truck, tower, van, radio_mast, pushback |
| ships | 27 | 774.8 KB | container_ship (171 KB), tanker, lng_carrier, cruise_ship, tug, fishing_boat |
| transit | 15 | 258.2 KB | metro, tram, high_speed, intercity, bus, gondola, funicular |
| iss/tiangong | 2 | 3.19 MB | نماذج مفصلية بمحركات/عقد متحركة |

## 11.2 Sprites
أربع رقائق WebP ثابتة، تُقطّع إلى زوايا/فئات: `aircraft-views.webp` 4096×3968 (3.61 MB)، `transit-views.webp` 4096×3968 (3.26 MB)، `vessel-views.webp` 4096×2496 (1.98 MB)، `satellite-views.webp` 4096×1856 (1.44 MB). يرتبط كل منها بـ`src/data/*Views.json` و`.js` واختبار `.test.mjs` و`src/fleet/index.d.ts`.

## 11.3 الأيقونات والشعارات والحدث
أيقونات PWA بخمسة أحجام (32/180/192/512/512-maskable) يولدها `scripts/generate-icons.mjs` من `logo.svg`، وتستدعيها `index.html` و`manifest.webmanifest`. `mic.svg` مستخدمة في `VoiceControl.vue`. حدث `bhote-koshi-2026` يحتوي `pre.webp` و`post.webp` (2048×4352) و`event.json` و`README.md`، وتدعمه وحدات `src/data/bhoteKoshi*.js` الضخمة (event 136 KB، locator 45 KB، embedded media 37 KB، واختبارات تتجاوز 144 KB).

## 11.4 الصور المتحركة في docs
`docs/media/site` يحتوي 13 WebP animated (480×270؛ hero 760×428) بإجمالي 7.4 MB وإطارات 35–190. هذه لقطات واجهة/ميزات وليست assets للتطبيق؛ مرجعها README. `docs/media/open-source-survey.png` 1128×680.

## 11.5 ملفات U16 وPBF وWAV
U16: 28 شبكة في `src/layers/airQuality/fixtures/field/{global,europe}/{000,024}/` للمتغيرات aqi/co/no2/o3/pm10/pm25/so2. global ‏1,352 بايت وeurope ‏5,000 بايت للملف، مع manifest.json. PBF: 7 fixtures في `src/data/fixtures` لاختبارات OpenFreeMap/ALPR/TomTom. WAV: fixture صوتي وحيد 884,274 بايت، 9.20s، 48kHz، mono، PCM16، يستخدمه `scripts/qa-voice-wav.mjs`.

---
# 12. `scripts/` و`build/` و`config/` و`dev/` و`tools/`

## 12.1 `scripts/` — 4.6 MB / 192 ملفاً
159 سكربت `.mjs` يمكن تصنيفها وظيفياً:
| العائلة | أمثلة | الوظيفة |
| --- | --- | --- |
| تشغيل/صحة | setup-doctor, docker-start, dev-secure.sh, opensky-import-client.sh | فحص البيئة، تشغيل الحاوية، HTTPS محلي، استيراد OpenSky |
| اختبار | run-unit-tests, run-perf-tests, track-regression | عدّاء الاختبارات والperf والregression |
| QA | qa-stub-boot, qa-conformance, qa-stories, qa-street-level, qa-transit, qa-data-library, qa-voice-wav | بوابات Puppeteer وأدلة بصرية/سلوكية |
| حدود | check-import-directions, check-package-boundaries | منع استيراد node في المتصفح والعكس |
| تدويل | i18n, next-layer-state-token, check-layer-state-tokens | catalogs وtokens |
| مكتبة | library (check/next/docs/probe) | إدارة 96 إدخالاً |
| changelog | assemble-changelog | تجميع 427 fragment |
| بناء أصول | generate-icons, build-owner-flags, build-tiangong-model.py, build-rail-paths, build-panel | أيقونات/أعلام/نماذج/مسارات/لوحة |
| قياسات | voice-bench/adapters | قياس مزودي الصوت |

## 12.2 `build/` — 32.3 KB / 8 ملفات
`vite.js` 10.9 KB (الإضافات والمسارات)، `panel.js` 5.3 KB، `vueLoader.js` 5.8 KB، `localeChunks.js` 3.6 KB، `allowedHosts.js` 3.6 KB، `embed-framing.js` 2.8 KB، `registerVue.js` 399 B، `vueOptions.js` 684 B. هذه مكتبة Node مُصدَّرة وليست مخرجات تجميع.

## 12.3 `config/` — 1.5 MB / 6 ملفات
خمسة تعريفات CCTV (`austin` 3 B، `romania` 956 B، `warendorf` 757 B، `tallinn` 172 KB، `world-image-cameras` 1.36 MB) و`street-level-suggestion-coverage.json` 221 B.

## 12.4 `dev/` و`tools/`
`dev/conformance` صفحة اختبار عقد renderer (11.3 KB)، `dev/stub-app` تشغيل stub (2.2 KB). `tools/` أدوات مستقلة: `cesium-render.mjs/.html` (14.2/11.4 KB)، `pano-pinhole.mjs` (13.6 KB)، `sat-ortho.mjs` (12.4 KB)، `streetview-panorama.mjs` (14.2 KB)، `streetview-headings.mjs` (10.7 KB)، `export-blender-camera.mjs` (4.5 KB)، مع README ‏8 KB.

---
# 13. `docs/` والتدويل

## 13.1 الوثائق
28 وثيقة Markdown في `docs/` (9 MB مع الوسائط). الأكبر `CURRENT-STATE.md` ‏1,018,918 بايت (سجل حالة تفصيلي)، ثم `RENDERER-CONTRACT.md` ‏58.8 KB، `CODE-BOUNDARIES.md` ‏51.3 KB، `VUE-MIGRATION.md` ‏51.7 KB، `SHARE-LINK-FORMAT.md` ‏29 KB، `APPLICATION.md` ‏31.4 KB، `TOOLS.md` ‏21 KB، `DATA-LIBRARY.md` ‏15.9 KB، `I18N.md` ‏15.2 KB، `PR_REVIEW_SANDBOX.md` ‏14.3 KB، `KNOWN-ISSUES.md` ‏10.5 KB، `panel-surfaces.md` ‏10.1 KB، `CCTV_INTEGRATION.md`، `DIRECTOR*.md`، `BLENDER-CAMERAS.md`، `PERFORMANCE.md`، `INFRASTRUCTURE-LAYERS.md`، `MCP_SETUP.md`، `LOCAL-RECEIVERS.md`، `MAINTAINER_WORKFLOW.md`، `TRANSLATORS.md`، `UI-OWNERSHIP.md`، `VOICE-OWNERSHIP.md`، `opensky-auth.md`، `SCENE-DOCUMENT.md`.

## 13.2 اللغات
`src/i18n/locales/`: ar ‏361 KB، ja ‏307 KB، ru ‏385 KB، إضافة إلى de, es, fr, he, it, pt, sv, uk, zh-CN, zh-Hant. `docs/translations/` يحتوي 13 ترجمة للوثائق (125.6 KB). `src/i18n/index.js` أكثر وحدة مستوردة (505)، و`page.js` يضمن تحميل اللغة قبل render، و`marker.js` للعلامات. خطوط Noto Sans Arabic/Hebrew محمّلة في index.html، و`opencc-js` للصينية التقليدية/المبسطة.

---
# 14. خريطة العلاقات والاعتماديات

## 14.1 الأكثر استيراداً داخلياً
| المستورَد | عدد الملفات المستورِدة | الدلالة |
| --- | --- | --- |
| src/i18n/index.js | 505 | كل نص واجهة يمر عبر t() |
| src/render/rendererOf.js | 376 | كل الطبقات تطلب renderer عبر العقد |
| src/geo/ellipsoid.js | 214 | الحسابات الجيوديسية |
| src/geo/vector.js | 139 | جبر المتجهات |
| src/testSupport/fakeDrawPort.mjs | 121 | اختبار الطبقات بلا WebGL |
| src/testSupport/fakeCameraPort.mjs | 110 | اختبار الكاميرا |
| src/ui/kit/UiButton.vue | 96 | مكوّن الزر الموحد |
| src/geoDistance.js | 88 | مسافات |
| src/data/pickRegistry.js | 87 | سجل الاختيار |
| src/ui/stores/entityCard.js | 78 | بطاقة الكيان |
| src/data/followed.js | 67 | الكيانات المتابَعة |
| src/ui/vueRuntime.js | 57 | جسر Vue |
| src/time/worldClock.js | 54 | الساعة العالمية |
| src/ui/kit/UiIcon.vue | 53 | الأيقونة الموحدة |
| src/input/dispatcher.js | 48 | توجيه الإدخال |

## 14.2 الاعتماديات الخارجية الأكثر استخداماً
من تحليل الاستيرادات: `node:assert` 1608 و`node:test` 1583 (الاختبارات)، `node:fs` 461، `vue` 340، `cesium` 296، `node:path` 254، `pinia` 250، `node:url` 151، `puppeteer` 119، `node:os` 81، `node:child_process` 56، `gods-eye-view` 51 (استيرادات self-reference عبر exports)، `pbf` 27، `vite` 27، `satellite.js` 24، `sharp` 21، `happy-dom`/`@vue/test-utils` للاختبار، و`hls.js`, `mapillary-js`, `h3-js`, `kdbush`, `hyparquet`, `egm96-universal`, `mgrs`, `fzstd`, `@jtarrio/*` و`@meri-imperiumi/eccodes-wasm`.

## 14.3 سلسلة بيانات حية نموذجية
```text
src/layers/flights/index.js
  └─ source.js / ingestion.js / records.js
       └─ src/sources/live/index.js أو src/data/adsbLolFallback.js
            └─ fetch("/api/...")  [نفس الأصل؛ المفتاح لا يصل المتصفح]
                 └─ server/standalone/vite.config.js (middleware)
                      └─ server/providers/aircraft/{opensky,adsb-lol,tracks,enrichment}.js
                           └─ تطبيع → كاش → JSON للمتصفح
  └─ src/render/rendererOf.js → cesium: billboards/sprites/models + labels
       └─ src/data/aircraftViews.json → public/sprites/aircraft-views.webp
       └─ src/data/fleetModels.js → public/models/fleet/aircraft/*.glb
```

## 14.4 سلسلة صوت/وكيل نموذجية
```text
الميكروفون → src/voice/realtimeController.js → /api/openai أو /api/gemini
  → server/providers/openai/realtime.js | gemini/realtime.js
  → src/voice/commands.js + actionSchemas.js
  → src/tools/catalog.js → src/tools/queries/* (aviation/maritime/...)
  → src/agent/worldPacket.js وsrc/data/* لقراءة حالة العالم
  → src/tools/mcp/* ↔ server/mcp/* للأدوات الخارجية
```

---
# 15. الاختبارات والجودة والتكامل المستمر

## 15.1 الحجم والكثافة
1,580 ملف `.test.` (28% من كل الملفات) يستخدم `node:test` و`node:assert`. الاختبارات ليست هامشية: `bhoteKoshiEvent.test.mjs` 144 KB، `cameraGlobeRotation.test.mjs` 76.6 KB، `aisLiveVessels.test.mjs` 82.7 KB، `routeCinematics.test.mjs` 52 KB، `contextPanel.test.mjs` 503 KB، `loadingFeedback.test.mjs` 42 KB، `locations.test.mjs` 42.5 KB، `firstRunExperience.test.mjs` 48 KB، `sharelink.celestial.test.mjs` 39.8 KB، `keylessGeocoder.test.mjs` 34.7 KB. هذا يفسر أيضاً كون `.mjs` 1,842 ملفاً.

## 15.2 استراتيجية الاختبار
ثلاث طبقات: (1) وحدات نقية للرياضيات/السياسات/التطبيع، (2) اختبارات مصادر مع fixtures PBF/JSON/U16/WAV حقيقية، (3) اختبارات تصيير بـstub وgolden images وPuppeteer QA. `src/testSupport` يمنع الحاجة إلى WebGL في معظم الاختبارات. `src/render/conformance/goldens/visual` يثبت 16 مشهداً مرجعياً.

## 15.3 CI والبوابات
`.github/workflows/ci.yml` (5.1 KB) يشغّل الفحوص على PRs. `npm test` → `scripts/run-unit-tests.mjs`. `npm run check:boundaries` يمنع انعكاس اعتماديات node/browser. `format:check` و`i18n` و`library:check` و`changelog:check` و`layer-token:check` تحمي الاتساق. `.gitattributes` يضمن LF لأن 44+ اختباراً يطابق regexes متعددة الأسطر على المصدر.

---
# 16. الأمن والأسرار وحدود الثقة

## 16.1 الوضع الافتراضي
الخادم يbrokert مفاتيح API؛ لذلك binding الافتراضي `localhost` والنشر في compose على `127.0.0.1:4173`. `HOST=0.0.0.0` تحذير صريح في `.env.example`. `GEV_ALLOWED_HOSTS` لا يقبل wildcards/suffixes، و`build/allowedHosts.js` يفرض ذلك. `embed-framing.js` و`GEV_EMBED_FRAME_ANCESTORS` يتحكمان فيمن يؤطر embed mode.

## 16.2 المفاتيح
المتغيرات SERVER-SIDE ONLY: `OPENAI_API_KEY`, `GEMINI_API_KEY`, `AISSTREAM_API_KEY`, `FIRMS_MAP_KEY`, `OPENSKY_CLIENT_SECRET`, `GOOGLE_MAPS_SERVER_API_KEY`, `MAPILLARY_CLIENT_TOKEN` (client-exposed by design), `CESIUM_ION_TOKEN` و`GOOGLE_MAPS_API_KEY` (client-exposed مع توصية referrer/API restrictions). لا توجد قيم حقيقية في `.env.example`، ولم يُعثر على private keys أو tokens مضمّنة عبر فحص الأنماط.

## 16.3 الحماية التشغيلية
rate limits لكل مزود (`GEV_RATELIMIT_*`)، bounded caches، Nominatim gate وdaily cap وdurable dispatch markers، OpenAQ budget، AIS watchdog، CCTV HLS capacity/health، key-setup hardening وtrusted peers، debug logs لا تسجل المحتوى افتراضياً (`GEV_VOICE_LOG_CONTENT` empty). `.gitignore` يستبعد `.gev-logs` و`.gev-cache` و`.env` و`qa-artifacts` و`.playwright-mcp` (لأن consoles قد تحمل tokens).

## 16.4 اسم ملف قد يربك
`server/providers/aircraft/openskyCredentials.test.mjs` اسم اختبار وليس مخزن credentials. محتواه ضمن corpus؛ لم يُحجب لأن الفحص لم يجد سراً حقيقياً. لا يوجد `.env` أو `credentials.json` متتبع.

---
# 17. تحليل الأحجام وأكبر الملفات

## 17.1 التوزيع حسب الحجم
| الفئة | عدد الملفات |
| --- | --- |
| 0 بايت | 0 |
| أقل من 1 KB | 1,182 |
| 1–10 KB | 2,719 |
| 10–100 KB | 1,554 |
| 100 KB–1 MB | 200 |
| 1 MB فأكثر | 15 |

## 17.2 أكبر 40 ملفاً
| الملف | بايت | الحجم | النوع |
| --- | --- | --- | --- |
| `src/data/local_data/osm_military_names/names.json` | 3,856,476 | 3.68 MB | JSON |
| `src/data/local_data/natural_earth/states_provinces.json` | 3,648,916 | 3.48 MB | JSON |
| `public/sprites/aircraft-views.webp` | 3,609,268 | 3.44 MB | صورة WebP |
| `public/sprites/transit-views.webp` | 3,261,028 | 3.11 MB | صورة WebP |
| `public/models/iss.glb` | 2,953,520 | 2.82 MB | نموذج glTF ثنائي |
| `src/data/local_data/datacenters/datacenters.geojsonl` | 2,562,509 | 2.44 MB | GeoJSON Lines |
| `src/data/local_data/cctv_ground_heights/cctv_ground_heights.json` | 1,991,265 | 1.90 MB | JSON |
| `src/data/local_data/natural_earth/regions.json` | 1,987,099 | 1.90 MB | JSON |
| `public/sprites/vessel-views.webp` | 1,977,524 | 1.89 MB | صورة WebP |
| `docs/media/site/hero.webp` | 1,883,228 | 1.80 MB | صورة WebP |
| `src/data/local_data/wikidata_cities/cities.json` | 1,643,287 | 1.57 MB | JSON |
| `src/data/local_data/us_census_counties/counties.json` | 1,541,464 | 1.47 MB | JSON |
| `public/sprites/satellite-views.webp` | 1,439,316 | 1.37 MB | صورة WebP |
| `config/cctv_sources.world-image-cameras.json` | 1,360,822 | 1.30 MB | JSON |
| `public/events/bhote-koshi-2026/pre.webp` | 1,353,906 | 1.29 MB | صورة WebP |
| `docs/CURRENT-STATE.md` | 1,018,918 | 995.0 KB | Markdown |
| `public/events/bhote-koshi-2026/post.webp` | 1,004,808 | 981.3 KB | صورة WebP |
| `src/data/local_data/natural_earth/countries.json` | 945,843 | 923.7 KB | JSON |
| `src/data/local_data/us_census_places/TX.json` | 893,385 | 872.4 KB | JSON |
| `scripts/fixtures/voice/full-globe-turn-on-radio.wav` | 884,274 | 863.5 KB | صوت WAV |
| `docs/media/site/transit.webp` | 806,658 | 787.8 KB | صورة WebP |
| `src/data/local_data/dams/dams.geojsonl` | 734,197 | 717.0 KB | GeoJSON Lines |
| `src/data/local_data/telegeography_submarine_cables/cable-geo.json` | 728,308 | 711.2 KB | JSON |
| `src/data/local_data/wikidata_places/20_85.json` | 721,069 | 704.2 KB | JSON |
| `docs/media/site/weather.webp` | 706,346 | 689.8 KB | صورة WebP |
| `src/data/local_data/us_census_places/CA.json` | 692,025 | 675.8 KB | JSON |
| `docs/media/site/flights.webp` | 680,362 | 664.4 KB | صورة WebP |
| `src/data/local_data/natural_earth/marine.json` | 633,342 | 618.5 KB | JSON |
| `src/data/local_data/us_census_places/IL.json` | 552,887 | 539.9 KB | JSON |
| `docs/media/site/director.webp` | 551,162 | 538.2 KB | صورة WebP |
| `public/quebec-cameras.json` | 549,981 | 537.1 KB | JSON |
| `src/data/local_data/ourairports/airports.json` | 548,510 | 535.7 KB | JSON |
| `src/ui/contextPanel.test.mjs` | 503,506 | 491.7 KB | JavaScript (ESM) |
| `src/data/local_data/us_census_places/NC.json` | 495,539 | 483.9 KB | JSON |
| `docs/media/site/cameras.webp` | 478,258 | 467.0 KB | صورة WebP |
| `src/data/local_data/us_census_places/PA.json` | 465,165 | 454.3 KB | JSON |
| `docs/media/site/radio.webp` | 463,744 | 452.9 KB | صورة WebP |
| `docs/media/site/cockpit.webp` | 457,692 | 447.0 KB | صورة WebP |
| `src/data/local_data/us_census_places/FL.json` | 451,112 | 440.5 KB | JSON |
| `src/data/local_data/us_census_places/OH.json` | 431,094 | 421.0 KB | JSON |

## 17.3 الحجم حسب الامتداد
| الامتداد | الملفات | مجموع البايت | الحجم |
| --- | --- | --- | --- |
| `.json` | 1,173 | 62,186,178 | 59.31 MB |
| `.mjs` | 1,842 | 23,480,366 | 22.39 MB |
| `.webp` | 25 | 20,466,724 | 19.52 MB |
| `.js` | 1,639 | 16,685,314 | 15.91 MB |
| `.glb` | 124 | 5,625,288 | 5.36 MB |
| `.geojsonl` | 2 | 3,296,706 | 3.14 MB |
| `.md` | 505 | 2,479,849 | 2.36 MB |
| `.vue` | 158 | 1,071,804 | 1.02 MB |
| `.wav` | 1 | 884,274 | 863.5 KB |
| `.css` | 73 | 869,532 | 849.2 KB |
| `.png` | 25 | 445,751 | 435.3 KB |
| `.ts` | 28 | 158,271 | 154.6 KB |
| `.py` | 5 | 106,359 | 103.9 KB |
| `.u16` | 28 | 88,928 | 86.8 KB |
| `.pbf` | 7 | 61,424 | 60.0 KB |
| `.sh` | 4 | 29,037 | 28.4 KB |
| `.example` | 1 | 27,831 | 27.2 KB |
| `.html` | 3 | 18,298 | 17.9 KB |
| `.yml` | 5 | 10,859 | 10.6 KB |
| `.svg` | 5 | 10,097 | 9.9 KB |
| `(بلا امتداد)` | 5 | 8,054 | 7.9 KB |
| `.csv` | 1 | 3,962 | 3.9 KB |
| `.jpg` | 1 | 3,697 | 3.6 KB |
| `.txt` | 1 | 2,842 | 2.8 KB |
| `` | 5 | 2,754 | 2.7 KB |
| `.yaml` | 1 | 1,495 | 1.5 KB |
| `.webmanifest` | 1 | 594 | 594 B |
| `.sql` | 1 | 491 | 491 B |
| `.sha256` | 1 | 77 | 77 B |

---
# 18. الفروع

يوجد 61 فرعاً بعيداً غير `HEAD`. `main` هو المفحوص. الباقي فروع عمل قصيرة العمر أو stacked branches. يمكن تصنيفها بالبادئة:

| البادئة | العدد | أمثلة |
| --- | --- | --- |
| mazeyar | 23 | `mazeyar/airport-vehicle-sprite`، `mazeyar/buttons-named-sizes`، `mazeyar/chips-one-look`، `mazeyar/datacenter-clusters` |
| fix | 7 | `fix/ais-unavailable-position-866`، `fix/load-chip-key-required`، `fix/mcp-keyless-geocode`، `fix/minimal-hud-bottom-banner` |
| bilawal | 6 | `bilawal/cockpit-ux-and-multilayer-ar`، `bilawal/firms-heat-restraint`، `bilawal/hal-1237-altitude-thinning`، `bilawal/smart-layers-and-cold-start` |
| claude | 4 | `claude/celestrak-omm-1191`، `claude/mobile-4d-world-app-k98w5m`، `claude/project-thread-5njyiy`، `claude/vcam-virtual-camera` |
| codex | 4 | `codex/community-weather-base`، `codex/local-adsb-altitude-freshness`، `codex/scope-controls-hud-readability`، `codex/spatial-conversations` |
| feat | 4 | `feat/cctv-us-registry`، `feat/global-radar`، `feat/transit-keyless-feeds`، `feat/voice-on-device` |
| german | 4 | `german/flight-thinning`، `german/hal-530-street-level-ux-cuts`، `german/navara`، `german/right-rail-vertical-tabs` |
| sameh | 2 | `sameh/mesh-floor-refused-wait`، `sameh/renderer-seam` |
| docs | 1 | `docs/gev-trademark-attribution` |
| intro-sequence-first-light | 1 | — |
| main | 1 | — |
| proto | 1 | `proto/timeline-entity-history` |
| refactor | 1 | `refactor/context-controls` |
| rpo-replay-iceye-x36 | 1 | — |
| stack | 1 | `stack/voice-core-outlines` |

القائمة الكاملة في ملحق د و`branches.txt`. لم تُفحص أشجار هذه الفروع؛ نطاق هذا التقرير `main` فقط.

---
# 19. سجل التغطية وحدود الفحص

| البند | العدد | النسبة |
| --- | --- | --- |
| مكتشف | 5,670 | 100% |
| نص مقروء كاملاً | 5,459 | 96.28% |
| وسيط/ثنائي محلل | 211 | 3.72% |
| جزئي | 0 | 0% |
| تعذر | 0 | 0% |
| غير مفحوص | 0 | 0% |
| مستثنى | 0 | 0% |

**المطابقة:** 5,459 + 211 = 5,670. **سلامة corpus:** 5,459 ترويسة ملف = 5,459 مساراً فريداً. **سلامة المصدر:** `git status --porcelain` فارغ. **الحكم:** مكتمل وفق نطاق المصدر المتاح.

### حدود صريحة
- لا معاينة بصرية للصور ولا سماع للصوت في البيئة؛ البيانات الفنية والمراجع فقط.
- PBF لم يُفك protobuf دلالياً؛ عُرضت الترويسات وأسماء الطبقات الظاهرة.
- GLB حُلّل JSON chunk ولم يُعرض mesh interactively.
- الفروع غير `main` لم تُفحص.
- `.git` internals وhistory الكامل خارج نطاق جرد الملفات؛ استخدمنا Git للهوية والترتيب فقط.

---
# ملحق أ. الشجرة الكاملة لكل الملفات مع الأحجام

هذه هي الشجرة الحرفية: الجذر، 22 ملفاً، وكل المجلدات والملفات الـ5,670 مع الحجم بالبايت. الوسوم `[binary]` تشير إلى الثنائي. لا توجد علامة `...` أو اختصار.

```text
gods-eye-view/
├── .agents/
│   └── skills/
│       └── community-pr/
│           └── SKILL.md (1672 B)
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.yml (2402 B)
│   │   ├── config.yml (619 B)
│   │   └── feature_request.yml (1310 B)
│   ├── workflows/
│   │   ├── ci.yml (5059 B)
│   │   └── discord-merged-pr.yml (1469 B)
│   ├── CODEOWNERS (29 B)
│   └── pull_request_template.md (1853 B)
├── build/
│   ├── allowedHosts.js (3602 B)
│   ├── embed-framing.js (2806 B)
│   ├── localeChunks.js (3629 B)
│   ├── panel.js (5264 B)
│   ├── registerVue.js (399 B)
│   ├── vite.js (10852 B)
│   ├── vueLoader.js (5830 B)
│   └── vueOptions.js (684 B)
├── changelog.d/
│   ├── 1014-director-callback-failures.md (261 B)
│   ├── 1078-firms-ipv4-fallback.md (275 B)
│   ├── 1086-prohibited-restricted-airspace.md (586 B)
│   ├── 1093-multipart-cable-feature-ownership.md (254 B)
│   ├── 1113-show-street-level.md (1293 B)
│   ├── 1125-houston-cctv-pack.md (1234 B)
│   ├── 114-open-map-overlays.md (217 B)
│   ├── 1152-acaray-yacyreta-dams.md (166 B)
│   ├── 1169-australian-transit.md (368 B)
│   ├── 1206-radio-priority-countries.md (431 B)
│   ├── 1209-layer-errors-english-in-data.md (330 B)
│   ├── 1210-installations-note-english.md (229 B)
│   ├── 1266-cctv-shared-fix-batch.md (830 B)
│   ├── 1267-cctv-hls-capacity-health.md (347 B)
│   ├── 1277-annotation-issue-fix.md (325 B)
│   ├── 1280-text-issue-fix.md (157 B)
│   ├── 1308-overpass-admission-review-fixes.md (951 B)
│   ├── 1319-cctv-bosch-mic-specs.md (238 B)
│   ├── 1344-inline-panel-visibility.md (245 B)
│   ├── 1360-alpr-model-specs.md (480 B)
│   ├── 1374-director-seek-visibility.md (310 B)
│   ├── 1401-geocode-place-region.md (148 B)
│   ├── 1402-terrain-429-pause.md (310 B)
│   ├── 1404-perimeters-stale.md (229 B)
│   ├── 1405-traffic-layer-stale.md (208 B)
│   ├── 1426-fire-intensity-filter.md (895 B)
│   ├── 1427-military-installations-cross-site-gate.md (315 B)
│   ├── 1430-traditional-chinese.md (256 B)
│   ├── 1432-vessel-course-north.md (236 B)
│   ├── 1433-awareness-marker-kilometre.md (404 B)
│   ├── 1434-voice-unknown-altitude.md (189 B)
│   ├── 1435-military-positionless-rows.md (359 B)
│   ├── 1436-military-geom-vertical-rate.md (167 B)
│   ├── 1441-cctv-heading-north.md (215 B)
│   ├── 1442-traffic-coverage-edges.md (276 B)
│   ├── 1443-replay-countdown-ten.md (179 B)
│   ├── 1444-replay-speed-countdown.md (170 B)
│   ├── 1445-annotation-label-units.md (216 B)
│   ├── 1446-draw-area-units.md (214 B)
│   ├── 1447-bikeshare-derived-capacity.md (205 B)
│   ├── 1448-local-adsb-geom-rate.md (405 B)
│   ├── 1449-cable-tool-duplicates.md (219 B)
│   ├── 1450-directions-ten-km.md (193 B)
│   ├── 1451-alpr-direction-north.md (135 B)
│   ├── 1452-transit-heading-north.md (211 B)
│   ├── 1453-satellite-launch-year.md (403 B)
│   ├── 1454-voice-context-heading-north.md (344 B)
│   ├── 1456-terrain-partial-heights.md (229 B)
│   ├── 1457-dock-icon-only-wings.md (361 B)
│   ├── 1458-node-24-22-1-security-release.md (235 B)
│   ├── 1459-hud-place-lookups.md (373 B)
│   ├── 1460-blender-camera-interchange.md (232 B)
│   ├── 1462-voice-alias-hint-budget.md (293 B)
│   ├── 1463-dev-tool-updates.md (252 B)
│   ├── 1464-infrastructure-ground-sample-in-view.md (251 B)
│   ├── 1466-panel-chrome-consistency.md (386 B)
│   ├── 1467-remove-operator-hud-layout.md (219 B)
│   ├── 1468-remove-snow-preset.md (267 B)
│   ├── 1469-utilities-panel.md (443 B)
│   ├── 1470-ukrainian.md (210 B)
│   ├── 1471-context-panel-cleanup.md (508 B)
│   ├── 1472-authoring-panel.md (263 B)
│   ├── 1473-italian.md (215 B)
│   ├── 1474-radio-next-no-autoplay.md (333 B)
│   ├── 1475-brazilian-portuguese.md (274 B)
│   ├── 1476-french.md (266 B)
│   ├── 1477-german.md (207 B)
│   ├── 1478-japanese.md (256 B)
│   ├── 1479-arabic.md (325 B)
│   ├── 1481-rio-transit.md (339 B)
│   ├── 1485-cctv-view-thinning.md (279 B)
│   ├── 1488-hud-summary-language.md (222 B)
│   ├── 1491-gnss-source-window.md (232 B)
│   ├── 1494-weather-product-display.md (279 B)
│   ├── 1495-traffic-paired-sides.md (256 B)
│   ├── 1499-vue-and-pinia.md (12987 B)
│   ├── 1500-vue-loader-cache.md (266 B)
│   ├── 1501-rail-pills.md (193 B)
│   ├── 1506-cctv-taiwan-quebec-ottawa-world.md (554 B)
│   ├── 1507-typed-ai-chat.md (686 B)
│   ├── 1509-route-outage-unavailable.md (177 B)
│   ├── 1512-world-clock-timeline.md (371 B)
│   ├── 1513-timeline-launches-speed-buffering.md (523 B)
│   ├── 1518-range-ring-visibility.md (243 B)
│   ├── 1519-range-ring-sonar-pulses.md (550 B)
│   ├── 1520-voice-camera-tilt.md (430 B)
│   ├── 1521-provider-labels.md (266 B)
│   ├── 1522-zoom-out-runaway.md (324 B)
│   ├── 1524-tools-heading-wrap.md (236 B)
│   ├── 1528-s2-ghostmaps-age-filter.md (294 B)
│   ├── 1531-firms-age-rounding.md (339 B)
│   ├── 1532-globe-in-view.md (784 B)
│   ├── 1535-fires-empty-heat-reenable.md (144 B)
│   ├── 1540-recent-imagery-dateline.md (448 B)
│   ├── 1543-cctv-visible-only-fetch.md (318 B)
│   ├── 1545-typed-chat-translations.md (323 B)
│   ├── 1546-chat-provider-switch.md (309 B)
│   ├── 1547-nominatim-cache-mode-windows.md (174 B)
│   ├── 1549-cockpit-phone-utility-row.md (658 B)
│   ├── 1552-firms-drop-snpp.md (282 B)
│   ├── 1556-cockpit-own-layer-entry.md (400 B)
│   ├── 1557-cockpit-ship-bridge.md (309 B)
│   ├── 1558-satellite-classes.md (264 B)
│   ├── 1559-cockpit-orbital-view.md (321 B)
│   ├── 1560-orbital-sensor-zoom.md (282 B)
│   ├── 1561-chat-autocomplete-arabic-marks.md (194 B)
│   ├── 1569-perimeters-sub-acre-size.md (188 B)
│   ├── 1570-places-no-store-on-errors.md (140 B)
│   ├── 1574-transit-icon-heading.md (384 B)
│   ├── 1576-transit-bikeshare-coverage-prompt.md (297 B)
│   ├── 1577-vessel-callout-under-card.md (231 B)
│   ├── 1578-space-missions-failed-entry.md (243 B)
│   ├── 1579-render-failure-notice.md (404 B)
│   ├── 1580-orbital-ground-focus.md (276 B)
│   ├── 1581-new-strings-translations.md (286 B)
│   ├── 1583-shipwrecks.md (300 B)
│   ├── 1585-keyless-unicode-search.md (191 B)
│   ├── 1591-wildlife-sightings.md (870 B)
│   ├── 1593-news-layer.md (2142 B)
│   ├── 1594-hebrew.md (324 B)
│   ├── 1598-f-collapses-data-layers.md (486 B)
│   ├── 1599-keyless-voice-key-hint.md (282 B)
│   ├── 1601-street-level-keyless-default.md (243 B)
│   ├── 1602-cctv-streetview-fallback-catalog.md (337 B)
│   ├── 1604-data-library.md (2088 B)
│   ├── 1609-traffic-lines-dots-toggles.md (297 B)
│   ├── 1611-fr-catalog-review.md (149 B)
│   ├── 1616-openai-chat-tool-patterns.md (271 B)
│   ├── 1617-cctv-iceland.md (926 B)
│   ├── 1619-giroc-camera-hls-segments.md (352 B)
│   ├── 1620-cctv-opening-camera.md (236 B)
│   ├── 1628-transit-more-cities.md (1060 B)
│   ├── 1630-swedish.md (206 B)
│   ├── 1633-usgs-event-types.md (198 B)
│   ├── 1634-layer-state-registered-only.md (182 B)
│   ├── 1636-draw-mark-actions.md (305 B)
│   ├── 1637-orbital-cockpit-followups.md (280 B)
│   ├── 1638-openai-realtime-tool-patterns.md (343 B)
│   ├── 1640-hud-sun-negative-zero.md (175 B)
│   ├── 1642-transit-floor-per-point.md (534 B)
│   ├── 1645-traffic-lines-one-build.md (190 B)
│   ├── 1647-planespotters-photo.md (464 B)
│   ├── 1650-firms-window-label.md (305 B)
│   ├── 1654-flight-trails-signal-lost.md (534 B)
│   ├── 1655-long-route-corridor.md (296 B)
│   ├── 1656-stalled-feed-dims-tracked.md (191 B)
│   ├── 1657-photo-without-credit.md (218 B)
│   ├── 1659-street-vehicle-occlusion.md (387 B)
│   ├── 1660-keyless-gemini-mic-hint.md (268 B)
│   ├── 1661-gemini-voice-message-locale.md (294 B)
│   ├── 1662-contacts-follow-world-clock.md (2630 B)
│   ├── 1665-weather-frame-source.md (274 B)
│   ├── 1675-rail-layer.md (1788 B)
│   ├── 1676-hud-altitude-km-rounding.md (188 B)
│   ├── 1677-news-world-clock.md (262 B)
│   ├── 1686-cockpit-subjects.md (893 B)
│   ├── 1688-transit-terrain-height-cache.md (398 B)
│   ├── 1691-shortcuts-ignore-modifier-chords.md (394 B)
│   ├── 1693-cctv-frame-no-flash.md (156 B)
│   ├── 1694-cctv-globe-plane-clamp.md (169 B)
│   ├── 1695-vessel-photos.md (183 B)
│   ├── 1696-i18n-entry.md (172 B)
│   ├── 1698-new-strings-translations.md (361 B)
│   ├── 1699-zh-hant-generated.md (279 B)
│   ├── 1700-i18n-plurals-context.md (518 B)
│   ├── 1701-recent-imagery-auto-successor.md (371 B)
│   ├── 1702-cctv-nearest-same-camera.md (342 B)
│   ├── 1704-camera-nadir-zoom-crash.md (127 B)
│   ├── 1705-traffic-road-load.md (181 B)
│   ├── 1706-alpr-anchor-sampling.md (340 B)
│   ├── 1707-cables-staged-landing-markers.md (190 B)
│   ├── 1708-flights-fleet-floor-lookups.md (174 B)
│   ├── 1709-radio-category-cache.md (197 B)
│   ├── 1710-cctv-still-render-hold.md (230 B)
│   ├── 1711-firms-cached-body.md (350 B)
│   ├── 1712-ais-store-prune.md (417 B)
│   ├── 1713-clouds-infrared-lut.md (115 B)
│   ├── 1714-fleet-models.md (559 B)
│   ├── 1715-vessel-typical-length.md (182 B)
│   ├── 1717-wind-server-decode.md (427 B)
│   ├── 1721-clouds-infrared-shader.md (214 B)
│   ├── 1723-cctv-panel-collapse-on-disable.md (321 B)
│   ├── 1724-stories.md (555 B)
│   ├── 1729-fleet-ground-vehicles.md (361 B)
│   ├── 1730-airport-vehicle-models.md (297 B)
│   ├── 1731-aircraft-mesh-colours.md (217 B)
│   ├── 1732-no-track-true-heading.md (245 B)
│   ├── 1733-buoy-models.md (842 B)
│   ├── 1734-transit-route-type-models.md (725 B)
│   ├── 1735-side-rails-edge.md (386 B)
│   ├── 1736-timeline-scrub-ages-cloud-gaps.md (675 B)
│   ├── 1737-placement-provider.md (485 B)
│   ├── 1738-visual-panel.md (298 B)
│   ├── 1739-cockpit-side-panels.md (278 B)
│   ├── 1740-layer-finder.md (220 B)
│   ├── 1741-message-overrides.md (369 B)
│   ├── 1743-wikidata-cities.md (200 B)
│   ├── 1744-weather-source-name.md (250 B)
│   ├── 1745-timeline-one-control-and-marks.md (3690 B)
│   ├── 1746-satellites-every-frame.md (375 B)
│   ├── 1747-vessels-every-frame.md (331 B)
│   ├── 1748-clouds-feed-detail.md (379 B)
│   ├── 1749-smooth-rewind.md (435 B)
│   ├── 1750-search-coordinate-formats.md (427 B)
│   ├── 1751-gnss-h3-cells.md (391 B)
│   ├── 1752-uncapped-frame-rate.md (498 B)
│   ├── 1753-course-from-fixes.md (327 B)
│   ├── 1755-vessel-playback-frames.md (439 B)
│   ├── 1758-ground-models-at-once.md (290 B)
│   ├── 1767-space-stations.md (2890 B)
│   ├── 1773-context-panel.md (347 B)
│   ├── 1774-card-previews.md (272 B)
│   ├── 1775-base-map-globe-port.md (323 B)
│   ├── 1778-clock-sources-on-destroy.md (209 B)
│   ├── 1781-earthquake-click-details.md (488 B)
│   ├── 1785-models-three-km-true-size.md (373 B)
│   ├── 1786-cockpit-ride-transit-rail.md (323 B)
│   ├── 1787-cockpit-subject-camera-hud.md (769 B)
│   ├── 1788-sprites-history-live.md (536 B)
│   ├── 1789-multi-part-fleet-models.md (345 B)
│   ├── 1790-vessels-toggle-without-feed.md (161 B)
│   ├── 1792-parts-check-while-spinning.md (148 B)
│   ├── 1793-panel-speed-reported.md (168 B)
│   ├── 1794-models-keep-paint.md (192 B)
│   ├── 1795-trail-follows-placed-aircraft.md (238 B)
│   ├── 1796-flights-feed-type.md (201 B)
│   ├── 1797-selection-keeps-colour.md (419 B)
│   ├── 1799-ground-types-plausible.md (175 B)
│   ├── 1800-live-aircraft-ground.md (180 B)
│   ├── 1801-logo-returns-to-start.md (224 B)
│   ├── 1802-bikeshare-coverage.md (160 B)
│   ├── 1803-shots-click-to-go-reorder.md (297 B)
│   ├── 1804-route-steps-export.md (199 B)
│   ├── 1805-timeline-real-time.md (180 B)
│   ├── 1806-renderer-engine-hook.md (187 B)
│   ├── 1807-library-server-routing.md (654 B)
│   ├── 1808-cctv-camera-counts.md (554 B)
│   ├── 1810-library-catalog-fetch.md (231 B)
│   ├── 1814-place-suggestions.md (433 B)
│   ├── 1815-library-off.md (183 B)
│   ├── 1816-wikidata-places.md (265 B)
│   ├── 1817-estimated-trail.md (306 B)
│   ├── 1818-line-reading.md (257 B)
│   ├── 1819-place-privacy.md (280 B)
│   ├── 1820-fleet-entry.md (392 B)
│   ├── 1822-firms-filter-export.md (210 B)
│   ├── 1824-omnibar.md (821 B)
│   ├── 1825-sonar-style.md (751 B)
│   ├── 1826-space-missions-panel.md (1143 B)
│   ├── 1827-three-step-welcome.md (391 B)
│   ├── 1828-firms-marker-stand-in.md (338 B)
│   ├── 1829-space-missions-fixes.md (643 B)
│   ├── 1830-place-privacy.md (505 B)
│   ├── 1831-omnibar-readings.md (493 B)
│   ├── 1832-firms-stand-in-focus-range.md (183 B)
│   ├── 1833-hud-credits-sonar-links.md (302 B)
│   ├── 1834-decoded-imagery.md (327 B)
│   ├── 1835-icon-near-plane-flicker.md (235 B)
│   ├── 1836-delayed-clock-test.md (170 B)
│   ├── 1837-rail-short-window.md (267 B)
│   ├── 1838-nearby-places-namesake.md (255 B)
│   ├── 1839-kit-standard-looks.md (242 B)
│   ├── 1840-kit-close-button.md (181 B)
│   ├── 1841-kit-search-field.md (184 B)
│   ├── 1842-kit-checkbox.md (267 B)
│   ├── 1843-kit-dialog.md (315 B)
│   ├── 1844-sfc-credits.md (196 B)
│   ├── 1845-sfc-quebec-cctv.md (219 B)
│   ├── 1846-sfc-omnibar-guide.md (202 B)
│   ├── 1847-kit-sweep-omnibar.md (150 B)
│   ├── 1848-kit-sweep-welcome.md (135 B)
│   ├── 1849-kit-sweep-display.md (135 B)
│   ├── 1850-kit-sweep-entity-card.md (134 B)
│   ├── 1851-kit-sweep-layer-finder.md (135 B)
│   ├── 1852-kit-sweep-stories.md (156 B)
│   ├── 1854-kit-doc-claims.md (173 B)
│   ├── 1855-kit-sweep-command-dock.md (169 B)
│   ├── 1856-kit-sweep-small-surfaces.md (224 B)
│   ├── 1857-zoom-freeze-under-icons.md (237 B)
│   ├── 1858-kit-sweep-cockpit.md (153 B)
│   ├── 1861-bare-address-defaults.md (230 B)
│   ├── 1862-kit-sweep-chat-voice.md (122 B)
│   ├── 1863-kit-sweep-draw.md (102 B)
│   ├── 1864-kit-sweep-missions-radio.md (154 B)
│   ├── 1865-kit-sweep-bhote-koshi.md (169 B)
│   ├── 1866-no-focus-zoom.md (186 B)
│   ├── 1867-start-layers.md (251 B)
│   ├── 1868-kit-sweep-photo-viewer.md (167 B)
│   ├── 1869-kit-sweep-final-scan.md (175 B)
│   ├── 1870-find-it.md (285 B)
│   ├── 1871-street-level-photo-followups.md (158 B)
│   ├── 1872-omnibar-centred.md (163 B)
│   ├── 1873-weather-texture-limit.md (294 B)
│   ├── 1875-imagery-shows.md (174 B)
│   ├── 1876-search-dock-above-timeline.md (128 B)
│   ├── 1877-landed-aircraft-on-ground.md (235 B)
│   ├── 1889-voice-cockpit-no-contacts.md (215 B)
│   ├── 1890-voice-selection-shows-context.md (202 B)
│   ├── 1891-jtwc-cyclones.md (352 B)
│   ├── 1892-line-age-fade.md (264 B)
│   ├── 1893-phone-context-no-contacts.md (131 B)
│   ├── 1894-line-time-window.md (313 B)
│   ├── 1895-line-breaks.md (339 B)
│   ├── 1898-hackrf-one-webusb.md (205 B)
│   ├── 1899-cctv-on-no-flight.md (142 B)
│   ├── 1901-cctv-plane-pick.md (212 B)
│   ├── 1902-terrain-fetch-tile.md (247 B)
│   ├── 1903-aircraft-angle-sprites.md (346 B)
│   ├── 1907-vessel-angle-sprites.md (726 B)
│   ├── 1908-context-nearby.md (627 B)
│   ├── 1909-opening-globe.md (703 B)
│   ├── 1910-perimeters-growth-age.md (572 B)
│   ├── 1911-page-root-classes.md (271 B)
│   ├── 1915-play-at-live.md (212 B)
│   ├── 1917-icon-guard.md (237 B)
│   ├── 1918-satellite-class-pills.md (249 B)
│   ├── 1919-moving-layers-redraw-pace.md (728 B)
│   ├── 1921-worldwide-air-quality.md (4639 B)
│   ├── 1922-perimeters-incremental-redraw.md (704 B)
│   ├── 1931-mac-command-drag.md (210 B)
│   ├── 1933-gnss-overlay.md (274 B)
│   ├── 1934-phone-search-dock.md (427 B)
│   ├── 1935-phone-tile-cache.md (343 B)
│   ├── 1937-search-shortcut-hidden-modal.md (200 B)
│   ├── 1938-click-selects-centres.md (1007 B)
│   ├── 1939-frame-rate-setting.md (237 B)
│   ├── 1940-search-privacy-check-removed.md (425 B)
│   ├── 1941-opening-export.md (335 B)
│   ├── 1942-vector-map-layers.md (670 B)
│   ├── 1943-vessel-brackets.md (278 B)
│   ├── 1944-entity-lookup.md (785 B)
│   ├── 1945-phone-overlay-canvases.md (316 B)
│   ├── 1948-fly-to-bounds-ecef-centre.md (446 B)
│   ├── 1949-satellite-deselect-globe-view.md (339 B)
│   ├── 1951-airport-vehicle-sprite.md (364 B)
│   ├── 1953-panel-hidden-repaint.md (436 B)
│   ├── 1954-air-quality-timeline.md (421 B)
│   ├── 1955-lookup-at-time.md (353 B)
│   ├── 1956-cctv-frame-time.md (395 B)
│   ├── 1958-hidden-timeline-no-redraw.md (193 B)
│   ├── 1959-cable-name-card.md (440 B)
│   ├── 1960-detection-idle-allocation.md (446 B)
│   ├── 1963-orbits-behind-globe.md (149 B)
│   ├── 1964-layer-panel-interface.md (613 B)
│   ├── 1965-context-card-descriptions.md (396 B)
│   ├── 1966-locale-catalogs-on-demand.md (905 B)
│   ├── 1967-context-lists-cards-nearby.md (516 B)
│   ├── 1968-perimeter-analyst-fields.md (497 B)
│   ├── 1969-fire-perimeters-look.md (950 B)
│   ├── 1970-credits-google-only-on-map.md (387 B)
│   ├── 1971-esri-credit-once.md (128 B)
│   ├── 1972-wider-cables-wrapped-facts.md (188 B)
│   ├── 1974-whole-project-cleanup.md (1306 B)
│   ├── 1975-windows-test-path-separators.md (177 B)
│   ├── 1977-cable-tool-facts.md (123 B)
│   ├── 1981-vessel-sea-surface.md (388 B)
│   ├── 1984-flight-categories.md (1647 B)
│   ├── 1985-vessel-categories.md (1868 B)
│   ├── 1986-trail-on-ground.md (1515 B)
│   ├── 1989-sprite-over-trail-order.md (237 B)
│   ├── 1992-satellite-smooth-handoff-and-depth.md (308 B)
│   ├── 1993-true-size-3d-handoffs.md (274 B)
│   ├── 1994-unified-contextual-credits.md (562 B)
│   ├── 1995-orbital-swath-reach.md (1249 B)
│   ├── 1996-position-plausibility.md (877 B)
│   ├── 1998-satellite-view-sheet.md (255 B)
│   ├── 2000-place-pick-framing.md (516 B)
│   ├── 2002-place-city-node.md (236 B)
│   ├── 2003-keyhole-hud-styles.md (353 B)
│   ├── 2004-bikeshare-ground.md (292 B)
│   ├── 2014-hud-caret-timer.md (206 B)
│   ├── 2019-satellite-view-sheet.md (200 B)
│   ├── 2025-mesh-floor-spread.md (379 B)
│   ├── 2026-transit-view-sprites.md (492 B)
│   ├── 2027-rail-badge-path.md (226 B)
│   ├── 2029-aircraft-card-word.md (208 B)
│   ├── 2031-military-trail-ground.md (1463 B)
│   ├── 2033-feed-position-hold.md (522 B)
│   ├── 2034-imagery-video-ready.md (271 B)
│   ├── 2035-fleet-view-exports.md (181 B)
│   ├── 2037-true-size-all-fleets.md (431 B)
│   ├── 2039-flaky-tests.md (376 B)
│   ├── 2044-cleanup-follow-ups.md (382 B)
│   ├── 2045-air-quality-dots-over-terrain.md (349 B)
│   ├── 2046-context-app-sources.md (326 B)
│   ├── 2047-aid-mark-handoff.md (304 B)
│   ├── 2048-context-hazard-sources.md (313 B)
│   ├── 2049-voice-time-and-flight-filter.md (373 B)
│   ├── 2050-arrow-points.md (168 B)
│   ├── 2052-globe-jump.md (258 B)
│   ├── 2053-voice-camera-bloom.md (296 B)
│   ├── 2054-air-quality-placed-dots.md (350 B)
│   ├── 2056-voice-names-cockpit.md (1186 B)
│   ├── 2057-google3d-token-renewal.md (127 B)
│   ├── 2059-air-quality-fewer-ground-reads.md (268 B)
│   ├── 2064-analyst-followup-distance.md (264 B)
│   ├── 2065-context-cockpit-followup.md (1613 B)
│   ├── 2066-voice-calls-in-order.md (1324 B)
│   ├── 2074-voice-tools-answer-what-was-asked.md (418 B)
│   ├── 2075-voice-day-offset-and-location.md (163 B)
│   ├── 2079-voice-during-radio.md (184 B)
│   ├── 2080-radio-tool-facts.md (149 B)
│   ├── 2082-radio-no-scripted-line.md (123 B)
│   ├── 2084-street-level-cones-no-clamp.md (184 B)
│   ├── 2085-fly-by-name-radio-layer.md (168 B)
│   ├── 2086-radio-enable-time-error.md (127 B)
│   ├── 2087-aircraft-one-path.md (256 B)
│   ├── 2088-kartaview-photos-via-proxy.md (328 B)
│   ├── 210-contributor-docs-refresh.md (296 B)
│   ├── 2101-timeline-fixes-own-course.md (224 B)
│   ├── 685-opensky-track-credit-governor.md (1500 B)
│   ├── 689-adsbdb-cache-and-rate-limit.md (1451 B)
│   ├── 762-tile-budget-module.md (273 B)
│   ├── 766-node26-allocation-gates.md (220 B)
│   ├── 794-api-method-guard.md (290 B)
│   ├── 795-opensky-compress-cached-body.md (355 B)
│   ├── 808-cctv-focus-nearest-point.md (198 B)
│   ├── 835-viewport-escalation-reasons.md (495 B)
│   ├── 842-voice-outlines.md (3547 B)
│   ├── 846-voice-geometry.md (1118 B)
│   ├── 847-cyclone-shared-selection.md (225 B)
│   ├── 871-vessels-idle-render.md (527 B)
│   ├── 881-imagery-cancellation.md (328 B)
│   ├── 953-datacenters-norway-refresh.md (142 B)
│   ├── 956-a22-brennero-webcams.md (608 B)
│   ├── 980-codespaces-setup.md (187 B)
│   └── README.md (2141 B)
├── config/
│   ├── cctv_sources.austin.json (3 B)
│   ├── cctv_sources.romania.json (956 B)
│   ├── cctv_sources.tallinn.json (172173 B)
│   ├── cctv_sources.warendorf.json (757 B)
│   ├── cctv_sources.world-image-cameras.json (1360822 B)
│   └── street-level-suggestion-coverage.json (221 B)
├── dev/
│   ├── conformance/
│   │   ├── index.html (2556 B)
│   │   └── main.js (9045 B)
│   └── stub-app/
│       └── main.js (2228 B)
├── docs/
│   ├── media/
│   │   ├── site/
│   │   │   ├── cameras.webp (478258 B) [binary]
│   │   │   ├── cockpit.webp (457692 B) [binary]
│   │   │   ├── director.webp (551162 B) [binary]
│   │   │   ├── flights.webp (680362 B) [binary]
│   │   │   ├── hero.webp (1883228 B) [binary]
│   │   │   ├── imagery.webp (321514 B) [binary]
│   │   │   ├── mcp.webp (414352 B) [binary]
│   │   │   ├── radio.webp (463744 B) [binary]
│   │   │   ├── satellites.webp (311654 B) [binary]
│   │   │   ├── sdr.webp (305706 B) [binary]
│   │   │   ├── transit.webp (806658 B) [binary]
│   │   │   ├── voice.webp (378720 B) [binary]
│   │   │   └── weather.webp (706346 B) [binary]
│   │   ├── README.md (2714 B)
│   │   └── open-source-survey.png (130925 B) [binary]
│   ├── translations/
│   │   ├── ar.md (15367 B)
│   │   ├── de.md (13602 B)
│   │   ├── es.md (7513 B)
│   │   ├── fr.md (13393 B)
│   │   ├── he.md (6321 B)
│   │   ├── it.md (12588 B)
│   │   ├── ja.md (11517 B)
│   │   ├── pt.md (11858 B)
│   │   ├── ru.md (6678 B)
│   │   ├── sv.md (8978 B)
│   │   ├── uk.md (12653 B)
│   │   ├── zh-CN.md (5694 B)
│   │   └── zh-Hant.md (2457 B)
│   ├── APPLICATION.md (31359 B)
│   ├── BLENDER-CAMERAS.md (7491 B)
│   ├── CCTV_INTEGRATION.md (8928 B)
│   ├── CODE-BOUNDARIES.md (51299 B)
│   ├── CURRENT-STATE.md (1018918 B)
│   ├── DATA-LIBRARY.md (15943 B)
│   ├── DIRECTOR-CAMERA.md (5588 B)
│   ├── DIRECTOR-DATA-PACKS.md (6646 B)
│   ├── DIRECTOR-INTERACTIONS.md (3545 B)
│   ├── DIRECTOR-SHARING.md (5166 B)
│   ├── DIRECTOR.md (8317 B)
│   ├── I18N.md (15243 B)
│   ├── INFRASTRUCTURE-LAYERS.md (5530 B)
│   ├── KNOWN-ISSUES.md (10508 B)
│   ├── LOCAL-RECEIVERS.md (4221 B)
│   ├── MAINTAINER_WORKFLOW.md (9309 B)
│   ├── MCP_SETUP.md (2798 B)
│   ├── PERFORMANCE.md (7570 B)
│   ├── PR_REVIEW_SANDBOX.md (14256 B)
│   ├── RENDERER-CONTRACT.md (58846 B)
│   ├── SCENE-DOCUMENT.md (6507 B)
│   ├── SHARE-LINK-FORMAT.md (28978 B)
│   ├── TOOLS.md (20986 B)
│   ├── TRANSLATORS.md (5520 B)
│   ├── UI-OWNERSHIP.md (5585 B)
│   ├── VOICE-OWNERSHIP.md (4441 B)
│   ├── VUE-MIGRATION.md (51684 B)
│   ├── opensky-auth.md (2168 B)
│   └── panel-surfaces.md (10105 B)
├── pinokio/
│   ├── _ENVIRONMENT (1545 B)
│   ├── install.js (1622 B)
│   ├── package.json (25 B)
│   ├── pinokio.js (1729 B)
│   ├── reset.js (172 B)
│   ├── start.js (1908 B)
│   └── update.js (1350 B)
├── public/
│   ├── events/
│   │   └── bhote-koshi-2026/
│   │       ├── README.md (3816 B)
│   │       ├── event.json (42175 B)
│   │       ├── post.webp (1004808 B) [binary]
│   │       └── pre.webp (1353906 B) [binary]
│   ├── icons/
│   │   ├── icon-180.png (12055 B) [binary]
│   │   ├── icon-192.png (12993 B) [binary]
│   │   ├── icon-32.png (1160 B) [binary]
│   │   ├── icon-512-maskable.png (28226 B) [binary]
│   │   └── icon-512.png (40995 B) [binary]
│   ├── models/
│   │   ├── fleet/
│   │   │   ├── aircraft/
│   │   │   │   ├── a320.glb (23888 B) [binary]
│   │   │   │   ├── a333.glb (23680 B) [binary]
│   │   │   │   ├── a343.glb (26280 B) [binary]
│   │   │   │   ├── a359.glb (23712 B) [binary]
│   │   │   │   ├── a388.glb (26416 B) [binary]
│   │   │   │   ├── at72.glb (24428 B) [binary]
│   │   │   │   ├── b738.glb (24064 B) [binary]
│   │   │   │   ├── b744.glb (27676 B) [binary]
│   │   │   │   ├── b763.glb (23720 B) [binary]
│   │   │   │   ├── b77w.glb (22268 B) [binary]
│   │   │   │   ├── b789.glb (22328 B) [binary]
│   │   │   │   ├── bcs3.glb (23768 B) [binary]
│   │   │   │   ├── be20.glb (24104 B) [binary]
│   │   │   │   ├── c17.glb (26924 B) [binary]
│   │   │   │   ├── c172.glb (19552 B) [binary]
│   │   │   │   ├── c30j.glb (28676 B) [binary]
│   │   │   │   ├── c56x.glb (22960 B) [binary]
│   │   │   │   ├── cl35.glb (25144 B) [binary]
│   │   │   │   ├── crj9.glb (23648 B) [binary]
│   │   │   │   ├── dh8d.glb (24708 B) [binary]
│   │   │   │   ├── e175.glb (23776 B) [binary]
│   │   │   │   ├── e55p.glb (24776 B) [binary]
│   │   │   │   ├── generic_plane.glb (22192 B) [binary]
│   │   │   │   ├── glf4.glb (25644 B) [binary]
│   │   │   │   ├── glider.glb (17784 B) [binary]
│   │   │   │   ├── k35r.glb (25464 B) [binary]
│   │   │   │   ├── md11.glb (24948 B) [binary]
│   │   │   │   ├── mq9.glb (18340 B) [binary]
│   │   │   │   ├── p28a.glb (19092 B) [binary]
│   │   │   │   ├── pc12.glb (23192 B) [binary]
│   │   │   │   ├── sr22.glb (21056 B) [binary]
│   │   │   │   ├── t38.glb (20436 B) [binary]
│   │   │   │   ├── tex2.glb (22124 B) [binary]
│   │   │   │   ├── ultralight.glb (18140 B) [binary]
│   │   │   │   └── v22.glb (22868 B) [binary]
│   │   │   ├── buoys/
│   │   │   │   ├── barrel_yellow.glb (2956 B) [binary]
│   │   │   │   ├── buoy_cardinal_east.glb (9092 B) [binary]
│   │   │   │   ├── buoy_cardinal_north.glb (8376 B) [binary]
│   │   │   │   ├── buoy_cardinal_south.glb (8344 B) [binary]
│   │   │   │   ├── buoy_cardinal_west.glb (9124 B) [binary]
│   │   │   │   ├── buoy_isolated_danger.glb (10832 B) [binary]
│   │   │   │   ├── buoy_lateral_port.glb (7568 B) [binary]
│   │   │   │   ├── buoy_lateral_starboard.glb (7364 B) [binary]
│   │   │   │   ├── buoy_safe_water.glb (8664 B) [binary]
│   │   │   │   ├── buoy_special.glb (7280 B) [binary]
│   │   │   │   ├── can_red.glb (4192 B) [binary]
│   │   │   │   ├── can_red_cylinder.glb (4876 B) [binary]
│   │   │   │   ├── conical_green.glb (3848 B) [binary]
│   │   │   │   ├── conical_green_cone.glb (4352 B) [binary]
│   │   │   │   ├── pile_green_cone.glb (3556 B) [binary]
│   │   │   │   ├── pile_red_cylinder.glb (3768 B) [binary]
│   │   │   │   ├── spar_lateral_port.glb (4832 B) [binary]
│   │   │   │   ├── spar_lateral_starboard.glb (4740 B) [binary]
│   │   │   │   ├── spherical_green.glb (4500 B) [binary]
│   │   │   │   ├── spherical_yellow.glb (4504 B) [binary]
│   │   │   │   ├── spherical_yellow_x.glb (5004 B) [binary]
│   │   │   │   ├── stake_green_cone.glb (2988 B) [binary]
│   │   │   │   ├── stake_red_cylinder.glb (3208 B) [binary]
│   │   │   │   └── stake_yellow_x.glb (3004 B) [binary]
│   │   │   ├── helicopters/
│   │   │   │   ├── a139.glb (15872 B) [binary]
│   │   │   │   ├── as50.glb (15252 B) [binary]
│   │   │   │   ├── b06.glb (14932 B) [binary]
│   │   │   │   ├── b407.glb (15720 B) [binary]
│   │   │   │   ├── ec35.glb (14480 B) [binary]
│   │   │   │   ├── ec45.glb (14332 B) [binary]
│   │   │   │   ├── generic_heli.glb (13324 B) [binary]
│   │   │   │   ├── h47.glb (15408 B) [binary]
│   │   │   │   ├── h60.glb (15900 B) [binary]
│   │   │   │   ├── h64.glb (20376 B) [binary]
│   │   │   │   ├── r44.glb (13492 B) [binary]
│   │   │   │   └── s76.glb (14904 B) [binary]
│   │   │   ├── other/
│   │   │   │   ├── balloon.glb (9476 B) [binary]
│   │   │   │   ├── blimp.glb (9736 B) [binary]
│   │   │   │   ├── car.glb (9604 B) [binary]
│   │   │   │   ├── fire_truck.glb (12624 B) [binary]
│   │   │   │   ├── pushback.glb (7880 B) [binary]
│   │   │   │   ├── radio_mast.glb (14948 B) [binary]
│   │   │   │   ├── tower.glb (9916 B) [binary]
│   │   │   │   └── van.glb (9728 B) [binary]
│   │   │   ├── ships/
│   │   │   │   ├── bulk_carrier.glb (24424 B) [binary]
│   │   │   │   ├── car_carrier.glb (31584 B) [binary]
│   │   │   │   ├── container_ship.glb (171256 B) [binary]
│   │   │   │   ├── cruise_ship.glb (33544 B) [binary]
│   │   │   │   ├── dredger.glb (19596 B) [binary]
│   │   │   │   ├── fast_ferry.glb (26496 B) [binary]
│   │   │   │   ├── feeder.glb (31648 B) [binary]
│   │   │   │   ├── ferry.glb (26856 B) [binary]
│   │   │   │   ├── fishing_boat.glb (26116 B) [binary]
│   │   │   │   ├── general_cargo.glb (22064 B) [binary]
│   │   │   │   ├── generic_vessel.glb (17680 B) [binary]
│   │   │   │   ├── inland_cargo.glb (26332 B) [binary]
│   │   │   │   ├── inland_tanker.glb (17136 B) [binary]
│   │   │   │   ├── lng_carrier.glb (22696 B) [binary]
│   │   │   │   ├── motor_yacht.glb (19000 B) [binary]
│   │   │   │   ├── patrol.glb (19360 B) [binary]
│   │   │   │   ├── pilot_boat.glb (24688 B) [binary]
│   │   │   │   ├── product_tanker.glb (22920 B) [binary]
│   │   │   │   ├── psv.glb (25904 B) [binary]
│   │   │   │   ├── river_cruise.glb (17056 B) [binary]
│   │   │   │   ├── sailboat.glb (18928 B) [binary]
│   │   │   │   ├── speedboat.glb (17904 B) [binary]
│   │   │   │   ├── superyacht.glb (20464 B) [binary]
│   │   │   │   ├── tanker.glb (26420 B) [binary]
│   │   │   │   ├── tour_boat.glb (18796 B) [binary]
│   │   │   │   ├── trawler.glb (29440 B) [binary]
│   │   │   │   └── tug.glb (35084 B) [binary]
│   │   │   ├── transit/
│   │   │   │   ├── articulated_bus.glb (11028 B) [binary]
│   │   │   │   ├── cable_tram.glb (8000 B) [binary]
│   │   │   │   ├── city_bus.glb (9056 B) [binary]
│   │   │   │   ├── coach.glb (9540 B) [binary]
│   │   │   │   ├── commuter_emu.glb (22940 B) [binary]
│   │   │   │   ├── double_decker.glb (9236 B) [binary]
│   │   │   │   ├── funicular.glb (7324 B) [binary]
│   │   │   │   ├── gondola.glb (7732 B) [binary]
│   │   │   │   ├── high_speed.glb (36596 B) [binary]
│   │   │   │   ├── intercity.glb (43744 B) [binary]
│   │   │   │   ├── light_rail.glb (14108 B) [binary]
│   │   │   │   ├── metro.glb (29868 B) [binary]
│   │   │   │   ├── monorail.glb (14780 B) [binary]
│   │   │   │   ├── regional_dmu.glb (13812 B) [binary]
│   │   │   │   ├── tram.glb (17056 B) [binary]
│   │   │   │   └── trolleybus.glb (9584 B) [binary]
│   │   │   ├── catalog.json (33283 B)
│   │   │   └── types.json (22679 B)
│   │   ├── README.md (7887 B)
│   │   ├── iss.glb (2953520 B) [binary]
│   │   └── tiangong.glb (391320 B) [binary]
│   ├── sprites/
│   │   ├── README.md (10259 B)
│   │   ├── aircraft-views.webp (3609268 B) [binary]
│   │   ├── satellite-views.webp (1439316 B) [binary]
│   │   ├── transit-views.webp (3261028 B) [binary]
│   │   └── vessel-views.webp (1977524 B) [binary]
│   ├── location.svg (325 B)
│   ├── logo.svg (8434 B)
│   ├── manifest.webmanifest (594 B)
│   ├── mic.svg (498 B)
│   ├── pin.svg (489 B)
│   ├── quebec-cameras.json (549981 B)
│   └── visual-presets.svg (351 B)
├── scripts/
│   ├── fixtures/
│   │   ├── street-level/
│   │   │   ├── kartaView.mjs (12560 B)
│   │   │   ├── mapillaryGraph.mjs (7635 B)
│   │   │   ├── panoramax.mjs (9453 B)
│   │   │   └── street-640x320.jpg (3697 B) [binary]
│   │   ├── voice/
│   │   │   ├── README.md (604 B)
│   │   │   └── full-globe-turn-on-radio.wav (884274 B) [binary]
│   │   └── perimeterPeak.mjs (5391 B)
│   ├── voice-bench/
│   │   ├── adapters/
│   │   │   ├── geminiLive.mjs (7746 B)
│   │   │   ├── localChat.mjs (12712 B)
│   │   │   └── openaiRealtime.mjs (7338 B)
│   │   ├── grade.mjs (12887 B)
│   │   ├── keys.mjs (1201 B)
│   │   ├── phrases.mjs (39889 B)
│   │   ├── pricing.mjs (2382 B)
│   │   ├── productionConfig.mjs (1558 B)
│   │   ├── report.mjs (18094 B)
│   │   ├── stub.mjs (839 B)
│   │   └── toolFormats.mjs (5060 B)
│   ├── assemble-changelog.mjs (7185 B)
│   ├── build-admin-packs.mjs (28004 B)
│   ├── build-bright-stars.mjs (5222 B)
│   ├── build-census-places.mjs (15196 B)
│   ├── build-home-countries.mjs (4623 B)
│   ├── build-military-names.py (4043 B)
│   ├── build-milky-way.mjs (15111 B)
│   ├── build-ourairports.mjs (6791 B)
│   ├── build-owner-flags.mjs (3397 B)
│   ├── build-panel.mjs (1496 B)
│   ├── build-rail-paths.mjs (83475 B)
│   ├── build-sf-neighborhoods.mjs (4940 B)
│   ├── build-tiangong-model.py (66935 B)
│   ├── build-ucs-satellites.py (4465 B)
│   ├── build-wikidata-cities.mjs (19744 B)
│   ├── build-wof-neighborhoods.py (19652 B)
│   ├── check-import-directions.mjs (10143 B)
│   ├── check-layer-state-tokens.mjs (2440 B)
│   ├── check-package-boundaries.mjs (7232 B)
│   ├── dev-cctv.sh (546 B)
│   ├── dev-fresh.sh (19573 B)
│   ├── dev-secure.sh (7063 B)
│   ├── docker-start.mjs (6165 B)
│   ├── focus-allocation-check.mjs (4055 B)
│   ├── format-runtime.json (33 B)
│   ├── format-scope.json (70741 B)
│   ├── format.mjs (4683 B)
│   ├── generate-icons.mjs (2509 B)
│   ├── generate-suggestion-coverage.mjs (1415 B)
│   ├── i18n.mjs (29487 B)
│   ├── library.mjs (12319 B)
│   ├── measure-fleet-trail-anchors.mjs (2037 B)
│   ├── military-names-files.json (11202 B)
│   ├── military-names.sql (491 B)
│   ├── module-analysis.mjs (2589 B)
│   ├── next-layer-state-token.mjs (718 B)
│   ├── opensky-import-client.sh (1855 B)
│   ├── pack_geometry.py (11264 B)
│   ├── package-boundaries.json (334216 B)
│   ├── pinokio-environment.mjs (4964 B)
│   ├── pinokio-install.mjs (2444 B)
│   ├── pinokio-preflight.mjs (1282 B)
│   ├── pinokio-reset.mjs (428 B)
│   ├── pinokio-start.mjs (2172 B)
│   ├── pinokio-update.mjs (9323 B)
│   ├── precompute-cctv-heights.mjs (15555 B)
│   ├── project-root.mjs (358 B)
│   ├── qa-action-buttons.mjs (8385 B)
│   ├── qa-admin-outlines.mjs (24787 B)
│   ├── qa-air-quality.mjs (17123 B)
│   ├── qa-aircraft-view-sheet.mjs (8335 B)
│   ├── qa-aircraft-views.mjs (13838 B)
│   ├── qa-alpr-journey.mjs (21545 B)
│   ├── qa-anime-sky.mjs (5237 B)
│   ├── qa-application.mjs (4270 B)
│   ├── qa-attribution-b12.mjs (18463 B)
│   ├── qa-browserEvidence.mjs (5763 B)
│   ├── qa-cables-overlay.mjs (11343 B)
│   ├── qa-cables-render-probe.mjs (4529 B)
│   ├── qa-cables-shot.mjs (2991 B)
│   ├── qa-camera-controls.mjs (15831 B)
│   ├── qa-cctv-v2.mjs (93244 B)
│   ├── qa-chrome.mjs (2031 B)
│   ├── qa-cockpit-plates.mjs (24665 B)
│   ├── qa-cockpit-utility.mjs (110978 B)
│   ├── qa-conformance.mjs (4143 B)
│   ├── qa-context-arrivals.mjs (26527 B)
│   ├── qa-data-library.mjs (25478 B)
│   ├── qa-directions.mjs (29078 B)
│   ├── qa-director-camera.mjs (7386 B)
│   ├── qa-director-interactions.mjs (12177 B)
│   ├── qa-director-packs.mjs (11569 B)
│   ├── qa-director-sharing.mjs (16106 B)
│   ├── qa-director-timing.mjs (7016 B)
│   ├── qa-draw-tool.mjs (44028 B)
│   ├── qa-emergency-squawk.mjs (18723 B)
│   ├── qa-enrich-ambient.mjs (29566 B)
│   ├── qa-failstate-b10.mjs (25068 B)
│   ├── qa-final-polish-credits.mjs (5345 B)
│   ├── qa-firms.mjs (23959 B)
│   ├── qa-firstrun-mutations.mjs (22724 B)
│   ├── qa-firstrun.mjs (45040 B)
│   ├── qa-floor-hold.mjs (12911 B)
│   ├── qa-floor-verify.mjs (8757 B)
│   ├── qa-floorhold-mutations.mjs (10846 B)
│   ├── qa-floorhold-probe-cost.mjs (2817 B)
│   ├── qa-floorhold-staircase.mjs (8430 B)
│   ├── qa-flyroute-cinema.mjs (29275 B)
│   ├── qa-flyroute-mutations.mjs (6907 B)
│   ├── qa-focus-evidence.mjs (28532 B)
│   ├── qa-form-fields.mjs (13482 B)
│   ├── qa-gbfs-names.mjs (11320 B)
│   ├── qa-geo-import-large.mjs (18874 B)
│   ├── qa-geo-import-regressions.mjs (18248 B)
│   ├── qa-geo-import.mjs (22327 B)
│   ├── qa-ghostmaps.mjs (26770 B)
│   ├── qa-gnss.mjs (37742 B)
│   ├── qa-heading-b3.mjs (60077 B)
│   ├── qa-height-datum.mjs (38444 B)
│   ├── qa-infra-lod.mjs (15305 B)
│   ├── qa-installation-navigation.mjs (14316 B)
│   ├── qa-installation-polish.mjs (15319 B)
│   ├── qa-journey-recorder.mjs (7725 B)
│   ├── qa-l9-matrix.mjs (128672 B)
│   ├── qa-label-readability.mjs (16450 B)
│   ├── qa-labels.mjs (23867 B)
│   ├── qa-layer-panel.mjs (5492 B)
│   ├── qa-layer-token-twochar.mjs (11352 B)
│   ├── qa-layer-visibility.mjs (4173 B)
│   ├── qa-military-names.mjs (16239 B)
│   ├── qa-nepal-media-playback.mjs (7187 B)
│   ├── qa-openaq.mjs (12101 B)
│   ├── qa-openfreemap-same-tile.mjs (29376 B)
│   ├── qa-overlay-baseline.mjs (39706 B)
│   ├── qa-overpass-offload.mjs (54011 B)
│   ├── qa-perf.mjs (21314 B)
│   ├── qa-perimeters-perf.mjs (8150 B)
│   ├── qa-photo-stub.mjs (2558 B)
│   ├── qa-radio.mjs (217329 B)
│   ├── qa-recent-imagery.mjs (49976 B)
│   ├── qa-scene-controls.mjs (17487 B)
│   ├── qa-scene-dialog-file-drop.mjs (4352 B)
│   ├── qa-scope-hud.mjs (22710 B)
│   ├── qa-segmented-controls.mjs (12410 B)
│   ├── qa-sky-model-lighting.mjs (5400 B)
│   ├── qa-sprites-b5.mjs (30906 B)
│   ├── qa-status-badges.mjs (8374 B)
│   ├── qa-stories.mjs (5473 B)
│   ├── qa-street-level.mjs (51679 B)
│   ├── qa-stub-boot.mjs (15967 B)
│   ├── qa-terrain-429.mjs (12604 B)
│   ├── qa-traffic-baseline.mjs (24289 B)
│   ├── qa-traffic-jamviz-ab.mjs (10694 B)
│   ├── qa-traffic-motion.mjs (18927 B)
│   ├── qa-traffic-navigation.mjs (4500 B)
│   ├── qa-traffic-oblique.mjs (10803 B)
│   ├── qa-traffic-preset-ab.mjs (12380 B)
│   ├── qa-traffic.mjs (17813 B)
│   ├── qa-trail-freeze.mjs (8400 B)
│   ├── qa-transit-browser.mjs (28041 B)
│   ├── qa-transit-controls.mjs (5879 B)
│   ├── qa-transit-heading.mjs (5907 B)
│   ├── qa-transit-recovery.mjs (11117 B)
│   ├── qa-transit-scenes.mjs (40130 B)
│   ├── qa-transit.mjs (78550 B)
│   ├── qa-ui-disposal.mjs (10057 B)
│   ├── qa-vessel-cards.mjs (17868 B)
│   ├── qa-vessel-datum.mjs (11071 B)
│   ├── qa-view-target-prewarm.mjs (15812 B)
│   ├── qa-visual-effects.mjs (8044 B)
│   ├── qa-visual-input.mjs (10200 B)
│   ├── qa-voice-auth-focus.mjs (10960 B)
│   ├── qa-voice-auth.mjs (9966 B)
│   ├── qa-voice-bench.mjs (22678 B)
│   ├── qa-voice-routing.mjs (113442 B)
│   ├── qa-voice-wav.mjs (6089 B)
│   ├── qa-weather-journey.mjs (14505 B)
│   ├── qa-weather-perf.mjs (20503 B)
│   ├── qa-weather-swap.mjs (6844 B)
│   ├── qa-weather-teardown.mjs (13590 B)
│   ├── qa-wind-canvas.mjs (3107 B)
│   ├── qa-zoom-out-guard.mjs (13366 B)
│   ├── qa-zoom-under-icon.mjs (9932 B)
│   ├── read-dotenv-value.mjs (1362 B)
│   ├── record-camera-goldens.mjs (1166 B)
│   ├── run-perf-tests.mjs (1906 B)
│   ├── run-unit-tests.mjs (4893 B)
│   ├── setup-doctor.mjs (12957 B)
│   ├── track-regression.mjs (250515 B)
│   ├── traffic-fixtures.mjs (5759 B)
│   ├── viewer-access-baseline.mjs (1984 B)
│   ├── voice-turn-spans.mjs (3837 B)
│   ├── wikidataPlaceTiles.mjs (6907 B)
│   └── wof-open-licenses.json (2111 B)
├── server/
│   ├── mcp/
│   │   ├── panelKey.js (3939 B)
│   │   ├── plugin.js (5004 B)
│   │   ├── server.js (2096 B)
│   │   ├── services.js (2075 B)
│   │   └── stdio.js (3992 B)
│   ├── providers/
│   │   ├── aircraft/
│   │   │   ├── adsb-lol.js (7398 B)
│   │   │   ├── enrichment.js (12518 B)
│   │   │   ├── opensky.js (33870 B)
│   │   │   ├── openskyCredentials.test.mjs (2830 B)
│   │   │   └── tracks.js (12024 B)
│   │   ├── cctv/
│   │   │   ├── a22.test.mjs (7265 B)
│   │   │   ├── calgary.test.mjs (10939 B)
│   │   │   ├── cap.js (4430 B)
│   │   │   ├── catalog.js (15864 B)
│   │   │   ├── catalogCap.test.mjs (15107 B)
│   │   │   ├── catalogPair.js (1870 B)
│   │   │   ├── catalonia.test.mjs (22178 B)
│   │   │   ├── constants.js (35674 B)
│   │   │   ├── displayCode.test.mjs (1663 B)
│   │   │   ├── driveBc.test.mjs (9269 B)
│   │   │   ├── estonia.test.mjs (13714 B)
│   │   │   ├── estoniaBodyPhase.test.mjs (3645 B)
│   │   │   ├── fintraffic.test.mjs (8351 B)
│   │   │   ├── florida.test.mjs (12568 B)
│   │   │   ├── groundHeights.js (2714 B)
│   │   │   ├── groundHeights.test.mjs (2273 B)
│   │   │   ├── hk.test.mjs (12666 B)
│   │   │   ├── hlsMiddleware.test.mjs (9274 B)
│   │   │   ├── hlsStream.test.mjs (11021 B)
│   │   │   ├── houston.test.mjs (11663 B)
│   │   │   ├── iceland.test.mjs (14881 B)
│   │   │   ├── kingCounty.test.mjs (12698 B)
│   │   │   ├── lithuania.js (4286 B)
│   │   │   ├── lithuania.test.mjs (6900 B)
│   │   │   ├── media.js (30630 B)
│   │   │   ├── mediaFeedType.test.mjs (19083 B)
│   │   │   ├── mediaRange.test.mjs (22465 B)
│   │   │   ├── missingNumbers.test.mjs (7976 B)
│   │   │   ├── normalize.js (22249 B)
│   │   │   ├── nsw.test.mjs (6176 B)
│   │   │   ├── nyc.test.mjs (11124 B)
│   │   │   ├── ontario511.test.mjs (7041 B)
│   │   │   ├── ottawa.js (6342 B)
│   │   │   ├── ottawa.test.mjs (8982 B)
│   │   │   ├── proxy.test.mjs (20300 B)
│   │   │   ├── quebec.js (4570 B)
│   │   │   ├── range.js (3710 B)
│   │   │   ├── refusedViewerBadge.test.mjs (3094 B)
│   │   │   ├── sourcePins.test.mjs (4126 B)
│   │   │   ├── sources.js (144476 B)
│   │   │   ├── stream.js (11914 B)
│   │   │   ├── streetViewDisconnect.test.mjs (2816 B)
│   │   │   ├── taiwan.js (14093 B)
│   │   │   ├── taiwan.test.mjs (14104 B)
│   │   │   ├── toronto.test.mjs (11772 B)
│   │   │   ├── txdot.test.mjs (10399 B)
│   │   │   ├── vegvesen.test.mjs (27894 B)
│   │   │   ├── warendorf.test.mjs (2289 B)
│   │   │   ├── worldCameras.js (4084 B)
│   │   │   ├── worldQuebec.test.mjs (13266 B)
│   │   │   └── wsdot.test.mjs (10181 B)
│   │   ├── common/
│   │   │   ├── boundedCache.js (4121 B)
│   │   │   ├── compress.js (2956 B)
│   │   │   ├── costEndpointThrottle.test.mjs (13511 B)
│   │   │   ├── geo.js (542 B)
│   │   │   ├── http.js (2248 B)
│   │   │   ├── layerCounts.js (5731 B)
│   │   │   ├── layerCounts.test.mjs (39442 B)
│   │   │   ├── openSkyWarmNeedsToken.test.mjs (1371 B)
│   │   │   ├── proxyErrorResponses.test.mjs (10747 B)
│   │   │   ├── query.js (430 B)
│   │   │   ├── rate-limit.js (4846 B)
│   │   │   ├── rateLimitKeys.test.mjs (1401 B)
│   │   │   ├── request.js (2391 B)
│   │   │   ├── request.test.mjs (4900 B)
│   │   │   ├── same-site.js (3796 B)
│   │   │   ├── source-root.js (259 B)
│   │   │   ├── textChat.js (7824 B)
│   │   │   ├── textChatServer.test.mjs (25098 B)
│   │   │   ├── textInstructions.js (1518 B)
│   │   │   ├── textTools.js (1821 B)
│   │   │   └── userAgent.js (217 B)
│   │   ├── gemini/
│   │   │   ├── chat.js (6228 B)
│   │   │   ├── config.js (2064 B)
│   │   │   ├── geminiChatServer.test.mjs (4811 B)
│   │   │   ├── geminiServer.test.mjs (33107 B)
│   │   │   ├── realtime.js (7831 B)
│   │   │   └── request.js (2315 B)
│   │   ├── inaturalist/
│   │   │   ├── client.js (12677 B)
│   │   │   ├── client.test.mjs (4905 B)
│   │   │   ├── grid.fixture.mjs (1570 B)
│   │   │   ├── grid.js (4543 B)
│   │   │   ├── grid.test.mjs (11826 B)
│   │   │   ├── observations.js (10813 B)
│   │   │   ├── observations.test.mjs (29380 B)
│   │   │   ├── proxy.fixture.mjs (1825 B)
│   │   │   ├── queue.js (3552 B)
│   │   │   ├── queue.test.mjs (3693 B)
│   │   │   └── speed.test.mjs (6660 B)
│   │   ├── mapillary/
│   │   │   ├── tiles.js (9243 B)
│   │   │   └── trim.js (1437 B)
│   │   ├── military-installations/
│   │   │   ├── cache.js (5586 B)
│   │   │   ├── constants.js (2406 B)
│   │   │   └── query.js (2928 B)
│   │   ├── news/
│   │   │   ├── areas.js (7248 B)
│   │   │   ├── categorize.js (23996 B)
│   │   │   ├── gdeltEvents.js (18868 B)
│   │   │   ├── gdeltEvents.test.mjs (13092 B)
│   │   │   ├── gdeltFixtures.mjs (2276 B)
│   │   │   ├── keyed.js (32703 B)
│   │   │   ├── keyed.test.mjs (45331 B)
│   │   │   └── upstream.js (9163 B)
│   │   ├── openai/
│   │   │   ├── chat.js (6571 B)
│   │   │   ├── codex-auth.js (11258 B)
│   │   │   ├── codexOauthRealtime.test.mjs (8137 B)
│   │   │   ├── constants.js (1108 B)
│   │   │   ├── debug-log.js (6099 B)
│   │   │   ├── hud-summary.js (6177 B)
│   │   │   ├── instructions.js (21113 B)
│   │   │   ├── rate-limit.js (2390 B)
│   │   │   ├── realtime.js (12503 B)
│   │   │   ├── toolDescriptions.js (32713 B)
│   │   │   └── tools.js (1418 B)
│   │   ├── overpass/
│   │   │   ├── cache.js (5735 B)
│   │   │   ├── constants.js (8226 B)
│   │   │   ├── geometry.js (3250 B)
│   │   │   ├── osmFeatures.js (7384 B)
│   │   │   ├── osmFeaturesRoute.js (9067 B)
│   │   │   ├── overpassOffload.test.mjs (15836 B)
│   │   │   ├── query.js (7419 B)
│   │   │   ├── requestAdmission.test.mjs (15399 B)
│   │   │   └── transport.js (7922 B)
│   │   ├── places/
│   │   │   ├── google-key.js (2412 B)
│   │   │   ├── google.js (19061 B)
│   │   │   ├── googlePlacesCoordinates.test.mjs (5114 B)
│   │   │   └── routes.js (14590 B)
│   │   ├── radio/
│   │   │   ├── catalog.js (16753 B)
│   │   │   ├── constants.js (1011 B)
│   │   │   ├── stations.js (191 B)
│   │   │   └── transport.js (5155 B)
│   │   ├── regional/
│   │   │   ├── briefing.js (5594 B)
│   │   │   ├── http.js (1992 B)
│   │   │   ├── news.js (4308 B)
│   │   │   ├── nominatimCache.js (4971 B)
│   │   │   ├── nominatimGate.js (31004 B)
│   │   │   ├── outlineSelect.js (23353 B)
│   │   │   ├── place.js (16467 B)
│   │   │   ├── query.js (478 B)
│   │   │   ├── weather-effects.js (4595 B)
│   │   │   └── weather.js (965 B)
│   │   ├── space/
│   │   │   ├── celestrak.js (11541 B)
│   │   │   ├── cooldown.js (532 B)
│   │   │   ├── issTelemetry.js (15081 B)
│   │   │   ├── issTelemetry.test.mjs (14381 B)
│   │   │   └── launch-library.js (5721 B)
│   │   ├── vessels/
│   │   │   ├── ais-live.js (15446 B)
│   │   │   ├── ais-store.js (21129 B)
│   │   │   ├── ais-store.test.mjs (29403 B)
│   │   │   ├── ais-stream-adapter.js (19036 B)
│   │   │   ├── ais-stream-adapter.test.mjs (28611 B)
│   │   │   ├── ais-watchdog-transport.test.mjs (5800 B)
│   │   │   ├── ais-watchdog.js (18700 B)
│   │   │   ├── ais-watchdog.test.mjs (32029 B)
│   │   │   ├── beaconAtRowCap.test.mjs (1072 B)
│   │   │   └── defaultSubscription.test.mjs (1367 B)
│   │   ├── wind/
│   │   │   ├── catalog.js (1328 B)
│   │   │   ├── decode-worker.js (339 B)
│   │   │   ├── decode.js (2256 B)
│   │   │   ├── decode.test.mjs (599 B)
│   │   │   ├── decoder.js (2853 B)
│   │   │   ├── decoder.test.mjs (22094 B)
│   │   │   ├── gfs.js (8957 B)
│   │   │   ├── gfs.test.mjs (7430 B)
│   │   │   ├── grid.js (5726 B)
│   │   │   ├── grid.test.mjs (3645 B)
│   │   │   ├── ifs.js (5309 B)
│   │   │   └── ifs.test.mjs (4251 B)
│   │   ├── acartia.js (6248 B)
│   │   ├── acartia.test.mjs (12966 B)
│   │   ├── airQualityField.js (7093 B)
│   │   ├── airQualityField.test.mjs (3456 B)
│   │   ├── airQualityFieldBom.test.mjs (2061 B)
│   │   ├── airQualityFieldRevalidation.test.mjs (2646 B)
│   │   ├── airQualityFieldRunSwitch.test.mjs (3254 B)
│   │   ├── airQualityRouteOrigin.test.mjs (1109 B)
│   │   ├── cctv.js (32430 B)
│   │   ├── cyclones.js (16925 B)
│   │   ├── cyclones.test.mjs (20431 B)
│   │   ├── droneAirspace.js (5618 B)
│   │   ├── droneAirspace.test.mjs (9128 B)
│   │   ├── firePerimeters.js (8509 B)
│   │   ├── firePerimeters.test.mjs (13527 B)
│   │   ├── firms.js (18157 B)
│   │   ├── firms.test.mjs (15368 B)
│   │   ├── gbfs.js (10391 B)
│   │   ├── gbfs.test.mjs (11223 B)
│   │   ├── gbfsRateLimit.test.mjs (5294 B)
│   │   ├── gemini.js (789 B)
│   │   ├── geminiComposition.test.mjs (4429 B)
│   │   ├── ghostMaps.js (13400 B)
│   │   ├── ghostMaps.test.mjs (9972 B)
│   │   ├── gnssIntegrity.js (8522 B)
│   │   ├── gnssIntegrity.test.mjs (13188 B)
│   │   ├── jtwc.js (16611 B)
│   │   ├── jtwc.test.mjs (11525 B)
│   │   ├── library.js (3383 B)
│   │   ├── library.test.mjs (12335 B)
│   │   ├── live.js (514 B)
│   │   ├── local-receivers.js (18073 B)
│   │   ├── local-receivers.test.mjs (16243 B)
│   │   ├── local.js (4216 B)
│   │   ├── mapillary.js (3747 B)
│   │   ├── military-installations.js (9772 B)
│   │   ├── military-installations.test.mjs (15386 B)
│   │   ├── news.js (6690 B)
│   │   ├── news.test.mjs (9608 B)
│   │   ├── openAq.fixture.mjs (1965 B)
│   │   ├── openAq.js (36764 B)
│   │   ├── openAq.test.mjs (34913 B)
│   │   ├── openAqBudget.js (2630 B)
│   │   ├── openAqBudget.test.mjs (2042 B)
│   │   ├── openAqCatalogMetadata.test.mjs (1184 B)
│   │   ├── openAqCatalogRenewal.test.mjs (2175 B)
│   │   ├── openAqColdOutage.test.mjs (4493 B)
│   │   ├── openAqDeadlineProgress.test.mjs (1574 B)
│   │   ├── openAqExpiredChecks.test.mjs (1131 B)
│   │   ├── openAqObservationOrdering.test.mjs (1616 B)
│   │   ├── openAqPartialStationFailure.test.mjs (2533 B)
│   │   ├── openAqPastHour.test.mjs (8612 B)
│   │   ├── openAqReplacementSensor.test.mjs (3138 B)
│   │   ├── openAqStationBackoff.test.mjs (1521 B)
│   │   ├── openAqViewShare.test.mjs (11303 B)
│   │   ├── openai.js (2210 B)
│   │   ├── overpass.js (11493 B)
│   │   ├── overpass.test.mjs (26056 B)
│   │   ├── places.js (512 B)
│   │   ├── radio.js (702 B)
│   │   ├── rail.js (10071 B)
│   │   ├── regional.js (339 B)
│   │   ├── regional.test.mjs (6564 B)
│   │   ├── shipwrecks.js (7830 B)
│   │   ├── shipwrecks.test.mjs (10740 B)
│   │   ├── space.js (248 B)
│   │   ├── tapAddress.js (2811 B)
│   │   ├── tapAddress.test.mjs (3746 B)
│   │   ├── terrain.js (15396 B)
│   │   ├── terrainHeightsBounds.test.mjs (15639 B)
│   │   ├── traffic.js (10592 B)
│   │   ├── transit.js (886 B)
│   │   ├── transitHistory.js (110 B)
│   │   ├── transitHistory.test.mjs (8082 B)
│   │   ├── weather.js (21774 B)
│   │   ├── weather.test.mjs (39415 B)
│   │   ├── wind.js (9049 B)
│   │   └── wind.test.mjs (21502 B)
│   └── standalone/
│       ├── api-not-found.js (508 B)
│       ├── conformance-references.js (2007 B)
│       ├── google-token-unavailable.js (737 B)
│       ├── key-setup-hardening.mjs (8351 B)
│       ├── key-setup.js (15454 B)
│       ├── keySetupHardening.test.mjs (16262 B)
│       ├── unwatched-cache.js (883 B)
│       ├── vite.config.js (2592 B)
│       ├── viteEnv.test.mjs (908 B)
│       └── voiceTools.js (503 B)
├── src/
│   ├── agent/
│   │   ├── worldPacket.js (5555 B)
│   │   └── worldPacket.test.mjs (10234 B)
│   ├── annotations/
│   │   ├── adminOutline.test.mjs (10718 B)
│   │   ├── annotationEngine.js (92224 B)
│   │   ├── annotationEngine.test.mjs (75600 B)
│   │   ├── annotationResolver.js (433 B)
│   │   ├── annotationResolver.test.mjs (28385 B)
│   │   ├── boundaryLabels.test.mjs (6058 B)
│   │   ├── drawMarks.js (7983 B)
│   │   ├── drawMarks.test.mjs (6187 B)
│   │   ├── drawMode.js (11565 B)
│   │   ├── drawMode.test.mjs (13217 B)
│   │   ├── drawTool.js (23110 B)
│   │   ├── drawTool.test.mjs (7921 B)
│   │   ├── drawToolBehaviour.test.mjs (31690 B)
│   │   ├── farMatch.test.mjs (3442 B)
│   │   ├── hybridAnnotationRenderer.js (10767 B)
│   │   ├── hybridAnnotationRenderer.test.mjs (32597 B)
│   │   ├── index.js (788 B)
│   │   ├── outlineIdentity.test.mjs (5057 B)
│   │   ├── outlineRungs.js (14110 B)
│   │   ├── outlineRungs.test.mjs (31832 B)
│   │   ├── outlineRungsFallback.test.mjs (6123 B)
│   │   ├── placeOutline.test.mjs (24973 B)
│   │   ├── regionRing.test.mjs (8959 B)
│   │   ├── resolver.js (108415 B)
│   │   ├── screenAnnotationRenderer.js (37019 B)
│   │   ├── screenAnnotationRenderer.test.mjs (41329 B)
│   │   ├── worldAnnotationRenderer.js (21340 B)
│   │   └── worldAnnotationRenderer.test.mjs (10358 B)
│   ├── app/
│   │   ├── layers/
│   │   │   ├── airQuality.js (572 B)
│   │   │   ├── aisLiveVessels.js (2051 B)
│   │   │   ├── alprCameras.js (1113 B)
│   │   │   ├── bikeshare.js (577 B)
│   │   │   ├── cctv.js (1095 B)
│   │   │   ├── directions.js (1068 B)
│   │   │   ├── droneAirspace.js (479 B)
│   │   │   ├── earthquakeRipples.js (15045 B)
│   │   │   ├── earthquakeRipples.test.mjs (14124 B)
│   │   │   ├── earthquakes.js (1713 B)
│   │   │   ├── firms.js (885 B)
│   │   │   ├── fleetModels.js (1000 B)
│   │   │   ├── flights.js (1523 B)
│   │   │   ├── ghostMaps.js (425 B)
│   │   │   ├── localAdsb.js (1843 B)
│   │   │   ├── militaryAwareness.js (582 B)
│   │   │   ├── militaryFlights.js (1531 B)
│   │   │   ├── militaryInstallations.js (828 B)
│   │   │   ├── overlayHost.js (799 B)
│   │   │   ├── perimeters.js (906 B)
│   │   │   ├── perimeters.test.mjs (3001 B)
│   │   │   ├── radio.js (578 B)
│   │   │   ├── rail.js (2100 B)
│   │   │   ├── recentImagery.js (1060 B)
│   │   │   ├── rocketLaunches.js (572 B)
│   │   │   ├── satellites.js (889 B)
│   │   │   ├── shipwrecks.js (528 B)
│   │   │   ├── streetLevel.js (1515 B)
│   │   │   ├── streetLevel.test.mjs (3444 B)
│   │   │   ├── submarineCables.js (476 B)
│   │   │   ├── traffic.js (501 B)
│   │   │   ├── transit.js (2287 B)
│   │   │   ├── transit.test.mjs (3513 B)
│   │   │   └── wildlifeSightings.js (777 B)
│   │   ├── application.js (5057 B)
│   │   ├── application.test.mjs (37506 B)
│   │   ├── atmosphereCompat.js (7286 B)
│   │   ├── atmosphereCompat.test.mjs (6904 B)
│   │   ├── catalog.js (2131 B)
│   │   ├── catalog.test.mjs (5360 B)
│   │   ├── constructCatalog.js (11834 B)
│   │   ├── constructCatalog.test.mjs (11689 B)
│   │   ├── controls.js (4902 B)
│   │   ├── controls.test.mjs (2609 B)
│   │   ├── data.js (2755 B)
│   │   ├── embed.js (18562 B)
│   │   ├── embed.test.mjs (39100 B)
│   │   ├── embedTerrainTakeover.test.mjs (5487 B)
│   │   ├── errors.js (936 B)
│   │   ├── globeInViewRecovery.js (8217 B)
│   │   ├── globePanelRuntime.js (25507 B)
│   │   ├── globePanelRuntime.test.mjs (2085 B)
│   │   ├── layerPresentation.js (3052 B)
│   │   ├── localGeojsonServices.js (627 B)
│   │   ├── mapLifecycle.test.mjs (1864 B)
│   │   ├── mapStackEvents.js (414 B)
│   │   ├── openingIntro.js (12672 B)
│   │   ├── openingIntro.test.mjs (13651 B)
│   │   ├── operations.js (2222 B)
│   │   ├── operations.test.mjs (8604 B)
│   │   ├── panelRendering.js (2849 B)
│   │   ├── panelRendering.test.mjs (3521 B)
│   │   ├── renderFailureInlineRetry.test.mjs (4298 B)
│   │   ├── scene.js (10252 B)
│   │   ├── scene.test.mjs (6224 B)
│   │   ├── sourceComposition.js (4704 B)
│   │   ├── sourceComposition.test.mjs (9870 B)
│   │   ├── sources.js (1796 B)
│   │   ├── startupCamera.test.mjs (1242 B)
│   │   ├── startupChrome.js (4541 B)
│   │   ├── startupChrome.test.mjs (8413 B)
│   │   ├── stateChannel.js (3294 B)
│   │   ├── stateChannel.test.mjs (3140 B)
│   │   ├── surfaceServices.js (1363 B)
│   │   └── tools.js (15472 B)
│   ├── data/
│   │   ├── fixtures/
│   │   │   ├── README.md (3996 B)
│   │   │   ├── adsb-austin-capture-timed.json (39995 B)
│   │   │   ├── adsb-austin-dump1090-aircraft.json (990 B)
│   │   │   ├── adsb-austin-frames.txt (2842 B)
│   │   │   ├── firms-csv-cases.json (1482 B)
│   │   │   ├── firms-viirs-noaa20-sample.csv (3962 B)
│   │   │   ├── ofm-austin-12-935-1686.pbf (1084 B) [binary]
│   │   │   ├── ofm-austin-14-3743-6745.pbf (3123 B) [binary]
│   │   │   ├── ofm-camp-mabry-12-935-1685.pbf (7493 B) [binary]
│   │   │   ├── ofm-outlines-austin-14-3743-6745.pbf (19128 B) [binary]
│   │   │   ├── ofm-outlines-austin-14-3743-6746.pbf (3247 B) [binary]
│   │   │   ├── osm-alpr-austin-11-467-843.pbf (4369 B) [binary]
│   │   │   ├── photon-moscow-search.json (2407 B)
│   │   │   ├── tomtom-flow-austin-12-935-1686.pbf (22980 B) [binary]
│   │   │   └── traffic-road-access.json (26156 B)
│   │   ├── local_data/
│   │   │   ├── cctv_ground_heights/
│   │   │   │   ├── README.md (1631 B)
│   │   │   │   └── cctv_ground_heights.json (1991265 B)
│   │   │   ├── dams/
│   │   │   │   ├── README.md (1219 B)
│   │   │   │   └── dams.geojsonl (734197 B)
│   │   │   ├── datacenters/
│   │   │   │   ├── README.md (1142 B)
│   │   │   │   └── datacenters.geojsonl (2562509 B)
│   │   │   ├── imaging_sensors/
│   │   │   │   ├── README.md (6829 B)
│   │   │   │   └── imaging_sensors.json (35251 B)
│   │   │   ├── natural_earth/
│   │   │   │   ├── README.md (9213 B)
│   │   │   │   ├── countries.json (945843 B)
│   │   │   │   ├── disputed_areas.json (14504 B)
│   │   │   │   ├── marine.json (633342 B)
│   │   │   │   ├── populated_places.json (229461 B)
│   │   │   │   ├── regions.json (1987099 B)
│   │   │   │   └── states_provinces.json (3648916 B)
│   │   │   ├── neighborhoods/
│   │   │   │   ├── SOURCE.md (2867 B)
│   │   │   │   └── san-francisco.json (222167 B)
│   │   │   ├── osm_military_names/
│   │   │   │   ├── README.md (1295 B)
│   │   │   │   ├── names.json (3856476 B)
│   │   │   │   └── names.sha256 (77 B)
│   │   │   ├── ourairports/
│   │   │   │   ├── README.md (991 B)
│   │   │   │   └── airports.json (548510 B)
│   │   │   ├── owner_flags/
│   │   │   │   ├── README.md (951 B)
│   │   │   │   └── owner_flags.png (15621 B) [binary]
│   │   │   ├── sky/
│   │   │   │   ├── README.md (2132 B)
│   │   │   │   ├── bright_stars.json (234501 B)
│   │   │   │   ├── milkyway_nx.webp (4638 B) [binary]
│   │   │   │   ├── milkyway_ny.webp (19124 B) [binary]
│   │   │   │   ├── milkyway_nz.webp (15880 B) [binary]
│   │   │   │   ├── milkyway_px.webp (3434 B) [binary]
│   │   │   │   ├── milkyway_py.webp (10138 B) [binary]
│   │   │   │   └── milkyway_pz.webp (8264 B) [binary]
│   │   │   ├── telegeography_submarine_cables/
│   │   │   │   ├── README.md (1460 B)
│   │   │   │   ├── cable-geo.json (728308 B)
│   │   │   │   ├── landing-point-geo.json (359269 B)
│   │   │   │   └── source.json (1113 B)
│   │   │   ├── ucs_satellites/
│   │   │   │   ├── README.md (2667 B)
│   │   │   │   └── ucs_satellites.json (86416 B)
│   │   │   ├── us_census_counties/
│   │   │   │   ├── README.md (2393 B)
│   │   │   │   └── counties.json (1541464 B)
│   │   │   ├── us_census_places/
│   │   │   │   ├── AK.json (289585 B)
│   │   │   │   ├── AL.json (420232 B)
│   │   │   │   ├── AR.json (215048 B)
│   │   │   │   ├── AS.json (15653 B)
│   │   │   │   ├── AZ.json (220086 B)
│   │   │   │   ├── CA.json (692025 B)
│   │   │   │   ├── CO.json (216273 B)
│   │   │   │   ├── CT.json (62967 B)
│   │   │   │   ├── DC.json (477 B)
│   │   │   │   ├── DE.json (28733 B)
│   │   │   │   ├── FL.json (451112 B)
│   │   │   │   ├── GA.json (374016 B)
│   │   │   │   ├── GU.json (12787 B)
│   │   │   │   ├── HI.json (56680 B)
│   │   │   │   ├── IA.json (222816 B)
│   │   │   │   ├── ID.json (89215 B)
│   │   │   │   ├── IL.json (552887 B)
│   │   │   │   ├── IN.json (272008 B)
│   │   │   │   ├── KS.json (183286 B)
│   │   │   │   ├── KY.json (238283 B)
│   │   │   │   ├── LA.json (183216 B)
│   │   │   │   ├── MA.json (79997 B)
│   │   │   │   ├── MD.json (193782 B)
│   │   │   │   ├── ME.json (52300 B)
│   │   │   │   ├── MI.json (192298 B)
│   │   │   │   ├── MN.json (237436 B)
│   │   │   │   ├── MO.json (322415 B)
│   │   │   │   ├── MP.json (27701 B)
│   │   │   │   ├── MS.json (125575 B)
│   │   │   │   ├── MT.json (169218 B)
│   │   │   │   ├── NC.json (495539 B)
│   │   │   │   ├── ND.json (79786 B)
│   │   │   │   ├── NE.json (131511 B)
│   │   │   │   ├── NH.json (31149 B)
│   │   │   │   ├── NJ.json (184996 B)
│   │   │   │   ├── NM.json (187485 B)
│   │   │   │   ├── NV.json (61430 B)
│   │   │   │   ├── NY.json (354302 B)
│   │   │   │   ├── OH.json (431094 B)
│   │   │   │   ├── OK.json (281092 B)
│   │   │   │   ├── OR.json (165097 B)
│   │   │   │   ├── PA.json (465165 B)
│   │   │   │   ├── PR.json (75749 B)
│   │   │   │   ├── README.md (2733 B)
│   │   │   │   ├── RI.json (13033 B)
│   │   │   │   ├── SC.json (299504 B)
│   │   │   │   ├── SD.json (110769 B)
│   │   │   │   ├── TN.json (324683 B)
│   │   │   │   ├── TX.json (893385 B)
│   │   │   │   ├── UT.json (134616 B)
│   │   │   │   ├── VA.json (233487 B)
│   │   │   │   ├── VI.json (2824 B)
│   │   │   │   ├── VT.json (48334 B)
│   │   │   │   ├── WA.json (235588 B)
│   │   │   │   ├── WI.json (293769 B)
│   │   │   │   ├── WV.json (142243 B)
│   │   │   │   ├── WY.json (75469 B)
│   │   │   │   ├── files.js (3022 B)
│   │   │   │   └── index.json (9836 B)
│   │   │   ├── wikidata_cities/
│   │   │   │   ├── README.md (2585 B)
│   │   │   │   └── cities.json (1643287 B)
│   │   │   ├── wikidata_places/
│   │   │   │   ├── -10_-40.json (66 B)
│   │   │   │   ├── -10_-70.json (117 B)
│   │   │   │   ├── -10_-75.json (489 B)
│   │   │   │   ├── -10_-80.json (9152 B)
│   │   │   │   ├── -10_-85.json (412 B)
│   │   │   │   ├── -10_10.json (62 B)
│   │   │   │   ├── -10_105.json (1948 B)
│   │   │   │   ├── -10_110.json (353 B)
│   │   │   │   ├── -10_115.json (348 B)
│   │   │   │   ├── -10_120.json (262 B)
│   │   │   │   ├── -10_125.json (767 B)
│   │   │   │   ├── -10_140.json (98 B)
│   │   │   │   ├── -10_145.json (155 B)
│   │   │   │   ├── -10_155.json (152 B)
│   │   │   │   ├── -10_160.json (117 B)
│   │   │   │   ├── -10_175.json (58 B)
│   │   │   │   ├── -10_25.json (101 B)
│   │   │   │   ├── -10_30.json (517 B)
│   │   │   │   ├── -10_35.json (302 B)
│   │   │   │   ├── -15_-175.json (656 B)
│   │   │   │   ├── -15_-180.json (60 B)
│   │   │   │   ├── -15_-40.json (143 B)
│   │   │   │   ├── -15_-50.json (61 B)
│   │   │   │   ├── -15_-65.json (288 B)
│   │   │   │   ├── -15_-70.json (1004 B)
│   │   │   │   ├── -15_-75.json (5237 B)
│   │   │   │   ├── -15_-80.json (4771 B)
│   │   │   │   ├── -15_105.json (67 B)
│   │   │   │   ├── -15_125.json (57 B)
│   │   │   │   ├── -15_130.json (2779 B)
│   │   │   │   ├── -15_135.json (165 B)
│   │   │   │   ├── -15_140.json (265 B)
│   │   │   │   ├── -15_165.json (55 B)
│   │   │   │   ├── -15_20.json (254 B)
│   │   │   │   ├── -15_25.json (350 B)
│   │   │   │   ├── -15_30.json (404 B)
│   │   │   │   ├── -15_35.json (157 B)
│   │   │   │   ├── -15_40.json (4014 B)
│   │   │   │   ├── -15_45.json (109 B)
│   │   │   │   ├── -20_-10.json (59 B)
│   │   │   │   ├── -20_-155.json (161 B)
│   │   │   │   ├── -20_-175.json (109 B)
│   │   │   │   ├── -20_-40.json (61 B)
│   │   │   │   ├── -20_-45.json (772 B)
│   │   │   │   ├── -20_-50.json (179 B)
│   │   │   │   ├── -20_-60.json (120 B)
│   │   │   │   ├── -20_-65.json (2812 B)
│   │   │   │   ├── -20_-70.json (3054 B)
│   │   │   │   ├── -20_-75.json (1917 B)
│   │   │   │   ├── -20_10.json (247 B)
│   │   │   │   ├── -20_120.json (320 B)
│   │   │   │   ├── -20_125.json (170 B)
│   │   │   │   ├── -20_130.json (63 B)
│   │   │   │   ├── -20_135.json (218 B)
│   │   │   │   ├── -20_140.json (113 B)
│   │   │   │   ├── -20_145.json (5732 B)
│   │   │   │   ├── -20_15.json (491 B)
│   │   │   │   ├── -20_165.json (256 B)
│   │   │   │   ├── -20_175.json (293 B)
│   │   │   │   ├── -20_20.json (347 B)
│   │   │   │   ├── -20_25.json (352 B)
│   │   │   │   ├── -20_30.json (255 B)
│   │   │   │   ├── -20_35.json (106 B)
│   │   │   │   ├── -20_55.json (65 B)
│   │   │   │   ├── -20_60.json (123 B)
│   │   │   │   ├── -25_-160.json (59 B)
│   │   │   │   ├── -25_-175.json (61 B)
│   │   │   │   ├── -25_-180.json (108 B)
│   │   │   │   ├── -25_-45.json (630 B)
│   │   │   │   ├── -25_-50.json (1238 B)
│   │   │   │   ├── -25_-55.json (373 B)
│   │   │   │   ├── -25_-60.json (732 B)
│   │   │   │   ├── -25_-65.json (872 B)
│   │   │   │   ├── -25_-70.json (1041 B)
│   │   │   │   ├── -25_-75.json (59 B)
│   │   │   │   ├── -25_10.json (203 B)
│   │   │   │   ├── -25_110.json (213 B)
│   │   │   │   ├── -25_115.json (678 B)
│   │   │   │   ├── -25_120.json (63 B)
│   │   │   │   ├── -25_130.json (419 B)
│   │   │   │   ├── -25_135.json (416 B)
│   │   │   │   ├── -25_140.json (161 B)
│   │   │   │   ├── -25_145.json (2612 B)
│   │   │   │   ├── -25_15.json (709 B)
│   │   │   │   ├── -25_150.json (3721 B)
│   │   │   │   ├── -25_20.json (203 B)
│   │   │   │   ├── -25_25.json (787 B)
│   │   │   │   ├── -25_30.json (257 B)
│   │   │   │   ├── -25_55.json (773 B)
│   │   │   │   ├── -30_-110.json (62 B)
│   │   │   │   ├── -30_-55.json (1531 B)
│   │   │   │   ├── -30_-60.json (3382 B)
│   │   │   │   ├── -30_-65.json (2532 B)
│   │   │   │   ├── -30_-70.json (2303 B)
│   │   │   │   ├── -30_-75.json (317 B)
│   │   │   │   ├── -30_110.json (1041 B)
│   │   │   │   ├── -30_130.json (63 B)
│   │   │   │   ├── -30_135.json (75 B)
│   │   │   │   ├── -30_145.json (407 B)
│   │   │   │   ├── -30_15.json (293 B)
│   │   │   │   ├── -30_150.json (31602 B)
│   │   │   │   ├── -30_20.json (101 B)
│   │   │   │   ├── -30_25.json (669 B)
│   │   │   │   ├── -30_30.json (400 B)
│   │   │   │   ├── -35_-55.json (1997 B)
│   │   │   │   ├── -35_-60.json (8107 B)
│   │   │   │   ├── -35_-65.json (5081 B)
│   │   │   │   ├── -35_-70.json (632 B)
│   │   │   │   ├── -35_-75.json (1615 B)
│   │   │   │   ├── -35_115.json (18052 B)
│   │   │   │   ├── -35_120.json (852 B)
│   │   │   │   ├── -35_130.json (108 B)
│   │   │   │   ├── -35_135.json (16346 B)
│   │   │   │   ├── -35_140.json (842 B)
│   │   │   │   ├── -35_145.json (2996 B)
│   │   │   │   ├── -35_15.json (1597 B)
│   │   │   │   ├── -35_150.json (49700 B)
│   │   │   │   ├── -35_170.json (63 B)
│   │   │   │   ├── -35_20.json (362 B)
│   │   │   │   ├── -35_25.json (56 B)
│   │   │   │   ├── -40_-60.json (596 B)
│   │   │   │   ├── -40_-65.json (1796 B)
│   │   │   │   ├── -40_-70.json (586 B)
│   │   │   │   ├── -40_-75.json (2118 B)
│   │   │   │   ├── -40_115.json (473 B)
│   │   │   │   ├── -40_135.json (4772 B)
│   │   │   │   ├── -40_140.json (14874 B)
│   │   │   │   ├── -40_145.json (23166 B)
│   │   │   │   ├── -40_150.json (1474 B)
│   │   │   │   ├── -40_170.json (2543 B)
│   │   │   │   ├── -40_175.json (2600 B)
│   │   │   │   ├── -45_-65.json (63 B)
│   │   │   │   ├── -45_-70.json (390 B)
│   │   │   │   ├── -45_-75.json (1188 B)
│   │   │   │   ├── -45_145.json (6622 B)
│   │   │   │   ├── -45_165.json (217 B)
│   │   │   │   ├── -45_170.json (2144 B)
│   │   │   │   ├── -45_175.json (854 B)
│   │   │   │   ├── -50_-70.json (78 B)
│   │   │   │   ├── -50_-75.json (547 B)
│   │   │   │   ├── -50_165.json (604 B)
│   │   │   │   ├── -50_170.json (366 B)
│   │   │   │   ├── -55_-60.json (57 B)
│   │   │   │   ├── -55_-70.json (173 B)
│   │   │   │   ├── -55_-75.json (111 B)
│   │   │   │   ├── -5_-40.json (66 B)
│   │   │   │   ├── -5_-50.json (57 B)
│   │   │   │   ├── -5_-60.json (63 B)
│   │   │   │   ├── -5_-70.json (126 B)
│   │   │   │   ├── -5_-75.json (386 B)
│   │   │   │   ├── -5_-80.json (2763 B)
│   │   │   │   ├── -5_-85.json (1308 B)
│   │   │   │   ├── -5_-90.json (74 B)
│   │   │   │   ├── -5_-95.json (121 B)
│   │   │   │   ├── -5_10.json (983 B)
│   │   │   │   ├── -5_100.json (212 B)
│   │   │   │   ├── -5_120.json (112 B)
│   │   │   │   ├── -5_125.json (63 B)
│   │   │   │   ├── -5_140.json (57 B)
│   │   │   │   ├── -5_15.json (107 B)
│   │   │   │   ├── -5_150.json (57 B)
│   │   │   │   ├── -5_25.json (869 B)
│   │   │   │   ├── -5_30.json (1054 B)
│   │   │   │   ├── -5_35.json (949 B)
│   │   │   │   ├── -5_40.json (94 B)
│   │   │   │   ├── -5_5.json (116 B)
│   │   │   │   ├── 0_-10.json (108 B)
│   │   │   │   ├── 0_-160.json (107 B)
│   │   │   │   ├── 0_-55.json (301 B)
│   │   │   │   ├── 0_-60.json (150 B)
│   │   │   │   ├── 0_-65.json (157 B)
│   │   │   │   ├── 0_-70.json (76 B)
│   │   │   │   ├── 0_-75.json (108 B)
│   │   │   │   ├── 0_-80.json (587 B)
│   │   │   │   ├── 0_-85.json (57 B)
│   │   │   │   ├── 0_10.json (714 B)
│   │   │   │   ├── 0_100.json (315 B)
│   │   │   │   ├── 0_110.json (6568 B)
│   │   │   │   ├── 0_115.json (726 B)
│   │   │   │   ├── 0_125.json (58 B)
│   │   │   │   ├── 0_15.json (469 B)
│   │   │   │   ├── 0_170.json (340 B)
│   │   │   │   ├── 0_20.json (101 B)
│   │   │   │   ├── 0_30.json (617 B)
│   │   │   │   ├── 0_35.json (151 B)
│   │   │   │   ├── 0_40.json (149 B)
│   │   │   │   ├── 0_5.json (525 B)
│   │   │   │   ├── 0_70.json (156 B)
│   │   │   │   ├── 0_95.json (109 B)
│   │   │   │   ├── 10_-10.json (396 B)
│   │   │   │   ├── 10_-15.json (1305 B)
│   │   │   │   ├── 10_-20.json (1334 B)
│   │   │   │   ├── 10_-25.json (218 B)
│   │   │   │   ├── 10_-5.json (662 B)
│   │   │   │   ├── 10_-60.json (210 B)
│   │   │   │   ├── 10_-65.json (1904 B)
│   │   │   │   ├── 10_-70.json (732 B)
│   │   │   │   ├── 10_-75.json (264 B)
│   │   │   │   ├── 10_-80.json (66 B)
│   │   │   │   ├── 10_-85.json (1360 B)
│   │   │   │   ├── 10_-90.json (28194 B)
│   │   │   │   ├── 10_-95.json (732 B)
│   │   │   │   ├── 10_0.json (21702 B)
│   │   │   │   ├── 10_10.json (1410 B)
│   │   │   │   ├── 10_100.json (1501 B)
│   │   │   │   ├── 10_105.json (113 B)
│   │   │   │   ├── 10_115.json (1997 B)
│   │   │   │   ├── 10_120.json (26633 B)
│   │   │   │   ├── 10_125.json (1501 B)
│   │   │   │   ├── 10_140.json (916 B)
│   │   │   │   ├── 10_15.json (101 B)
│   │   │   │   ├── 10_20.json (98 B)
│   │   │   │   ├── 10_35.json (617 B)
│   │   │   │   ├── 10_40.json (46821 B)
│   │   │   │   ├── 10_45.json (2607 B)
│   │   │   │   ├── 10_5.json (18892 B)
│   │   │   │   ├── 10_50.json (107 B)
│   │   │   │   ├── 10_70.json (102 B)
│   │   │   │   ├── 10_75.json (140075 B)
│   │   │   │   ├── 10_80.json (8647 B)
│   │   │   │   ├── 10_90.json (59 B)
│   │   │   │   ├── 10_95.json (221 B)
│   │   │   │   ├── 15_-100.json (211897 B)
│   │   │   │   ├── 15_-105.json (42266 B)
│   │   │   │   ├── 15_-110.json (299 B)
│   │   │   │   ├── 15_-15.json (377 B)
│   │   │   │   ├── 15_-155.json (295 B)
│   │   │   │   ├── 15_-160.json (1294 B)
│   │   │   │   ├── 15_-25.json (920 B)
│   │   │   │   ├── 15_-30.json (164 B)
│   │   │   │   ├── 15_-5.json (55 B)
│   │   │   │   ├── 15_-65.json (1159 B)
│   │   │   │   ├── 15_-70.json (11204 B)
│   │   │   │   ├── 15_-75.json (59 B)
│   │   │   │   ├── 15_-80.json (518 B)
│   │   │   │   ├── 15_-85.json (310 B)
│   │   │   │   ├── 15_-90.json (10524 B)
│   │   │   │   ├── 15_-95.json (43389 B)
│   │   │   │   ├── 15_0.json (1138 B)
│   │   │   │   ├── 15_10.json (55 B)
│   │   │   │   ├── 15_100.json (740 B)
│   │   │   │   ├── 15_105.json (1075 B)
│   │   │   │   ├── 15_110.json (1064 B)
│   │   │   │   ├── 15_115.json (2132 B)
│   │   │   │   ├── 15_120.json (5180 B)
│   │   │   │   ├── 15_145.json (53 B)
│   │   │   │   ├── 15_35.json (379 B)
│   │   │   │   ├── 15_40.json (30969 B)
│   │   │   │   ├── 15_45.json (1466 B)
│   │   │   │   ├── 15_5.json (2018 B)
│   │   │   │   ├── 15_50.json (744 B)
│   │   │   │   ├── 15_55.json (56 B)
│   │   │   │   ├── 15_70.json (688 B)
│   │   │   │   ├── 15_75.json (111902 B)
│   │   │   │   ├── 15_80.json (249132 B)
│   │   │   │   ├── 15_95.json (520 B)
│   │   │   │   ├── 20_-100.json (49181 B)
│   │   │   │   ├── 20_-105.json (68952 B)
│   │   │   │   ├── 20_-110.json (10600 B)
│   │   │   │   ├── 20_-115.json (469 B)
│   │   │   │   ├── 20_-15.json (322 B)
│   │   │   │   ├── 20_-160.json (4131 B)
│   │   │   │   ├── 20_-20.json (206 B)
│   │   │   │   ├── 20_-5.json (60 B)
│   │   │   │   ├── 20_-75.json (252 B)
│   │   │   │   ├── 20_-80.json (824 B)
│   │   │   │   ├── 20_-85.json (543 B)
│   │   │   │   ├── 20_-90.json (11018 B)
│   │   │   │   ├── 20_-95.json (1448 B)
│   │   │   │   ├── 20_0.json (62 B)
│   │   │   │   ├── 20_10.json (54 B)
│   │   │   │   ├── 20_100.json (2945 B)
│   │   │   │   ├── 20_105.json (294 B)
│   │   │   │   ├── 20_110.json (4707 B)
│   │   │   │   ├── 20_115.json (7167 B)
│   │   │   │   ├── 20_120.json (272242 B)
│   │   │   │   ├── 20_15.json (55 B)
│   │   │   │   ├── 20_30.json (163 B)
│   │   │   │   ├── 20_35.json (260 B)
│   │   │   │   ├── 20_40.json (213 B)
│   │   │   │   ├── 20_45.json (148 B)
│   │   │   │   ├── 20_5.json (57 B)
│   │   │   │   ├── 20_55.json (111 B)
│   │   │   │   ├── 20_65.json (153 B)
│   │   │   │   ├── 20_70.json (773 B)
│   │   │   │   ├── 20_75.json (513 B)
│   │   │   │   ├── 20_80.json (299 B)
│   │   │   │   ├── 20_85.json (721069 B)
│   │   │   │   ├── 20_90.json (1177 B)
│   │   │   │   ├── 20_95.json (1124 B)
│   │   │   │   ├── 25_-10.json (3688 B)
│   │   │   │   ├── 25_-100.json (14103 B)
│   │   │   │   ├── 25_-105.json (9801 B)
│   │   │   │   ├── 25_-110.json (14343 B)
│   │   │   │   ├── 25_-115.json (2978 B)
│   │   │   │   ├── 25_-120.json (60 B)
│   │   │   │   ├── 25_-15.json (2418 B)
│   │   │   │   ├── 25_-20.json (3337 B)
│   │   │   │   ├── 25_-5.json (815 B)
│   │   │   │   ├── 25_-80.json (286 B)
│   │   │   │   ├── 25_-85.json (29837 B)
│   │   │   │   ├── 25_-90.json (460 B)
│   │   │   │   ├── 25_-95.json (6061 B)
│   │   │   │   ├── 25_0.json (607 B)
│   │   │   │   ├── 25_10.json (65 B)
│   │   │   │   ├── 25_100.json (2927 B)
│   │   │   │   ├── 25_105.json (10303 B)
│   │   │   │   ├── 25_110.json (1631 B)
│   │   │   │   ├── 25_115.json (2418 B)
│   │   │   │   ├── 25_120.json (72969 B)
│   │   │   │   ├── 25_125.json (1146 B)
│   │   │   │   ├── 25_130.json (68 B)
│   │   │   │   ├── 25_140.json (69 B)
│   │   │   │   ├── 25_25.json (721 B)
│   │   │   │   ├── 25_30.json (2143 B)
│   │   │   │   ├── 25_35.json (162 B)
│   │   │   │   ├── 25_40.json (597 B)
│   │   │   │   ├── 25_45.json (715 B)
│   │   │   │   ├── 25_50.json (12049 B)
│   │   │   │   ├── 25_55.json (8577 B)
│   │   │   │   ├── 25_60.json (2688 B)
│   │   │   │   ├── 25_65.json (332 B)
│   │   │   │   ├── 25_70.json (1442 B)
│   │   │   │   ├── 25_75.json (2922 B)
│   │   │   │   ├── 25_80.json (12982 B)
│   │   │   │   ├── 25_85.json (197254 B)
│   │   │   │   ├── 25_90.json (332 B)
│   │   │   │   ├── 25_95.json (1091 B)
│   │   │   │   ├── 30_-10.json (31381 B)
│   │   │   │   ├── 30_-100.json (19804 B)
│   │   │   │   ├── 30_-105.json (3877 B)
│   │   │   │   ├── 30_-110.json (5645 B)
│   │   │   │   ├── 30_-115.json (7085 B)
│   │   │   │   ├── 30_-120.json (15345 B)
│   │   │   │   ├── 30_-125.json (427 B)
│   │   │   │   ├── 30_-20.json (172 B)
│   │   │   │   ├── 30_-5.json (9812 B)
│   │   │   │   ├── 30_-65.json (58 B)
│   │   │   │   ├── 30_-80.json (5396 B)
│   │   │   │   ├── 30_-85.json (23793 B)
│   │   │   │   ├── 30_-90.json (22167 B)
│   │   │   │   ├── 30_-95.json (17800 B)
│   │   │   │   ├── 30_10.json (249 B)
│   │   │   │   ├── 30_100.json (4612 B)
│   │   │   │   ├── 30_105.json (17556 B)
│   │   │   │   ├── 30_110.json (1124 B)
│   │   │   │   ├── 30_120.json (329 B)
│   │   │   │   ├── 30_125.json (1847 B)
│   │   │   │   ├── 30_130.json (19718 B)
│   │   │   │   ├── 30_135.json (4022 B)
│   │   │   │   ├── 30_15.json (151 B)
│   │   │   │   ├── 30_25.json (217 B)
│   │   │   │   ├── 30_30.json (16910 B)
│   │   │   │   ├── 30_35.json (25089 B)
│   │   │   │   ├── 30_40.json (487 B)
│   │   │   │   ├── 30_45.json (15413 B)
│   │   │   │   ├── 30_50.json (17305 B)
│   │   │   │   ├── 30_55.json (5075 B)
│   │   │   │   ├── 30_60.json (2030 B)
│   │   │   │   ├── 30_65.json (57 B)
│   │   │   │   ├── 30_70.json (4825 B)
│   │   │   │   ├── 30_75.json (4140 B)
│   │   │   │   ├── 30_90.json (63 B)
│   │   │   │   ├── 30_95.json (653 B)
│   │   │   │   ├── 35_-10.json (19043 B)
│   │   │   │   ├── 35_-100.json (20243 B)
│   │   │   │   ├── 35_-105.json (7580 B)
│   │   │   │   ├── 35_-110.json (9505 B)
│   │   │   │   ├── 35_-115.json (4128 B)
│   │   │   │   ├── 35_-120.json (6617 B)
│   │   │   │   ├── 35_-125.json (19891 B)
│   │   │   │   ├── 35_-30.json (302 B)
│   │   │   │   ├── 35_-5.json (50218 B)
│   │   │   │   ├── 35_-75.json (4929 B)
│   │   │   │   ├── 35_-80.json (58829 B)
│   │   │   │   ├── 35_-85.json (63051 B)
│   │   │   │   ├── 35_-90.json (60412 B)
│   │   │   │   ├── 35_-95.json (55701 B)
│   │   │   │   ├── 35_0.json (8601 B)
│   │   │   │   ├── 35_10.json (4805 B)
│   │   │   │   ├── 35_100.json (8261 B)
│   │   │   │   ├── 35_105.json (10198 B)
│   │   │   │   ├── 35_110.json (15047 B)
│   │   │   │   ├── 35_115.json (906 B)
│   │   │   │   ├── 35_125.json (987 B)
│   │   │   │   ├── 35_130.json (1123 B)
│   │   │   │   ├── 35_135.json (14042 B)
│   │   │   │   ├── 35_140.json (6664 B)
│   │   │   │   ├── 35_15.json (1664 B)
│   │   │   │   ├── 35_20.json (26341 B)
│   │   │   │   ├── 35_25.json (68769 B)
│   │   │   │   ├── 35_30.json (63640 B)
│   │   │   │   ├── 35_35.json (66237 B)
│   │   │   │   ├── 35_40.json (40907 B)
│   │   │   │   ├── 35_45.json (35861 B)
│   │   │   │   ├── 35_5.json (1764 B)
│   │   │   │   ├── 35_50.json (20507 B)
│   │   │   │   ├── 35_55.json (13039 B)
│   │   │   │   ├── 35_60.json (2935 B)
│   │   │   │   ├── 35_65.json (5629 B)
│   │   │   │   ├── 35_70.json (1343 B)
│   │   │   │   ├── 35_75.json (1162 B)
│   │   │   │   ├── 35_80.json (264 B)
│   │   │   │   ├── 35_85.json (403 B)
│   │   │   │   ├── 35_90.json (280 B)
│   │   │   │   ├── 35_95.json (1872 B)
│   │   │   │   ├── 40_-10.json (10293 B)
│   │   │   │   ├── 40_-100.json (14300 B)
│   │   │   │   ├── 40_-105.json (3924 B)
│   │   │   │   ├── 40_-110.json (2308 B)
│   │   │   │   ├── 40_-115.json (6343 B)
│   │   │   │   ├── 40_-120.json (1623 B)
│   │   │   │   ├── 40_-125.json (7317 B)
│   │   │   │   ├── 40_-5.json (30832 B)
│   │   │   │   ├── 40_-65.json (157 B)
│   │   │   │   ├── 40_-70.json (7194 B)
│   │   │   │   ├── 40_-75.json (100143 B)
│   │   │   │   ├── 40_-80.json (97199 B)
│   │   │   │   ├── 40_-85.json (103183 B)
│   │   │   │   ├── 40_-90.json (107185 B)
│   │   │   │   ├── 40_-95.json (52726 B)
│   │   │   │   ├── 40_0.json (35022 B)
│   │   │   │   ├── 40_10.json (13038 B)
│   │   │   │   ├── 40_100.json (59 B)
│   │   │   │   ├── 40_105.json (111 B)
│   │   │   │   ├── 40_110.json (1452 B)
│   │   │   │   ├── 40_115.json (3873 B)
│   │   │   │   ├── 40_120.json (70 B)
│   │   │   │   ├── 40_130.json (4994 B)
│   │   │   │   ├── 40_135.json (664 B)
│   │   │   │   ├── 40_140.json (7759 B)
│   │   │   │   ├── 40_145.json (513 B)
│   │   │   │   ├── 40_15.json (26618 B)
│   │   │   │   ├── 40_20.json (67542 B)
│   │   │   │   ├── 40_25.json (88967 B)
│   │   │   │   ├── 40_30.json (26168 B)
│   │   │   │   ├── 40_35.json (28500 B)
│   │   │   │   ├── 40_40.json (77345 B)
│   │   │   │   ├── 40_45.json (84793 B)
│   │   │   │   ├── 40_5.json (4760 B)
│   │   │   │   ├── 40_50.json (1527 B)
│   │   │   │   ├── 40_55.json (501 B)
│   │   │   │   ├── 40_60.json (1077 B)
│   │   │   │   ├── 40_65.json (21705 B)
│   │   │   │   ├── 40_70.json (11636 B)
│   │   │   │   ├── 40_75.json (15104 B)
│   │   │   │   ├── 40_80.json (4221 B)
│   │   │   │   ├── 40_85.json (3858 B)
│   │   │   │   ├── 40_90.json (1271 B)
│   │   │   │   ├── 40_95.json (1237 B)
│   │   │   │   ├── 45_-10.json (110 B)
│   │   │   │   ├── 45_-100.json (6230 B)
│   │   │   │   ├── 45_-105.json (1980 B)
│   │   │   │   ├── 45_-110.json (1205 B)
│   │   │   │   ├── 45_-115.json (4137 B)
│   │   │   │   ├── 45_-120.json (5163 B)
│   │   │   │   ├── 45_-125.json (19045 B)
│   │   │   │   ├── 45_-130.json (63 B)
│   │   │   │   ├── 45_-5.json (2309 B)
│   │   │   │   ├── 45_-55.json (405 B)
│   │   │   │   ├── 45_-60.json (339 B)
│   │   │   │   ├── 45_-65.json (922 B)
│   │   │   │   ├── 45_-70.json (5333 B)
│   │   │   │   ├── 45_-75.json (23967 B)
│   │   │   │   ├── 45_-80.json (3517 B)
│   │   │   │   ├── 45_-85.json (3303 B)
│   │   │   │   ├── 45_-90.json (8416 B)
│   │   │   │   ├── 45_-95.json (19276 B)
│   │   │   │   ├── 45_0.json (1151 B)
│   │   │   │   ├── 45_10.json (104257 B)
│   │   │   │   ├── 45_100.json (59 B)
│   │   │   │   ├── 45_105.json (105 B)
│   │   │   │   ├── 45_110.json (108 B)
│   │   │   │   ├── 45_115.json (215 B)
│   │   │   │   ├── 45_120.json (185 B)
│   │   │   │   ├── 45_125.json (826 B)
│   │   │   │   ├── 45_130.json (4157 B)
│   │   │   │   ├── 45_135.json (2419 B)
│   │   │   │   ├── 45_140.json (2200 B)
│   │   │   │   ├── 45_145.json (244 B)
│   │   │   │   ├── 45_15.json (135226 B)
│   │   │   │   ├── 45_20.json (120547 B)
│   │   │   │   ├── 45_25.json (115447 B)
│   │   │   │   ├── 45_30.json (39981 B)
│   │   │   │   ├── 45_35.json (35692 B)
│   │   │   │   ├── 45_40.json (22333 B)
│   │   │   │   ├── 45_45.json (11422 B)
│   │   │   │   ├── 45_5.json (53581 B)
│   │   │   │   ├── 45_50.json (3991 B)
│   │   │   │   ├── 45_55.json (1471 B)
│   │   │   │   ├── 45_60.json (2372 B)
│   │   │   │   ├── 45_65.json (521 B)
│   │   │   │   ├── 45_70.json (2063 B)
│   │   │   │   ├── 45_75.json (2415 B)
│   │   │   │   ├── 45_80.json (6219 B)
│   │   │   │   ├── 45_85.json (2099 B)
│   │   │   │   ├── 45_90.json (154 B)
│   │   │   │   ├── 50_-10.json (11835 B)
│   │   │   │   ├── 50_-100.json (297 B)
│   │   │   │   ├── 50_-105.json (769 B)
│   │   │   │   ├── 50_-110.json (682 B)
│   │   │   │   ├── 50_-115.json (6035 B)
│   │   │   │   ├── 50_-120.json (887 B)
│   │   │   │   ├── 50_-125.json (268 B)
│   │   │   │   ├── 50_-130.json (165 B)
│   │   │   │   ├── 50_-135.json (67 B)
│   │   │   │   ├── 50_-15.json (59 B)
│   │   │   │   ├── 50_-170.json (105 B)
│   │   │   │   ├── 50_-5.json (201119 B)
│   │   │   │   ├── 50_-60.json (64 B)
│   │   │   │   ├── 50_-65.json (133 B)
│   │   │   │   ├── 50_-70.json (259 B)
│   │   │   │   ├── 50_-75.json (61 B)
│   │   │   │   ├── 50_-85.json (128 B)
│   │   │   │   ├── 50_-95.json (110 B)
│   │   │   │   ├── 50_0.json (56365 B)
│   │   │   │   ├── 50_10.json (76106 B)
│   │   │   │   ├── 50_100.json (6411 B)
│   │   │   │   ├── 50_105.json (13702 B)
│   │   │   │   ├── 50_110.json (4384 B)
│   │   │   │   ├── 50_115.json (1843 B)
│   │   │   │   ├── 50_120.json (531 B)
│   │   │   │   ├── 50_125.json (3503 B)
│   │   │   │   ├── 50_130.json (822 B)
│   │   │   │   ├── 50_135.json (1262 B)
│   │   │   │   ├── 50_140.json (795 B)
│   │   │   │   ├── 50_15.json (91183 B)
│   │   │   │   ├── 50_155.json (678 B)
│   │   │   │   ├── 50_20.json (64376 B)
│   │   │   │   ├── 50_25.json (24126 B)
│   │   │   │   ├── 50_30.json (23961 B)
│   │   │   │   ├── 50_35.json (44451 B)
│   │   │   │   ├── 50_40.json (23614 B)
│   │   │   │   ├── 50_45.json (20931 B)
│   │   │   │   ├── 50_5.json (50665 B)
│   │   │   │   ├── 50_50.json (14075 B)
│   │   │   │   ├── 50_55.json (16474 B)
│   │   │   │   ├── 50_60.json (9270 B)
│   │   │   │   ├── 50_65.json (6065 B)
│   │   │   │   ├── 50_70.json (7329 B)
│   │   │   │   ├── 50_75.json (7319 B)
│   │   │   │   ├── 50_80.json (25330 B)
│   │   │   │   ├── 50_85.json (10516 B)
│   │   │   │   ├── 50_90.json (5152 B)
│   │   │   │   ├── 50_95.json (924 B)
│   │   │   │   ├── 55_-10.json (1592 B)
│   │   │   │   ├── 55_-100.json (60 B)
│   │   │   │   ├── 55_-110.json (111 B)
│   │   │   │   ├── 55_-115.json (323 B)
│   │   │   │   ├── 55_-120.json (1376 B)
│   │   │   │   ├── 55_-125.json (118 B)
│   │   │   │   ├── 55_-135.json (257 B)
│   │   │   │   ├── 55_-140.json (150 B)
│   │   │   │   ├── 55_-155.json (370 B)
│   │   │   │   ├── 55_-160.json (60 B)
│   │   │   │   ├── 55_-5.json (25609 B)
│   │   │   │   ├── 55_-65.json (56 B)
│   │   │   │   ├── 55_10.json (23998 B)
│   │   │   │   ├── 55_100.json (1265 B)
│   │   │   │   ├── 55_105.json (599 B)
│   │   │   │   ├── 55_110.json (1183 B)
│   │   │   │   ├── 55_115.json (275 B)
│   │   │   │   ├── 55_120.json (460 B)
│   │   │   │   ├── 55_125.json (540 B)
│   │   │   │   ├── 55_135.json (102 B)
│   │   │   │   ├── 55_140.json (154 B)
│   │   │   │   ├── 55_15.json (13468 B)
│   │   │   │   ├── 55_150.json (191 B)
│   │   │   │   ├── 55_155.json (321 B)
│   │   │   │   ├── 55_160.json (252 B)
│   │   │   │   ├── 55_165.json (78 B)
│   │   │   │   ├── 55_20.json (10864 B)
│   │   │   │   ├── 55_25.json (15428 B)
│   │   │   │   ├── 55_30.json (14625 B)
│   │   │   │   ├── 55_35.json (31470 B)
│   │   │   │   ├── 55_40.json (20134 B)
│   │   │   │   ├── 55_45.json (16355 B)
│   │   │   │   ├── 55_5.json (4846 B)
│   │   │   │   ├── 55_50.json (12522 B)
│   │   │   │   ├── 55_55.json (12192 B)
│   │   │   │   ├── 55_60.json (9357 B)
│   │   │   │   ├── 55_65.json (5215 B)
│   │   │   │   ├── 55_70.json (2906 B)
│   │   │   │   ├── 55_75.json (1049 B)
│   │   │   │   ├── 55_80.json (2837 B)
│   │   │   │   ├── 55_85.json (3752 B)
│   │   │   │   ├── 55_90.json (5620 B)
│   │   │   │   ├── 55_95.json (2309 B)
│   │   │   │   ├── 5_-10.json (4118 B)
│   │   │   │   ├── 5_-15.json (300 B)
│   │   │   │   ├── 5_-5.json (4988 B)
│   │   │   │   ├── 5_-55.json (288 B)
│   │   │   │   ├── 5_-60.json (699 B)
│   │   │   │   ├── 5_-65.json (168 B)
│   │   │   │   ├── 5_-70.json (557 B)
│   │   │   │   ├── 5_-75.json (151 B)
│   │   │   │   ├── 5_-80.json (212 B)
│   │   │   │   ├── 5_-85.json (572 B)
│   │   │   │   ├── 5_0.json (7225 B)
│   │   │   │   ├── 5_10.json (143 B)
│   │   │   │   ├── 5_100.json (111 B)
│   │   │   │   ├── 5_115.json (2863 B)
│   │   │   │   ├── 5_120.json (7630 B)
│   │   │   │   ├── 5_125.json (1409 B)
│   │   │   │   ├── 5_130.json (103 B)
│   │   │   │   ├── 5_15.json (389 B)
│   │   │   │   ├── 5_150.json (99 B)
│   │   │   │   ├── 5_155.json (102 B)
│   │   │   │   ├── 5_165.json (61 B)
│   │   │   │   ├── 5_170.json (208 B)
│   │   │   │   ├── 5_20.json (197 B)
│   │   │   │   ├── 5_25.json (138 B)
│   │   │   │   ├── 5_30.json (97 B)
│   │   │   │   ├── 5_35.json (1281 B)
│   │   │   │   ├── 5_40.json (943 B)
│   │   │   │   ├── 5_45.json (149 B)
│   │   │   │   ├── 5_5.json (307 B)
│   │   │   │   ├── 5_70.json (158 B)
│   │   │   │   ├── 5_75.json (491 B)
│   │   │   │   ├── 5_80.json (110 B)
│   │   │   │   ├── 5_90.json (170 B)
│   │   │   │   ├── 5_95.json (437 B)
│   │   │   │   ├── 60_-10.json (584 B)
│   │   │   │   ├── 60_-100.json (61 B)
│   │   │   │   ├── 60_-115.json (62 B)
│   │   │   │   ├── 60_-120.json (114 B)
│   │   │   │   ├── 60_-140.json (63 B)
│   │   │   │   ├── 60_-145.json (56 B)
│   │   │   │   ├── 60_-150.json (1715 B)
│   │   │   │   ├── 60_-155.json (504 B)
│   │   │   │   ├── 60_-165.json (57 B)
│   │   │   │   ├── 60_-170.json (101 B)
│   │   │   │   ├── 60_-175.json (64 B)
│   │   │   │   ├── 60_-20.json (55 B)
│   │   │   │   ├── 60_-25.json (914 B)
│   │   │   │   ├── 60_-5.json (106 B)
│   │   │   │   ├── 60_-50.json (200 B)
│   │   │   │   ├── 60_-70.json (56 B)
│   │   │   │   ├── 60_-80.json (59 B)
│   │   │   │   ├── 60_-95.json (110 B)
│   │   │   │   ├── 60_0.json (63 B)
│   │   │   │   ├── 60_10.json (5569 B)
│   │   │   │   ├── 60_100.json (103 B)
│   │   │   │   ├── 60_105.json (63 B)
│   │   │   │   ├── 60_110.json (257 B)
│   │   │   │   ├── 60_115.json (539 B)
│   │   │   │   ├── 60_120.json (1319 B)
│   │   │   │   ├── 60_125.json (1683 B)
│   │   │   │   ├── 60_130.json (1477 B)
│   │   │   │   ├── 60_135.json (263 B)
│   │   │   │   ├── 60_140.json (260 B)
│   │   │   │   ├── 60_145.json (518 B)
│   │   │   │   ├── 60_15.json (5272 B)
│   │   │   │   ├── 60_150.json (486 B)
│   │   │   │   ├── 60_155.json (154 B)
│   │   │   │   ├── 60_165.json (155 B)
│   │   │   │   ├── 60_170.json (59 B)
│   │   │   │   ├── 60_175.json (241 B)
│   │   │   │   ├── 60_20.json (9603 B)
│   │   │   │   ├── 60_25.json (7602 B)
│   │   │   │   ├── 60_30.json (10366 B)
│   │   │   │   ├── 60_35.json (2277 B)
│   │   │   │   ├── 60_40.json (3552 B)
│   │   │   │   ├── 60_45.json (2341 B)
│   │   │   │   ├── 60_5.json (4794 B)
│   │   │   │   ├── 60_50.json (2820 B)
│   │   │   │   ├── 60_55.json (1052 B)
│   │   │   │   ├── 60_60.json (567 B)
│   │   │   │   ├── 60_65.json (629 B)
│   │   │   │   ├── 60_70.json (562 B)
│   │   │   │   ├── 60_75.json (203 B)
│   │   │   │   ├── 60_90.json (288 B)
│   │   │   │   ├── 60_95.json (108 B)
│   │   │   │   ├── 65_-110.json (65 B)
│   │   │   │   ├── 65_-120.json (61 B)
│   │   │   │   ├── 65_-135.json (58 B)
│   │   │   │   ├── 65_-15.json (223 B)
│   │   │   │   ├── 65_-165.json (59 B)
│   │   │   │   ├── 65_-175.json (109 B)
│   │   │   │   ├── 65_-180.json (115 B)
│   │   │   │   ├── 65_-20.json (272 B)
│   │   │   │   ├── 65_-25.json (122 B)
│   │   │   │   ├── 65_-40.json (60 B)
│   │   │   │   ├── 65_-55.json (249 B)
│   │   │   │   ├── 65_-70.json (62 B)
│   │   │   │   ├── 65_-85.json (59 B)
│   │   │   │   ├── 65_-90.json (59 B)
│   │   │   │   ├── 65_10.json (729 B)
│   │   │   │   ├── 65_110.json (150 B)
│   │   │   │   ├── 65_120.json (61 B)
│   │   │   │   ├── 65_130.json (179 B)
│   │   │   │   ├── 65_135.json (62 B)
│   │   │   │   ├── 65_140.json (57 B)
│   │   │   │   ├── 65_145.json (111 B)
│   │   │   │   ├── 65_15.json (1150 B)
│   │   │   │   ├── 65_150.json (177 B)
│   │   │   │   ├── 65_160.json (58 B)
│   │   │   │   ├── 65_165.json (230 B)
│   │   │   │   ├── 65_170.json (261 B)
│   │   │   │   ├── 65_175.json (89 B)
│   │   │   │   ├── 65_20.json (1515 B)
│   │   │   │   ├── 65_25.json (462 B)
│   │   │   │   ├── 65_30.json (3585 B)
│   │   │   │   ├── 65_35.json (253 B)
│   │   │   │   ├── 65_40.json (287 B)
│   │   │   │   ├── 65_50.json (822 B)
│   │   │   │   ├── 65_55.json (446 B)
│   │   │   │   ├── 65_60.json (610 B)
│   │   │   │   ├── 65_65.json (231 B)
│   │   │   │   ├── 65_70.json (531 B)
│   │   │   │   ├── 65_75.json (299 B)
│   │   │   │   ├── 65_80.json (62 B)
│   │   │   │   ├── 65_85.json (205 B)
│   │   │   │   ├── 70_-150.json (64 B)
│   │   │   │   ├── 70_-160.json (60 B)
│   │   │   │   ├── 70_-55.json (107 B)
│   │   │   │   ├── 70_-60.json (60 B)
│   │   │   │   ├── 70_-80.json (61 B)
│   │   │   │   ├── 70_100.json (60 B)
│   │   │   │   ├── 70_110.json (251 B)
│   │   │   │   ├── 70_125.json (168 B)
│   │   │   │   ├── 70_135.json (60 B)
│   │   │   │   ├── 70_140.json (59 B)
│   │   │   │   ├── 70_145.json (131 B)
│   │   │   │   ├── 70_20.json (204 B)
│   │   │   │   ├── 70_25.json (107 B)
│   │   │   │   ├── 70_30.json (56 B)
│   │   │   │   ├── 70_50.json (62 B)
│   │   │   │   ├── 70_70.json (58 B)
│   │   │   │   ├── 70_75.json (55 B)
│   │   │   │   ├── 70_80.json (230 B)
│   │   │   │   ├── 75_15.json (61 B)
│   │   │   │   ├── README.md (4911 B)
│   │   │   │   ├── files.js (44555 B)
│   │   │   │   └── index.json (8843 B)
│   │   │   └── wof_neighborhoods/
│   │   │       ├── 0.json (143369 B)
│   │   │       ├── 11.json (50855 B)
│   │   │       ├── 12.json (40889 B)
│   │   │       ├── 13110.json (4952 B)
│   │   │       ├── 13111.json (110500 B)
│   │   │       ├── 13113.json (161119 B)
│   │   │       ├── 132.json (165134 B)
│   │   │       ├── 200.json (24631 B)
│   │   │       ├── 201.json (63372 B)
│   │   │       ├── 2030.json (41707 B)
│   │   │       ├── 20312.json (60549 B)
│   │   │       ├── 203130.json (136000 B)
│   │   │       ├── 203131.json (120935 B)
│   │   │       ├── 203132.json (113841 B)
│   │   │       ├── 203210.json (124377 B)
│   │   │       ├── 203211.json (62113 B)
│   │   │       ├── 20321201.json (60346 B)
│   │   │       ├── 20321202.json (48450 B)
│   │   │       ├── 20321203.json (198387 B)
│   │   │       ├── 2032122.json (28598 B)
│   │   │       ├── 20330.json (3057 B)
│   │   │       ├── 20331.json (76489 B)
│   │   │       ├── 20332.json (121849 B)
│   │   │       ├── 20333.json (41102 B)
│   │   │       ├── 21200.json (95124 B)
│   │   │       ├── 21202.json (179377 B)
│   │   │       ├── 212200.json (102236 B)
│   │   │       ├── 212201.json (113566 B)
│   │   │       ├── 212202.json (54635 B)
│   │   │       ├── 212210.json (44759 B)
│   │   │       ├── 212212.json (164872 B)
│   │   │       ├── 212220.json (118543 B)
│   │   │       ├── 212221.json (120433 B)
│   │   │       ├── 212222.json (64964 B)
│   │   │       ├── 212223.json (162576 B)
│   │   │       ├── 2122300.json (6844 B)
│   │   │       ├── 2122301.json (179092 B)
│   │   │       ├── 2122303.json (43536 B)
│   │   │       ├── 212231.json (13606 B)
│   │   │       ├── 212232.json (315 B)
│   │   │       ├── 212233.json (43900 B)
│   │   │       ├── 213.json (106119 B)
│   │   │       ├── 221010.json (116386 B)
│   │   │       ├── 221012.json (110992 B)
│   │   │       ├── 221031.json (85492 B)
│   │   │       ├── 221033.json (115687 B)
│   │   │       ├── 2211.json (92247 B)
│   │   │       ├── 230010.json (171544 B)
│   │   │       ├── 230011.json (35281 B)
│   │   │       ├── 23111.json (158501 B)
│   │   │       ├── 231130.json (17819 B)
│   │   │       ├── 23113111.json (3221 B)
│   │   │       ├── 23113112.json (27784 B)
│   │   │       ├── 2311311310.json (8176 B)
│   │   │       ├── 2311311311.json (86629 B)
│   │   │       ├── 2311311312.json (10242 B)
│   │   │       ├── 2311311313.json (95668 B)
│   │   │       ├── 231131133.json (1365 B)
│   │   │       ├── 2311312.json (15764 B)
│   │   │       ├── 2311313.json (43271 B)
│   │   │       ├── 231133.json (94603 B)
│   │   │       ├── 300.json (54946 B)
│   │   │       ├── 30112.json (191446 B)
│   │   │       ├── 30113.json (51113 B)
│   │   │       ├── 3013010.json (34369 B)
│   │   │       ├── 3013011.json (103118 B)
│   │   │       ├── 3013012.json (30603 B)
│   │   │       ├── 3013013.json (193437 B)
│   │   │       ├── 301303.json (25502 B)
│   │   │       ├── 301310.json (190132 B)
│   │   │       ├── 301312.json (35847 B)
│   │   │       ├── 301320.json (119073 B)
│   │   │       ├── 301321.json (169420 B)
│   │   │       ├── 301322.json (39168 B)
│   │   │       ├── 301323.json (35952 B)
│   │   │       ├── 301330.json (61520 B)
│   │   │       ├── 301331.json (11624 B)
│   │   │       ├── 301332.json (62616 B)
│   │   │       ├── 3013330.json (127657 B)
│   │   │       ├── 3013332.json (61028 B)
│   │   │       ├── 30133330.json (13930 B)
│   │   │       ├── 30133332.json (183833 B)
│   │   │       ├── 30133333.json (9562 B)
│   │   │       ├── 3021.json (99724 B)
│   │   │       ├── 3022.json (185820 B)
│   │   │       ├── 30230.json (27810 B)
│   │   │       ├── 302321.json (196296 B)
│   │   │       ├── 302322.json (6815 B)
│   │   │       ├── 303000.json (47371 B)
│   │   │       ├── 303001.json (76757 B)
│   │   │       ├── 303002.json (47300 B)
│   │   │       ├── 303003.json (38242 B)
│   │   │       ├── 30301.json (152625 B)
│   │   │       ├── 30302.json (18318 B)
│   │   │       ├── 303100.json (50276 B)
│   │   │       ├── 303101.json (49173 B)
│   │   │       ├── 303102.json (2294 B)
│   │   │       ├── 303103.json (167949 B)
│   │   │       ├── 303110.json (158614 B)
│   │   │       ├── 3031110.json (70627 B)
│   │   │       ├── 303111100.json (30078 B)
│   │   │       ├── 303111101.json (158021 B)
│   │   │       ├── 303111102.json (9103 B)
│   │   │       ├── 303111103.json (38230 B)
│   │   │       ├── 30311111.json (51079 B)
│   │   │       ├── 30311112.json (54322 B)
│   │   │       ├── 30311113.json (13109 B)
│   │   │       ├── 3031112.json (195433 B)
│   │   │       ├── 30311130.json (100435 B)
│   │   │       ├── 30311131.json (22711 B)
│   │   │       ├── 30311132.json (75372 B)
│   │   │       ├── 30311133.json (4864 B)
│   │   │       ├── 3031120.json (60360 B)
│   │   │       ├── 30311210.json (184293 B)
│   │   │       ├── 30311211.json (155089 B)
│   │   │       ├── 30311212.json (121297 B)
│   │   │       ├── 303112130.json (66812 B)
│   │   │       ├── 303112131.json (59568 B)
│   │   │       ├── 303112132.json (70708 B)
│   │   │       ├── 303112133.json (67150 B)
│   │   │       ├── 3031122.json (68643 B)
│   │   │       ├── 30311230.json (50284 B)
│   │   │       ├── 30311231.json (178149 B)
│   │   │       ├── 30311232.json (10038 B)
│   │   │       ├── 30311233.json (4210 B)
│   │   │       ├── 30311300.json (147171 B)
│   │   │       ├── 30311301.json (160087 B)
│   │   │       ├── 303113020.json (108756 B)
│   │   │       ├── 303113021.json (29242 B)
│   │   │       ├── 303113022.json (74816 B)
│   │   │       ├── 303113023.json (29953 B)
│   │   │       ├── 30311303.json (127241 B)
│   │   │       ├── 30311310.json (175312 B)
│   │   │       ├── 30311311.json (12527 B)
│   │   │       ├── 30311312.json (96008 B)
│   │   │       ├── 30311313.json (61610 B)
│   │   │       ├── 3031132.json (52433 B)
│   │   │       ├── 3031133.json (7810 B)
│   │   │       ├── 303120.json (293 B)
│   │   │       ├── 3031210.json (6498 B)
│   │   │       ├── 3031211.json (184550 B)
│   │   │       ├── 3031212.json (8637 B)
│   │   │       ├── 3031213.json (96986 B)
│   │   │       ├── 303122.json (49972 B)
│   │   │       ├── 303123.json (73049 B)
│   │   │       ├── 30313.json (57979 B)
│   │   │       ├── 3033.json (13223 B)
│   │   │       ├── 310.json (176993 B)
│   │   │       ├── 312000.json (112297 B)
│   │   │       ├── 31200200.json (5780 B)
│   │   │       ├── 31200201.json (2448 B)
│   │   │       ├── 312002020.json (41603 B)
│   │   │       ├── 312002021.json (83410 B)
│   │   │       ├── 312002022.json (10551 B)
│   │   │       ├── 312002023.json (75017 B)
│   │   │       ├── 312002030.json (48174 B)
│   │   │       ├── 312002031.json (49223 B)
│   │   │       ├── 312002032.json (49737 B)
│   │   │       ├── 312002033.json (60616 B)
│   │   │       ├── 3120021.json (65275 B)
│   │   │       ├── 3120022.json (20443 B)
│   │   │       ├── 3120023.json (151851 B)
│   │   │       ├── 312003.json (3680 B)
│   │   │       ├── 3121010.json (72535 B)
│   │   │       ├── 3121012.json (32770 B)
│   │   │       ├── 3121013.json (100497 B)
│   │   │       ├── 31212.json (13287 B)
│   │   │       ├── 3123.json (76496 B)
│   │   │       ├── 313.json (2382 B)
│   │   │       ├── 320000.json (70399 B)
│   │   │       ├── 320001.json (93461 B)
│   │   │       ├── 320002.json (161258 B)
│   │   │       ├── 320003.json (43909 B)
│   │   │       ├── 32001.json (167815 B)
│   │   │       ├── 3200200.json (54420 B)
│   │   │       ├── 32002010.json (39966 B)
│   │   │       ├── 32002011.json (38075 B)
│   │   │       ├── 32002012.json (166828 B)
│   │   │       ├── 320020130.json (111703 B)
│   │   │       ├── 320020131.json (172450 B)
│   │   │       ├── 3200201320.json (58625 B)
│   │   │       ├── 3200201321.json (72818 B)
│   │   │       ├── 3200201322.json (115916 B)
│   │   │       ├── 3200201323.json (66790 B)
│   │   │       ├── 320020133.json (199611 B)
│   │   │       ├── 32002030.json (1545 B)
│   │   │       ├── 3200203100.json (88059 B)
│   │   │       ├── 3200203101.json (52836 B)
│   │   │       ├── 3200203102.json (15123 B)
│   │   │       ├── 3200203103.json (61270 B)
│   │   │       ├── 3200203110.json (70069 B)
│   │   │       ├── 3200203111.json (76403 B)
│   │   │       ├── 3200203112.json (73501 B)
│   │   │       ├── 3200203113.json (27217 B)
│   │   │       ├── 320020312.json (117727 B)
│   │   │       ├── 320020313.json (85362 B)
│   │   │       ├── 32002033.json (113998 B)
│   │   │       ├── 32002100.json (199240 B)
│   │   │       ├── 320021020.json (104565 B)
│   │   │       ├── 320021022.json (176042 B)
│   │   │       ├── 320021023.json (34358 B)
│   │   │       ├── 320021200.json (122657 B)
│   │   │       ├── 320021201.json (130968 B)
│   │   │       ├── 320021202.json (123276 B)
│   │   │       ├── 320021203.json (81454 B)
│   │   │       ├── 32002121.json (1661 B)
│   │   │       ├── 320021220.json (72324 B)
│   │   │       ├── 320021221.json (116614 B)
│   │   │       ├── 320021222.json (108003 B)
│   │   │       ├── 320021223.json (143150 B)
│   │   │       ├── 32002123.json (29412 B)
│   │   │       ├── 3200213.json (6783 B)
│   │   │       ├── 320023.json (78503 B)
│   │   │       ├── 32003.json (109620 B)
│   │   │       ├── 3201.json (49751 B)
│   │   │       ├── 3202.json (165982 B)
│   │   │       ├── 3203.json (173642 B)
│   │   │       ├── ATTRIBUTION.md (16800 B)
│   │   │       ├── README.md (3101 B)
│   │   │       ├── files.js (13610 B)
│   │   │       ├── index.json (38135 B)
│   │   │       ├── quattroshapes-LICENSE.md (3962 B)
│   │   │       └── whosonfirst-LICENSE.md (33383 B)
│   │   ├── a140Category.test.mjs (381 B)
│   │   ├── adminBoundaries.js (31791 B)
│   │   ├── adminBoundaries.test.mjs (18484 B)
│   │   ├── adsbLolFallback.js (5289 B)
│   │   ├── adsbLolFallback.test.mjs (4043 B)
│   │   ├── adsbLolSurfaceCategory.test.mjs (1298 B)
│   │   ├── ageFormat.js (530 B)
│   │   ├── aircraftClass.js (14714 B)
│   │   ├── aircraftClass.test.mjs (10965 B)
│   │   ├── aircraftCountry.js (4387 B)
│   │   ├── aircraftCountry.test.mjs (2218 B)
│   │   ├── aircraftEmergency.js (3702 B)
│   │   ├── aircraftEmergency.test.mjs (3310 B)
│   │   ├── aircraftEmergencyAnalyst.test.mjs (17327 B)
│   │   ├── aircraftIconArt.js (14238 B)
│   │   ├── aircraftIconLayer.js (54483 B)
│   │   ├── aircraftIconLayer.test.mjs (40020 B)
│   │   ├── aircraftIcons.js (5218 B)
│   │   ├── aircraftIcons.test.mjs (1500 B)
│   │   ├── aircraftLayerIds.js (111 B)
│   │   ├── aircraftMeta.js (701 B)
│   │   ├── aircraftMeta.test.mjs (881 B)
│   │   ├── aircraftModelLayer.js (70870 B)
│   │   ├── aircraftModelLayer.test.mjs (35252 B)
│   │   ├── aircraftModelLighting.js (2046 B)
│   │   ├── aircraftModelLighting.test.mjs (2657 B)
│   │   ├── aircraftMotionRegime.js (12848 B)
│   │   ├── aircraftMotionRegime.test.mjs (2082 B)
│   │   ├── aircraftNearbyPolicy.js (664 B)
│   │   ├── aircraftNearbyPolicy.test.mjs (517 B)
│   │   ├── aircraftRecession.js (3824 B)
│   │   ├── aircraftRecession.test.mjs (3805 B)
│   │   ├── aircraftViews.js (6936 B)
│   │   ├── aircraftViews.json (1742 B)
│   │   ├── aircraftViews.test.mjs (8979 B)
│   │   ├── airports.js (13117 B)
│   │   ├── airports.test.mjs (15824 B)
│   │   ├── aisLiveVessels.i18n.test.mjs (1354 B)
│   │   ├── aisLiveVessels.js (657 B)
│   │   ├── aisLiveVessels.test.mjs (82675 B)
│   │   ├── alprCameras.js (574 B)
│   │   ├── alprCameras.test.mjs (48426 B)
│   │   ├── ambientLabelOverlay.js (1299 B)
│   │   ├── analystEngine.js (46416 B)
│   │   ├── analystEngine.perf.test.mjs (1184 B)
│   │   ├── analystEngine.test.mjs (63232 B)
│   │   ├── analystRecordLimit.js (332 B)
│   │   ├── approxDistance.js (621 B)
│   │   ├── approxDistance.test.mjs (866 B)
│   │   ├── areaGeometry.js (12372 B)
│   │   ├── areaGeometry.test.mjs (5852 B)
│   │   ├── areaResolver.js (22796 B)
│   │   ├── areaResolver.test.mjs (29929 B)
│   │   ├── areaStore.js (6335 B)
│   │   ├── bhoteKoshiEmbeddedMedia.js (37198 B)
│   │   ├── bhoteKoshiEmbeddedMedia.test.mjs (25510 B)
│   │   ├── bhoteKoshiEvent.js (136242 B)
│   │   ├── bhoteKoshiEvent.test.mjs (144272 B)
│   │   ├── bhoteKoshiEvidenceFit.test.mjs (4035 B)
│   │   ├── bhoteKoshiEvidencePublisher.test.mjs (2400 B)
│   │   ├── bhoteKoshiFloodPath.js (614 B)
│   │   ├── bhoteKoshiFloodPath.json (11635 B)
│   │   ├── bhoteKoshiIncidentPlaces.js (2259 B)
│   │   ├── bhoteKoshiLocator.js (44889 B)
│   │   ├── bhoteKoshiLocator.test.mjs (37653 B)
│   │   ├── bhoteKoshiRecords.test.mjs (4143 B)
│   │   ├── bhoteKoshiShotPaths.js (3442 B)
│   │   ├── bhoteKoshiShotPaths.test.mjs (3128 B)
│   │   ├── bikeshare.js (681 B)
│   │   ├── bundledJson.js (1948 B)
│   │   ├── bundledJson.test.mjs (2726 B)
│   │   ├── cameraArrival.js (562 B)
│   │   ├── cameraFraming.js (1281 B)
│   │   ├── cameraFraming.test.mjs (1469 B)
│   │   ├── cctv.js (4090 B)
│   │   ├── cctv.test.mjs (67250 B)
│   │   ├── cctvCalibrationWords.js (454 B)
│   │   ├── cctvCameraDetails.test.mjs (3610 B)
│   │   ├── cctvCards.js (13589 B)
│   │   ├── cctvCards.test.mjs (11054 B)
│   │   ├── cctvCellCounts.js (8506 B)
│   │   ├── cctvCellCounts.test.mjs (7079 B)
│   │   ├── cctvEstimatedHeading.test.mjs (1318 B)
│   │   ├── cctvExplicitPickEndsOpening.test.mjs (4433 B)
│   │   ├── cctvFootprint.js (6626 B)
│   │   ├── cctvFootprint.test.mjs (2788 B)
│   │   ├── cctvGizmo.js (24868 B)
│   │   ├── cctvGizmo.test.mjs (14282 B)
│   │   ├── cctvLod.js (19775 B)
│   │   ├── cctvLod.test.mjs (21744 B)
│   │   ├── cctvSceneQuiet.test.mjs (3127 B)
│   │   ├── cctvVideoOnlyRefresh.test.mjs (1228 B)
│   │   ├── cctvViewPass.test.mjs (7513 B)
│   │   ├── cctvViewThinning.test.mjs (44992 B)
│   │   ├── cctvViewshed.js (3536 B)
│   │   ├── cctvViewshed.test.mjs (6160 B)
│   │   ├── clickSelect.js (14417 B)
│   │   ├── clickSelect.test.mjs (12879 B)
│   │   ├── cockpitAirBand.test.mjs (2722 B)
│   │   ├── cockpitAirLod.js (1437 B)
│   │   ├── cockpitAirLod.test.mjs (1051 B)
│   │   ├── cockpitContactDot.js (1721 B)
│   │   ├── cockpitDetectionSubjects.test.mjs (5763 B)
│   │   ├── contactMatch.js (4624 B)
│   │   ├── contactMatch.test.mjs (5622 B)
│   │   ├── contactPlayback.js (21897 B)
│   │   ├── contactPlayback.test.mjs (10625 B)
│   │   ├── contactTrailRenderer.js (9315 B)
│   │   ├── contactTrailRenderer.test.mjs (11106 B)
│   │   ├── contextGeometry.js (19788 B)
│   │   ├── contextGeometry.test.mjs (1791 B)
│   │   ├── contextStore.js (7257 B)
│   │   ├── contextStore.test.mjs (7410 B)
│   │   ├── courseFromFixes.js (2593 B)
│   │   ├── courseFromFixes.test.mjs (1777 B)
│   │   ├── dataCredits.js (42338 B)
│   │   ├── dataCredits.test.mjs (13584 B)
│   │   ├── designatorCoverage.test.mjs (1614 B)
│   │   ├── detailedBeatsBroad.test.mjs (1207 B)
│   │   ├── detection.js (64659 B)
│   │   ├── detectionAwarenessEcho.test.mjs (3993 B)
│   │   ├── detectionCohort.js (4195 B)
│   │   ├── detectionCohort.test.mjs (2258 B)
│   │   ├── detectionDraw.js (8519 B)
│   │   ├── detectionDraw.test.mjs (7242 B)
│   │   ├── detectionHost.test.mjs (74447 B)
│   │   ├── detectionOcclusion.js (18863 B)
│   │   ├── detectionOcclusion.test.mjs (30539 B)
│   │   ├── detectionPolicy.js (9263 B)
│   │   ├── detectionPolicy.test.mjs (9502 B)
│   │   ├── detectionPresentation.js (532 B)
│   │   ├── detectionPresentation.test.mjs (1110 B)
│   │   ├── detectionRenderDemand.js (4963 B)
│   │   ├── detectionRenderDemand.test.mjs (19869 B)
│   │   ├── directionText.js (2268 B)
│   │   ├── directionText.test.mjs (4111 B)
│   │   ├── directions.test.mjs (33904 B)
│   │   ├── displayDelay.js (6628 B)
│   │   ├── displayDelay.test.mjs (6398 B)
│   │   ├── displayText.js (409 B)
│   │   ├── distanceFormat.js (1806 B)
│   │   ├── distanceFormat.test.mjs (1901 B)
│   │   ├── earthquakes.test.mjs (16523 B)
│   │   ├── entityContext.js (108711 B)
│   │   ├── entityContext.test.mjs (56097 B)
│   │   ├── entityRecords.js (2779 B)
│   │   ├── entityRecords.test.mjs (1824 B)
│   │   ├── feedState.js (1977 B)
│   │   ├── fireAnchors.js (326 B)
│   │   ├── fireAnchors.test.mjs (6416 B)
│   │   ├── firms-calendar-validity.test.mjs (763 B)
│   │   ├── firms-coordinate-evidence.test.mjs (1866 B)
│   │   ├── firmsAdapt.js (3820 B)
│   │   ├── firmsAdapt.test.mjs (4348 B)
│   │   ├── firmsCards.test.mjs (10054 B)
│   │   ├── firmsCsv.js (9128 B)
│   │   ├── firmsCsv.test.mjs (8436 B)
│   │   ├── firmsHeatRaster.js (7115 B)
│   │   ├── firmsHeatRaster.test.mjs (4411 B)
│   │   ├── firmsHeatmap.test.mjs (6362 B)
│   │   ├── firmsHorizonCull.test.mjs (26405 B)
│   │   ├── firmsIntensity.js (7409 B)
│   │   ├── firmsIntensity.test.mjs (8106 B)
│   │   ├── firmsInteraction.test.mjs (33353 B)
│   │   ├── firmsLabels.js (2294 B)
│   │   ├── firmsLabels.test.mjs (1834 B)
│   │   ├── fixCurve.js (10321 B)
│   │   ├── fixCurve.test.mjs (5498 B)
│   │   ├── fixedStationLabels.test.mjs (824 B)
│   │   ├── fleetModelDraw.js (2375 B)
│   │   ├── fleetModelInstances.js (27238 B)
│   │   ├── fleetModelInstances.test.mjs (36249 B)
│   │   ├── fleetModels.js (24327 B)
│   │   ├── fleetModels.test.mjs (26190 B)
│   │   ├── fleetTrailAnchors.js (3024 B)
│   │   ├── flights.js (476 B)
│   │   ├── flights.test.mjs (92213 B)
│   │   ├── flowMatch.js (11452 B)
│   │   ├── flowMatch.test.mjs (8553 B)
│   │   ├── fnv1a.js (262 B)
│   │   ├── focusAllocations.test.mjs (681 B)
│   │   ├── focusDeemphasis.js (17789 B)
│   │   ├── focusDeemphasis.test.mjs (7888 B)
│   │   ├── focusResumeGate.test.mjs (4051 B)
│   │   ├── followed.js (5694 B)
│   │   ├── followed.test.mjs (4507 B)
│   │   ├── gbfsSource.js (2937 B)
│   │   ├── geoFileImport.js (40549 B)
│   │   ├── geoFileImport.test.mjs (39780 B)
│   │   ├── geoImportFeatures.js (22351 B)
│   │   ├── geoImportFeatures.test.mjs (12606 B)
│   │   ├── geoImportImages.js (2801 B)
│   │   ├── geoImportPins.js (17796 B)
│   │   ├── geoImportPins.test.mjs (7599 B)
│   │   ├── geoImportShared.js (1903 B)
│   │   ├── geoid.js (3838 B)
│   │   ├── geoid.test.mjs (6006 B)
│   │   ├── geojsonPins.js (11224 B)
│   │   ├── geojsonPins.test.mjs (8859 B)
│   │   ├── groundFloor.js (815 B)
│   │   ├── groundFloor.test.mjs (31752 B)
│   │   ├── groundSnap.js (266 B)
│   │   ├── gtfsRealtime.js (10788 B)
│   │   ├── gtfsRealtime.test.mjs (11563 B)
│   │   ├── headingDegrees.js (793 B)
│   │   ├── headingDegrees.test.mjs (1678 B)
│   │   ├── homeCountries.js (19588 B)
│   │   ├── iconAtlas.js (8168 B)
│   │   ├── iconAtlas.test.mjs (997 B)
│   │   ├── iconOrientation.js (8235 B)
│   │   ├── iconOrientation.test.mjs (31335 B)
│   │   ├── iconSegment.d.ts (2021 B)
│   │   ├── iconSegment.js (14168 B)
│   │   ├── iconSegment.test.mjs (9807 B)
│   │   ├── iconSet.js (26945 B)
│   │   ├── iconSet.test.mjs (15703 B)
│   │   ├── iconTrueSize.d.ts (4494 B)
│   │   ├── iconTrueSize.js (12255 B)
│   │   ├── iconTrueSize.test.mjs (9733 B)
│   │   ├── idSwitches.js (2160 B)
│   │   ├── imagingSensors.js (914 B)
│   │   ├── infrastructure.js (1209 B)
│   │   ├── infrastructure.test.mjs (9378 B)
│   │   ├── infrastructureOverlayEntry.js (1004 B)
│   │   ├── inputOwnership.js (7188 B)
│   │   ├── inputOwnership.test.mjs (9959 B)
│   │   ├── insertRanked.js (397 B)
│   │   ├── installationFeedback.js (2870 B)
│   │   ├── installationFeedback.test.mjs (1989 B)
│   │   ├── installationNames.js (986 B)
│   │   ├── irishRail.js (9065 B)
│   │   ├── irishRail.test.mjs (6185 B)
│   │   ├── labelArbiter.js (41544 B)
│   │   ├── labelArbiter.test.mjs (23809 B)
│   │   ├── labelArbiterDifferential.test.mjs (14631 B)
│   │   ├── landingPlatformDock.test.mjs (648 B)
│   │   ├── layerPanelContract.test.mjs (15884 B)
│   │   ├── layerSnapshot.js (10488 B)
│   │   ├── layerSnapshot.test.mjs (9034 B)
│   │   ├── layerState.js (40692 B)
│   │   ├── layerState.test.mjs (108444 B)
│   │   ├── layerStateCoordinator.js (30256 B)
│   │   ├── layerStateTokenLedger.test.mjs (14181 B)
│   │   ├── layerStateTokenReservations.json (991 B)
│   │   ├── layerSteps.js (1043 B)
│   │   ├── layerTracking.js (1450 B)
│   │   ├── libraryLayerIds.js (851 B)
│   │   ├── libraryRegistration.test.mjs (1947 B)
│   │   ├── lifecycle.js (89971 B)
│   │   ├── lineLimbViewport.test.mjs (2608 B)
│   │   ├── liveStreams.js (2917 B)
│   │   ├── liveStreams.test.mjs (2751 B)
│   │   ├── localGeojson.analyst.test.mjs (32247 B)
│   │   ├── localGeojson.test.mjs (53764 B)
│   │   ├── localGeojsonCore.js (79552 B)
│   │   ├── localGeojsonDraw.test.mjs (15473 B)
│   │   ├── localGeojsonLifecycle.test.mjs (8448 B)
│   │   ├── localGeojsonLod.js (16672 B)
│   │   ├── localGeojsonLod.test.mjs (15984 B)
│   │   ├── locate.js (3911 B)
│   │   ├── locate.test.mjs (3745 B)
│   │   ├── lru.js (522 B)
│   │   ├── lru.test.mjs (803 B)
│   │   ├── manager.test.mjs (115419 B)
│   │   ├── managerPanel.test.mjs (30228 B)
│   │   ├── meshFloorSampler.js (353 B)
│   │   ├── meshFloorSampler.test.mjs (26028 B)
│   │   ├── militaryAwareness.test.mjs (128254 B)
│   │   ├── militaryAwarenessEngine.js (9873 B)
│   │   ├── militaryAwarenessEngine.test.mjs (14326 B)
│   │   ├── militaryFlights.js (2214 B)
│   │   ├── militaryFlights.test.mjs (27691 B)
│   │   ├── militaryInstallationData.js (6256 B)
│   │   ├── militaryInstallationData.test.mjs (7859 B)
│   │   ├── militaryInstallations.js (711 B)
│   │   ├── militaryInstallations.test.mjs (39945 B)
│   │   ├── militaryNames.js (3771 B)
│   │   ├── militaryNames.test.mjs (6962 B)
│   │   ├── militaryRegistry.js (816 B)
│   │   ├── militaryRegistry.test.mjs (2346 B)
│   │   ├── missionsByTime.js (1956 B)
│   │   ├── modelEligibility.js (1878 B)
│   │   ├── modelEligibility.test.mjs (1335 B)
│   │   ├── modelMatrix.test.mjs (3094 B)
│   │   ├── modelPartDrivers.js (10149 B)
│   │   ├── modelPartDrivers.test.mjs (8840 B)
│   │   ├── modelRecord.js (4509 B)
│   │   ├── modelRecord.test.mjs (1724 B)
│   │   ├── modelScale.test.mjs (18893 B)
│   │   ├── modelVisualAnchor.js (13132 B)
│   │   ├── motionModel.js (28238 B)
│   │   ├── motionModel.test.mjs (17866 B)
│   │   ├── naturalEarthRegions.js (13045 B)
│   │   ├── naturalEarthRegions.test.mjs (10666 B)
│   │   ├── nearbyModelHandoff.test.mjs (7288 B)
│   │   ├── neighborhoodPolygons.js (7272 B)
│   │   ├── neighborhoodPolygons.test.mjs (4867 B)
│   │   ├── openVesselPhoto.js (4447 B)
│   │   ├── openVesselPhoto.test.mjs (3605 B)
│   │   ├── osmOverlays.js (5779 B)
│   │   ├── osmOverlays.test.mjs (5913 B)
│   │   ├── osmPresets.js (11433 B)
│   │   ├── packGeometry.test.mjs (8635 B)
│   │   ├── pickRegistry.js (8038 B)
│   │   ├── pickRegistry.test.mjs (10094 B)
│   │   ├── pickedContext.js (4841 B)
│   │   ├── pickedContext.test.mjs (7431 B)
│   │   ├── placeBelow.js (15599 B)
│   │   ├── placeBelow.test.mjs (10469 B)
│   │   ├── placeBoundaries.js (21249 B)
│   │   ├── placeBoundaries.test.mjs (21099 B)
│   │   ├── placeNames.js (1534 B)
│   │   ├── placePacksLoading.test.mjs (4255 B)
│   │   ├── placeProviderPayloads.js (4767 B)
│   │   ├── placementProvider.js (4921 B)
│   │   ├── placementProvider.test.mjs (3381 B)
│   │   ├── planespottersPhoto.js (4050 B)
│   │   ├── planespottersPhoto.test.mjs (5777 B)
│   │   ├── positionPlausibility.js (11766 B)
│   │   ├── radio.js (3587 B)
│   │   ├── radio.test.mjs (75193 B)
│   │   ├── radioCountry.js (3995 B)
│   │   ├── radioCountry.test.mjs (2250 B)
│   │   ├── radioNextState.test.mjs (19527 B)
│   │   ├── radioProxy.test.mjs (34957 B)
│   │   ├── railFeeds.js (71579 B)
│   │   ├── railFeeds.test.mjs (19919 B)
│   │   ├── railFeedsAsia.test.mjs (2258 B)
│   │   ├── railFeedsDocs.test.mjs (2002 B)
│   │   ├── railFeedsFrance.test.mjs (3251 B)
│   │   ├── railFeedsNational.test.mjs (3809 B)
│   │   ├── railFeedsUs.test.mjs (1938 B)
│   │   ├── railFeedsUsNoTerms.test.mjs (2518 B)
│   │   ├── railFeedsUsUrban.test.mjs (2117 B)
│   │   ├── railIreland.test.mjs (5358 B)
│   │   ├── railNoPositions.js (80053 B)
│   │   ├── railNoPositions.test.mjs (9561 B)
│   │   ├── railPaths.js (9705 B)
│   │   ├── railPaths.test.mjs (5622 B)
│   │   ├── railProxy.js (19307 B)
│   │   ├── railProxy.test.mjs (21822 B)
│   │   ├── railSchedule.js (26600 B)
│   │   ├── railSchedule.test.mjs (14858 B)
│   │   ├── railScheduleIndex.js (4635 B)
│   │   ├── railSiriVm.js (7359 B)
│   │   ├── railSiriVm.test.mjs (6824 B)
│   │   ├── railTimeZones.js (5246 B)
│   │   ├── railTripUpdates.js (9975 B)
│   │   ├── railTripUpdates.test.mjs (8837 B)
│   │   ├── regional-calendar-evidence.test.mjs (1164 B)
│   │   ├── regionalBrief.js (957 B)
│   │   ├── regionalBrief.test.mjs (4932 B)
│   │   ├── regionalJetCategory.test.mjs (821 B)
│   │   ├── regionalModel.js (6265 B)
│   │   ├── regionalNewsWindow.js (2210 B)
│   │   ├── renderAltitude.js (4791 B)
│   │   ├── renderAltitude.test.mjs (7846 B)
│   │   ├── renderedFrames.js (1137 B)
│   │   ├── renderedFrames.test.mjs (988 B)
│   │   ├── retryableLoad.js (3379 B)
│   │   ├── retryableLoad.test.mjs (5774 B)
│   │   ├── rioRouteNames.js (11231 B)
│   │   ├── rocketLaunches.js (915 B)
│   │   ├── rocketLaunches.test.mjs (58607 B)
│   │   ├── rotorFrames.js (2594 B)
│   │   ├── rotorFrames.test.mjs (3761 B)
│   │   ├── route-cap-truthfulness.test.mjs (911 B)
│   │   ├── routePlausible.js (5117 B)
│   │   ├── routePlausible.test.mjs (2681 B)
│   │   ├── routeSegment.test.mjs (6075 B)
│   │   ├── routeSteps.js (8290 B)
│   │   ├── routeSteps.test.mjs (7431 B)
│   │   ├── satelliteClass.js (8910 B)
│   │   ├── satelliteClass.test.mjs (23672 B)
│   │   ├── satelliteClassMask.js (1799 B)
│   │   ├── satelliteDotArt.js (505 B)
│   │   ├── satellitePass.js (14463 B)
│   │   ├── satellitePass.test.mjs (9275 B)
│   │   ├── satelliteViews.js (5037 B)
│   │   ├── satelliteViews.json (1125 B)
│   │   ├── satelliteViews.test.mjs (3964 B)
│   │   ├── satellites.analyst.test.mjs (6185 B)
│   │   ├── satellites.js (793 B)
│   │   ├── satellitesTrackedRefresh.test.mjs (14238 B)
│   │   ├── satellitesVisibility.test.mjs (691 B)
│   │   ├── scenePick.js (2594 B)
│   │   ├── scenePick.test.mjs (7798 B)
│   │   ├── screenRotation.js (7645 B)
│   │   ├── sentenceCase.js (784 B)
│   │   ├── shipWordsNotDevices.test.mjs (807 B)
│   │   ├── spaceProviderRequests.js (1140 B)
│   │   ├── spriteOrder.js (1387 B)
│   │   ├── spriteOrder.test.mjs (3753 B)
│   │   ├── surfaceServices.js (431 B)
│   │   ├── telegeographySubmarineCables.test.mjs (52579 B)
│   │   ├── terrainHeights.js (346 B)
│   │   ├── terrainHeights.test.mjs (15882 B)
│   │   ├── terrainHeightsProxy.js (10230 B)
│   │   ├── terrainHeightsProxy.test.mjs (8362 B)
│   │   ├── testTransmitterLabel.test.mjs (742 B)
│   │   ├── tileBudget.js (1865 B)
│   │   ├── tileBudget.test.mjs (431 B)
│   │   ├── timelineHistory.js (10643 B)
│   │   ├── timelineHistory.test.mjs (9088 B)
│   │   ├── timelineTrailGround.test.mjs (14205 B)
│   │   ├── tomtomTiles.js (4971 B)
│   │   ├── tomtomTiles.test.mjs (6703 B)
│   │   ├── tr3bRegistry.js (4686 B)
│   │   ├── tr3bRegistry.test.mjs (18935 B)
│   │   ├── trackedAircraftIcon.js (9783 B)
│   │   ├── trackedAircraftIcon.test.mjs (9189 B)
│   │   ├── trackedCamera.js (2961 B)
│   │   ├── trackedCamera.test.mjs (5339 B)
│   │   ├── trackedCardLocale.test.mjs (2213 B)
│   │   ├── trackedModelForm.test.mjs (51105 B)
│   │   ├── trackedReadout.js (10632 B)
│   │   ├── trackedReadout.test.mjs (13337 B)
│   │   ├── trackedTransparentPick.test.mjs (1997 B)
│   │   ├── trackingClickGesture.js (1557 B)
│   │   ├── trackingClickGesture.test.mjs (3821 B)
│   │   ├── traffic.js (1196 B)
│   │   ├── traffic.test.mjs (9424 B)
│   │   ├── trafficBounds.js (5000 B)
│   │   ├── trafficBounds.test.mjs (5238 B)
│   │   ├── trafficFlowStyle.js (2485 B)
│   │   ├── trafficFlowStyle.test.mjs (3583 B)
│   │   ├── trafficPresetStyle.js (6185 B)
│   │   ├── trafficPresetStyle.test.mjs (4957 B)
│   │   ├── trafficQueue.js (3079 B)
│   │   ├── trafficQueue.test.mjs (3199 B)
│   │   ├── trafficRadiusCost.perf.test.mjs (3030 B)
│   │   ├── trafficTiming.test.mjs (17769 B)
│   │   ├── trafficUnmatchedSearch.test.mjs (3747 B)
│   │   ├── trailContinuity.js (19747 B)
│   │   ├── trailFloor.js (27272 B)
│   │   ├── trailFloorPolicy.js (947 B)
│   │   ├── trailGroundJoin.test.mjs (3278 B)
│   │   ├── trailRenderer.js (12503 B)
│   │   ├── trailRenderer.test.mjs (8229 B)
│   │   ├── trailReports.test.mjs (7367 B)
│   │   ├── transit.js (1738 B)
│   │   ├── transit.test.mjs (6541 B)
│   │   ├── transitFeeds.js (87876 B)
│   │   ├── transitFeeds.test.mjs (36318 B)
│   │   ├── transitFeedsAustralia.test.mjs (3352 B)
│   │   ├── transitIconArt.js (8345 B)
│   │   ├── transitIcons.js (8281 B)
│   │   ├── transitIcons.test.mjs (10907 B)
│   │   ├── transitMovement.js (11263 B)
│   │   ├── transitMovement.test.mjs (8022 B)
│   │   ├── transitPolicy.js (11085 B)
│   │   ├── transitPresetStyle.js (5883 B)
│   │   ├── transitPresetStyle.test.mjs (3211 B)
│   │   ├── transitProxy.js (13017 B)
│   │   ├── transitProxy.test.mjs (15104 B)
│   │   ├── transitSnapshot.js (2090 B)
│   │   ├── transitViews.js (7218 B)
│   │   ├── transitViews.json (1959 B)
│   │   ├── transitViews.test.mjs (5905 B)
│   │   ├── ucsSatellites.js (2220 B)
│   │   ├── ucsSatellites.test.mjs (2667 B)
│   │   ├── unavailableRetry.js (1570 B)
│   │   ├── units.js (259 B)
│   │   ├── unlistedTypeOther.test.mjs (631 B)
│   │   ├── vesselCategoryLabels.js (1441 B)
│   │   ├── vesselFacts.js (6481 B)
│   │   ├── vesselFacts.test.mjs (5005 B)
│   │   ├── vesselLabels.js (4426 B)
│   │   ├── vesselLabels.test.mjs (4356 B)
│   │   ├── vesselSpriteArt.js (6305 B)
│   │   ├── vesselSprites.js (3209 B)
│   │   ├── vesselSprites.test.mjs (7025 B)
│   │   ├── vesselTypeCardLabel.test.mjs (2441 B)
│   │   ├── vesselTypes.js (22003 B)
│   │   ├── vesselTypes.test.mjs (18450 B)
│   │   ├── vesselViews.js (5158 B)
│   │   ├── vesselViews.json (1756 B)
│   │   ├── vesselViews.test.mjs (7290 B)
│   │   ├── viewSheet.js (4016 B)
│   │   ├── viewSheet.test.mjs (5419 B)
│   │   ├── weather-missing-observations.test.mjs (817 B)
│   │   ├── wikidataCities.js (13949 B)
│   │   ├── wikidataCities.test.mjs (11854 B)
│   │   ├── wind.js (278 B)
│   │   ├── youtubeApi.js (2149 B)
│   │   ├── youtubeApi.test.mjs (2779 B)
│   │   ├── youtubeLivePlayer.js (3822 B)
│   │   └── youtubeLivePlayer.test.mjs (6361 B)
│   ├── director/
│   │   ├── interactions/
│   │   │   ├── document.js (3495 B)
│   │   │   ├── interactions.test.mjs (10253 B)
│   │   │   └── session.js (1878 B)
│   │   ├── packs/
│   │   │   ├── asset-stream-cancellation.test.mjs (2426 B)
│   │   │   ├── geojson.js (2084 B)
│   │   │   ├── manifest.js (4369 B)
│   │   │   ├── packs.test.mjs (10863 B)
│   │   │   ├── session.js (5162 B)
│   │   │   └── source.js (2145 B)
│   │   ├── sharing/
│   │   │   ├── bundle.js (7418 B)
│   │   │   ├── lifetime.js (800 B)
│   │   │   ├── preview.js (1591 B)
│   │   │   └── sharing.test.mjs (8334 B)
│   │   ├── authoring.js (1749 B)
│   │   ├── camera.js (1888 B)
│   │   ├── camera.test.mjs (4328 B)
│   │   ├── cameraDocument.js (2973 B)
│   │   ├── clock.js (8856 B)
│   │   ├── clock.test.mjs (5944 B)
│   │   ├── director-dateline-seek.test.mjs (1887 B)
│   │   ├── document.js (7529 B)
│   │   ├── document.test.mjs (6468 B)
│   │   ├── documentFields.js (3411 B)
│   │   ├── playback.js (5293 B)
│   │   ├── playback.test.mjs (7841 B)
│   │   ├── timeline.js (4953 B)
│   │   └── timeline.test.mjs (3142 B)
│   ├── fleet/
│   │   ├── index.d.ts (16350 B)
│   │   ├── index.js (2600 B)
│   │   └── index.test.mjs (3504 B)
│   ├── geo/
│   │   ├── celestial.js (20931 B)
│   │   ├── celestial.test.mjs (5697 B)
│   │   ├── ellipsoid.js (9147 B)
│   │   ├── eyeMoves.js (3452 B)
│   │   ├── frames.js (5427 B)
│   │   ├── frustum.js (4682 B)
│   │   ├── frustum.test.mjs (6166 B)
│   │   ├── geo.test.mjs (10834 B)
│   │   ├── geodesic.js (7634 B)
│   │   ├── geodesic.test.mjs (2750 B)
│   │   ├── horizon.js (3103 B)
│   │   ├── horizon.test.mjs (3322 B)
│   │   ├── index.js (619 B)
│   │   ├── julian.js (10220 B)
│   │   ├── julian.test.mjs (3471 B)
│   │   ├── lowPrecisionSun.js (1010 B)
│   │   ├── polyline.js (1978 B)
│   │   ├── polyline.test.mjs (1166 B)
│   │   ├── quaternion.js (5241 B)
│   │   ├── quaternion.test.mjs (6696 B)
│   │   ├── rectangle.js (813 B)
│   │   ├── rectangle.test.mjs (2208 B)
│   │   ├── rhumb.js (6899 B)
│   │   ├── rhumb.test.mjs (2426 B)
│   │   ├── screenCluster.d.ts (1083 B)
│   │   ├── screenCluster.js (6543 B)
│   │   ├── screenCluster.test.mjs (6150 B)
│   │   ├── sphere.js (4028 B)
│   │   ├── sphere.test.mjs (2261 B)
│   │   └── vector.js (4533 B)
│   ├── i18n/
│   │   ├── locales/
│   │   │   ├── ar.json (361018 B)
│   │   │   ├── de.json (286033 B)
│   │   │   ├── es.json (294592 B)
│   │   │   ├── fr.json (298206 B)
│   │   │   ├── he.json (322821 B)
│   │   │   ├── it.json (290367 B)
│   │   │   ├── ja.json (307447 B)
│   │   │   ├── pt.json (292201 B)
│   │   │   ├── ru.json (385132 B)
│   │   │   ├── sv.json (278696 B)
│   │   │   ├── uk.json (383834 B)
│   │   │   ├── zh-CN.json (259385 B)
│   │   │   └── zh-Hant.json (259385 B)
│   │   ├── ar-display.test.mjs (6214 B)
│   │   ├── catalog.test.mjs (14316 B)
│   │   ├── catalogLoading.test.mjs (9840 B)
│   │   ├── empty-translation.test.mjs (1844 B)
│   │   ├── firms-live-zh.test.mjs (1446 B)
│   │   ├── i18n.test.mjs (12320 B)
│   │   ├── index.js (20727 B)
│   │   ├── ja-display.test.mjs (976 B)
│   │   ├── kartaviewMessages.test.mjs (2374 B)
│   │   ├── layerStatusText.test.mjs (2770 B)
│   │   ├── locale.js (4101 B)
│   │   ├── marker.js (719 B)
│   │   ├── messageOverrides.test.mjs (3280 B)
│   │   ├── page.js (4945 B)
│   │   ├── page.test.mjs (3386 B)
│   │   ├── plural-english.test.mjs (2579 B)
│   │   ├── same-as-english.json (31163 B)
│   │   ├── shippedLocales.js (243 B)
│   │   ├── stale-index.test.mjs (1716 B)
│   │   ├── zh-CN-display.test.mjs (3989 B)
│   │   ├── zh-Hant-display.test.mjs (2499 B)
│   │   └── zh-hant-cli.test.mjs (4884 B)
│   ├── input/
│   │   ├── dispatcher.js (23453 B)
│   │   ├── dispatcher.test.mjs (30661 B)
│   │   ├── sensorPick.js (2009 B)
│   │   └── testDoubles.mjs (6102 B)
│   ├── layers/
│   │   ├── airQuality/
│   │   │   ├── fixtures/
│   │   │   │   └── field/
│   │   │   │       ├── europe/
│   │   │   │       │   ├── 000/
│   │   │   │       │   │   ├── aqi.u16 (5000 B) [binary]
│   │   │   │       │   │   ├── co.u16 (5000 B) [binary]
│   │   │   │       │   │   ├── no2.u16 (5000 B) [binary]
│   │   │   │       │   │   ├── o3.u16 (5000 B) [binary]
│   │   │   │       │   │   ├── pm10.u16 (5000 B) [binary]
│   │   │   │       │   │   ├── pm25.u16 (5000 B) [binary]
│   │   │   │       │   │   └── so2.u16 (5000 B) [binary]
│   │   │   │       │   └── 024/
│   │   │   │       │       ├── aqi.u16 (5000 B) [binary]
│   │   │   │       │       ├── co.u16 (5000 B) [binary]
│   │   │   │       │       ├── no2.u16 (5000 B) [binary]
│   │   │   │       │       ├── o3.u16 (5000 B) [binary]
│   │   │   │       │       ├── pm10.u16 (5000 B) [binary]
│   │   │   │       │       ├── pm25.u16 (5000 B) [binary]
│   │   │   │       │       └── so2.u16 (5000 B) [binary]
│   │   │   │       ├── global/
│   │   │   │       │   ├── 000/
│   │   │   │       │   │   ├── aqi.u16 (1352 B) [binary]
│   │   │   │       │   │   ├── co.u16 (1352 B) [binary]
│   │   │   │       │   │   ├── no2.u16 (1352 B) [binary]
│   │   │   │       │   │   ├── o3.u16 (1352 B) [binary]
│   │   │   │       │   │   ├── pm10.u16 (1352 B) [binary]
│   │   │   │       │   │   ├── pm25.u16 (1352 B) [binary]
│   │   │   │       │   │   └── so2.u16 (1352 B) [binary]
│   │   │   │       │   └── 024/
│   │   │   │       │       ├── aqi.u16 (1352 B) [binary]
│   │   │   │       │       ├── co.u16 (1352 B) [binary]
│   │   │   │       │       ├── no2.u16 (1352 B) [binary]
│   │   │   │       │       ├── o3.u16 (1352 B) [binary]
│   │   │   │       │       ├── pm10.u16 (1352 B) [binary]
│   │   │   │       │       ├── pm25.u16 (1352 B) [binary]
│   │   │   │       │       └── so2.u16 (1352 B) [binary]
│   │   │   │       ├── NOTICE (619 B)
│   │   │   │       └── manifest.json (976 B)
│   │   │   ├── airQualityLocale.test.mjs (9689 B)
│   │   │   ├── analyst_comparable_value.test.mjs (939 B)
│   │   │   ├── aqPendingBorder.test.mjs (1538 B)
│   │   │   ├── aqViewPopulation.test.mjs (2891 B)
│   │   │   ├── aqiAnalystAvailability.test.mjs (2294 B)
│   │   │   ├── aqiContextDisplay.test.mjs (2472 B)
│   │   │   ├── aqiPortugueseModerate.test.mjs (2515 B)
│   │   │   ├── card.test.mjs (59306 B)
│   │   │   ├── cluster_partition.test.mjs (523 B)
│   │   │   ├── field.js (24799 B)
│   │   │   ├── field.test.mjs (70042 B)
│   │   │   ├── fieldDrawing.js (9509 B)
│   │   │   ├── fieldSource.js (5497 B)
│   │   │   ├── fieldSource.test.mjs (7681 B)
│   │   │   ├── field_credit_length.test.mjs (883 B)
│   │   │   ├── field_half_cell.test.mjs (1623 B)
│   │   │   ├── field_lon_bounds.test.mjs (2528 B)
│   │   │   ├── field_paint_cost.perf.test.mjs (4060 B)
│   │   │   ├── field_run_timezone.test.mjs (2010 B)
│   │   │   ├── groups.js (10775 B)
│   │   │   ├── groups.test.mjs (7343 B)
│   │   │   ├── hostMigrationNotes.test.mjs (1838 B)
│   │   │   ├── hourly_coverage_threshold.test.mjs (668 B)
│   │   │   ├── index.js (123525 B)
│   │   │   ├── interpretation.js (5307 B)
│   │   │   ├── interpretation.test.mjs (9526 B)
│   │   │   ├── late_answers.test.mjs (4904 B)
│   │   │   ├── merge.js (10456 B)
│   │   │   ├── merge.test.mjs (10226 B)
│   │   │   ├── merge_one_to_one.test.mjs (868 B)
│   │   │   ├── model.js (6472 B)
│   │   │   ├── model.test.mjs (3787 B)
│   │   │   ├── nowcast.js (10056 B)
│   │   │   ├── nowcast.test.mjs (9654 B)
│   │   │   ├── openAq.js (7985 B)
│   │   │   ├── openAq.test.mjs (9007 B)
│   │   │   ├── openAqViewport.test.mjs (7704 B)
│   │   │   ├── openaq_null_hour.test.mjs (1107 B)
│   │   │   ├── ownership.test.mjs (42172 B)
│   │   │   ├── pm10_dust_storm.test.mjs (652 B)
│   │   │   ├── pm_spread_order.test.mjs (1088 B)
│   │   │   ├── providers.js (13253 B)
│   │   │   ├── source.js (1016 B)
│   │   │   ├── source.test.mjs (4964 B)
│   │   │   ├── stations_follow_timeline.test.mjs (8713 B)
│   │   │   ├── units.js (1929 B)
│   │   │   ├── usAqi.js (26477 B)
│   │   │   ├── usAqi.test.mjs (29741 B)
│   │   │   ├── valueAt.test.mjs (5856 B)
│   │   │   └── wrapped_budget.test.mjs (1095 B)
│   │   ├── aircraft/
│   │   │   ├── classification.js (5509 B)
│   │   │   ├── classification.test.mjs (4054 B)
│   │   │   └── index.js (843 B)
│   │   ├── alpr/
│   │   │   ├── assets/
│   │   │   │   ├── alpr-marker-normal.png (13199 B) [binary]
│   │   │   │   ├── alpr-marker-selected-brackets.png (4733 B) [binary]
│   │   │   │   └── alpr-marker-selected.png (10261 B) [binary]
│   │   │   ├── floors.js (2280 B)
│   │   │   ├── index.js (16742 B)
│   │   │   ├── markerState.js (5493 B)
│   │   │   ├── model.js (648 B)
│   │   │   ├── modelSpecs.js (8176 B)
│   │   │   ├── modelSpecs.test.mjs (5519 B)
│   │   │   ├── overlay.js (20176 B)
│   │   │   ├── overlay.test.mjs (28341 B)
│   │   │   ├── policy.js (3071 B)
│   │   │   ├── presentation.js (20163 B)
│   │   │   ├── presentation.test.mjs (5466 B)
│   │   │   ├── records.js (5425 B)
│   │   │   ├── source.js (9232 B)
│   │   │   ├── source.test.mjs (9276 B)
│   │   │   ├── tileRecords.js (1539 B)
│   │   │   └── visuals.js (5438 B)
│   │   ├── awareness/
│   │   │   ├── analystRecords.test.mjs (4614 B)
│   │   │   ├── anchor.test.mjs (2112 B)
│   │   │   ├── controls.js (8491 B)
│   │   │   ├── dependencies.js (5530 B)
│   │   │   ├── directionOverlay.test.mjs (7001 B)
│   │   │   ├── focus.js (6615 B)
│   │   │   ├── history.js (7008 B)
│   │   │   ├── index.js (1989 B)
│   │   │   ├── lifecycle.js (13711 B)
│   │   │   ├── model.js (7110 B)
│   │   │   ├── navigation.js (6564 B)
│   │   │   ├── panel.js (9916 B)
│   │   │   ├── panel.test.mjs (7018 B)
│   │   │   ├── policy.js (8343 B)
│   │   │   ├── presentation.js (347 B)
│   │   │   ├── presentation.test.mjs (496 B)
│   │   │   ├── queries.js (6866 B)
│   │   │   ├── queries.test.mjs (5327 B)
│   │   │   ├── rangeRing.js (28498 B)
│   │   │   ├── rangeRing.test.mjs (55096 B)
│   │   │   ├── rendering.js (10251 B)
│   │   │   ├── selectedVessel.test.mjs (3455 B)
│   │   │   ├── staleAfterLoading.test.mjs (6079 B)
│   │   │   ├── state.js (2545 B)
│   │   │   ├── subject.js (22212 B)
│   │   │   └── testing.js (973 B)
│   │   ├── bikeshare/
│   │   │   ├── citySystems.test.mjs (12138 B)
│   │   │   ├── controls.js (4919 B)
│   │   │   ├── coverage.test.mjs (4846 B)
│   │   │   ├── failureReporting.test.mjs (12009 B)
│   │   │   ├── ground.test.mjs (7696 B)
│   │   │   ├── index.js (1472 B)
│   │   │   ├── ingestion.js (7034 B)
│   │   │   ├── lifecycle.js (4675 B)
│   │   │   ├── policy.js (4155 B)
│   │   │   ├── proxyRoute.test.mjs (16777 B)
│   │   │   ├── queries.js (2795 B)
│   │   │   ├── registry.js (23453 B)
│   │   │   ├── registry.test.mjs (1912 B)
│   │   │   ├── rendering.js (15609 B)
│   │   │   ├── rowRepaint.test.mjs (11431 B)
│   │   │   ├── selection.js (7121 B)
│   │   │   ├── selection.test.mjs (6011 B)
│   │   │   ├── source.js (935 B)
│   │   │   ├── source.test.mjs (1415 B)
│   │   │   ├── state.js (2216 B)
│   │   │   └── viewport.js (9911 B)
│   │   ├── cctv/
│   │   │   ├── calibration.js (12594 B)
│   │   │   ├── cameraSteps.test.mjs (9195 B)
│   │   │   ├── cards.js (15009 B)
│   │   │   ├── catalog.js (9911 B)
│   │   │   ├── controls.js (24275 B)
│   │   │   ├── countMarkers.js (14598 B)
│   │   │   ├── countMarkers.test.mjs (5187 B)
│   │   │   ├── count_click_framing.test.mjs (8056 B)
│   │   │   ├── count_click_overlay.test.mjs (1909 B)
│   │   │   ├── count_hud_pan.test.mjs (3807 B)
│   │   │   ├── count_over_quake_disc.test.mjs (2061 B)
│   │   │   ├── drawSets.js (5877 B)
│   │   │   ├── drawSets.test.mjs (4461 B)
│   │   │   ├── frames.js (16232 B)
│   │   │   ├── frames.test.mjs (8419 B)
│   │   │   ├── geometry.js (28722 B)
│   │   │   ├── geometry.test.mjs (5857 B)
│   │   │   ├── geometryQueue.js (16896 B)
│   │   │   ├── ground.js (18204 B)
│   │   │   ├── ground.test.mjs (1834 B)
│   │   │   ├── headingConfidence.js (2028 B)
│   │   │   ├── headingConfidence.test.mjs (2402 B)
│   │   │   ├── health.js (1441 B)
│   │   │   ├── hover.js (4477 B)
│   │   │   ├── index.js (7215 B)
│   │   │   ├── ingestion.js (2344 B)
│   │   │   ├── lifecycle.js (25143 B)
│   │   │   ├── lifecycle.test.mjs (13828 B)
│   │   │   ├── model.js (14647 B)
│   │   │   ├── modelSpecs.js (20463 B)
│   │   │   ├── modelSpecs.test.mjs (15192 B)
│   │   │   ├── navigation.js (15932 B)
│   │   │   ├── navigation.test.mjs (3133 B)
│   │   │   ├── pickIds.js (559 B)
│   │   │   ├── pickIds.test.mjs (2108 B)
│   │   │   ├── policy.js (16977 B)
│   │   │   ├── presentation.i18n.test.mjs (1833 B)
│   │   │   ├── presentation.js (16047 B)
│   │   │   ├── projection.js (17337 B)
│   │   │   ├── projectionLoop.test.mjs (5983 B)
│   │   │   ├── rendering.js (46510 B)
│   │   │   ├── rendering.test.mjs (16262 B)
│   │   │   ├── selection.js (11942 B)
│   │   │   ├── selection.test.mjs (7339 B)
│   │   │   ├── source.js (3017 B)
│   │   │   ├── source.test.mjs (6834 B)
│   │   │   ├── sourcePolicy.js (316 B)
│   │   │   ├── state.js (8684 B)
│   │   │   ├── testing.js (6370 B)
│   │   │   ├── videoPlayback.js (4056 B)
│   │   │   ├── videoPlayback.test.mjs (3871 B)
│   │   │   └── videoRate.test.mjs (4373 B)
│   │   ├── cyclones/
│   │   │   ├── coverage.test.mjs (3735 B)
│   │   │   ├── index.js (21613 B)
│   │   │   ├── index.test.mjs (35035 B)
│   │   │   ├── labels.js (6353 B)
│   │   │   ├── labels.test.mjs (7161 B)
│   │   │   ├── rendering.js (10991 B)
│   │   │   ├── rendering.test.mjs (16609 B)
│   │   │   ├── source.js (9071 B)
│   │   │   └── source.test.mjs (8399 B)
│   │   ├── directions/
│   │   │   ├── index.js (60900 B)
│   │   │   ├── source.js (1922 B)
│   │   │   ├── source.test.mjs (2560 B)
│   │   │   └── statusLocale.test.mjs (3589 B)
│   │   ├── droneAirspace/
│   │   │   ├── airspaceInView.test.mjs (2725 B)
│   │   │   ├── cards.js (2938 B)
│   │   │   ├── cards.test.mjs (1994 B)
│   │   │   ├── index.js (12629 B)
│   │   │   ├── ownership.test.mjs (12920 B)
│   │   │   ├── records.js (4703 B)
│   │   │   ├── records.test.mjs (4912 B)
│   │   │   ├── source.js (533 B)
│   │   │   └── source.test.mjs (3235 B)
│   │   ├── earthquakes/
│   │   │   ├── index.js (23220 B)
│   │   │   ├── model.js (16404 B)
│   │   │   ├── ownership.test.mjs (7393 B)
│   │   │   ├── records.js (2341 B)
│   │   │   ├── records.test.mjs (8124 B)
│   │   │   ├── selection.test.mjs (45309 B)
│   │   │   └── source.js (803 B)
│   │   ├── firms/
│   │   │   ├── anchors.js (4063 B)
│   │   │   ├── cards.js (5499 B)
│   │   │   ├── cells.test.mjs (7148 B)
│   │   │   ├── heatImagery.js (3505 B)
│   │   │   ├── heatImagery.test.mjs (4433 B)
│   │   │   ├── heatVisibility.test.mjs (1383 B)
│   │   │   ├── index.js (2020 B)
│   │   │   ├── ingestion.js (5515 B)
│   │   │   ├── lifecycle.js (5891 B)
│   │   │   ├── model.js (21354 B)
│   │   │   ├── model.test.mjs (1530 B)
│   │   │   ├── policy.js (4192 B)
│   │   │   ├── queries.js (14509 B)
│   │   │   ├── rendering.js (19063 B)
│   │   │   ├── selection.js (9142 B)
│   │   │   ├── selection.test.mjs (2745 B)
│   │   │   ├── source.js (874 B)
│   │   │   ├── source.test.mjs (1447 B)
│   │   │   ├── state.js (3503 B)
│   │   │   ├── viewport.js (7121 B)
│   │   │   ├── windowLabel.js (619 B)
│   │   │   └── windowLabel.test.mjs (3482 B)
│   │   ├── flights/
│   │   │   ├── categories.js (15045 B)
│   │   │   ├── categories.test.mjs (24104 B)
│   │   │   ├── categoryClasses.test.mjs (9225 B)
│   │   │   ├── categoryReconcile.test.mjs (17215 B)
│   │   │   ├── clickSelect.test.mjs (11573 B)
│   │   │   ├── clockFollow.js (3695 B)
│   │   │   ├── clockFollow.test.mjs (8618 B)
│   │   │   ├── enrichment.js (14153 B)
│   │   │   ├── enrichmentQueue.js (4046 B)
│   │   │   ├── evidence.js (6247 B)
│   │   │   ├── feedLatency.test.mjs (328 B)
│   │   │   ├── feedPositionHold.test.mjs (12638 B)
│   │   │   ├── hiddenLookup.test.mjs (5056 B)
│   │   │   ├── icons.js (5711 B)
│   │   │   ├── icons.test.mjs (15501 B)
│   │   │   ├── index.js (3751 B)
│   │   │   ├── ingestion.js (8030 B)
│   │   │   ├── ingestion.test.mjs (5851 B)
│   │   │   ├── lifecycle.js (11481 B)
│   │   │   ├── liveHandover.test.mjs (8556 B)
│   │   │   ├── modelSpec.js (4023 B)
│   │   │   ├── motion.js (51455 B)
│   │   │   ├── motion.test.mjs (14969 B)
│   │   │   ├── ownership.test.mjs (22903 B)
│   │   │   ├── placed.js (4906 B)
│   │   │   ├── policy.js (23723 B)
│   │   │   ├── positionPlausibility.test.mjs (20324 B)
│   │   │   ├── queries.js (50648 B)
│   │   │   ├── queries.test.mjs (10346 B)
│   │   │   ├── recordPolicy.js (641 B)
│   │   │   ├── records.js (33196 B)
│   │   │   ├── records.test.mjs (27325 B)
│   │   │   ├── rendering.js (4912 B)
│   │   │   ├── rendering.test.mjs (1501 B)
│   │   │   ├── snapshotRenderer.js (19289 B)
│   │   │   ├── snapshotStale.test.mjs (13918 B)
│   │   │   ├── staleHold.test.mjs (13794 B)
│   │   │   ├── state.js (18351 B)
│   │   │   ├── stationModels.test.mjs (4453 B)
│   │   │   ├── testing.js (10961 B)
│   │   │   ├── tracking.js (64061 B)
│   │   │   ├── trail.test.mjs (62983 B)
│   │   │   ├── trailLiveGround.test.mjs (10878 B)
│   │   │   └── trailRecord.test.mjs (31943 B)
│   │   ├── ghostMaps/
│   │   │   ├── catalog.js (8075 B)
│   │   │   ├── catalog.test.mjs (5809 B)
│   │   │   ├── index.js (31196 B)
│   │   │   ├── kml.js (6589 B)
│   │   │   ├── lifecycle.test.mjs (25891 B)
│   │   │   ├── records.js (8115 B)
│   │   │   ├── records.test.mjs (7053 B)
│   │   │   └── source.js (2687 B)
│   │   ├── gnss/
│   │   │   ├── gnssHeadline.test.mjs (1751 B)
│   │   │   ├── index.js (18496 B)
│   │   │   ├── ownership.test.mjs (24205 B)
│   │   │   ├── records.js (13825 B)
│   │   │   ├── records.test.mjs (19253 B)
│   │   │   ├── source.js (2605 B)
│   │   │   ├── source.test.mjs (3579 B)
│   │   │   ├── sourceErrorLocale.test.mjs (1690 B)
│   │   │   └── valueAt.test.mjs (7352 B)
│   │   ├── installations/
│   │   │   ├── classLabel.js (1782 B)
│   │   │   ├── classLabel.packClasses.test.mjs (1046 B)
│   │   │   ├── controls.js (12121 B)
│   │   │   ├── index.js (1448 B)
│   │   │   ├── ingestion.js (11588 B)
│   │   │   ├── ingestion.test.mjs (3090 B)
│   │   │   ├── installationFeedbackLocale.test.mjs (3447 B)
│   │   │   ├── labelBoxClick.test.mjs (2523 B)
│   │   │   ├── lifecycle.js (3074 B)
│   │   │   ├── lifecycle.test.mjs (1402 B)
│   │   │   ├── model.js (4079 B)
│   │   │   ├── namedMarkers.js (11023 B)
│   │   │   ├── namedMarkers.test.mjs (11733 B)
│   │   │   ├── namesLoading.test.mjs (4524 B)
│   │   │   ├── navigation.test.mjs (6641 B)
│   │   │   ├── policy.js (660 B)
│   │   │   ├── rendering.js (16092 B)
│   │   │   ├── rowControls.test.mjs (2359 B)
│   │   │   ├── selection.js (4699 B)
│   │   │   ├── selection.test.mjs (11628 B)
│   │   │   ├── selectionFill.test.mjs (5092 B)
│   │   │   ├── source.js (9372 B)
│   │   │   ├── source.test.mjs (8231 B)
│   │   │   ├── state.js (1590 B)
│   │   │   ├── unnamedInstallationTitle.test.mjs (2789 B)
│   │   │   └── viewport.js (2958 B)
│   │   ├── launches/
│   │   │   ├── camera.js (11459 B)
│   │   │   ├── clickYield.test.mjs (3733 B)
│   │   │   ├── controls.js (6282 B)
│   │   │   ├── failedEntry.test.mjs (34468 B)
│   │   │   ├── hover.test.mjs (8030 B)
│   │   │   ├── index.js (2380 B)
│   │   │   ├── ingestion.js (12101 B)
│   │   │   ├── ingestion.test.mjs (10615 B)
│   │   │   ├── labelClick.test.mjs (8330 B)
│   │   │   ├── launchPad.js (6124 B)
│   │   │   ├── lifecycle.js (15694 B)
│   │   │   ├── missionCycler.test.mjs (7998 B)
│   │   │   ├── missionStatus.i18n.test.mjs (3921 B)
│   │   │   ├── model.js (9263 B)
│   │   │   ├── orbitRendering.js (6754 B)
│   │   │   ├── overlays.js (19562 B)
│   │   │   ├── padFlights.test.mjs (1720 B)
│   │   │   ├── panel.js (19292 B)
│   │   │   ├── panel.test.mjs (10356 B)
│   │   │   ├── paths.js (18130 B)
│   │   │   ├── policy.js (2881 B)
│   │   │   ├── policyHelpers.js (7880 B)
│   │   │   ├── rendering.js (26808 B)
│   │   │   ├── replay.js (16336 B)
│   │   │   ├── replay.test.mjs (1288 B)
│   │   │   ├── replayOverlay.test.mjs (6738 B)
│   │   │   ├── satelliteIntents.js (5404 B)
│   │   │   ├── satelliteIntents.test.mjs (5868 B)
│   │   │   ├── selection.js (7344 B)
│   │   │   ├── selectionFollow.test.mjs (3290 B)
│   │   │   ├── source.js (1411 B)
│   │   │   ├── source.test.mjs (1820 B)
│   │   │   ├── state.js (3951 B)
│   │   │   ├── testing.js (299 B)
│   │   │   └── worldTime.test.mjs (5066 B)
│   │   ├── localAdsb/
│   │   │   ├── card.i18n.test.mjs (3322 B)
│   │   │   ├── card.js (6000 B)
│   │   │   ├── enrichment.js (4581 B)
│   │   │   ├── enrichment.test.mjs (3281 B)
│   │   │   ├── feedNames.js (803 B)
│   │   │   ├── feeds.js (6776 B)
│   │   │   ├── feeds.test.mjs (8432 B)
│   │   │   ├── index.js (36072 B)
│   │   │   ├── index.test.mjs (59585 B)
│   │   │   ├── models.js (12598 B)
│   │   │   ├── motion.js (14984 B)
│   │   │   ├── motion.test.mjs (8329 B)
│   │   │   ├── policy.js (658 B)
│   │   │   ├── proxyRetry.test.mjs (3739 B)
│   │   │   ├── status.js (5569 B)
│   │   │   └── statusLocale.test.mjs (3239 B)
│   │   ├── military/
│   │   │   ├── clockFollow.js (3577 B)
│   │   │   ├── clockFollow.test.mjs (2954 B)
│   │   │   ├── feedLatency.test.mjs (329 B)
│   │   │   ├── icons.js (676 B)
│   │   │   ├── index.js (3318 B)
│   │   │   ├── ingestion.js (1428 B)
│   │   │   ├── ingestion.test.mjs (3467 B)
│   │   │   ├── lifecycle.js (10242 B)
│   │   │   ├── liveHandover.test.mjs (5656 B)
│   │   │   ├── motion.js (28616 B)
│   │   │   ├── ownership.test.mjs (11714 B)
│   │   │   ├── policy.js (10229 B)
│   │   │   ├── queries.js (36433 B)
│   │   │   ├── records.js (17533 B)
│   │   │   ├── records.test.mjs (21766 B)
│   │   │   ├── rendering.js (3242 B)
│   │   │   ├── snapshotRenderer.js (16200 B)
│   │   │   ├── snapshotRenderer.test.mjs (7447 B)
│   │   │   ├── snapshotStale.test.mjs (12706 B)
│   │   │   ├── staleHold.test.mjs (6272 B)
│   │   │   ├── state.js (14099 B)
│   │   │   ├── testing.js (8675 B)
│   │   │   ├── tracking.js (58808 B)
│   │   │   ├── trail.test.mjs (9029 B)
│   │   │   ├── trailFloor.test.mjs (22628 B)
│   │   │   └── trailRecord.test.mjs (26406 B)
│   │   ├── news/
│   │   │   ├── cards.js (7658 B)
│   │   │   ├── cards.test.mjs (3843 B)
│   │   │   ├── index.js (63281 B)
│   │   │   ├── layer.test.mjs (51176 B)
│   │   │   ├── model.js (27873 B)
│   │   │   ├── model.test.mjs (24194 B)
│   │   │   ├── records.js (11850 B)
│   │   │   ├── source.js (7624 B)
│   │   │   ├── source.test.mjs (8301 B)
│   │   │   └── sprites.js (4716 B)
│   │   ├── osmPlaces/
│   │   │   ├── index.js (5718 B)
│   │   │   ├── index.test.mjs (4673 B)
│   │   │   └── model.js (3449 B)
│   │   ├── perimeters/
│   │   │   ├── cards.i18n.test.mjs (4365 B)
│   │   │   ├── cards.js (8042 B)
│   │   │   ├── cards.test.mjs (6877 B)
│   │   │   ├── collinearGrowth.test.mjs (1801 B)
│   │   │   ├── context_anchor.test.mjs (5304 B)
│   │   │   ├── drawing.js (24959 B)
│   │   │   ├── edgeGroupGrowth.test.mjs (1449 B)
│   │   │   ├── edgeWalkBounds.test.mjs (2762 B)
│   │   │   ├── edges.js (12067 B)
│   │   │   ├── edges.test.mjs (2275 B)
│   │   │   ├── fillBudgetReplacements.test.mjs (2094 B)
│   │   │   ├── filteredSnapshot.test.mjs (2062 B)
│   │   │   ├── followup_scope_positions.test.mjs (2259 B)
│   │   │   ├── id-encoding.test.mjs (2230 B)
│   │   │   ├── inciweb.js (5447 B)
│   │   │   ├── inciweb.test.mjs (10057 B)
│   │   │   ├── incremental.test.mjs (15104 B)
│   │   │   ├── index.js (26446 B)
│   │   │   ├── interrupted-read-lifecycle.test.mjs (2136 B)
│   │   │   ├── labelBudget.test.mjs (3623 B)
│   │   │   ├── labelIncumbents.test.mjs (1556 B)
│   │   │   ├── labelLocale.test.mjs (1850 B)
│   │   │   ├── labelReenable.test.mjs (1375 B)
│   │   │   ├── markers.test.mjs (6245 B)
│   │   │   ├── ownership.test.mjs (42635 B)
│   │   │   ├── pick-during-swap.test.mjs (2132 B)
│   │   │   ├── pointer_scope_counts_drawn_fire.test.mjs (1601 B)
│   │   │   ├── radius_followup_distance.test.mjs (1567 B)
│   │   │   ├── records.js (9031 B)
│   │   │   ├── records.test.mjs (13708 B)
│   │   │   ├── seamOldMidpoint.test.mjs (2092 B)
│   │   │   ├── source.js (983 B)
│   │   │   ├── source.test.mjs (5500 B)
│   │   │   ├── staged-state.test.mjs (3108 B)
│   │   │   ├── subdividedEdge.test.mjs (2914 B)
│   │   │   ├── view_scope_counts_drawn_fire.test.mjs (2251 B)
│   │   │   └── withoutSetDrawn.test.mjs (2374 B)
│   │   ├── radio/
│   │   │   ├── catalogModel.js (3334 B)
│   │   │   ├── categories.js (4422 B)
│   │   │   ├── categories.test.mjs (5027 B)
│   │   │   ├── clustering.js (9110 B)
│   │   │   ├── controls.js (6891 B)
│   │   │   ├── index.js (6685 B)
│   │   │   ├── ingestion.js (8081 B)
│   │   │   ├── ingestionErrors.i18n.test.mjs (2678 B)
│   │   │   ├── interaction.js (4292 B)
│   │   │   ├── interaction.test.mjs (3851 B)
│   │   │   ├── labels.js (6970 B)
│   │   │   ├── lifecycle.js (5139 B)
│   │   │   ├── lifecycle.test.mjs (4039 B)
│   │   │   ├── localReceiver.test.mjs (10528 B)
│   │   │   ├── model.js (4823 B)
│   │   │   ├── navigation.js (11771 B)
│   │   │   ├── pinnedStream.test.mjs (14717 B)
│   │   │   ├── playback.js (14118 B)
│   │   │   ├── policy.js (4507 B)
│   │   │   ├── presentation.js (4835 B)
│   │   │   ├── queries.js (4840 B)
│   │   │   ├── rendering.js (21097 B)
│   │   │   ├── rendering.test.mjs (4653 B)
│   │   │   ├── selection.js (13572 B)
│   │   │   ├── source.js (1104 B)
│   │   │   ├── source.test.mjs (3217 B)
│   │   │   ├── state.js (2933 B)
│   │   │   ├── tuning.js (7758 B)
│   │   │   ├── tuningNoise.js (5360 B)
│   │   │   └── volume.js (4645 B)
│   │   ├── rail/
│   │   │   ├── analystRecords.test.mjs (1604 B)
│   │   │   ├── cockpitSubject.js (12155 B)
│   │   │   ├── cockpitSubject.test.mjs (24378 B)
│   │   │   ├── controls.js (8692 B)
│   │   │   ├── dedupe.js (14148 B)
│   │   │   ├── dedupe.test.mjs (13823 B)
│   │   │   ├── focus.js (1892 B)
│   │   │   ├── focus.test.mjs (14283 B)
│   │   │   ├── groundHeight.test.mjs (18736 B)
│   │   │   ├── index.js (9093 B)
│   │   │   ├── ingestion.js (17741 B)
│   │   │   ├── layerStats.test.mjs (4132 B)
│   │   │   ├── lifecycle.js (5108 B)
│   │   │   ├── liveOnly.test.mjs (13865 B)
│   │   │   ├── pathBinding.js (10791 B)
│   │   │   ├── pathBinding.test.mjs (15723 B)
│   │   │   ├── policy.js (13670 B)
│   │   │   ├── policy.test.mjs (15524 B)
│   │   │   ├── railBadgeArt.js (545 B)
│   │   │   ├── rendering.js (41411 B)
│   │   │   ├── routeDisplay.js (23482 B)
│   │   │   ├── routeLines.js (11681 B)
│   │   │   ├── routeLines.test.mjs (12694 B)
│   │   │   ├── schedules.js (17251 B)
│   │   │   ├── schedules.test.mjs (19442 B)
│   │   │   ├── selection.js (7601 B)
│   │   │   ├── source.js (2442 B)
│   │   │   ├── source.test.mjs (6629 B)
│   │   │   ├── stopLabels.js (9530 B)
│   │   │   ├── stopLabels.test.mjs (9087 B)
│   │   │   ├── viewport.js (10054 B)
│   │   │   └── views.test.mjs (3507 B)
│   │   ├── recentImagery/
│   │   │   ├── catalog.js (7462 B)
│   │   │   ├── catalog.test.mjs (11828 B)
│   │   │   ├── display.js (1870 B)
│   │   │   ├── index.js (54028 B)
│   │   │   ├── index.test.mjs (78128 B)
│   │   │   ├── model.js (25598 B)
│   │   │   ├── model.test.mjs (19425 B)
│   │   │   ├── rendering.js (14095 B)
│   │   │   ├── rendering.test.mjs (18302 B)
│   │   │   ├── source.js (5979 B)
│   │   │   ├── source.test.mjs (10089 B)
│   │   │   ├── testDoubles.mjs (10031 B)
│   │   │   ├── thumbnails.js (10902 B)
│   │   │   ├── thumbnails.test.mjs (19094 B)
│   │   │   └── valueAt.test.mjs (7097 B)
│   │   ├── satellites/
│   │   │   ├── catalog.js (9945 B)
│   │   │   ├── classes.js (22012 B)
│   │   │   ├── classes.test.mjs (16867 B)
│   │   │   ├── clickSelect.test.mjs (18106 B)
│   │   │   ├── cockpitSubject.js (16994 B)
│   │   │   ├── cockpitSubject.test.mjs (34412 B)
│   │   │   ├── controls.js (31019 B)
│   │   │   ├── index.js (3574 B)
│   │   │   ├── ingestion.js (16143 B)
│   │   │   ├── ingestion.test.mjs (11584 B)
│   │   │   ├── interaction.js (6159 B)
│   │   │   ├── interaction.test.mjs (2273 B)
│   │   │   ├── issArticulation.js (26533 B)
│   │   │   ├── issArticulation.test.mjs (8160 B)
│   │   │   ├── issCommand.js (4068 B)
│   │   │   ├── issCommand.test.mjs (5418 B)
│   │   │   ├── issModel.js (3583 B)
│   │   │   ├── issModel.test.mjs (5731 B)
│   │   │   ├── issMounts.js (9834 B)
│   │   │   ├── issMounts.test.mjs (7682 B)
│   │   │   ├── issStation.js (6819 B)
│   │   │   ├── issTelemetry.js (10845 B)
│   │   │   ├── issTelemetry.test.mjs (17286 B)
│   │   │   ├── labels.js (4362 B)
│   │   │   ├── lifecycle.js (8619 B)
│   │   │   ├── motion.js (2851 B)
│   │   │   ├── motion.test.mjs (2645 B)
│   │   │   ├── nearestPositions.test.mjs (2931 B)
│   │   │   ├── offCesium.test.mjs (19952 B)
│   │   │   ├── orbits.js (16150 B)
│   │   │   ├── orbitsBehindEarth.test.mjs (5769 B)
│   │   │   ├── policy.js (15816 B)
│   │   │   ├── reckon.test.mjs (5415 B)
│   │   │   ├── records.js (7998 B)
│   │   │   ├── rendering.js (49207 B)
│   │   │   ├── sensors.js (6935 B)
│   │   │   ├── sensors.test.mjs (12180 B)
│   │   │   ├── source.js (2571 B)
│   │   │   ├── source.test.mjs (5694 B)
│   │   │   ├── stale.test.mjs (11644 B)
│   │   │   ├── state.js (6814 B)
│   │   │   ├── stationModel.js (38292 B)
│   │   │   ├── stationModel.test.mjs (40729 B)
│   │   │   ├── stationModels.js (3766 B)
│   │   │   ├── stationModels.test.mjs (3322 B)
│   │   │   ├── stationPanel.js (12487 B)
│   │   │   ├── stationPanel.test.mjs (12284 B)
│   │   │   ├── stationResume.test.mjs (3797 B)
│   │   │   ├── testing.js (9191 B)
│   │   │   ├── tiangongArticulation.js (16991 B)
│   │   │   ├── tiangongArticulation.test.mjs (9052 B)
│   │   │   ├── tiangongJoints.js (6625 B)
│   │   │   ├── tiangongModel.js (2662 B)
│   │   │   ├── tiangongModel.test.mjs (4493 B)
│   │   │   ├── tiangongMounts.js (5084 B)
│   │   │   ├── tiangongMounts.test.mjs (5308 B)
│   │   │   ├── tiangongStation.js (3368 B)
│   │   │   ├── tiangongStation.test.mjs (5862 B)
│   │   │   ├── tracking.js (28490 B)
│   │   │   ├── viewSprites.js (51999 B)
│   │   │   └── viewSprites.test.mjs (40333 B)
│   │   ├── shipwrecks/
│   │   │   ├── cards.js (4358 B)
│   │   │   ├── cards.test.mjs (2219 B)
│   │   │   ├── eras.js (682 B)
│   │   │   ├── eras.test.mjs (525 B)
│   │   │   ├── index.js (17977 B)
│   │   │   ├── index.test.mjs (15173 B)
│   │   │   ├── period.js (2764 B)
│   │   │   ├── period.test.mjs (1987 B)
│   │   │   ├── records.js (16124 B)
│   │   │   ├── records.test.mjs (10307 B)
│   │   │   ├── source.js (1664 B)
│   │   │   └── source.test.mjs (964 B)
│   │   ├── streetLevel/
│   │   │   ├── providers/
│   │   │   │   ├── google/
│   │   │   │   │   ├── index.js (5782 B)
│   │   │   │   │   ├── mapsLoader.js (2994 B)
│   │   │   │   │   ├── mapsLoader.test.mjs (5931 B)
│   │   │   │   │   ├── policy.js (2602 B)
│   │   │   │   │   ├── provider.test.mjs (10813 B)
│   │   │   │   │   ├── viewer.js (16611 B)
│   │   │   │   │   └── viewer.test.mjs (31568 B)
│   │   │   │   ├── kartaview/
│   │   │   │   │   ├── decode.js (6355 B)
│   │   │   │   │   ├── decode.test.mjs (6212 B)
│   │   │   │   │   ├── index.js (22079 B)
│   │   │   │   │   ├── policy.js (15762 B)
│   │   │   │   │   ├── policy.test.mjs (12603 B)
│   │   │   │   │   ├── provider.test.mjs (40056 B)
│   │   │   │   │   ├── source.js (14588 B)
│   │   │   │   │   ├── source.test.mjs (22775 B)
│   │   │   │   │   ├── viewer.js (3550 B)
│   │   │   │   │   └── viewer.test.mjs (36195 B)
│   │   │   │   ├── mapillary/
│   │   │   │   │   ├── coverageFixture.mjs (3549 B)
│   │   │   │   │   ├── decode.js (1870 B)
│   │   │   │   │   ├── decode.test.mjs (4932 B)
│   │   │   │   │   ├── index.js (9907 B)
│   │   │   │   │   ├── policy.js (3596 B)
│   │   │   │   │   ├── provider.test.mjs (12792 B)
│   │   │   │   │   ├── replacePlay.test.mjs (7787 B)
│   │   │   │   │   ├── source.js (6048 B)
│   │   │   │   │   ├── source.test.mjs (8940 B)
│   │   │   │   │   └── viewer.js (12628 B)
│   │   │   │   └── panoramax/
│   │   │   │       ├── decode.js (7460 B)
│   │   │   │       ├── decode.test.mjs (7953 B)
│   │   │   │       ├── index.js (20117 B)
│   │   │   │       ├── policy.js (11732 B)
│   │   │   │       ├── policy.test.mjs (10210 B)
│   │   │   │       ├── provider.test.mjs (44340 B)
│   │   │   │       ├── source.js (10758 B)
│   │   │   │       ├── source.test.mjs (18420 B)
│   │   │   │       ├── viewer.js (3653 B)
│   │   │   │       └── viewer.test.mjs (12653 B)
│   │   │   ├── cameraFraming.js (3233 B)
│   │   │   ├── cameraFraming.test.mjs (5525 B)
│   │   │   ├── credits.js (1117 B)
│   │   │   ├── filter.js (1955 B)
│   │   │   ├── filter.test.mjs (3140 B)
│   │   │   ├── glyphs.js (2377 B)
│   │   │   ├── groundClick.js (1760 B)
│   │   │   ├── groundClick.test.mjs (4757 B)
│   │   │   ├── imageSize.js (2370 B)
│   │   │   ├── imageSize.test.mjs (2586 B)
│   │   │   ├── index.js (57638 B)
│   │   │   ├── index.test.mjs (89114 B)
│   │   │   ├── limiter.js (1174 B)
│   │   │   ├── limiter.test.mjs (2909 B)
│   │   │   ├── lineCoverage.js (29989 B)
│   │   │   ├── lineCoverage.test.mjs (39916 B)
│   │   │   ├── marker.js (3564 B)
│   │   │   ├── marker.test.mjs (5103 B)
│   │   │   ├── panorama.js (7262 B)
│   │   │   ├── panorama.test.mjs (5445 B)
│   │   │   ├── params.js (1798 B)
│   │   │   ├── params.test.mjs (2041 B)
│   │   │   ├── photoViewer.js (43015 B)
│   │   │   ├── photoViewer.test.mjs (37449 B)
│   │   │   ├── photoViewers.js (3716 B)
│   │   │   ├── photoViewers.test.mjs (7192 B)
│   │   │   ├── photos.js (4711 B)
│   │   │   ├── policy.js (2579 B)
│   │   │   ├── providerSwitches.test.mjs (4656 B)
│   │   │   ├── registry.js (11815 B)
│   │   │   ├── registry.test.mjs (3678 B)
│   │   │   ├── selection.js (4301 B)
│   │   │   ├── selection.test.mjs (17076 B)
│   │   │   ├── sequenceCones.js (13294 B)
│   │   │   ├── sequenceCones.test.mjs (15802 B)
│   │   │   ├── state.js (2412 B)
│   │   │   ├── tileCache.js (1011 B)
│   │   │   ├── tileCache.test.mjs (1394 B)
│   │   │   ├── tileMath.js (5040 B)
│   │   │   ├── tileMath.test.mjs (6468 B)
│   │   │   ├── uiState.js (4001 B)
│   │   │   ├── uiState.test.mjs (6609 B)
│   │   │   ├── view.js (6976 B)
│   │   │   ├── view.test.mjs (9030 B)
│   │   │   ├── viewerHost.js (15318 B)
│   │   │   └── viewerHost.test.mjs (28348 B)
│   │   ├── submarineCables/
│   │   │   ├── bundledSource.js (1484 B)
│   │   │   ├── bundledSource.test.mjs (953 B)
│   │   │   ├── geometry.js (3098 B)
│   │   │   ├── index.js (1601 B)
│   │   │   ├── ingestion.js (3456 B)
│   │   │   ├── interaction.js (1766 B)
│   │   │   ├── interaction.test.mjs (2424 B)
│   │   │   ├── lifecycle.js (5430 B)
│   │   │   ├── overlay.js (11384 B)
│   │   │   ├── pin.js (2595 B)
│   │   │   ├── policy.js (3426 B)
│   │   │   ├── records.js (8917 B)
│   │   │   ├── records.test.mjs (15008 B)
│   │   │   ├── rendering.js (21720 B)
│   │   │   ├── state.js (2401 B)
│   │   │   └── surface.js (1675 B)
│   │   ├── traffic/
│   │   │   ├── animation.js (14121 B)
│   │   │   ├── controls.js (19697 B)
│   │   │   ├── deadline.test.mjs (15431 B)
│   │   │   ├── feedPresentation.i18n.test.mjs (848 B)
│   │   │   ├── flow.js (23630 B)
│   │   │   ├── flowDecode.js (3127 B)
│   │   │   ├── flowSource.js (5510 B)
│   │   │   ├── footprint.js (5845 B)
│   │   │   ├── footprint.test.mjs (4093 B)
│   │   │   ├── heatLines.test.mjs (6287 B)
│   │   │   ├── hostModes.test.mjs (11435 B)
│   │   │   ├── index.js (2413 B)
│   │   │   ├── ingestion.js (24279 B)
│   │   │   ├── lifecycle.js (8054 B)
│   │   │   ├── meshFloorAtReplacement.test.mjs (4154 B)
│   │   │   ├── model.js (18973 B)
│   │   │   ├── motion.test.mjs (31196 B)
│   │   │   ├── navigation.test.mjs (19848 B)
│   │   │   ├── policy.js (6651 B)
│   │   │   ├── records.js (4643 B)
│   │   │   ├── records.test.mjs (7015 B)
│   │   │   ├── renderDemand.test.mjs (1484 B)
│   │   │   ├── rendering.js (12634 B)
│   │   │   ├── retention.js (10855 B)
│   │   │   ├── roadLoadCost.test.mjs (13943 B)
│   │   │   ├── roadModes.js (13108 B)
│   │   │   ├── roadModes.test.mjs (27612 B)
│   │   │   ├── roadStatus.i18n.test.mjs (4612 B)
│   │   │   ├── snapshotSurfaceIsolation.test.mjs (3609 B)
│   │   │   ├── source.js (17878 B)
│   │   │   ├── source.test.mjs (36556 B)
│   │   │   ├── state.js (10888 B)
│   │   │   ├── streaming.test.mjs (5648 B)
│   │   │   ├── style.js (6137 B)
│   │   │   ├── style.test.mjs (3168 B)
│   │   │   ├── surface.js (16242 B)
│   │   │   ├── surface.test.mjs (14283 B)
│   │   │   ├── timing.js (14053 B)
│   │   │   ├── timing.test.mjs (2861 B)
│   │   │   ├── viewport.js (8430 B)
│   │   │   └── warmDemAtReplacement.test.mjs (3030 B)
│   │   ├── transit/
│   │   │   ├── clickSelect.test.mjs (4824 B)
│   │   │   ├── cockpitSubject.js (8230 B)
│   │   │   ├── height.js (15741 B)
│   │   │   ├── height.test.mjs (35786 B)
│   │   │   ├── index.js (3182 B)
│   │   │   ├── ingestion.js (17450 B)
│   │   │   ├── lifecycle.js (7470 B)
│   │   │   ├── lifecycle.test.mjs (163754 B)
│   │   │   ├── policy.js (18318 B)
│   │   │   ├── qaMetrics.js (12445 B)
│   │   │   ├── qaMetrics.test.mjs (12315 B)
│   │   │   ├── queries.js (12093 B)
│   │   │   ├── queries.test.mjs (1354 B)
│   │   │   ├── refreshErrorRepaint.test.mjs (3323 B)
│   │   │   ├── rendering.js (46982 B)
│   │   │   ├── selection.js (8776 B)
│   │   │   ├── selectionCopy.i18n.test.mjs (2559 B)
│   │   │   ├── source.js (1728 B)
│   │   │   ├── source.test.mjs (1408 B)
│   │   │   ├── state.js (5839 B)
│   │   │   ├── testing.js (11726 B)
│   │   │   ├── trails.js (12731 B)
│   │   │   ├── trails.test.mjs (3209 B)
│   │   │   ├── viewport.js (5295 B)
│   │   │   ├── views.test.mjs (6314 B)
│   │   │   └── vocabulary.test.mjs (3748 B)
│   │   ├── vessels/
│   │   │   ├── cameraArea.js (878 B)
│   │   │   ├── cameraArea.test.mjs (2325 B)
│   │   │   ├── cards.js (10094 B)
│   │   │   ├── cards.test.mjs (2712 B)
│   │   │   ├── categories.test.mjs (16676 B)
│   │   │   ├── categoryCounts.test.mjs (5547 B)
│   │   │   ├── clickSelect.test.mjs (8650 B)
│   │   │   ├── clockFollow.test.mjs (10364 B)
│   │   │   ├── cockpitSubject.js (5175 B)
│   │   │   ├── cockpitSubject.test.mjs (4419 B)
│   │   │   ├── controls.js (3125 B)
│   │   │   ├── evidence.js (1893 B)
│   │   │   ├── hiddenCategoryBridgeRelease.test.mjs (1483 B)
│   │   │   ├── hiddenCategoryRefresh.test.mjs (2829 B)
│   │   │   ├── hiddenCategorySelection.test.mjs (3001 B)
│   │   │   ├── index.js (4059 B)
│   │   │   ├── ingestion.js (13681 B)
│   │   │   ├── ingestion.test.mjs (5730 B)
│   │   │   ├── legacyContactIds.test.mjs (1126 B)
│   │   │   ├── lifecycle.js (9936 B)
│   │   │   ├── motion.js (6314 B)
│   │   │   ├── motion.test.mjs (4182 B)
│   │   │   ├── motionSegments.test.mjs (19004 B)
│   │   │   ├── overGround.test.mjs (21097 B)
│   │   │   ├── ownership.test.mjs (22594 B)
│   │   │   ├── photos.js (2116 B)
│   │   │   ├── photos.test.mjs (2961 B)
│   │   │   ├── placement.test.mjs (5511 B)
│   │   │   ├── policy.js (4315 B)
│   │   │   ├── queries.js (39970 B)
│   │   │   ├── radarContacts.test.mjs (5877 B)
│   │   │   ├── radarHiddenCategories.test.mjs (1079 B)
│   │   │   ├── recordPolicy.js (313 B)
│   │   │   ├── records.js (9393 B)
│   │   │   ├── records.test.mjs (7226 B)
│   │   │   ├── renderGovernor.test.mjs (27936 B)
│   │   │   ├── rendering.js (79816 B)
│   │   │   ├── selection.js (13214 B)
│   │   │   ├── selection.test.mjs (2709 B)
│   │   │   ├── snapshotRenderer.js (3498 B)
│   │   │   ├── state.js (4481 B)
│   │   │   ├── testing.js (5135 B)
│   │   │   ├── tracking.js (12386 B)
│   │   │   ├── tracking.test.mjs (9986 B)
│   │   │   ├── vesselLayerFixture.mjs (5117 B)
│   │   │   ├── viewArea.js (1358 B)
│   │   │   └── viewArea.test.mjs (1266 B)
│   │   ├── weather/
│   │   │   ├── clock.js (12657 B)
│   │   │   ├── clock.test.mjs (19830 B)
│   │   │   ├── display.js (5199 B)
│   │   │   ├── display.test.mjs (20073 B)
│   │   │   ├── imageryOrder.js (765 B)
│   │   │   ├── imageryOrder.test.mjs (1894 B)
│   │   │   ├── index.js (30842 B)
│   │   │   ├── infraredAlpha.js (1326 B)
│   │   │   ├── infraredAlpha.test.mjs (3754 B)
│   │   │   ├── infraredImage.js (4726 B)
│   │   │   ├── infraredImage.test.mjs (9433 B)
│   │   │   ├── rasterTiles.js (3797 B)
│   │   │   ├── rasterTiles.test.mjs (8658 B)
│   │   │   ├── rendering.js (27656 B)
│   │   │   ├── shellFixture.mjs (5885 B)
│   │   │   ├── shellPlacement.js (2399 B)
│   │   │   ├── shellRendering.js (24448 B)
│   │   │   ├── shellRendering.test.mjs (45230 B)
│   │   │   ├── source.js (9106 B)
│   │   │   ├── source.test.mjs (9925 B)
│   │   │   └── weather.test.mjs (112084 B)
│   │   ├── wildlifeSightings/
│   │   │   ├── acartiaTaxa.js (4118 B)
│   │   │   ├── acartiaTaxa.test.mjs (1324 B)
│   │   │   ├── acquisition.test.mjs (41419 B)
│   │   │   ├── analystRecords.test.mjs (2304 B)
│   │   │   ├── billboardModel.js (3677 B)
│   │   │   ├── bounds.js (1625 B)
│   │   │   ├── cache.integration.test.mjs (3390 B)
│   │   │   ├── cards.js (10095 B)
│   │   │   ├── cards.test.mjs (21189 B)
│   │   │   ├── controls.js (12082 B)
│   │   │   ├── density.js (15594 B)
│   │   │   ├── density.test.mjs (17163 B)
│   │   │   ├── gridViewport.js (6130 B)
│   │   │   ├── gridViewport.test.mjs (4485 B)
│   │   │   ├── iconCollection.js (3324 B)
│   │   │   ├── index.js (3574 B)
│   │   │   ├── lifecycle.js (29524 B)
│   │   │   ├── model.js (6468 B)
│   │   │   ├── model.perf.test.mjs (2645 B)
│   │   │   ├── model.test.mjs (4615 B)
│   │   │   ├── ownership.test.mjs (73331 B)
│   │   │   ├── performance.js (3550 B)
│   │   │   ├── performance.test.mjs (9160 B)
│   │   │   ├── photoText.js (994 B)
│   │   │   ├── photos.js (4995 B)
│   │   │   ├── photos.test.mjs (4269 B)
│   │   │   ├── policy.js (4218 B)
│   │   │   ├── records.js (12297 B)
│   │   │   ├── records.test.mjs (17570 B)
│   │   │   ├── render.perf.test.mjs (6754 B)
│   │   │   ├── renderPerformanceFixtures.mjs (5529 B)
│   │   │   ├── rendering.js (20365 B)
│   │   │   ├── rendering.test.mjs (16574 B)
│   │   │   ├── selection.js (18287 B)
│   │   │   ├── selection.test.mjs (13652 B)
│   │   │   ├── source.js (22257 B)
│   │   │   ├── source.test.mjs (28326 B)
│   │   │   ├── sprites.js (4350 B)
│   │   │   ├── sprites.test.mjs (5927 B)
│   │   │   ├── view.js (561 B)
│   │   │   ├── viewport.js (1717 B)
│   │   │   └── viewport.test.mjs (4095 B)
│   │   ├── wind/
│   │   │   ├── fieldUnavailableLocale.test.mjs (600 B)
│   │   │   ├── fields.js (5382 B)
│   │   │   ├── fields.test.mjs (4260 B)
│   │   │   ├── gpuRendering.js (5113 B)
│   │   │   ├── gpuRendering.test.mjs (5762 B)
│   │   │   ├── index.js (18147 B)
│   │   │   ├── index.test.mjs (18796 B)
│   │   │   ├── inspection.js (3774 B)
│   │   │   ├── inspection.test.mjs (2124 B)
│   │   │   ├── inspectionMarker.js (2671 B)
│   │   │   ├── inspectionMarker.test.mjs (4420 B)
│   │   │   ├── model.js (2206 B)
│   │   │   ├── model.test.mjs (942 B)
│   │   │   ├── presentation.js (4372 B)
│   │   │   ├── presentation.test.mjs (1723 B)
│   │   │   ├── relief.js (2376 B)
│   │   │   ├── relief.test.mjs (3195 B)
│   │   │   ├── rendering.js (26868 B)
│   │   │   ├── rendering.test.mjs (36580 B)
│   │   │   ├── source.js (4545 B)
│   │   │   ├── source.test.mjs (7665 B)
│   │   │   ├── staleInfo.test.mjs (1295 B)
│   │   │   ├── streamlines.d.ts (1246 B)
│   │   │   ├── streamlines.js (5645 B)
│   │   │   ├── streamlines.test.mjs (4011 B)
│   │   │   ├── valueAt.test.mjs (2316 B)
│   │   │   ├── windProblemLocale.test.mjs (1745 B)
│   │   │   └── windUpstreamReason.test.mjs (2891 B)
│   │   └── enrichmentRateLimitRetry.test.mjs (5507 B)
│   ├── library/
│   │   ├── entries/
│   │   │   ├── ak-statewide-imagery.json (1416 B)
│   │   │   ├── amsterdam-traffic-cameras.json (1440 B)
│   │   │   ├── ar-statewide-imagery.json (1370 B)
│   │   │   ├── az-statewide-imagery.json (1230 B)
│   │   │   ├── bayern-dop40.json (1411 B)
│   │   │   ├── bismarck-mandan-nd.json (1458 B)
│   │   │   ├── bkg-topplus-open.json (913 B)
│   │   │   ├── cctv-florida-fl511.json (836 B)
│   │   │   ├── cctv-lithuania.json (886 B)
│   │   │   ├── cctv-nyc-dot.json (867 B)
│   │   │   ├── ct-statewide-imagery.json (1455 B)
│   │   │   ├── dakota-county-mn.json (1433 B)
│   │   │   ├── dc-statewide-imagery.json (1359 B)
│   │   │   ├── de-statewide-imagery.json (1569 B)
│   │   │   ├── ee-maa-amet-ortofoto.json (1327 B)
│   │   │   ├── eia-power-plants.json (2017 B)
│   │   │   ├── epa-superfund-sites.json (1173 B)
│   │   │   ├── epa-toxic-release-facilities.json (1392 B)
│   │   │   ├── epc-england-wales.json (2234 B)
│   │   │   ├── fema-usa-structures.json (2105 B)
│   │   │   ├── gbif-occurrence-density.json (1498 B)
│   │   │   ├── gdacs-disaster-alerts.json (1461 B)
│   │   │   ├── grand-forks-nd.json (1490 B)
│   │   │   ├── gsi-japan-map.json (915 B)
│   │   │   ├── gsi-japan-photo.json (1316 B)
│   │   │   ├── gvp-holocene-volcanoes.json (1453 B)
│   │   │   ├── ia-statewide-imagery.json (1398 B)
│   │   │   ├── id-statewide-imagery.json (1431 B)
│   │   │   ├── ign-orthophotos-france.json (1380 B)
│   │   │   ├── il-statewide-imagery.json (1388 B)
│   │   │   ├── imf-portwatch-chokepoints.json (1319 B)
│   │   │   ├── imf-portwatch-disruptions.json (1632 B)
│   │   │   ├── in-statewide-imagery.json (1448 B)
│   │   │   ├── jrc-surface-water.json (1283 B)
│   │   │   ├── kartverket-admin-units.json (1333 B)
│   │   │   ├── kartverket-cadastre.json (1141 B)
│   │   │   ├── kartverket-depth.json (2573 B)
│   │   │   ├── kartverket-hillshade.json (1101 B)
│   │   │   ├── kartverket-nautical-charts.json (1000 B)
│   │   │   ├── kartverket-terrain-relief.json (1106 B)
│   │   │   ├── kartverket-topo-grey.json (987 B)
│   │   │   ├── kartverket-topo.json (977 B)
│   │   │   ├── kartverket-toporaster.json (986 B)
│   │   │   ├── ks-statewide-imagery.json (1356 B)
│   │   │   ├── ky-statewide-imagery.json (1371 B)
│   │   │   ├── lake-county-in.json (1370 B)
│   │   │   ├── lawrence-ks.json (1388 B)
│   │   │   ├── lee-county-fl.json (1461 B)
│   │   │   ├── loudoun-county-va.json (1457 B)
│   │   │   ├── louisville-lojic-ky.json (1426 B)
│   │   │   ├── ma-statewide-imagery.json (1305 B)
│   │   │   ├── macrostrat-geology.json (1966 B)
│   │   │   ├── mapterhorn-terrain.json (1030 B)
│   │   │   ├── maris-ms.json (1318 B)
│   │   │   ├── md-statewide-imagery.json (1361 B)
│   │   │   ├── me-statewide-imagery.json (1361 B)
│   │   │   ├── mi-statewide-imagery.json (1442 B)
│   │   │   ├── mountain-village-co.json (1416 B)
│   │   │   ├── ms-statewide-imagery.json (1244 B)
│   │   │   ├── mt-statewide-imagery.json (1355 B)
│   │   │   ├── naip.json (1361 B)
│   │   │   ├── nasa-black-marble.json (1085 B)
│   │   │   ├── nasa-eonet-events.json (1568 B)
│   │   │   ├── nc-statewide-imagery.json (1390 B)
│   │   │   ├── nctcog-tx.json (1442 B)
│   │   │   ├── nd-statewide-imagery.json (1354 B)
│   │   │   ├── new-orleans-rpc-la.json (1518 B)
│   │   │   ├── nh-statewide-imagery.json (1370 B)
│   │   │   ├── nj-statewide-imagery.json (1486 B)
│   │   │   ├── noaa-tide-stations.json (1197 B)
│   │   │   ├── nrw-dop.json (1431 B)
│   │   │   ├── nsw-imagery.json (1279 B)
│   │   │   ├── ntad-national-bridges.json (1684 B)
│   │   │   ├── nwa-benton-washington-ar.json (1445 B)
│   │   │   ├── nws-active-alerts.json (1439 B)
│   │   │   ├── ny-statewide-imagery.json (1262 B)
│   │   │   ├── oakland-county-mi.json (1470 B)
│   │   │   ├── oh-statewide-imagery.json (1265 B)
│   │   │   ├── or-statewide-imagery.json (1362 B)
│   │   │   ├── pa-statewide-imagery.json (1390 B)
│   │   │   ├── pl-ortofotomapa.json (1463 B)
│   │   │   ├── pnoa-ma.json (1475 B)
│   │   │   ├── portland-metro-or.json (1425 B)
│   │   │   ├── pt-dgt-ortos.json (1384 B)
│   │   │   ├── ri-statewide-imagery.json (1251 B)
│   │   │   ├── swisstopo-swissimage.json (1620 B)
│   │   │   ├── tx-statewide-imagery.json (1357 B)
│   │   │   ├── union-county-oh.json (1513 B)
│   │   │   ├── usgs-hydrography.json (1037 B)
│   │   │   ├── usgs-topo.json (1026 B)
│   │   │   ├── va-statewide-imagery.json (1310 B)
│   │   │   ├── vt-statewide-imagery.json (1370 B)
│   │   │   ├── wallonie-ortho.json (1402 B)
│   │   │   ├── wi-statewide-imagery.json (1388 B)
│   │   │   ├── wri-global-power-plants.json (1910 B)
│   │   │   └── wv-statewide-imagery.json (1443 B)
│   │   ├── camera.js (2440 B)
│   │   ├── camera.test.mjs (1976 B)
│   │   ├── catalog.js (11750 B)
│   │   ├── catalog.test.mjs (1692 B)
│   │   ├── controller.js (20248 B)
│   │   ├── controller.test.mjs (27361 B)
│   │   ├── datasetLayer.test.mjs (13261 B)
│   │   ├── extent.js (3523 B)
│   │   ├── extent.test.mjs (1920 B)
│   │   ├── formats.js (16084 B)
│   │   ├── formats.test.mjs (9331 B)
│   │   ├── layers.js (32866 B)
│   │   ├── ledger.json (2997 B)
│   │   ├── libraryLocationHistory.test.mjs (4429 B)
│   │   ├── manifest.js (28540 B)
│   │   ├── manifest.test.mjs (8088 B)
│   │   ├── outlines.js (3939 B)
│   │   ├── outlines.test.mjs (2941 B)
│   │   ├── parquet.js (11930 B)
│   │   ├── parquet.test.mjs (14885 B)
│   │   ├── proxy.js (19479 B)
│   │   ├── proxy.test.mjs (8223 B)
│   │   ├── relief.js (4132 B)
│   │   ├── relief.test.mjs (3171 B)
│   │   ├── selection.js (4723 B)
│   │   ├── selection.test.mjs (2974 B)
│   │   ├── source.js (21228 B)
│   │   ├── source.test.mjs (3281 B)
│   │   ├── tileLayer.test.mjs (8671 B)
│   │   ├── viewLayer.test.mjs (10299 B)
│   │   └── warningIdentity.test.mjs (5788 B)
│   ├── maps/
│   │   ├── attribution.js (2337 B)
│   │   ├── availability.js (939 B)
│   │   ├── catalog.js (1089 B)
│   │   ├── controller.js (24636 B)
│   │   ├── controller.test.mjs (47970 B)
│   │   ├── credits.js (825 B)
│   │   ├── credits.test.mjs (944 B)
│   │   ├── defaultSources.js (2922 B)
│   │   ├── engine.js (1800 B)
│   │   ├── globeEngine.js (12318 B)
│   │   ├── globeEngine.test.mjs (16446 B)
│   │   ├── googleTokens.js (2133 B)
│   │   ├── googleTokens.test.mjs (3002 B)
│   │   ├── imageryComparison.js (4200 B)
│   │   ├── imageryHost.js (1899 B)
│   │   ├── imageryHost.test.mjs (2755 B)
│   │   ├── keylessTerrain.js (342 B)
│   │   ├── labelNames.js (532 B)
│   │   ├── map-subscription-ownership.test.mjs (2702 B)
│   │   ├── registry.js (745 B)
│   │   ├── startupRoute.js (602 B)
│   │   ├── terrainRetry.js (5556 B)
│   │   └── terrainRetry.test.mjs (10269 B)
│   ├── overlays/
│   │   ├── canvasPixelRatio.js (2788 B)
│   │   ├── canvasPixelRatio.test.mjs (2806 B)
│   │   ├── wildlifeSightingOverlay.test.mjs (5633 B)
│   │   ├── worldOverlay.js (108942 B)
│   │   ├── worldOverlay.test.mjs (117214 B)
│   │   ├── worldOverlayActionsView.test.mjs (4078 B)
│   │   ├── worldOverlayAllocation.test.mjs (18349 B)
│   │   ├── worldOverlayAllocation.worker.mjs (43522 B)
│   │   ├── worldOverlayChrome.js (1029 B)
│   │   ├── worldOverlayDraw.js (41107 B)
│   │   ├── worldOverlayDraw.test.mjs (27622 B)
│   │   ├── worldOverlayTokens.js (9776 B)
│   │   └── worldOverlayTokens.test.mjs (1043 B)
│   ├── queries/
│   │   ├── heights.js (7825 B)
│   │   └── heights.test.mjs (10781 B)
│   ├── render/
│   │   ├── camera/
│   │   │   ├── events.js (7147 B)
│   │   │   ├── events.test.mjs (3049 B)
│   │   │   ├── followTransition.js (3851 B)
│   │   │   ├── poseSignature.js (752 B)
│   │   │   └── poseSignature.test.mjs (1317 B)
│   │   ├── cesium/
│   │   │   ├── fixtures/
│   │   │   │   └── fakeDepthScene.mjs (11895 B)
│   │   │   ├── appRenderer.js (9061 B)
│   │   │   ├── appRenderer.test.mjs (13469 B)
│   │   │   ├── application.js (520 B)
│   │   │   ├── applicationViewer.js (6215 B)
│   │   │   ├── applicationViewer.test.mjs (4683 B)
│   │   │   ├── camera.js (26391 B)
│   │   │   ├── cameraControls.js (11952 B)
│   │   │   ├── cameraControls.test.mjs (10622 B)
│   │   │   ├── cameraGoldens.js (14002 B)
│   │   │   ├── cameraGoldens.test.mjs (3679 B)
│   │   │   ├── cameraInput.js (4136 B)
│   │   │   ├── cameraInput.test.mjs (1806 B)
│   │   │   ├── cameraPort.test.mjs (22393 B)
│   │   │   ├── cardPreviews.js (28107 B)
│   │   │   ├── commandDrag.js (3119 B)
│   │   │   ├── commandDrag.test.mjs (4092 B)
│   │   │   ├── common.js (6334 B)
│   │   │   ├── common.test.mjs (4444 B)
│   │   │   ├── controlledCamera.js (7705 B)
│   │   │   ├── controlledCamera.test.mjs (12251 B)
│   │   │   ├── creditKeyboard.js (3182 B)
│   │   │   ├── creditKeyboard.test.mjs (8749 B)
│   │   │   ├── credits.js (12586 B)
│   │   │   ├── credits.test.mjs (14484 B)
│   │   │   ├── ctrlWheelZoom.js (2347 B)
│   │   │   ├── draw.js (244666 B)
│   │   │   ├── draw.test.mjs (346417 B)
│   │   │   ├── drawFields.js (24547 B)
│   │   │   ├── drawFields.test.mjs (25381 B)
│   │   │   ├── drawHit.js (1003 B)
│   │   │   ├── drawIconMoves.test.mjs (2193 B)
│   │   │   ├── drawLineAges.test.mjs (13812 B)
│   │   │   ├── drawLineBreaks.test.mjs (11472 B)
│   │   │   ├── drawMeshes.js (6046 B)
│   │   │   ├── drawModels.js (48396 B)
│   │   │   ├── drawModels.test.mjs (6034 B)
│   │   │   ├── drawQuads.js (12781 B)
│   │   │   ├── drawStreamlines.js (16058 B)
│   │   │   ├── drawStreamlines.test.mjs (17478 B)
│   │   │   ├── edgeGroupHandoff.test.mjs (2888 B)
│   │   │   ├── edgeHandoffCrossMove.test.mjs (3419 B)
│   │   │   ├── edgeHandoffRepeatRead.test.mjs (3028 B)
│   │   │   ├── effects.js (15233 B)
│   │   │   ├── effects.test.mjs (14168 B)
│   │   │   ├── fillHandoffRepeatRead.test.mjs (3830 B)
│   │   │   ├── fillHandoffReversedOrder.test.mjs (2887 B)
│   │   │   ├── fillHandoffTwoSets.test.mjs (3552 B)
│   │   │   ├── fillReleaseOneWrite.test.mjs (2488 B)
│   │   │   ├── follow.js (15534 B)
│   │   │   ├── follow.test.mjs (10582 B)
│   │   │   ├── frame.js (12242 B)
│   │   │   ├── frame.test.mjs (8650 B)
│   │   │   ├── freeLookLimit.js (2219 B)
│   │   │   ├── globe.js (25890 B)
│   │   │   ├── globe.test.mjs (28711 B)
│   │   │   ├── globeJumpNadirRoll.test.mjs (3542 B)
│   │   │   ├── google3d.js (9161 B)
│   │   │   ├── google3d.test.mjs (10135 B)
│   │   │   ├── gpuIcons.js (39762 B)
│   │   │   ├── gpuIcons.test.mjs (55592 B)
│   │   │   ├── harness.js (9250 B)
│   │   │   ├── heights.js (7172 B)
│   │   │   ├── heights.test.mjs (6649 B)
│   │   │   ├── iconOrientation.js (7396 B)
│   │   │   ├── iconSetPrimitive.js (54630 B)
│   │   │   ├── iconSetPrimitive.test.mjs (12105 B)
│   │   │   ├── imagery.js (33314 B)
│   │   │   ├── imageryFrames.js (19346 B)
│   │   │   ├── imageryFrames.test.mjs (18229 B)
│   │   │   ├── imageryLookAhead.js (12049 B)
│   │   │   ├── imageryLookAhead.test.mjs (9593 B)
│   │   │   ├── input.js (18354 B)
│   │   │   ├── input.test.mjs (16821 B)
│   │   │   ├── internals.js (10245 B)
│   │   │   ├── internals.test.mjs (11382 B)
│   │   │   ├── mapEngine.js (3753 B)
│   │   │   ├── mapImagery.js (2469 B)
│   │   │   ├── mapSources.test.mjs (12695 B)
│   │   │   ├── mapTerrain.js (2462 B)
│   │   │   ├── nativeClick.js (5199 B)
│   │   │   ├── nativeClick.test.mjs (6499 B)
│   │   │   ├── pending-sheet.test.mjs (1865 B)
│   │   │   ├── perimeterFillMigration.test.mjs (2570 B)
│   │   │   ├── perimeterMarkerOrder.test.mjs (2322 B)
│   │   │   ├── pickMemo.js (1530 B)
│   │   │   ├── plugin.js (437 B)
│   │   │   ├── ports.js (32070 B)
│   │   │   ├── ports.test.mjs (37959 B)
│   │   │   ├── quality.js (15327 B)
│   │   │   ├── quality.test.mjs (13254 B)
│   │   │   ├── query.js (18804 B)
│   │   │   ├── query.test.mjs (10274 B)
│   │   │   ├── railRouteOrder.test.mjs (2115 B)
│   │   │   ├── renderFailure.js (6079 B)
│   │   │   ├── renderFailure.test.mjs (17880 B)
│   │   │   ├── renderLoopFixture.mjs (2291 B)
│   │   │   ├── route_paused_update.test.mjs (4598 B)
│   │   │   ├── route_reduced_motion_tiles.test.mjs (1122 B)
│   │   │   ├── sceneCommandRelease.js (2496 B)
│   │   │   ├── sceneCommandRelease.test.mjs (3598 B)
│   │   │   ├── sceneOcclusionProbe.js (5591 B)
│   │   │   ├── sceneOcclusionProbe.test.mjs (23637 B)
│   │   │   ├── sceneRenderer.js (4624 B)
│   │   │   ├── screenModulation.js (24395 B)
│   │   │   ├── screenModulation.test.mjs (20195 B)
│   │   │   ├── setBlend.js (7921 B)
│   │   │   ├── setBlend.test.mjs (10817 B)
│   │   │   ├── starrySky.js (14732 B)
│   │   │   ├── starrySky.test.mjs (8532 B)
│   │   │   ├── terrainTiles.js (4947 B)
│   │   │   ├── terrainTiles.test.mjs (5472 B)
│   │   │   ├── tileRequests.js (2006 B)
│   │   │   ├── tileRequests.test.mjs (2117 B)
│   │   │   ├── unbound.js (694 B)
│   │   │   ├── unboundFlameMotion.test.mjs (2105 B)
│   │   │   ├── uploadProbe.js (3097 B)
│   │   │   ├── uploadProbe.test.mjs (3039 B)
│   │   │   ├── viewSheetSubscribers.test.mjs (6723 B)
│   │   │   ├── viewers.js (1158 B)
│   │   │   ├── zoomOutGuard.js (9305 B)
│   │   │   └── zoomOutGuard.test.mjs (23866 B)
│   │   ├── conformance/
│   │   │   ├── checks/
│   │   │   │   ├── camera.js (34014 B)
│   │   │   │   └── ports.js (258679 B)
│   │   │   ├── goldens/
│   │   │   │   ├── visual/
│   │   │   │   │   ├── city-city.png (15073 B) [binary]
│   │   │   │   │   ├── city-orbit.png (9715 B) [binary]
│   │   │   │   │   ├── city-street.png (8832 B) [binary]
│   │   │   │   │   ├── fields-regional.png (5365 B) [binary]
│   │   │   │   │   ├── icons-tilted.png (24159 B) [binary]
│   │   │   │   │   ├── icons-top.png (25534 B) [binary]
│   │   │   │   │   ├── lines-tilted.png (10142 B) [binary]
│   │   │   │   │   ├── lines-top.png (10929 B) [binary]
│   │   │   │   │   ├── manifest.json (455 B)
│   │   │   │   │   ├── meshes-oblique.png (5785 B) [binary]
│   │   │   │   │   ├── models-oblique.png (12776 B) [binary]
│   │   │   │   │   ├── points-top.png (17195 B) [binary]
│   │   │   │   │   ├── quads-oblique.png (8475 B) [binary]
│   │   │   │   │   ├── shapes-lit-tilted.png (7015 B) [binary]
│   │   │   │   │   ├── shapes-tilted.png (8853 B) [binary]
│   │   │   │   │   └── shapes-top.png (5735 B) [binary]
│   │   │   │   └── camera.json (84391 B)
│   │   │   ├── cameraRunner.js (8746 B)
│   │   │   ├── cameraRunner.test.mjs (1631 B)
│   │   │   ├── cameraScripts.js (16925 B)
│   │   │   ├── expect.js (2414 B)
│   │   │   ├── index.d.ts (7273 B)
│   │   │   ├── index.js (5766 B)
│   │   │   ├── partsModel.js (8119 B)
│   │   │   ├── scenes.js (17514 B)
│   │   │   ├── scenes.test.mjs (7852 B)
│   │   │   ├── vectorTileFixture.js (2837 B)
│   │   │   └── visual.js (8807 B)
│   │   ├── contract/
│   │   │   ├── camera.d.ts (15589 B)
│   │   │   ├── common.d.ts (7710 B)
│   │   │   ├── contract.test.mjs (7969 B)
│   │   │   ├── credits.d.ts (1321 B)
│   │   │   ├── draw.d.ts (35603 B)
│   │   │   ├── effects.d.ts (4425 B)
│   │   │   ├── flyToBoundsCentre.test.mjs (27129 B)
│   │   │   ├── frame.d.ts (4351 B)
│   │   │   ├── globe.d.ts (16652 B)
│   │   │   ├── index.d.ts (1501 B)
│   │   │   ├── index.js (8970 B)
│   │   │   ├── input.d.ts (5439 B)
│   │   │   ├── legacyDrawSet.test.mjs (2092 B)
│   │   │   ├── quality.d.ts (3202 B)
│   │   │   ├── query.d.ts (6441 B)
│   │   │   └── renderer.d.ts (9711 B)
│   │   ├── input/
│   │   │   ├── router.d.ts (1506 B)
│   │   │   ├── router.js (8737 B)
│   │   │   ├── router.test.mjs (5290 B)
│   │   │   └── wheel.js (1190 B)
│   │   ├── motion/
│   │   │   ├── iconBook.js (5512 B)
│   │   │   ├── iconBook.test.mjs (6356 B)
│   │   │   ├── iconMotion.d.ts (1944 B)
│   │   │   ├── iconMotion.js (9528 B)
│   │   │   └── iconMotion.test.mjs (8679 B)
│   │   ├── occlusion/
│   │   │   ├── depthProbe.js (27882 B)
│   │   │   ├── depthProbe.test.mjs (4560 B)
│   │   │   └── index.js (271 B)
│   │   ├── stub/
│   │   │   ├── camera.d.ts (1707 B)
│   │   │   ├── camera.js (25031 B)
│   │   │   ├── harness.d.ts (208 B)
│   │   │   ├── harness.js (1929 B)
│   │   │   ├── index.js (80388 B)
│   │   │   ├── math.js (1890 B)
│   │   │   ├── stub.test.mjs (15225 B)
│   │   │   ├── viewRectangle.d.ts (323 B)
│   │   │   └── viewRectangle.js (5237 B)
│   │   ├── applicationHooks.js (3104 B)
│   │   ├── baseTilesets.js (953 B)
│   │   ├── cesiumAllowList.json (3 B)
│   │   ├── color.js (6833 B)
│   │   ├── color.test.mjs (2566 B)
│   │   ├── creditMarkup.js (4263 B)
│   │   ├── creditMarkup.test.mjs (2658 B)
│   │   ├── horizonCull.js (2989 B)
│   │   ├── horizonCull.test.mjs (4819 B)
│   │   ├── modelParts.d.ts (3495 B)
│   │   ├── modelParts.js (23591 B)
│   │   ├── modelParts.test.mjs (19516 B)
│   │   ├── neutralExports.test.mjs (5998 B)
│   │   ├── noCesiumOutsideRender.test.mjs (17444 B)
│   │   ├── recession.d.ts (1930 B)
│   │   ├── recession.js (6193 B)
│   │   ├── recession.test.mjs (3257 B)
│   │   ├── rendererOf.js (18843 B)
│   │   ├── rendererOf.test.mjs (10472 B)
│   │   ├── unboundCamera.test.mjs (19509 B)
│   │   ├── viewCentre.js (929 B)
│   │   ├── viewerAccess.test.mjs (5788 B)
│   │   ├── viewerAccessAllowList.json (3 B)
│   │   ├── weather.d.ts (485 B)
│   │   ├── weather.js (1500 B)
│   │   └── weather.test.mjs (1037 B)
│   ├── scenes/
│   │   ├── dataPacks/
│   │   │   ├── controller.js (858 B)
│   │   │   ├── geometry.js (2399 B)
│   │   │   ├── presentation.js (8408 B)
│   │   │   ├── presentation.test.mjs (10409 B)
│   │   │   └── presentationView.test.mjs (5390 B)
│   │   ├── packs/
│   │   │   ├── defaults.js (408 B)
│   │   │   ├── nepal.js (1013 B)
│   │   │   ├── registry.js (831 B)
│   │   │   └── registry.test.mjs (1844 B)
│   │   ├── cameraMotion.js (2794 B)
│   │   ├── cameraMotion.test.mjs (2594 B)
│   │   ├── director.js (109495 B)
│   │   ├── director.test.mjs (115429 B)
│   │   ├── directorStorageNotices.test.mjs (1450 B)
│   │   ├── interactions.js (5021 B)
│   │   ├── interactionsView.test.mjs (8768 B)
│   │   ├── nepalEvidencePack.js (10219 B)
│   │   ├── playbackAdapter.js (4191 B)
│   │   ├── project.js (15095 B)
│   │   ├── recipes.js (27774 B)
│   │   ├── scenePolicy.js (4147 B)
│   │   ├── scenePolicy.test.mjs (8400 B)
│   │   ├── sceneSaveError.js (2057 B)
│   │   ├── sceneSaveError.test.mjs (2829 B)
│   │   ├── sceneTitleDisplay.test.mjs (6635 B)
│   │   ├── sharing.js (13864 B)
│   │   ├── sharingDialogs.test.mjs (6280 B)
│   │   ├── shotPresentation.js (6558 B)
│   │   ├── storyTags.js (1017 B)
│   │   ├── storyThumb.js (5442 B)
│   │   └── storyThumb.test.mjs (5365 B)
│   ├── sdr/
│   │   ├── adsbDecoder.js (21017 B)
│   │   ├── adsbDecoder.test.mjs (23797 B)
│   │   ├── controller.js (71764 B)
│   │   ├── controller.test.mjs (72701 B)
│   │   ├── gain.js (4554 B)
│   │   ├── gain.test.mjs (2932 B)
│   │   ├── hackrfOne.js (5828 B)
│   │   ├── hackrfOne.test.mjs (3023 B)
│   │   ├── sdr.worker.js (6048 B)
│   │   ├── sdrAudioWorklet.js (5152 B)
│   │   ├── sdrAudioWorklet.test.mjs (7843 B)
│   │   ├── sdrLocaleSwitch.test.mjs (1500 B)
│   │   ├── sdrSeekLocalized.test.mjs (2715 B)
│   │   ├── spectrum.js (5784 B)
│   │   ├── spectrum.test.mjs (3811 B)
│   │   ├── usbDevices.js (8072 B)
│   │   ├── usbDevices.test.mjs (6838 B)
│   │   └── workerAdmission.test.mjs (20518 B)
│   ├── search/
│   │   ├── alpsGeocoder.js (1838 B)
│   │   ├── coordinate-empty-components.test.mjs (518 B)
│   │   ├── coordinateGeocoder.js (1762 B)
│   │   ├── coordinateParser.js (7233 B)
│   │   ├── coordinateParser.test.mjs (7378 B)
│   │   ├── defaults.js (5130 B)
│   │   ├── geospatial.js (2792 B)
│   │   ├── geospatial.test.mjs (7404 B)
│   │   ├── google.js (2260 B)
│   │   ├── gridReference.js (9786 B)
│   │   ├── gridReference.test.mjs (12486 B)
│   │   ├── http.js (4197 B)
│   │   ├── index.js (584 B)
│   │   ├── nominatim.js (1419 B)
│   │   ├── nominatim.test.mjs (6389 B)
│   │   ├── offlineGeocoders.test.mjs (8184 B)
│   │   ├── photonSetting.js (280 B)
│   │   ├── photonSetting.test.mjs (2875 B)
│   │   ├── placeSearch.js (2213 B)
│   │   ├── placeSearch.test.mjs (5247 B)
│   │   ├── placeSuggestions.js (9028 B)
│   │   ├── placeSuggestions.test.mjs (9833 B)
│   │   ├── plusCode.js (3061 B)
│   │   └── presetGeocoder.js (3107 B)
│   ├── services/
│   │   ├── application.js (2086 B)
│   │   ├── boundary-probe-recovery.test.mjs (1348 B)
│   │   ├── fixedIndex.js (1047 B)
│   │   ├── groundFloor.js (30581 B)
│   │   ├── groundFloor.test.mjs (7613 B)
│   │   ├── groundSnap.js (14747 B)
│   │   ├── groundSnap.test.mjs (9170 B)
│   │   ├── meshFloorSampler.js (14602 B)
│   │   ├── requests.js (8728 B)
│   │   ├── requests.test.mjs (11529 B)
│   │   ├── signedZeroDedupe.test.mjs (1125 B)
│   │   ├── terrainHeights.js (15237 B)
│   │   └── terrainHeights.test.mjs (8208 B)
│   ├── share/
│   │   ├── follow.js (5962 B)
│   │   ├── legacyShareState.js (3551 B)
│   │   ├── legacyShareState.test.mjs (12447 B)
│   │   ├── shareLinkPath.js (1885 B)
│   │   ├── shareLinkPath.test.mjs (1517 B)
│   │   ├── viewCodec.js (56347 B)
│   │   ├── viewCodec.test.mjs (60495 B)
│   │   ├── wire.js (8191 B)
│   │   └── wire.test.mjs (5761 B)
│   ├── sky/
│   │   ├── assets.js (1440 B)
│   │   ├── icrf.js (912 B)
│   │   ├── index.js (521 B)
│   │   ├── stars.js (4354 B)
│   │   └── stars.test.mjs (4523 B)
│   ├── sources/
│   │   ├── live/
│   │   │   ├── aircraft.js (9654 B)
│   │   │   ├── contract.js (7699 B)
│   │   │   ├── contract.test.mjs (23207 B)
│   │   │   ├── index.js (473 B)
│   │   │   ├── standalone.js (10325 B)
│   │   │   ├── standalone.test.mjs (814 B)
│   │   │   └── vessels.js (5796 B)
│   │   ├── adsbFields.js (2437 B)
│   │   ├── adsbFields.test.mjs (904 B)
│   │   ├── adsbRecords.js (15380 B)
│   │   ├── adsbRecords.test.mjs (10969 B)
│   │   ├── capability.js (737 B)
│   │   ├── cctvTypes.js (836 B)
│   │   ├── eventPacks.js (751 B)
│   │   ├── featureGeometry.js (10770 B)
│   │   ├── featureGeometry.test.mjs (1118 B)
│   │   ├── featureSource.js (574 B)
│   │   ├── gbfsStations.js (6562 B)
│   │   ├── gbfsStations.test.mjs (8928 B)
│   │   ├── httpBody.js (4228 B)
│   │   ├── httpBody.test.mjs (4758 B)
│   │   ├── httpUrl.js (1719 B)
│   │   ├── infrastructureData.js (5480 B)
│   │   ├── militaryTileGeometry.js (11038 B)
│   │   ├── militaryTileGeometry.test.mjs (12091 B)
│   │   ├── nominatim.js (3991 B)
│   │   ├── nominatimOutlines.js (5990 B)
│   │   ├── nominatimOutlines.test.mjs (7517 B)
│   │   ├── nominatimStatus.js (1405 B)
│   │   ├── openFreeMap.js (12436 B)
│   │   ├── openFreeMap.test.mjs (12831 B)
│   │   ├── openFreeMapCardMap.js (5301 B)
│   │   ├── openFreeMapOutlines.js (22899 B)
│   │   ├── openFreeMapOutlines.test.mjs (11516 B)
│   │   ├── openFreeMapOutlinesEdges.test.mjs (14577 B)
│   │   ├── osmFeatures.js (1939 B)
│   │   ├── osmFeatures.test.mjs (3038 B)
│   │   ├── overpass.js (1305 B)
│   │   ├── overpassFeatures.js (8525 B)
│   │   ├── overpassFeatures.test.mjs (10692 B)
│   │   ├── overpassFeaturesRecords.js (2775 B)
│   │   ├── overpassRoads.js (768 B)
│   │   ├── phaseTiming.js (1332 B)
│   │   ├── phaseTiming.test.mjs (1376 B)
│   │   ├── protocols.test.mjs (3747 B)
│   │   ├── proxyRows.js (1165 B)
│   │   ├── radioBrowser.js (3779 B)
│   │   ├── railService.js (36070 B)
│   │   ├── rateLimit.js (1177 B)
│   │   ├── rateLimit.test.mjs (630 B)
│   │   ├── reference.js (1987 B)
│   │   ├── reference.test.mjs (1780 B)
│   │   ├── reference_unqualified.test.mjs (1118 B)
│   │   ├── requestDeadline.js (1531 B)
│   │   ├── retryAfter.js (1229 B)
│   │   ├── sourceSlot.js (1587 B)
│   │   ├── tle.js (2920 B)
│   │   ├── transitHistory.js (2973 B)
│   │   ├── transitHistoryStore.js (15692 B)
│   │   ├── transitService.js (14355 B)
│   │   ├── vectorTiles.js (20260 B)
│   │   ├── vectorTiles.test.mjs (16494 B)
│   │   └── windBody.js (1225 B)
│   ├── standalone/
│   │   ├── application.js (4231 B)
│   │   ├── catalog.js (1252 B)
│   │   ├── controls.js (572 B)
│   │   ├── data.js (271 B)
│   │   ├── layerSources.js (4333 B)
│   │   ├── layerSources.test.mjs (1488 B)
│   │   ├── placeSearch.js (97 B)
│   │   ├── scene.js (377 B)
│   │   ├── startupChrome.js (691 B)
│   │   ├── toolCatalog.js (926 B)
│   │   └── tools.js (863 B)
│   ├── stories/
│   │   ├── boot.js (4720 B)
│   │   ├── boot.test.mjs (7034 B)
│   │   ├── catalog.js (10898 B)
│   │   ├── controller.js (48307 B)
│   │   ├── controller.test.mjs (50874 B)
│   │   ├── format.js (2790 B)
│   │   ├── gevLogo.js (8060 B)
│   │   ├── gevPlayer.js (5556 B)
│   │   ├── gevPlayer.test.mjs (9757 B)
│   │   ├── keyboard.js (1675 B)
│   │   ├── keyboard.test.mjs (2877 B)
│   │   ├── storyMeta.js (4180 B)
│   │   ├── thumbs.js (4499 B)
│   │   └── thumbs.test.mjs (2849 B)
│   ├── styles/
│   │   ├── anime.js (2756 B)
│   │   ├── noir.js (2041 B)
│   │   ├── retro.js (8149 B)
│   │   ├── styleStages.js (1096 B)
│   │   ├── surveillance.js (11893 B)
│   │   └── thermal.js (14384 B)
│   ├── testSupport/
│   │   ├── airQualityViewer.mjs (2442 B)
│   │   ├── aircraftFeedLatency.mjs (7536 B)
│   │   ├── aircraftFeedSim.mjs (15855 B)
│   │   ├── applicationHtml.mjs (1504 B)
│   │   ├── cctvPackFixture.mjs (3221 B)
│   │   ├── cctvProviderHarness.mjs (2810 B)
│   │   ├── clickCamera.mjs (4113 B)
│   │   ├── dataLayerManager.mjs (660 B)
│   │   ├── demGround.mjs (733 B)
│   │   ├── domAssert.mjs (627 B)
│   │   ├── fakeCameraPort.mjs (10725 B)
│   │   ├── fakeCesiumScene.mjs (10379 B)
│   │   ├── fakeCreditsPort.mjs (1120 B)
│   │   ├── fakeDrawPort.mjs (3809 B)
│   │   ├── fakeDrawScene.mjs (1250 B)
│   │   ├── fakeFramePort.mjs (2105 B)
│   │   ├── fakeGlobePort.mjs (3260 B)
│   │   ├── fakeGroundRenderer.mjs (7353 B)
│   │   ├── fakeOverlayPorts.mjs (2494 B)
│   │   ├── fakeResizeObserver.mjs (1264 B)
│   │   ├── fakeSceneSurface.mjs (5841 B)
│   │   ├── firmsLayer.mjs (774 B)
│   │   ├── fleetGlb.mjs (11324 B)
│   │   ├── fleetModelFakes.mjs (2043 B)
│   │   ├── geminiIntegrationFixture.mjs (11653 B)
│   │   ├── geminiNativeHarness.mjs (6601 B)
│   │   ├── globeJump.mjs (2803 B)
│   │   ├── googleStreetViewFakes.mjs (4950 B)
│   │   ├── holdAirportPack.mjs (551 B)
│   │   ├── hudReadouts.mjs (963 B)
│   │   ├── inLocale.mjs (239 B)
│   │   ├── kartaViewFakes.mjs (8183 B)
│   │   ├── loadCatalogs.mjs (536 B)
│   │   ├── memoryStorage.mjs (335 B)
│   │   ├── panelState.mjs (775 B)
│   │   ├── panoramaxFixtures.mjs (4593 B)
│   │   ├── pausedRoute.mjs (2649 B)
│   │   ├── perimeterCesiumScene.mjs (1442 B)
│   │   ├── perimeterLayerHarness.mjs (3364 B)
│   │   ├── pictureCredit.mjs (1001 B)
│   │   ├── radioLayerHarness.mjs (3256 B)
│   │   ├── railLayerHarness.mjs (16940 B)
│   │   ├── readLayerSource.mjs (1472 B)
│   │   ├── readRealtimeSource.mjs (587 B)
│   │   ├── readShellSource.mjs (1754 B)
│   │   ├── readStylesheet.mjs (666 B)
│   │   ├── registerDom.mjs (215 B)
│   │   ├── rng.mjs (343 B)
│   │   ├── shareViewFixtures.mjs (2050 B)
│   │   ├── shellServices.mjs (1594 B)
│   │   ├── streetLevelFakes.mjs (15949 B)
│   │   ├── stubMgrs.mjs (703 B)
│   │   ├── styleFixture.mjs (695 B)
│   │   ├── viewerAccess.mjs (9302 B)
│   │   ├── voiceRunnerFakes.mjs (1572 B)
│   │   ├── voiceUi.mjs (575 B)
│   │   ├── voiceView.mjs (1429 B)
│   │   ├── voiceWorkflowHarness.mjs (6666 B)
│   │   ├── vueDom.mjs (363 B)
│   │   ├── wildlifeBillboardModel.mjs (2213 B)
│   │   ├── wildlifeViewer.mjs (3207 B)
│   │   ├── windProxyHarness.mjs (906 B)
│   │   └── zip.mjs (1912 B)
│   ├── time/
│   │   ├── frameWait.js (1189 B)
│   │   ├── frameWait.test.mjs (1350 B)
│   │   ├── snapshotTimeline.js (19916 B)
│   │   ├── snapshotTimeline.test.mjs (22801 B)
│   │   ├── timelineFixes.js (6020 B)
│   │   ├── timelineFixes.test.mjs (2992 B)
│   │   ├── viewerClock.js (1815 B)
│   │   ├── viewerClock.test.mjs (1663 B)
│   │   ├── worldClock.js (19751 B)
│   │   └── worldClock.test.mjs (17041 B)
│   ├── tooling/
│   │   ├── allowedHosts.test.mjs (4631 B)
│   │   ├── applicationHtml.test.mjs (1517 B)
│   │   ├── blenderCamera.js (15284 B)
│   │   ├── blenderCamera.test.mjs (24883 B)
│   │   ├── blenderCameraCli.test.mjs (6291 B)
│   │   ├── boundedCache.test.mjs (2778 B)
│   │   ├── buildRailPaths.test.mjs (20685 B)
│   │   ├── buildRailPathsCli.test.mjs (9849 B)
│   │   ├── buildRailPathsLocal.test.mjs (5577 B)
│   │   ├── buildRailPathsRoutes.test.mjs (3782 B)
│   │   ├── buildRailPathsTripEnds.test.mjs (4542 B)
│   │   ├── buildRailPathsUnlocated.test.mjs (5594 B)
│   │   ├── buildRailPathsWrite.test.mjs (11377 B)
│   │   ├── changelogFragments.test.mjs (10745 B)
│   │   ├── devCctv.test.mjs (5532 B)
│   │   ├── devFreshDotenv.test.mjs (6675 B)
│   │   ├── dockerLauncher.test.mjs (3957 B)
│   │   ├── dockerTrustedPeers.test.mjs (6609 B)
│   │   ├── environmentProviders.test.mjs (25305 B)
│   │   ├── fixtureRoot.mjs (893 B)
│   │   ├── fixtureRoot.test.mjs (2079 B)
│   │   ├── format.test.mjs (5683 B)
│   │   ├── googleGeocodeProxy.test.mjs (8459 B)
│   │   ├── googlePlacesKeyless.test.mjs (3561 B)
│   │   ├── googleServerKey.test.mjs (6057 B)
│   │   ├── googleTokenUnavailable.test.mjs (3007 B)
│   │   ├── importDirections.test.mjs (8028 B)
│   │   ├── liveProviders.test.mjs (34693 B)
│   │   ├── ll2Integration.test.mjs (7559 B)
│   │   ├── localServices.test.mjs (47395 B)
│   │   ├── localeChunks.test.mjs (3418 B)
│   │   ├── mapillaryProvider.test.mjs (24972 B)
│   │   ├── mediaProviders.test.mjs (6310 B)
│   │   ├── nominatimGuardLifecycle.test.mjs (30931 B)
│   │   ├── nominatimLockOwnership.test.mjs (7664 B)
│   │   ├── nominatimOutlineRoute.test.mjs (45598 B)
│   │   ├── nominatimSearchRoute.test.mjs (14988 B)
│   │   ├── osmFeaturesRoute.test.mjs (17601 B)
│   │   ├── packageBoundaries.test.mjs (8653 B)
│   │   ├── panelBuild.test.mjs (4063 B)
│   │   ├── panelStorageDocs.test.mjs (5220 B)
│   │   ├── perfTestRunner.test.mjs (2453 B)
│   │   ├── pinokioEnvironment.test.mjs (9227 B)
│   │   ├── pinokioLauncherContract.test.mjs (10023 B)
│   │   ├── pinokioPreflight.test.mjs (1817 B)
│   │   ├── pinokioUpdatePreview.test.mjs (16523 B)
│   │   ├── placeProviders.test.mjs (23899 B)
│   │   ├── precomputeCctvHeights.test.mjs (11546 B)
│   │   ├── previewServing.test.mjs (7439 B)
│   │   ├── qaAircraftViewSheetOutput.test.mjs (1521 B)
│   │   ├── qaAircraftViewsBrowserFlags.test.mjs (934 B)
│   │   ├── qaChrome.test.mjs (2076 B)
│   │   ├── qaL9MatrixVerdicts.test.mjs (12846 B)
│   │   ├── qaVesselCardsHarness.test.mjs (3655 B)
│   │   ├── railCatalogPacks.test.mjs (8282 B)
│   │   ├── railService.test.mjs (32498 B)
│   │   ├── railServiceFaults.test.mjs (7577 B)
│   │   ├── railServicePacks.test.mjs (11282 B)
│   │   ├── responseCompression.test.mjs (4986 B)
│   │   ├── setupDoctor.test.mjs (14442 B)
│   │   ├── skyAssets.paintOut.test.mjs (2360 B)
│   │   ├── skyAssets.test.mjs (5306 B)
│   │   ├── spaceProviders.test.mjs (17142 B)
│   │   ├── streetLevelQa.test.mjs (15051 B)
│   │   ├── toolProjectRoot.test.mjs (4744 B)
│   │   ├── trackArrivalObservation.mjs (5869 B)
│   │   ├── trackArrivalObservation.test.mjs (12501 B)
│   │   ├── trafficFixtures.test.mjs (5470 B)
│   │   ├── transitProvider.test.mjs (15493 B)
│   │   ├── transitQa.test.mjs (22911 B)
│   │   ├── transitService.test.mjs (4000 B)
│   │   ├── unitTestRunner.test.mjs (4755 B)
│   │   ├── viteBuild.test.mjs (17901 B)
│   │   ├── voiceBench.test.mjs (23065 B)
│   │   ├── vueLoader.test.mjs (3850 B)
│   │   ├── webAppIcons.test.mjs (5861 B)
│   │   └── wikidataPlaceTiles.test.mjs (5560 B)
│   ├── tools/
│   │   ├── mcp/
│   │   │   ├── http.js (2641 B)
│   │   │   ├── index.js (241 B)
│   │   │   ├── mcp.test.mjs (10209 B)
│   │   │   └── protocol.js (7316 B)
│   │   ├── queries/
│   │   │   ├── atmosphere.js (7901 B)
│   │   │   ├── atmosphere.test.mjs (6360 B)
│   │   │   ├── aviation.js (15880 B)
│   │   │   ├── aviation.test.mjs (19962 B)
│   │   │   ├── brief.js (6784 B)
│   │   │   ├── cables.js (4292 B)
│   │   │   ├── cables.test.mjs (6868 B)
│   │   │   ├── environment.js (17283 B)
│   │   │   ├── environment.test.mjs (25661 B)
│   │   │   ├── events.js (5087 B)
│   │   │   ├── events.test.mjs (2919 B)
│   │   │   ├── findVesselNonVessels.test.mjs (2489 B)
│   │   │   ├── hazards.js (7129 B)
│   │   │   ├── hazards.test.mjs (4488 B)
│   │   │   ├── imagery.js (4160 B)
│   │   │   ├── imagery.test.mjs (3291 B)
│   │   │   ├── infrastructure.js (2359 B)
│   │   │   ├── infrastructure.test.mjs (3877 B)
│   │   │   ├── maritime.js (10461 B)
│   │   │   ├── maritime.test.mjs (16514 B)
│   │   │   ├── media.js (10157 B)
│   │   │   ├── media.test.mjs (15609 B)
│   │   │   ├── mobility.js (17521 B)
│   │   │   ├── mobility.test.mjs (19207 B)
│   │   │   ├── panelRequest.js (11956 B)
│   │   │   ├── panelRequest.test.mjs (11073 B)
│   │   │   ├── places.js (6045 B)
│   │   │   ├── places.test.mjs (10292 B)
│   │   │   ├── queries.test.mjs (6604 B)
│   │   │   ├── share.js (6417 B)
│   │   │   ├── share.test.mjs (10437 B)
│   │   │   ├── space.js (10039 B)
│   │   │   ├── space.test.mjs (12895 B)
│   │   │   ├── surveillance.js (3490 B)
│   │   │   └── surveillance.test.mjs (3158 B)
│   │   ├── area.js (12597 B)
│   │   ├── area.test.mjs (10555 B)
│   │   ├── catalog-cancellation.test.mjs (1417 B)
│   │   ├── catalog.js (7565 B)
│   │   ├── catalog.test.mjs (7313 B)
│   │   ├── functions.js (849 B)
│   │   ├── functions.test.mjs (1696 B)
│   │   ├── globePanel.js (6120 B)
│   │   ├── globePanel.test.mjs (7058 B)
│   │   ├── index.js (2930 B)
│   │   ├── localRoute.test.mjs (10342 B)
│   │   ├── localServer.test.mjs (7188 B)
│   │   ├── mcpPanelKey.test.mjs (7380 B)
│   │   ├── panel.js (433 B)
│   │   ├── places.js (7740 B)
│   │   ├── places.test.mjs (5267 B)
│   │   ├── results.js (4062 B)
│   │   ├── results.test.mjs (2547 B)
│   │   ├── schema.js (5314 B)
│   │   ├── services.js (5280 B)
│   │   ├── surfaces.js (3587 B)
│   │   ├── surfaces.test.mjs (3542 B)
│   │   ├── tool-schema-codepoints.test.mjs (1465 B)
│   │   ├── tool-timestamp-range.test.mjs (1861 B)
│   │   ├── views.js (2767 B)
│   │   └── views.test.mjs (4268 B)
│   ├── ui/
│   │   ├── bhoteKoshi/
│   │   │   └── BhoteKoshiMediaCards.vue (3193 B)
│   │   ├── cctv/
│   │   │   └── CctvCalValue.vue (3065 B)
│   │   ├── credits/
│   │   │   ├── CreditItem.vue (1496 B)
│   │   │   └── CreditsView.vue (9692 B)
│   │   ├── kit/
│   │   │   ├── ContextListCard.test.mjs (16428 B)
│   │   │   ├── ContextListCard.vue (22953 B)
│   │   │   ├── UiBadge.test.mjs (1700 B)
│   │   │   ├── UiBadge.vue (592 B)
│   │   │   ├── UiButton.test.mjs (5276 B)
│   │   │   ├── UiButton.vue (3882 B)
│   │   │   ├── UiCheckbox.test.mjs (5623 B)
│   │   │   ├── UiCheckbox.vue (2067 B)
│   │   │   ├── UiChip.test.mjs (967 B)
│   │   │   ├── UiChip.vue (561 B)
│   │   │   ├── UiCloseButton.test.mjs (3325 B)
│   │   │   ├── UiCloseButton.vue (1514 B)
│   │   │   ├── UiDialog.test.mjs (6772 B)
│   │   │   ├── UiDialog.vue (2536 B)
│   │   │   ├── UiEmpty.vue (596 B)
│   │   │   ├── UiIcon.vue (479 B)
│   │   │   ├── UiPanel.vue (2992 B)
│   │   │   ├── UiPanelEdge.vue (1399 B)
│   │   │   ├── UiPanelToggle.vue (1836 B)
│   │   │   ├── UiRail.test.mjs (5590 B)
│   │   │   ├── UiRail.vue (3645 B)
│   │   │   ├── UiSearchField.test.mjs (5260 B)
│   │   │   ├── UiSearchField.vue (2931 B)
│   │   │   ├── UiSegmented.test.mjs (5530 B)
│   │   │   ├── UiSegmented.vue (5167 B)
│   │   │   ├── UiSelect.js (2620 B)
│   │   │   ├── UiSelect.test.mjs (3954 B)
│   │   │   ├── UiSlider.js (3212 B)
│   │   │   ├── UiSlider.test.mjs (4805 B)
│   │   │   ├── UiSwitch.test.mjs (3933 B)
│   │   │   ├── UiSwitch.vue (1669 B)
│   │   │   ├── UiTooltip.vue (1063 B)
│   │   │   ├── collapsedEmptyCard.test.mjs (1780 B)
│   │   │   ├── dialogs.test.mjs (2663 B)
│   │   │   ├── kitStyles.test.mjs (10896 B)
│   │   │   ├── rail.js (585 B)
│   │   │   └── viewControls.test.mjs (18550 B)
│   │   ├── layerPanel/
│   │   │   ├── LayerRows.vue (5426 B)
│   │   │   ├── RowPanel.vue (835 B)
│   │   │   ├── RowRange.vue (1722 B)
│   │   │   ├── RowSlider.vue (2600 B)
│   │   │   ├── RowSwitch.vue (1264 B)
│   │   │   ├── RowText.vue (721 B)
│   │   │   ├── layerRows.test.mjs (11363 B)
│   │   │   ├── rowPanelPlacement.js (1811 B)
│   │   │   └── rowRange.test.mjs (1571 B)
│   │   ├── news/
│   │   │   ├── NewsCard.vue (5977 B)
│   │   │   └── NewsFeed.vue (10655 B)
│   │   ├── rail/
│   │   │   ├── PanelCollapseButton.vue (1160 B)
│   │   │   ├── RailCard.vue (2754 B)
│   │   │   ├── RailCardBlocks.vue (9562 B)
│   │   │   ├── RailCardSetting.vue (3635 B)
│   │   │   ├── RailCards.vue (626 B)
│   │   │   ├── RailChips.vue (2002 B)
│   │   │   ├── RailPanel.vue (1324 B)
│   │   │   ├── RailRowList.vue (2622 B)
│   │   │   ├── classToggle.js (477 B)
│   │   │   ├── fieldValue.js (833 B)
│   │   │   ├── fieldValue.test.mjs (2865 B)
│   │   │   ├── focusSafeChildren.js (2172 B)
│   │   │   ├── ownedValue.js (418 B)
│   │   │   ├── panelContent.js (2828 B)
│   │   │   ├── panelState.js (2660 B)
│   │   │   ├── rangeValue.js (495 B)
│   │   │   ├── rootClass.js (5471 B)
│   │   │   ├── statusText.js (429 B)
│   │   │   ├── textData.js (728 B)
│   │   │   └── utcClock.js (347 B)
│   │   ├── recentImagery/
│   │   │   ├── RecentImageryCard.vue (1997 B)
│   │   │   └── RecentImageryReadout.vue (5612 B)
│   │   ├── stores/
│   │   │   ├── awarenessDirection.js (810 B)
│   │   │   ├── bhoteKoshiPanel.js (1704 B)
│   │   │   ├── cctv.js (3456 B)
│   │   │   ├── celestialRing.js (923 B)
│   │   │   ├── cockpit.js (6177 B)
│   │   │   ├── context.js (489 B)
│   │   │   ├── dataLibrary.js (759 B)
│   │   │   ├── dataPacks.js (1212 B)
│   │   │   ├── display.js (5596 B)
│   │   │   ├── docked.js (3049 B)
│   │   │   ├── entityCard.js (69658 B)
│   │   │   ├── entityCardInspectorScope.test.mjs (13687 B)
│   │   │   ├── entityCardLocate.test.mjs (6606 B)
│   │   │   ├── firstRun.js (722 B)
│   │   │   ├── globeActions.js (3034 B)
│   │   │   ├── hud.js (1569 B)
│   │   │   ├── imagerySplit.js (1260 B)
│   │   │   ├── layerCounts.js (416 B)
│   │   │   ├── layerFinder.js (726 B)
│   │   │   ├── live.js (707 B)
│   │   │   ├── locale.js (535 B)
│   │   │   ├── location.js (688 B)
│   │   │   ├── missionReplay.js (611 B)
│   │   │   ├── omnibar.js (1462 B)
│   │   │   ├── owners.js (1985 B)
│   │   │   ├── owners.test.mjs (1938 B)
│   │   │   ├── panelChrome.js (3408 B)
│   │   │   ├── panels.js (1680 B)
│   │   │   ├── panels.test.mjs (993 B)
│   │   │   ├── pinned.js (6305 B)
│   │   │   ├── pinned.test.mjs (4887 B)
│   │   │   ├── pointerReticle.js (1079 B)
│   │   │   ├── presented.js (301 B)
│   │   │   ├── providerSettings.js (757 B)
│   │   │   ├── radio.js (1878 B)
│   │   │   ├── recording.js (595 B)
│   │   │   ├── sceneInteractions.js (893 B)
│   │   │   ├── sceneSharing.js (856 B)
│   │   │   ├── scenes.js (4168 B)
│   │   │   ├── screenAnnotations.js (987 B)
│   │   │   ├── spaceMissions.js (1397 B)
│   │   │   ├── station.js (826 B)
│   │   │   ├── status.js (2029 B)
│   │   │   ├── stories.js (2267 B)
│   │   │   ├── streetLevel.js (2933 B)
│   │   │   ├── streetLevelPhoto.js (952 B)
│   │   │   ├── voice.js (1324 B)
│   │   │   ├── windInspection.js (581 B)
│   │   │   ├── worldOverlayActions.js (842 B)
│   │   │   └── worldTime.js (7023 B)
│   │   ├── styles/
│   │   │   ├── action-button.css (6167 B)
│   │   │   ├── ai-chat.css (37415 B)
│   │   │   ├── annotations.css (1941 B)
│   │   │   ├── bhote-koshi.css (15342 B)
│   │   │   ├── cctv.css (1689 B)
│   │   │   ├── checkbox.css (437 B)
│   │   │   ├── chip.css (758 B)
│   │   │   ├── cjk.css (2414 B)
│   │   │   ├── close-button.css (558 B)
│   │   │   ├── cockpit-panels.css (21310 B)
│   │   │   ├── cockpit.css (56588 B)
│   │   │   ├── cockpitBridge.css (12334 B)
│   │   │   ├── cockpitBridgeLayout.test.mjs (2446 B)
│   │   │   ├── cockpitOrbital.css (13512 B)
│   │   │   ├── cockpitOrbitalFocus.css (332 B)
│   │   │   ├── cockpitRadar.css (5626 B)
│   │   │   ├── cockpitSubject.css (8770 B)
│   │   │   ├── command-dock-compact.css (4212 B)
│   │   │   ├── command-dock-sliding.css (4866 B)
│   │   │   ├── command-dock-trays.css (11253 B)
│   │   │   ├── command-dock.css (4987 B)
│   │   │   ├── context-dock.css (10477 B)
│   │   │   ├── controls.css (25243 B)
│   │   │   ├── embed.css (1227 B)
│   │   │   ├── empty-state.css (438 B)
│   │   │   ├── english-css-parity.test.mjs (7164 B)
│   │   │   ├── entity-card.css (105320 B)
│   │   │   ├── first-run.css (44050 B)
│   │   │   ├── form-field.css (2225 B)
│   │   │   ├── foundation.css (25716 B)
│   │   │   ├── guide.css (9461 B)
│   │   │   ├── hud-styles.css (32718 B)
│   │   │   ├── iconGuard.test.mjs (660 B)
│   │   │   ├── kit.css (5533 B)
│   │   │   ├── layer-finder.css (4335 B)
│   │   │   ├── layer-section-index.css (2265 B)
│   │   │   ├── layers.css (21921 B)
│   │   │   ├── left-tools.css (1220 B)
│   │   │   ├── library.css (7068 B)
│   │   │   ├── listCardDetail.test.mjs (1465 B)
│   │   │   ├── live.css (4745 B)
│   │   │   ├── locale-picker.css (7263 B)
│   │   │   ├── mobile-shell.css (16399 B)
│   │   │   ├── news.css (7023 B)
│   │   │   ├── omnibar-dock.css (13085 B)
│   │   │   ├── overlays.css (8649 B)
│   │   │   ├── panel-edge.css (4757 B)
│   │   │   ├── panel-surfaces.css (5811 B)
│   │   │   ├── provider-settings.css (9384 B)
│   │   │   ├── quebecCctvOverlay.css (1373 B)
│   │   │   ├── radio.css (27449 B)
│   │   │   ├── rail-edge.css (2666 B)
│   │   │   ├── rail-split.css (10111 B)
│   │   │   ├── recent-imagery.css (12125 B)
│   │   │   ├── recording.css (1061 B)
│   │   │   ├── responsive.css (4843 B)
│   │   │   ├── rtl.css (9259 B)
│   │   │   ├── scenes.css (12591 B)
│   │   │   ├── scope-off-shadows.css (1016 B)
│   │   │   ├── search-field.css (553 B)
│   │   │   ├── segmented-control.css (1527 B)
│   │   │   ├── slider.css (1690 B)
│   │   │   ├── sonar.css (2402 B)
│   │   │   ├── spot-conditions.css (8996 B)
│   │   │   ├── station.css (3134 B)
│   │   │   ├── status-badge.css (1212 B)
│   │   │   ├── status.css (14215 B)
│   │   │   ├── stories-entry.css (6506 B)
│   │   │   ├── stories.css (90534 B)
│   │   │   ├── street-level.css (10586 B)
│   │   │   ├── switch.css (1401 B)
│   │   │   ├── visual-panel.css (7711 B)
│   │   │   ├── voice-card.css (14531 B)
│   │   │   ├── voice-cost.css (13457 B)
│   │   │   ├── weather.css (9626 B)
│   │   │   └── world-timeline.css (9023 B)
│   │   ├── views/
│   │   │   ├── panels/
│   │   │   │   ├── AircraftModelHero.vue (5097 B)
│   │   │   │   ├── AirportLink.vue (2014 B)
│   │   │   │   ├── AltitudeGraph.vue (7214 B)
│   │   │   │   ├── AwarenessDirection.vue (1513 B)
│   │   │   │   ├── BhoteKoshiPanel.vue (6856 B)
│   │   │   │   ├── CameraList.vue (13139 B)
│   │   │   │   ├── CardBack.vue (1612 B)
│   │   │   │   ├── CardMapCanvas.vue (6946 B)
│   │   │   │   ├── CctvPreview.vue (10762 B)
│   │   │   │   ├── CctvTools.vue (7541 B)
│   │   │   │   ├── CelestialRing.vue (2336 B)
│   │   │   │   ├── ChatPanel.vue (9281 B)
│   │   │   │   ├── CityFilterChips.vue (4613 B)
│   │   │   │   ├── CloseUpMap.vue (5905 B)
│   │   │   │   ├── CockpitBriefing.vue (7200 B)
│   │   │   │   ├── CockpitContext.vue (7220 B)
│   │   │   │   ├── CockpitLivePage.vue (3669 B)
│   │   │   │   ├── CockpitOrbital.vue (21800 B)
│   │   │   │   ├── CockpitProgress.vue (2757 B)
│   │   │   │   ├── CockpitRadar.vue (8904 B)
│   │   │   │   ├── CockpitRollingValue.vue (1569 B)
│   │   │   │   ├── CockpitRoute.vue (1859 B)
│   │   │   │   ├── CockpitSignalList.vue (1591 B)
│   │   │   │   ├── CockpitUtilityControls.vue (6372 B)
│   │   │   │   ├── ContextBreakdownBar.vue (1435 B)
│   │   │   │   ├── ContextRadius.vue (2173 B)
│   │   │   │   ├── ContextSummary.vue (2698 B)
│   │   │   │   ├── DataLibraryBrowse.vue (1077 B)
│   │   │   │   ├── DataLibraryCard.vue (3304 B)
│   │   │   │   ├── DataLibraryDialog.test.mjs (9344 B)
│   │   │   │   ├── DataLibraryDialog.vue (6429 B)
│   │   │   │   ├── DataPacks.vue (1731 B)
│   │   │   │   ├── DisplayPanel.vue (21830 B)
│   │   │   │   ├── DockedView.vue (18715 B)
│   │   │   │   ├── DrawControls.vue (2526 B)
│   │   │   │   ├── DrawMarkList.test.mjs (9863 B)
│   │   │   │   ├── DrawMarkList.vue (6289 B)
│   │   │   │   ├── DrawSwatches.test.mjs (1911 B)
│   │   │   │   ├── DrawSwatches.vue (2531 B)
│   │   │   │   ├── EntityCard.vue (45718 B)
│   │   │   │   ├── EntityMark.vue (1551 B)
│   │   │   │   ├── EntityPreview.vue (22026 B)
│   │   │   │   ├── FeedDot.vue (991 B)
│   │   │   │   ├── FieldPill.vue (906 B)
│   │   │   │   ├── FlightCockpitView.vue (4520 B)
│   │   │   │   ├── GeoImport.test.mjs (5797 B)
│   │   │   │   ├── GeoImport.vue (3885 B)
│   │   │   │   ├── GlobeActions.vue (2163 B)
│   │   │   │   ├── GlobeCompass.vue (1266 B)
│   │   │   │   ├── ImagerySplitView.vue (1400 B)
│   │   │   │   ├── ItemCharts.vue (8187 B)
│   │   │   │   ├── LayerCard.vue (9123 B)
│   │   │   │   ├── LayerFinder.vue (7187 B)
│   │   │   │   ├── LayerSectionIndex.vue (4647 B)
│   │   │   │   ├── LivePanel.vue (4374 B)
│   │   │   │   ├── LocalConditions.vue (1945 B)
│   │   │   │   ├── LocalReceiverPlayer.vue (2590 B)
│   │   │   │   ├── LocalePicker.vue (8654 B)
│   │   │   │   ├── MarqueeText.vue (2771 B)
│   │   │   │   ├── MissionDetail.vue (9264 B)
│   │   │   │   ├── MissionReplayOverlay.vue (2026 B)
│   │   │   │   ├── NearbyLists.vue (7980 B)
│   │   │   │   ├── NearbyMissions.vue (4423 B)
│   │   │   │   ├── Omnibar.vue (65960 B)
│   │   │   │   ├── OmnibarGuide.vue (3986 B)
│   │   │   │   ├── PanelLayoutButtons.vue (665 B)
│   │   │   │   ├── PausedChip.vue (740 B)
│   │   │   │   ├── PhoneTabBar.vue (1161 B)
│   │   │   │   ├── PinUndoNotice.vue (1903 B)
│   │   │   │   ├── PinnedGrid.vue (12277 B)
│   │   │   │   ├── PlaceDetails.vue (10319 B)
│   │   │   │   ├── PlaceLine.vue (6127 B)
│   │   │   │   ├── PreviewHud.vue (970 B)
│   │   │   │   ├── QuebecCctvOverlay.vue (2642 B)
│   │   │   │   ├── RadioFold.vue (3020 B)
│   │   │   │   ├── RadioMiniPlayer.vue (9469 B)
│   │   │   │   ├── RadioStations.vue (17473 B)
│   │   │   │   ├── RadioTuner.vue (4172 B)
│   │   │   │   ├── RadioVolume.vue (8151 B)
│   │   │   │   ├── ReadingHero.vue (1971 B)
│   │   │   │   ├── RenderFailure.vue (3516 B)
│   │   │   │   ├── RouteGlobe.vue (3997 B)
│   │   │   │   ├── RouteProfile.vue (4704 B)
│   │   │   │   ├── SatelliteGroundView.vue (7061 B)
│   │   │   │   ├── SceneDialog.vue (5076 B)
│   │   │   │   ├── SceneInteractions.vue (2101 B)
│   │   │   │   ├── ScreenAnnotations.vue (2907 B)
│   │   │   │   ├── SdrCard.vue (7540 B)
│   │   │   │   ├── SplitFlapText.vue (5840 B)
│   │   │   │   ├── SpotConditions.vue (24958 B)
│   │   │   │   ├── StationPanel.vue (6733 B)
│   │   │   │   ├── StreetLevelPhotoViewer.test.mjs (12079 B)
│   │   │   │   ├── StreetLevelPhotoViewer.vue (2834 B)
│   │   │   │   ├── StreetLevelViewer.vue (3904 B)
│   │   │   │   ├── StreetViewHero.vue (7797 B)
│   │   │   │   ├── SuggestedLayers.vue (1253 B)
│   │   │   │   ├── ViewContext.vue (48008 B)
│   │   │   │   ├── VisualPresets.vue (3864 B)
│   │   │   │   ├── VoiceCard.vue (3918 B)
│   │   │   │   ├── VoiceControl.vue (14227 B)
│   │   │   │   ├── VoiceVisualizer.vue (3416 B)
│   │   │   │   ├── WildlifeSightingCard.vue (8141 B)
│   │   │   │   ├── WindInspectionMarker.vue (839 B)
│   │   │   │   ├── WorldTimeline.test.mjs (30939 B)
│   │   │   │   └── WorldTimeline.vue (17575 B)
│   │   │   ├── stories/
│   │   │   │   ├── ExploreScreen.vue (23388 B)
│   │   │   │   ├── StoriesHeader.vue (4698 B)
│   │   │   │   ├── StoryContext.vue (12168 B)
│   │   │   │   ├── StoryRail.vue (1503 B)
│   │   │   │   ├── StoryScreen.vue (18030 B)
│   │   │   │   └── StoryTimeline.vue (13728 B)
│   │   │   ├── CockpitView.vue (17658 B)
│   │   │   ├── CommandDockView.vue (1530 B)
│   │   │   ├── ContextView.vue (52550 B)
│   │   │   ├── DisplayControlsView.vue (441 B)
│   │   │   ├── IntelHudView.vue (5019 B)
│   │   │   ├── LayerPanelsView.vue (10234 B)
│   │   │   ├── ProviderSettingsView.vue (6609 B)
│   │   │   ├── SceneChromeView.vue (6811 B)
│   │   │   ├── SceneOptions.vue (910 B)
│   │   │   ├── SceneShotList.vue (6578 B)
│   │   │   ├── StoriesView.vue (12910 B)
│   │   │   ├── WelcomeView.vue (21314 B)
│   │   │   ├── cardImageryFailedStart.test.mjs (6584 B)
│   │   │   ├── cardWeatherSignal.test.mjs (7134 B)
│   │   │   ├── index.js (2550 B)
│   │   │   ├── intelHudView.test.mjs (21009 B)
│   │   │   ├── mountApplicationViews.test.mjs (20668 B)
│   │   │   └── roadFraming.test.mjs (5280 B)
│   │   ├── weather/
│   │   │   └── WeatherReadout.vue (2476 B)
│   │   ├── PanelRailView.vue (2107 B)
│   │   ├── aircraftCardModel.test.mjs (2990 B)
│   │   ├── aircraftDisplay.js (2164 B)
│   │   ├── aircraftModelHeroCallouts.test.mjs (2510 B)
│   │   ├── airportLinks.test.mjs (26767 B)
│   │   ├── airportOverheadElevation.test.mjs (1281 B)
│   │   ├── altitudeGraph.test.mjs (1785 B)
│   │   ├── applicationShell.js (81937 B)
│   │   ├── applicationShortcuts.js (1543 B)
│   │   ├── bhoteKoshiPanelView.test.mjs (7631 B)
│   │   ├── cameraCredit.js (1386 B)
│   │   ├── cameraCredit.test.mjs (4269 B)
│   │   ├── cameraList.test.mjs (30770 B)
│   │   ├── cameraOrientationControls.js (11261 B)
│   │   ├── cameraOrientationControls.test.mjs (26072 B)
│   │   ├── cardFocus.js (3266 B)
│   │   ├── cardFocus.test.mjs (1211 B)
│   │   ├── cardHistory.test.mjs (9720 B)
│   │   ├── cardMap.js (11576 B)
│   │   ├── cardMap.test.mjs (56539 B)
│   │   ├── cardMapLabels.js (8811 B)
│   │   ├── cardMapStyle.js (6345 B)
│   │   ├── cardView.js (1201 B)
│   │   ├── cctv.js (50 B)
│   │   ├── cctvBadges.test.mjs (4299 B)
│   │   ├── cctvBindings.js (2354 B)
│   │   ├── cctvCalibration.js (6600 B)
│   │   ├── cctvControls.js (5852 B)
│   │   ├── cctvControls.test.mjs (5025 B)
│   │   ├── cctvEvents.js (1040 B)
│   │   ├── cctvFrameTime.test.mjs (9787 B)
│   │   ├── cctvFrames.js (11863 B)
│   │   ├── cctvPanel.test.mjs (33397 B)
│   │   ├── cctvPickerOpening.test.mjs (8988 B)
│   │   ├── cctvPresentation.js (15420 B)
│   │   ├── cctvStreamPreview.test.mjs (13194 B)
│   │   ├── cctvToolsPlacement.js (1441 B)
│   │   ├── cctvVideo.js (3007 B)
│   │   ├── cctvVideo.test.mjs (3627 B)
│   │   ├── cityFilterChips.test.mjs (2883 B)
│   │   ├── clearLayersControl.js (940 B)
│   │   ├── closeUpMap.test.mjs (18963 B)
│   │   ├── cockpit.js (130 B)
│   │   ├── cockpitBodyClasses.test.mjs (3431 B)
│   │   ├── cockpitBridge.test.mjs (65106 B)
│   │   ├── cockpitBridgePrevious.test.mjs (7776 B)
│   │   ├── cockpitBriefPages.js (4312 B)
│   │   ├── cockpitBriefing.js (14084 B)
│   │   ├── cockpitBriefing.test.mjs (30255 B)
│   │   ├── cockpitCamera.js (26311 B)
│   │   ├── cockpitContext.js (12502 B)
│   │   ├── cockpitContext.test.mjs (29668 B)
│   │   ├── cockpitContextFlightRow.test.mjs (1615 B)
│   │   ├── cockpitContextState.js (1194 B)
│   │   ├── cockpitController.js (23039 B)
│   │   ├── cockpitController.test.mjs (17546 B)
│   │   ├── cockpitCoordinator.js (23132 B)
│   │   ├── cockpitCredit.test.mjs (4386 B)
│   │   ├── cockpitDisplayPortal.js (4607 B)
│   │   ├── cockpitDisplayPortal.test.mjs (7439 B)
│   │   ├── cockpitDoubleClick.test.mjs (8337 B)
│   │   ├── cockpitEntryGate.test.mjs (32267 B)
│   │   ├── cockpitInput.js (13611 B)
│   │   ├── cockpitInstrumentState.js (3765 B)
│   │   ├── cockpitInstruments.js (23137 B)
│   │   ├── cockpitInstruments.test.mjs (15346 B)
│   │   ├── cockpitLauncherFocus.js (683 B)
│   │   ├── cockpitLauncherFocus.test.mjs (988 B)
│   │   ├── cockpitLayout.js (6817 B)
│   │   ├── cockpitOrbital.test.mjs (15148 B)
│   │   ├── cockpitOrbitalFocus.js (18133 B)
│   │   ├── cockpitOrbitalFocus.test.mjs (60240 B)
│   │   ├── cockpitOrbitalSatellites.js (8884 B)
│   │   ├── cockpitOrbitalSignals.js (6308 B)
│   │   ├── cockpitOrbitalSwath.js (14401 B)
│   │   ├── cockpitOrbitalSwath.test.mjs (22502 B)
│   │   ├── cockpitOrbitalView.js (31614 B)
│   │   ├── cockpitOrbitalView.test.mjs (76436 B)
│   │   ├── cockpitPresence.test.mjs (11221 B)
│   │   ├── cockpitPresentation.js (6302 B)
│   │   ├── cockpitPresentation.test.mjs (1533 B)
│   │   ├── cockpitRadarNav.test.mjs (2475 B)
│   │   ├── cockpitRollingValue.js (3730 B)
│   │   ├── cockpitRollingValue.test.mjs (3894 B)
│   │   ├── cockpitSignals.js (8851 B)
│   │   ├── cockpitSubjectView.test.mjs (58087 B)
│   │   ├── cockpitTrackingController.js (36100 B)
│   │   ├── cockpitTunerEscape.test.mjs (4121 B)
│   │   ├── cockpitUtilityControls.test.mjs (16084 B)
│   │   ├── commandDock.test.mjs (79540 B)
│   │   ├── composition.js (4127 B)
│   │   ├── context.js (56 B)
│   │   ├── contextActions.js (9370 B)
│   │   ├── contextBarTones.test.mjs (1672 B)
│   │   ├── contextCard.js (2851 B)
│   │   ├── contextCard.test.mjs (3289 B)
│   │   ├── contextCardFrame.test.mjs (26955 B)
│   │   ├── contextControls.js (3483 B)
│   │   ├── contextControls.test.mjs (4726 B)
│   │   ├── contextDockLayout.test.mjs (3494 B)
│   │   ├── contextEvents.js (1448 B)
│   │   ├── contextLayerChanges.i18n.test.mjs (1934 B)
│   │   ├── contextLayerChanges.js (6626 B)
│   │   ├── contextListBody.js (2061 B)
│   │   ├── contextLists.js (4619 B)
│   │   ├── contextLists.test.mjs (23810 B)
│   │   ├── contextPanel.test.mjs (503506 B)
│   │   ├── contextPresentation.js (578 B)
│   │   ├── contextRadioSheet.test.mjs (3311 B)
│   │   ├── contextRadius.js (2243 B)
│   │   ├── contextSearch.js (1350 B)
│   │   ├── contextSession.js (7338 B)
│   │   ├── contextSubscriptions.js (3841 B)
│   │   ├── contextTime.js (3858 B)
│   │   ├── contextTime.test.mjs (2246 B)
│   │   ├── contextTransactions.js (7834 B)
│   │   ├── creditLineHeight.js (1506 B)
│   │   ├── creditLineHeight.test.mjs (2446 B)
│   │   ├── creditsView.js (5868 B)
│   │   ├── creditsView.test.mjs (13906 B)
│   │   ├── cssContentCaption.test.mjs (1037 B)
│   │   ├── cyberSonarControls.js (2864 B)
│   │   ├── cyberSonarControls.test.mjs (7692 B)
│   │   ├── displayBindings.js (6681 B)
│   │   ├── displayControls.js (398 B)
│   │   ├── displayGroups.d.ts (1161 B)
│   │   ├── displayGroups.js (1314 B)
│   │   ├── displayGroups.test.mjs (792 B)
│   │   ├── displayPanel.test.mjs (33758 B)
│   │   ├── displayPanelActions.test.mjs (12862 B)
│   │   ├── displayWatch.js (1967 B)
│   │   ├── distanceText.js (868 B)
│   │   ├── distanceText.test.mjs (276 B)
│   │   ├── dockedCamera.js (16438 B)
│   │   ├── dockedCamera.test.mjs (28344 B)
│   │   ├── effects.js (178 B)
│   │   ├── entityContextBridge.js (49785 B)
│   │   ├── entityContextBridge.test.mjs (99222 B)
│   │   ├── entityHeroSize.test.mjs (1730 B)
│   │   ├── entityHeroViews.js (3940 B)
│   │   ├── entityHeroViews.test.mjs (6671 B)
│   │   ├── entityLookup.js (9831 B)
│   │   ├── entityLookup.test.mjs (11101 B)
│   │   ├── entityMark.js (2818 B)
│   │   ├── entityMark.test.mjs (5121 B)
│   │   ├── entityPreviewAutoplay.test.mjs (26590 B)
│   │   ├── entityPreviewDock.test.mjs (3445 B)
│   │   ├── feedErrorI18n.test.mjs (2102 B)
│   │   ├── fieldReading.js (3289 B)
│   │   ├── flightRowState.js (1416 B)
│   │   ├── flightRowState.test.mjs (3174 B)
│   │   ├── flyToDataSource.js (2181 B)
│   │   ├── flyToDataSource.test.mjs (6003 B)
│   │   ├── frameRateMonitor.js (2997 B)
│   │   ├── frameRateMonitor.test.mjs (4208 B)
│   │   ├── frameRateView.test.mjs (3374 B)
│   │   ├── frameStill.js (5876 B)
│   │   ├── frameStill.test.mjs (6248 B)
│   │   ├── geoFileImport.js (15523 B)
│   │   ├── geoFileImport.test.mjs (22133 B)
│   │   ├── globeActions.test.mjs (6779 B)
│   │   ├── hazardSources.js (1368 B)
│   │   ├── hudSonarStyle.test.mjs (32577 B)
│   │   ├── i18n.js (2357 B)
│   │   ├── i18n.test.mjs (3001 B)
│   │   ├── imageryBoxTool.js (7072 B)
│   │   ├── imageryBoxTool.test.mjs (9436 B)
│   │   ├── imagerySplit.js (6219 B)
│   │   ├── imagerySplit.test.mjs (8146 B)
│   │   ├── imagerySplitView.test.mjs (4974 B)
│   │   ├── inViewMemo.perf.test.mjs (2227 B)
│   │   ├── inViewMemo.test.mjs (50989 B)
│   │   ├── inspectorOverhead.js (2565 B)
│   │   ├── inspectorOverhead.test.mjs (969 B)
│   │   ├── inspectorSpatialIndex.js (13757 B)
│   │   ├── inspectorSpatialIndex.test.mjs (6323 B)
│   │   ├── itemCharts.test.mjs (7399 B)
│   │   ├── keyGuidance.js (2343 B)
│   │   ├── labelLayers.js (563 B)
│   │   ├── layerBindings.js (11853 B)
│   │   ├── layerCounts.js (6015 B)
│   │   ├── layerCounts.test.mjs (18738 B)
│   │   ├── layerFinder.test.mjs (17376 B)
│   │   ├── layerFinderFilter.js (4076 B)
│   │   ├── layerKeyRequirement.test.mjs (6194 B)
│   │   ├── layerNames.js (6204 B)
│   │   ├── layerNames.test.mjs (2258 B)
│   │   ├── layerPanel.js (37229 B)
│   │   ├── layerPanel.test.mjs (39757 B)
│   │   ├── layerRowState.js (3519 B)
│   │   ├── layerRowText.js (2035 B)
│   │   ├── layerStatusLocale.test.mjs (2608 B)
│   │   ├── layerSuggestions.js (2888 B)
│   │   ├── layerSuggestions.test.mjs (4625 B)
│   │   ├── layers.js (128 B)
│   │   ├── leftPanelRail.js (14795 B)
│   │   ├── libraryBrowser.js (12674 B)
│   │   ├── libraryBrowser.test.mjs (4353 B)
│   │   ├── liveControls.js (12405 B)
│   │   ├── liveControls.test.mjs (14776 B)
│   │   ├── livePanel.test.mjs (9882 B)
│   │   ├── liveScreen.js (1665 B)
│   │   ├── localAdsbGuidanceI18n.test.mjs (1819 B)
│   │   ├── localConditionsCredit.test.mjs (4700 B)
│   │   ├── localSdrAudioState.i18n.test.mjs (1616 B)
│   │   ├── localSdrControls.js (8557 B)
│   │   ├── localSdrControls.test.mjs (9447 B)
│   │   ├── localSdrFeedLine.i18n.test.mjs (1708 B)
│   │   ├── localSdrFmStopMessage.i18n.test.mjs (2587 B)
│   │   ├── localSdrMarkup.test.mjs (2762 B)
│   │   ├── localSdrNumbers.i18n.test.mjs (1598 B)
│   │   ├── localSdrPresentation.js (8093 B)
│   │   ├── localSdrPresentation.test.mjs (5230 B)
│   │   ├── localePicker.js (10065 B)
│   │   ├── localePicker.test.mjs (10907 B)
│   │   ├── localePickerView.test.mjs (12146 B)
│   │   ├── localeSwitch.test.mjs (4505 B)
│   │   ├── location.js (112 B)
│   │   ├── locationControls.js (4800 B)
│   │   ├── locationControls.test.mjs (4392 B)
│   │   ├── locationNavigation.js (14449 B)
│   │   ├── locationSearch.js (4115 B)
│   │   ├── locationSearch.test.mjs (5836 B)
│   │   ├── locationSearchRecovery.test.mjs (2130 B)
│   │   ├── mapSource.js (175 B)
│   │   ├── mapSourceControls.js (2815 B)
│   │   ├── mapSourceControls.test.mjs (6255 B)
│   │   ├── mapTiles.js (6355 B)
│   │   ├── mapTiles.test.mjs (4570 B)
│   │   ├── marqueeText.test.mjs (7622 B)
│   │   ├── miniPlayerTeleport.test.mjs (1575 B)
│   │   ├── missionPanels.test.mjs (10658 B)
│   │   ├── missionsByTime.test.mjs (3608 B)
│   │   ├── mobileSheets.js (1958 B)
│   │   ├── mobileShell.js (21991 B)
│   │   ├── mobileShell.test.mjs (35462 B)
│   │   ├── navigationController.js (7355 B)
│   │   ├── nearbyMissions.test.mjs (33262 B)
│   │   ├── nearbyVesselRows.test.mjs (1920 B)
│   │   ├── newsPanel.js (3981 B)
│   │   ├── newsPanel.test.mjs (27198 B)
│   │   ├── omnibarEnter.js (7320 B)
│   │   ├── omnibarGuide.js (25445 B)
│   │   ├── omnibarGuide.test.mjs (10854 B)
│   │   ├── omnibarIntent.js (43064 B)
│   │   ├── omnibarIntent.test.mjs (16552 B)
│   │   ├── omnibarRows.js (61982 B)
│   │   ├── omnibarRows.test.mjs (43614 B)
│   │   ├── ownerFlag.js (4864 B)
│   │   ├── ownerFlag.test.mjs (4996 B)
│   │   ├── ownerFlagSheet.js (1360 B)
│   │   ├── pageRootClasses.test.mjs (19186 B)
│   │   ├── panelAccordion.js (1534 B)
│   │   ├── panelChrome.js (16254 B)
│   │   ├── panelChromeButtons.test.mjs (22751 B)
│   │   ├── panelDisclosure.js (2140 B)
│   │   ├── panelEdge.js (1362 B)
│   │   ├── panelLayoutController.js (18072 B)
│   │   ├── panelMeasurement.js (2145 B)
│   │   ├── panelNavigation.js (4217 B)
│   │   ├── panelNavigation.test.mjs (5025 B)
│   │   ├── panelPositionControls.js (3299 B)
│   │   ├── panelPositionControls.test.mjs (1291 B)
│   │   ├── panelRailCatalog.js (1404 B)
│   │   ├── panelRailGeometry.js (6238 B)
│   │   ├── panelRailView.test.mjs (1888 B)
│   │   ├── panelRails.js (452 B)
│   │   ├── panelRails.test.mjs (37810 B)
│   │   ├── pinnedStation.js (2314 B)
│   │   ├── pinnedStation.test.mjs (3150 B)
│   │   ├── placeCard.js (16819 B)
│   │   ├── placeCard.test.mjs (54145 B)
│   │   ├── placeNames.js (1385 B)
│   │   ├── placeNames.test.mjs (1277 B)
│   │   ├── placePacksLoading.js (927 B)
│   │   ├── placePacksLoading.test.mjs (1847 B)
│   │   ├── placePick.js (8239 B)
│   │   ├── providerSettings.test.mjs (13995 B)
│   │   ├── quebecCctvOverlay.js (12864 B)
│   │   ├── quebecCctvOverlay.test.mjs (11385 B)
│   │   ├── radio.js (187 B)
│   │   ├── radioBindings.js (22268 B)
│   │   ├── radioCockpitDistance.test.mjs (1768 B)
│   │   ├── radioContext.js (4764 B)
│   │   ├── radioContext.test.mjs (2255 B)
│   │   ├── radioControls.js (3531 B)
│   │   ├── radioControls.test.mjs (5803 B)
│   │   ├── radioFold.test.mjs (10970 B)
│   │   ├── radioFoldActions.test.mjs (2574 B)
│   │   ├── radioPresentation.js (8457 B)
│   │   ├── radioPresentation.playbackError.test.mjs (1855 B)
│   │   ├── radioPresentationTransition.test.mjs (1501 B)
│   │   ├── radioSource.test.mjs (5860 B)
│   │   ├── radioStations.test.mjs (8565 B)
│   │   ├── radioTuner.test.mjs (13155 B)
│   │   ├── radioTunerModel.js (3938 B)
│   │   ├── railCards.test.mjs (23879 B)
│   │   ├── railEdgeScroll.js (14588 B)
│   │   ├── railEdgeScroll.test.mjs (5632 B)
│   │   ├── railPanelChrome.test.mjs (7644 B)
│   │   ├── railScrollers.test.mjs (1593 B)
│   │   ├── railTestFixture.mjs (4475 B)
│   │   ├── recentImagery.js (35283 B)
│   │   ├── recentImagery.test.mjs (44625 B)
│   │   ├── recentImageryNotice.test.mjs (1943 B)
│   │   ├── recordingControls.js (2574 B)
│   │   ├── renderFailureView.test.mjs (5848 B)
│   │   ├── revealPanel.test.mjs (1261 B)
│   │   ├── rideFace.js (1490 B)
│   │   ├── rightPanelRail.js (16058 B)
│   │   ├── rtlLayout.test.mjs (5653 B)
│   │   ├── safeFrameView.test.mjs (2279 B)
│   │   ├── satelliteGroundView.test.mjs (24024 B)
│   │   ├── satelliteSwath.js (4404 B)
│   │   ├── sceneControls.js (9979 B)
│   │   ├── sceneControls.test.mjs (34454 B)
│   │   ├── scenePresentation.js (3067 B)
│   │   ├── sceneSharing.js (4432 B)
│   │   ├── sceneSharingView.test.mjs (10098 B)
│   │   ├── scenes.js (52 B)
│   │   ├── sdrCardActions.test.mjs (4457 B)
│   │   ├── setMapStackReason.test.mjs (1006 B)
│   │   ├── shareButton.test.mjs (12162 B)
│   │   ├── shareFollow.js (10514 B)
│   │   ├── shareFollow.test.mjs (6901 B)
│   │   ├── shareLinks.test.mjs (33602 B)
│   │   ├── shareRestoration.js (25649 B)
│   │   ├── shareRestorationNotice.test.mjs (2768 B)
│   │   ├── shellElements.js (2307 B)
│   │   ├── shellEntityLookup.test.mjs (2982 B)
│   │   ├── shellFacade.js (24684 B)
│   │   ├── shellFacade.test.mjs (1563 B)
│   │   ├── shellFeedback.js (13781 B)
│   │   ├── shellFeedbackStatusLocalization.test.mjs (4890 B)
│   │   ├── shellLifecycle.test.mjs (11404 B)
│   │   ├── shellLifetime.test.mjs (7964 B)
│   │   ├── shellToasts.i18n.test.mjs (2935 B)
│   │   ├── sidePanelDisclosure.test.mjs (8650 B)
│   │   ├── spaceMissionsControls.js (4486 B)
│   │   ├── spaceMissionsControls.test.mjs (7530 B)
│   │   ├── spotConditions.js (11093 B)
│   │   ├── spotConditions.test.mjs (7506 B)
│   │   ├── spotHazards.test.mjs (19329 B)
│   │   ├── stateOwners.test.mjs (4614 B)
│   │   ├── stationPanel.test.mjs (7939 B)
│   │   ├── statusChipOwners.test.mjs (3618 B)
│   │   ├── statusChipsView.test.mjs (10761 B)
│   │   ├── statusText.js (12316 B)
│   │   ├── statusText.test.mjs (4097 B)
│   │   ├── storiesCredit.test.mjs (5852 B)
│   │   ├── storiesView.test.mjs (4575 B)
│   │   ├── streetLevelCard.test.mjs (110158 B)
│   │   ├── streetLevelControls.js (20661 B)
│   │   ├── streetLevelControls.test.mjs (52577 B)
│   │   ├── streetLevelEvents.js (1375 B)
│   │   ├── streetLevelMetaLocale.test.mjs (1568 B)
│   │   ├── streetLevelPresentation.js (11898 B)
│   │   ├── streetLevelPresentation.test.mjs (13031 B)
│   │   ├── streetLevelRowControls.js (2410 B)
│   │   ├── streetLevelViewerPlacement.js (3314 B)
│   │   ├── streetPhotoCredit.js (1515 B)
│   │   ├── streetPhotoCredit.test.mjs (8425 B)
│   │   ├── streetViewHero.test.mjs (15820 B)
│   │   ├── styleParameters.js (4975 B)
│   │   ├── styleParameters.test.mjs (6128 B)
│   │   ├── styles.js (82 B)
│   │   ├── suggestedLayersLabel.test.mjs (747 B)
│   │   ├── suggestionCoverage.js (897 B)
│   │   ├── suggestionCoverage.json (4452 B)
│   │   ├── surface-tab-order.test.mjs (1623 B)
│   │   ├── surfaceKeyboard.js (3846 B)
│   │   ├── surfaceKeyboard.test.mjs (7197 B)
│   │   ├── tileErrorI18n.test.mjs (3397 B)
│   │   ├── tileWrap.test.mjs (3051 B)
│   │   ├── toast.js (1318 B)
│   │   ├── toastView.test.mjs (3132 B)
│   │   ├── uiLifetime.js (1779 B)
│   │   ├── unitLabels.js (2689 B)
│   │   ├── unitLabels.test.mjs (1658 B)
│   │   ├── untranslatedErrors.test.mjs (5310 B)
│   │   ├── useCardWeather.js (1722 B)
│   │   ├── useCardWeather.test.mjs (1247 B)
│   │   ├── useNow.js (581 B)
│   │   ├── viewWeather.js (5602 B)
│   │   ├── viewWeather.test.mjs (22002 B)
│   │   ├── visualEffects.js (9423 B)
│   │   ├── visualEffects.test.mjs (13016 B)
│   │   ├── visualInput.js (132 B)
│   │   ├── visualInput.test.mjs (4112 B)
│   │   ├── visualPresets.js (5284 B)
│   │   ├── visualSettings.js (55231 B)
│   │   ├── visualSettingsBloom.test.mjs (2107 B)
│   │   ├── vueRuntime.js (1448 B)
│   │   ├── weatherPanel.js (15430 B)
│   │   ├── weatherPanel.test.mjs (33874 B)
│   │   ├── wildlifeSightingCard.js (8720 B)
│   │   ├── wildlifeSightingCard.test.mjs (25303 B)
│   │   └── wildlifeSightingPlacement.js (8426 B)
│   ├── view/
│   │   ├── index.js (20231 B)
│   │   └── index.test.mjs (16934 B)
│   ├── voice/
│   │   ├── panel/
│   │   │   ├── actionObserver.js (6034 B)
│   │   │   ├── actionObserver.test.mjs (14679 B)
│   │   │   ├── host.js (10308 B)
│   │   │   ├── host.test.mjs (55105 B)
│   │   │   ├── inactivity.js (1874 B)
│   │   │   ├── inactivity.test.mjs (3218 B)
│   │   │   ├── manualPanel.js (6116 B)
│   │   │   ├── manualPanel.test.mjs (7370 B)
│   │   │   ├── nativeActivity.js (9583 B)
│   │   │   ├── nativeActivity.test.mjs (24009 B)
│   │   │   ├── preferences.js (6043 B)
│   │   │   ├── preferences.test.mjs (9198 B)
│   │   │   └── preferencesView.test.mjs (1499 B)
│   │   ├── actionSchemas.js (28352 B)
│   │   ├── actionSchemas.test.mjs (17235 B)
│   │   ├── aircraftIdentityNarration.test.mjs (1067 B)
│   │   ├── analystAccessors.test.mjs (5811 B)
│   │   ├── analystCardLocale.test.mjs (4342 B)
│   │   ├── analystEmptyNotes.test.mjs (3987 B)
│   │   ├── areaActions.js (28084 B)
│   │   ├── areaActions.test.mjs (29446 B)
│   │   ├── areaCandidateContract.js (760 B)
│   │   ├── cctvRouting.test.mjs (15793 B)
│   │   ├── chatAttachments.js (7154 B)
│   │   ├── chatAttachments.test.mjs (5772 B)
│   │   ├── chatControl.js (17809 B)
│   │   ├── chatControlView.test.mjs (25435 B)
│   │   ├── chatItemAttachment.test.mjs (4399 B)
│   │   ├── chatPreferences.js (3794 B)
│   │   ├── chatPreferences.test.mjs (4236 B)
│   │   ├── cloudVoiceAuth.js (993 B)
│   │   ├── cloudVoiceAuth.test.mjs (822 B)
│   │   ├── coarseBasemapPlace.test.mjs (2247 B)
│   │   ├── commands.js (1889 B)
│   │   ├── control.js (13010 B)
│   │   ├── deixis.js (11898 B)
│   │   ├── deixis.test.mjs (9004 B)
│   │   ├── earcon.js (2086 B)
│   │   ├── flightFilterActions.js (8604 B)
│   │   ├── flightFilterActions.test.mjs (13628 B)
│   │   ├── geminiAcquisition.test.mjs (4332 B)
│   │   ├── geminiAudio.js (12849 B)
│   │   ├── geminiAudio.test.mjs (37695 B)
│   │   ├── geminiAutomaticVad.test.mjs (24466 B)
│   │   ├── geminiCaptureWorklet.js (4149 B)
│   │   ├── geminiDeferredInput.test.mjs (9497 B)
│   │   ├── geminiIntegration.test.mjs (9563 B)
│   │   ├── geminiNativeCaptionEvents.test.mjs (2541 B)
│   │   ├── geminiNativeOwnership.test.mjs (21398 B)
│   │   ├── geminiNativeRadio.test.mjs (24452 B)
│   │   ├── geminiNativeRecovery.test.mjs (8190 B)
│   │   ├── geminiPacketOwnership.test.mjs (17999 B)
│   │   ├── geminiSession.js (93053 B)
│   │   ├── geminiSession.test.mjs (122436 B)
│   │   ├── geminiTextChat.js (160 B)
│   │   ├── geminiTextChat.test.mjs (17283 B)
│   │   ├── gevActions.js (285283 B)
│   │   ├── gevActions.test.mjs (375974 B)
│   │   ├── gevRealtime.js (4722 B)
│   │   ├── gevRealtime.test.mjs (148366 B)
│   │   ├── globeResetConfirmation.test.mjs (38720 B)
│   │   ├── hudPlaceLabels.test.mjs (11607 B)
│   │   ├── imageryActions.js (14668 B)
│   │   ├── imageryActions.test.mjs (16284 B)
│   │   ├── integrationContract.test.mjs (25363 B)
│   │   ├── layerActionOwnership.js (1449 B)
│   │   ├── layerManifest.js (17643 B)
│   │   ├── layerManifest.test.mjs (6882 B)
│   │   ├── layerSummary.js (1011 B)
│   │   ├── layerTurnOn.test.mjs (19961 B)
│   │   ├── narration.js (7490 B)
│   │   ├── narration.test.mjs (5755 B)
│   │   ├── osmActions.js (11026 B)
│   │   ├── osmActions.test.mjs (18634 B)
│   │   ├── panelLayout.js (6308 B)
│   │   ├── pointAndAsk.test.mjs (12454 B)
│   │   ├── pointAndAskReview.test.mjs (7755 B)
│   │   ├── pointerContext.js (13985 B)
│   │   ├── pointerContext.test.mjs (10533 B)
│   │   ├── pointerCrop.test.mjs (9622 B)
│   │   ├── pointerPick.js (2432 B)
│   │   ├── pointerReticle.js (4087 B)
│   │   ├── pointerReticle.test.mjs (4385 B)
│   │   ├── pointerReticleView.test.mjs (3025 B)
│   │   ├── providerCapabilities.js (777 B)
│   │   ├── providerCommands.js (5452 B)
│   │   ├── providerCommands.test.mjs (30401 B)
│   │   ├── realtimeBackend.js (3570 B)
│   │   ├── realtimeBackend.test.mjs (5341 B)
│   │   ├── realtimeConnection.js (13797 B)
│   │   ├── realtimeController.js (19499 B)
│   │   ├── realtimeCost.js (11379 B)
│   │   ├── realtimeCostIncompleteNote.i18n.test.mjs (1729 B)
│   │   ├── realtimeCostPanel.test.mjs (4710 B)
│   │   ├── realtimeCostTierStatus.test.mjs (1687 B)
│   │   ├── realtimeDiagnostics.js (6900 B)
│   │   ├── realtimeEvents.js (1225 B)
│   │   ├── realtimeFacade.js (14717 B)
│   │   ├── realtimeInput.js (15800 B)
│   │   ├── realtimeInputPolicy.js (5564 B)
│   │   ├── realtimeNarration.test.mjs (12207 B)
│   │   ├── realtimeOwners.test.mjs (11719 B)
│   │   ├── realtimePreferences.js (2336 B)
│   │   ├── realtimeProtocol.js (11957 B)
│   │   ├── realtimeProtocol.test.mjs (7462 B)
│   │   ├── realtimeRadio.js (14233 B)
│   │   ├── realtimeRadio.test.mjs (4109 B)
│   │   ├── realtimeReplyAfterCalls.test.mjs (19275 B)
│   │   ├── realtimeSession.js (2408 B)
│   │   ├── realtimeToolRounds.test.mjs (3330 B)
│   │   ├── realtimeTurns.js (62771 B)
│   │   ├── realtimeTypedSend.test.mjs (8063 B)
│   │   ├── realtimeViewport.js (24083 B)
│   │   ├── realtimeViewportPolicy.test.mjs (18533 B)
│   │   ├── referents.js (3844 B)
│   │   ├── resultDisplay.js (20935 B)
│   │   ├── session.js (6028 B)
│   │   ├── session.test.mjs (21177 B)
│   │   ├── sessionCommands.js (14246 B)
│   │   ├── speech.js (43108 B)
│   │   ├── speech.test.mjs (26919 B)
│   │   ├── speechLint.js (1306 B)
│   │   ├── textChat.js (18512 B)
│   │   ├── textChat.test.mjs (16229 B)
│   │   ├── textProtocol.js (5682 B)
│   │   ├── timeActions.js (13718 B)
│   │   ├── timeActions.test.mjs (14748 B)
│   │   ├── turnMetrics.js (9789 B)
│   │   ├── turnMetrics.test.mjs (6730 B)
│   │   ├── viewBounds.js (1677 B)
│   │   ├── viewBounds.test.mjs (3028 B)
│   │   ├── viewportCapture.test.mjs (4216 B)
│   │   ├── voiceCard.js (4795 B)
│   │   ├── voiceCard.test.mjs (18376 B)
│   │   ├── voiceCardErrorLines.i18n.test.mjs (3162 B)
│   │   ├── voiceCardLocale.test.mjs (4493 B)
│   │   ├── voiceCardPlaceNames.i18n.test.mjs (1525 B)
│   │   ├── voiceCardPlanSteps.i18n.test.mjs (12021 B)
│   │   ├── voiceCardPresentation.js (10827 B)
│   │   ├── voiceControlView.test.mjs (4830 B)
│   │   ├── voiceCost.js (20081 B)
│   │   ├── voiceCost.test.mjs (25483 B)
│   │   ├── voiceMiniPreview.js (2374 B)
│   │   └── voiceMiniPreview.test.mjs (3505 B)
│   ├── adsbdbCacheGovernor.test.mjs (20934 B)
│   ├── awarenessEcho.js (6772 B)
│   ├── awarenessEcho.test.mjs (5846 B)
│   ├── bloom.js (3147 B)
│   ├── browserModuleBoundary.test.mjs (1657 B)
│   ├── browserStorage.js (199 B)
│   ├── camera.js (808 B)
│   ├── cameraGlobeRotation.test.mjs (76609 B)
│   ├── cameraGroundGuard.js (8186 B)
│   ├── cameraGroundGuard.test.mjs (11292 B)
│   ├── cameraHandoff.test.mjs (19302 B)
│   ├── cameraTilt.test.mjs (30400 B)
│   ├── cameraVerbs.js (100263 B)
│   ├── cctvFocusRequest.js (1949 B)
│   ├── cctvFocusRequest.test.mjs (2332 B)
│   ├── celestialRing.js (31098 B)
│   ├── celestialRing.test.mjs (6151 B)
│   ├── celestialRingView.test.mjs (13363 B)
│   ├── cityPois.js (10694 B)
│   ├── cityPresets.test.mjs (6528 B)
│   ├── cockpitCloudEffects.js (18614 B)
│   ├── cockpitCloudEffects.test.mjs (1449 B)
│   ├── cockpitLook.js (8720 B)
│   ├── cockpitLook.test.mjs (6760 B)
│   ├── cockpitMarkup.test.mjs (14335 B)
│   ├── cockpitMath.js (18703 B)
│   ├── cockpitMath.test.mjs (23574 B)
│   ├── cockpitOrbital.js (29667 B)
│   ├── cockpitOrbital.test.mjs (23138 B)
│   ├── cockpitOrbitalFocus.js (5660 B)
│   ├── cockpitOrbitalFocus.test.mjs (9399 B)
│   ├── cockpitOrbitalSatellites.js (2576 B)
│   ├── cockpitOrbitalSatellites.test.mjs (2618 B)
│   ├── cockpitProgress.js (6188 B)
│   ├── cockpitProgress.test.mjs (6633 B)
│   ├── cockpitRadar.js (6004 B)
│   ├── cockpitRadar.test.mjs (4725 B)
│   ├── cockpitSignalFocus.test.mjs (14179 B)
│   ├── cockpitSubjectProviders.js (23893 B)
│   ├── cockpitSubjectProviders.test.mjs (24569 B)
│   ├── cockpitSubjects.js (6869 B)
│   ├── cockpitSubjects.test.mjs (4668 B)
│   ├── cockpitSwath.js (15581 B)
│   ├── cockpitSwath.test.mjs (17057 B)
│   ├── cockpitTracking.js (3568 B)
│   ├── cockpitTracking.test.mjs (9012 B)
│   ├── cockpitUtilityLayout.js (3101 B)
│   ├── cockpitUtilityLayout.test.mjs (3317 B)
│   ├── cockpitVisionPolicy.js (1896 B)
│   ├── cockpitVisionPolicy.test.mjs (4378 B)
│   ├── contactsDetectionPolicy.js (7959 B)
│   ├── contactsDetectionPolicy.test.mjs (16570 B)
│   ├── contextModePolicy.js (14031 B)
│   ├── contextModePolicy.test.mjs (21408 B)
│   ├── contextSessionOrdering.test.mjs (17138 B)
│   ├── contextTabKeyboard.test.mjs (5688 B)
│   ├── creditAttribution.test.mjs (37753 B)
│   ├── cyberSonar.js (13508 B)
│   ├── cyberSonar.test.mjs (7618 B)
│   ├── cyberSonarScene.js (4798 B)
│   ├── cyberSonarScene.test.mjs (10593 B)
│   ├── exclusiveSurfaces.js (686 B)
│   ├── firstRunCopy.js (790 B)
│   ├── firstRunExperience.js (25377 B)
│   ├── firstRunExperience.test.mjs (48388 B)
│   ├── firstRunLauncherView.test.mjs (15847 B)
│   ├── geoDistance.js (5421 B)
│   ├── geoDistance.test.mjs (2820 B)
│   ├── globeFlight.js (6087 B)
│   ├── globeInView.js (8061 B)
│   ├── globeJump.js (9692 B)
│   ├── globeJump.test.mjs (22074 B)
│   ├── globeJumpFraming.test.mjs (5527 B)
│   ├── globeJumpHandoff.test.mjs (11071 B)
│   ├── homeCountry.js (1547 B)
│   ├── homeCountry.test.mjs (2351 B)
│   ├── hud.js (55137 B)
│   ├── hudA11y.test.mjs (1843 B)
│   ├── hudAltitudeDatum.test.mjs (25484 B)
│   ├── hudDms.test.mjs (3531 B)
│   ├── hudLayoutPolicy.js (638 B)
│   ├── hudLayouts.js (2291 B)
│   ├── hudLocality.js (2692 B)
│   ├── hudLocality.test.mjs (5702 B)
│   ├── hudLocalityFormat.js (2567 B)
│   ├── hudPageVisibility.test.mjs (2670 B)
│   ├── hudPlaceLookup.js (3010 B)
│   ├── hudReadouts.js (1000 B)
│   ├── hudSummaryGate.test.mjs (6555 B)
│   ├── hudSummaryLine.test.mjs (10342 B)
│   ├── hudSummaryResponse.js (9648 B)
│   ├── hudSummaryResponse.test.mjs (15819 B)
│   ├── keySetup.js (20543 B)
│   ├── keySetup.test.mjs (5256 B)
│   ├── keySetupCore.mjs (23978 B)
│   ├── keySetupCore.test.mjs (21633 B)
│   ├── keySetupErrorLocale.test.mjs (4377 B)
│   ├── keySetupOAuthFailure.test.mjs (2025 B)
│   ├── keySetupOAuthI18n.test.mjs (2568 B)
│   ├── keyboardFocusStyles.test.mjs (1846 B)
│   ├── keylessGeocoder.js (19688 B)
│   ├── keylessGeocoder.test.mjs (34679 B)
│   ├── loadingFeedback.js (16858 B)
│   ├── loadingFeedback.test.mjs (42118 B)
│   ├── localRequestGate.mjs (6399 B)
│   ├── localRequestGate.test.mjs (4137 B)
│   ├── locations.js (41355 B)
│   ├── locations.test.mjs (42511 B)
│   ├── logoGaze.js (5410 B)
│   ├── logoGaze.test.mjs (1400 B)
│   ├── main.js (1141 B)
│   ├── mapStackChips.js (3879 B)
│   ├── mapStackChips.test.mjs (9132 B)
│   ├── mapStackController.js (1385 B)
│   ├── mapStackUnavailableReason.test.mjs (1044 B)
│   ├── mapStartup.js (64 B)
│   ├── mapStartup.test.mjs (11137 B)
│   ├── materialSymbolsSubset.test.mjs (5625 B)
│   ├── navigationPolicy.js (8045 B)
│   ├── navigationPolicy.test.mjs (10335 B)
│   ├── navigationPolicyFrame.test.mjs (4907 B)
│   ├── noCesiumLabels.test.mjs (6079 B)
│   ├── nominatimGeocode.js (6427 B)
│   ├── nominatimGeocode.test.mjs (5973 B)
│   ├── openSkyTrackGovernor.test.mjs (32249 B)
│   ├── orbit.js (3672 B)
│   ├── panelEscape.test.mjs (8854 B)
│   ├── panelStackLayout.js (5968 B)
│   ├── panelStackLayout.test.mjs (13202 B)
│   ├── parameterDefaults.test.mjs (4373 B)
│   ├── qaFixtureMmsis.test.mjs (1008 B)
│   ├── radioMarkup.test.mjs (24385 B)
│   ├── reasonableDefaults.test.mjs (14153 B)
│   ├── reducedMotion.js (302 B)
│   ├── renderGovernor.js (16374 B)
│   ├── renderGovernor.test.mjs (17696 B)
│   ├── renderPace.js (7709 B)
│   ├── renderPace.test.mjs (7022 B)
│   ├── rightRailLayout.test.mjs (5028 B)
│   ├── routeCinematics.test.mjs (52159 B)
│   ├── sceneCommandRelease.js (1345 B)
│   ├── sceneCommandRelease.test.mjs (2559 B)
│   ├── scopeMask.js (21877 B)
│   ├── scopeMask.test.mjs (28724 B)
│   ├── scopeMaskPolicy.js (420 B)
│   ├── sharelink.camera.test.mjs (2295 B)
│   ├── sharelink.celestial.test.mjs (39818 B)
│   ├── sharelink.js (36262 B)
│   ├── sharelink.lang.test.mjs (2252 B)
│   ├── sharelink.navigation.test.mjs (20751 B)
│   ├── splitFlap.js (10986 B)
│   ├── splitFlap.test.mjs (14080 B)
│   ├── streetLevelLifecycle.test.mjs (9421 B)
│   ├── streetLevelMarkup.test.mjs (3860 B)
│   ├── streetLevelReplacement.test.mjs (14464 B)
│   ├── viewFrameRate.js (2656 B)
│   ├── viewFrameRate.test.mjs (2380 B)
│   ├── viewSky.js (2819 B)
│   ├── viewSky.test.mjs (2746 B)
│   ├── weatherEffectsMath.d.ts (1100 B)
│   ├── weatherEffectsMath.js (3050 B)
│   ├── weatherEffectsMath.test.mjs (2507 B)
│   ├── worldFocus.js (4990 B)
│   └── worldFocus.test.mjs (10683 B)
├── tools/
│   ├── README.md (7978 B)
│   ├── cesium-render.html (11413 B)
│   ├── cesium-render.mjs (14218 B)
│   ├── export-blender-camera.mjs (4514 B)
│   ├── pano-pinhole.mjs (13567 B)
│   ├── sat-ortho.mjs (12461 B)
│   ├── streetview-headings.mjs (10710 B)
│   └── streetview-panorama.mjs (14172 B)
├── .dockerignore (433 B)
├── .env.example (27831 B)
├── .git-blame-ignore-revs (148 B)
├── .gitattributes (750 B)
├── .gitignore (891 B)
├── .prettierignore (532 B)
├── .prettierrc.json (197 B)
├── CHANGELOG.md (177030 B)
├── CONTRIBUTING.md (20025 B)
├── DATA_SOURCES.md (260420 B)
├── Dockerfile (2614 B)
├── LICENSE (3247 B)
├── README.md (80129 B)
├── SECURITY.md (37035 B)
├── TESTING.md (14248 B)
├── THIRD_PARTY_NOTICES.md (2640 B)
├── compose.yaml (1495 B)
├── index.html (4329 B)
├── package-lock.json (140029 B)
├── package.json (16875 B)
├── style.css (3090 B)
└── vite.config.js (62 B)
```

---
# ملحق ب. فهرس كل مجلد وكل ملف مباشر مع الحجم

هذا الفهرس مختلف عن الشجرة: يشرح كل مجلد على حدة، ويسرد **محتوياته المباشرة** فقط (الملفات والأولاد) مع الحجم والنوع. حجم المجلد نفسه تراكمي. الترتيب أبجدي ثابت لأن المصدر لا يكشف ترتيباً ثابتاً غير Git tree؛ الشجرة في ملحق أ تتبع Git tree.

## الجذر `/`
**المحتوى التراكمي:** 138,026,856 بايت (131.63 MB) — 5,670 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `.agents/` | 1,672 | 1.6 KB | 1 |
| `.github/` | 12,741 | 12.4 KB | 7 |
| `build/` | 33,066 | 32.3 KB | 8 |
| `changelog.d/` | 189,204 | 184.8 KB | 427 |
| `config/` | 1,534,932 | 1.46 MB | 6 |
| `dev/` | 13,829 | 13.5 KB | 3 |
| `docs/` | 9,449,109 | 9.01 MB | 57 |
| `pinokio/` | 8,351 | 8.2 KB | 7 |
| `public/` | 19,047,338 | 18.16 MB | 148 |
| `scripts/` | 4,782,792 | 4.56 MB | 192 |
| `server/` | 2,647,240 | 2.52 MB | 265 |
| `src/` | 99,423,499 | 94.82 MB | 4,519 |
| `tools/` | 89,033 | 86.9 KB | 8 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `.dockerignore` | 433 | 433 B | ملف | نص |
| `.env.example` | 27,831 | 27.2 KB | قالب بيئة | نص |
| `.git-blame-ignore-revs` | 148 | 148 B | ملف | نص |
| `.gitattributes` | 750 | 750 B | ملف | نص |
| `.gitignore` | 891 | 891 B | ملف | نص |
| `.prettierignore` | 532 | 532 B | ملف | نص |
| `.prettierrc.json` | 197 | 197 B | JSON | نص |
| `CHANGELOG.md` | 177,030 | 172.9 KB | Markdown | نص |
| `CONTRIBUTING.md` | 20,025 | 19.6 KB | Markdown | نص |
| `DATA_SOURCES.md` | 260,420 | 254.3 KB | Markdown | نص |
| `Dockerfile` | 2,614 | 2.6 KB | (بلا امتداد) | نص |
| `LICENSE` | 3,247 | 3.2 KB | (بلا امتداد) | نص |
| `README.md` | 80,129 | 78.3 KB | Markdown | نص |
| `SECURITY.md` | 37,035 | 36.2 KB | Markdown | نص |
| `TESTING.md` | 14,248 | 13.9 KB | Markdown | نص |
| `THIRD_PARTY_NOTICES.md` | 2,640 | 2.6 KB | Markdown | نص |
| `compose.yaml` | 1,495 | 1.5 KB | YAML | نص |
| `index.html` | 4,329 | 4.2 KB | HTML | نص |
| `package-lock.json` | 140,029 | 136.7 KB | JSON | نص |
| `package.json` | 16,875 | 16.5 KB | JSON | نص |
| `style.css` | 3,090 | 3.0 KB | CSS | نص |
| `vite.config.js` | 62 | 62 B | JavaScript | نص |

## `.agents/`
**المحتوى التراكمي:** 1,672 بايت (1.6 KB) — 1 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `skills/` | 1,672 | 1.6 KB | 1 |

## `.agents/skills/`
**المحتوى التراكمي:** 1,672 بايت (1.6 KB) — 1 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `community-pr/` | 1,672 | 1.6 KB | 1 |

## `.agents/skills/community-pr/`
**المحتوى التراكمي:** 1,672 بايت (1.6 KB) — 1 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `SKILL.md` | 1,672 | 1.6 KB | Markdown | نص |

## `.github/`
**المحتوى التراكمي:** 12,741 بايت (12.4 KB) — 7 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `ISSUE_TEMPLATE/` | 4,331 | 4.2 KB | 3 |
| `workflows/` | 6,528 | 6.4 KB | 2 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `CODEOWNERS` | 29 | 29 B | (بلا امتداد) | نص |
| `pull_request_template.md` | 1,853 | 1.8 KB | Markdown | نص |

## `.github/ISSUE_TEMPLATE/`
**المحتوى التراكمي:** 4,331 بايت (4.2 KB) — 3 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `bug_report.yml` | 2,402 | 2.3 KB | YAML | نص |
| `config.yml` | 619 | 619 B | YAML | نص |
| `feature_request.yml` | 1,310 | 1.3 KB | YAML | نص |

## `.github/workflows/`
**المحتوى التراكمي:** 6,528 بايت (6.4 KB) — 2 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `ci.yml` | 5,059 | 4.9 KB | YAML | نص |
| `discord-merged-pr.yml` | 1,469 | 1.4 KB | YAML | نص |

## `build/`
**المحتوى التراكمي:** 33,066 بايت (32.3 KB) — 8 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `allowedHosts.js` | 3,602 | 3.5 KB | JavaScript | نص |
| `embed-framing.js` | 2,806 | 2.7 KB | JavaScript | نص |
| `localeChunks.js` | 3,629 | 3.5 KB | JavaScript | نص |
| `panel.js` | 5,264 | 5.1 KB | JavaScript | نص |
| `registerVue.js` | 399 | 399 B | JavaScript | نص |
| `vite.js` | 10,852 | 10.6 KB | JavaScript | نص |
| `vueLoader.js` | 5,830 | 5.7 KB | JavaScript | نص |
| `vueOptions.js` | 684 | 684 B | JavaScript | نص |

## `changelog.d/`
**المحتوى التراكمي:** 189,204 بايت (184.8 KB) — 427 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `1014-director-callback-failures.md` | 261 | 261 B | Markdown | نص |
| `1078-firms-ipv4-fallback.md` | 275 | 275 B | Markdown | نص |
| `1086-prohibited-restricted-airspace.md` | 586 | 586 B | Markdown | نص |
| `1093-multipart-cable-feature-ownership.md` | 254 | 254 B | Markdown | نص |
| `1113-show-street-level.md` | 1,293 | 1.3 KB | Markdown | نص |
| `1125-houston-cctv-pack.md` | 1,234 | 1.2 KB | Markdown | نص |
| `114-open-map-overlays.md` | 217 | 217 B | Markdown | نص |
| `1152-acaray-yacyreta-dams.md` | 166 | 166 B | Markdown | نص |
| `1169-australian-transit.md` | 368 | 368 B | Markdown | نص |
| `1206-radio-priority-countries.md` | 431 | 431 B | Markdown | نص |
| `1209-layer-errors-english-in-data.md` | 330 | 330 B | Markdown | نص |
| `1210-installations-note-english.md` | 229 | 229 B | Markdown | نص |
| `1266-cctv-shared-fix-batch.md` | 830 | 830 B | Markdown | نص |
| `1267-cctv-hls-capacity-health.md` | 347 | 347 B | Markdown | نص |
| `1277-annotation-issue-fix.md` | 325 | 325 B | Markdown | نص |
| `1280-text-issue-fix.md` | 157 | 157 B | Markdown | نص |
| `1308-overpass-admission-review-fixes.md` | 951 | 951 B | Markdown | نص |
| `1319-cctv-bosch-mic-specs.md` | 238 | 238 B | Markdown | نص |
| `1344-inline-panel-visibility.md` | 245 | 245 B | Markdown | نص |
| `1360-alpr-model-specs.md` | 480 | 480 B | Markdown | نص |
| `1374-director-seek-visibility.md` | 310 | 310 B | Markdown | نص |
| `1401-geocode-place-region.md` | 148 | 148 B | Markdown | نص |
| `1402-terrain-429-pause.md` | 310 | 310 B | Markdown | نص |
| `1404-perimeters-stale.md` | 229 | 229 B | Markdown | نص |
| `1405-traffic-layer-stale.md` | 208 | 208 B | Markdown | نص |
| `1426-fire-intensity-filter.md` | 895 | 895 B | Markdown | نص |
| `1427-military-installations-cross-site-gate.md` | 315 | 315 B | Markdown | نص |
| `1430-traditional-chinese.md` | 256 | 256 B | Markdown | نص |
| `1432-vessel-course-north.md` | 236 | 236 B | Markdown | نص |
| `1433-awareness-marker-kilometre.md` | 404 | 404 B | Markdown | نص |
| `1434-voice-unknown-altitude.md` | 189 | 189 B | Markdown | نص |
| `1435-military-positionless-rows.md` | 359 | 359 B | Markdown | نص |
| `1436-military-geom-vertical-rate.md` | 167 | 167 B | Markdown | نص |
| `1441-cctv-heading-north.md` | 215 | 215 B | Markdown | نص |
| `1442-traffic-coverage-edges.md` | 276 | 276 B | Markdown | نص |
| `1443-replay-countdown-ten.md` | 179 | 179 B | Markdown | نص |
| `1444-replay-speed-countdown.md` | 170 | 170 B | Markdown | نص |
| `1445-annotation-label-units.md` | 216 | 216 B | Markdown | نص |
| `1446-draw-area-units.md` | 214 | 214 B | Markdown | نص |
| `1447-bikeshare-derived-capacity.md` | 205 | 205 B | Markdown | نص |
| `1448-local-adsb-geom-rate.md` | 405 | 405 B | Markdown | نص |
| `1449-cable-tool-duplicates.md` | 219 | 219 B | Markdown | نص |
| `1450-directions-ten-km.md` | 193 | 193 B | Markdown | نص |
| `1451-alpr-direction-north.md` | 135 | 135 B | Markdown | نص |
| `1452-transit-heading-north.md` | 211 | 211 B | Markdown | نص |
| `1453-satellite-launch-year.md` | 403 | 403 B | Markdown | نص |
| `1454-voice-context-heading-north.md` | 344 | 344 B | Markdown | نص |
| `1456-terrain-partial-heights.md` | 229 | 229 B | Markdown | نص |
| `1457-dock-icon-only-wings.md` | 361 | 361 B | Markdown | نص |
| `1458-node-24-22-1-security-release.md` | 235 | 235 B | Markdown | نص |
| `1459-hud-place-lookups.md` | 373 | 373 B | Markdown | نص |
| `1460-blender-camera-interchange.md` | 232 | 232 B | Markdown | نص |
| `1462-voice-alias-hint-budget.md` | 293 | 293 B | Markdown | نص |
| `1463-dev-tool-updates.md` | 252 | 252 B | Markdown | نص |
| `1464-infrastructure-ground-sample-in-view.md` | 251 | 251 B | Markdown | نص |
| `1466-panel-chrome-consistency.md` | 386 | 386 B | Markdown | نص |
| `1467-remove-operator-hud-layout.md` | 219 | 219 B | Markdown | نص |
| `1468-remove-snow-preset.md` | 267 | 267 B | Markdown | نص |
| `1469-utilities-panel.md` | 443 | 443 B | Markdown | نص |
| `1470-ukrainian.md` | 210 | 210 B | Markdown | نص |
| `1471-context-panel-cleanup.md` | 508 | 508 B | Markdown | نص |
| `1472-authoring-panel.md` | 263 | 263 B | Markdown | نص |
| `1473-italian.md` | 215 | 215 B | Markdown | نص |
| `1474-radio-next-no-autoplay.md` | 333 | 333 B | Markdown | نص |
| `1475-brazilian-portuguese.md` | 274 | 274 B | Markdown | نص |
| `1476-french.md` | 266 | 266 B | Markdown | نص |
| `1477-german.md` | 207 | 207 B | Markdown | نص |
| `1478-japanese.md` | 256 | 256 B | Markdown | نص |
| `1479-arabic.md` | 325 | 325 B | Markdown | نص |
| `1481-rio-transit.md` | 339 | 339 B | Markdown | نص |
| `1485-cctv-view-thinning.md` | 279 | 279 B | Markdown | نص |
| `1488-hud-summary-language.md` | 222 | 222 B | Markdown | نص |
| `1491-gnss-source-window.md` | 232 | 232 B | Markdown | نص |
| `1494-weather-product-display.md` | 279 | 279 B | Markdown | نص |
| `1495-traffic-paired-sides.md` | 256 | 256 B | Markdown | نص |
| `1499-vue-and-pinia.md` | 12,987 | 12.7 KB | Markdown | نص |
| `1500-vue-loader-cache.md` | 266 | 266 B | Markdown | نص |
| `1501-rail-pills.md` | 193 | 193 B | Markdown | نص |
| `1506-cctv-taiwan-quebec-ottawa-world.md` | 554 | 554 B | Markdown | نص |
| `1507-typed-ai-chat.md` | 686 | 686 B | Markdown | نص |
| `1509-route-outage-unavailable.md` | 177 | 177 B | Markdown | نص |
| `1512-world-clock-timeline.md` | 371 | 371 B | Markdown | نص |
| `1513-timeline-launches-speed-buffering.md` | 523 | 523 B | Markdown | نص |
| `1518-range-ring-visibility.md` | 243 | 243 B | Markdown | نص |
| `1519-range-ring-sonar-pulses.md` | 550 | 550 B | Markdown | نص |
| `1520-voice-camera-tilt.md` | 430 | 430 B | Markdown | نص |
| `1521-provider-labels.md` | 266 | 266 B | Markdown | نص |
| `1522-zoom-out-runaway.md` | 324 | 324 B | Markdown | نص |
| `1524-tools-heading-wrap.md` | 236 | 236 B | Markdown | نص |
| `1528-s2-ghostmaps-age-filter.md` | 294 | 294 B | Markdown | نص |
| `1531-firms-age-rounding.md` | 339 | 339 B | Markdown | نص |
| `1532-globe-in-view.md` | 784 | 784 B | Markdown | نص |
| `1535-fires-empty-heat-reenable.md` | 144 | 144 B | Markdown | نص |
| `1540-recent-imagery-dateline.md` | 448 | 448 B | Markdown | نص |
| `1543-cctv-visible-only-fetch.md` | 318 | 318 B | Markdown | نص |
| `1545-typed-chat-translations.md` | 323 | 323 B | Markdown | نص |
| `1546-chat-provider-switch.md` | 309 | 309 B | Markdown | نص |
| `1547-nominatim-cache-mode-windows.md` | 174 | 174 B | Markdown | نص |
| `1549-cockpit-phone-utility-row.md` | 658 | 658 B | Markdown | نص |
| `1552-firms-drop-snpp.md` | 282 | 282 B | Markdown | نص |
| `1556-cockpit-own-layer-entry.md` | 400 | 400 B | Markdown | نص |
| `1557-cockpit-ship-bridge.md` | 309 | 309 B | Markdown | نص |
| `1558-satellite-classes.md` | 264 | 264 B | Markdown | نص |
| `1559-cockpit-orbital-view.md` | 321 | 321 B | Markdown | نص |
| `1560-orbital-sensor-zoom.md` | 282 | 282 B | Markdown | نص |
| `1561-chat-autocomplete-arabic-marks.md` | 194 | 194 B | Markdown | نص |
| `1569-perimeters-sub-acre-size.md` | 188 | 188 B | Markdown | نص |
| `1570-places-no-store-on-errors.md` | 140 | 140 B | Markdown | نص |
| `1574-transit-icon-heading.md` | 384 | 384 B | Markdown | نص |
| `1576-transit-bikeshare-coverage-prompt.md` | 297 | 297 B | Markdown | نص |
| `1577-vessel-callout-under-card.md` | 231 | 231 B | Markdown | نص |
| `1578-space-missions-failed-entry.md` | 243 | 243 B | Markdown | نص |
| `1579-render-failure-notice.md` | 404 | 404 B | Markdown | نص |
| `1580-orbital-ground-focus.md` | 276 | 276 B | Markdown | نص |
| `1581-new-strings-translations.md` | 286 | 286 B | Markdown | نص |
| `1583-shipwrecks.md` | 300 | 300 B | Markdown | نص |
| `1585-keyless-unicode-search.md` | 191 | 191 B | Markdown | نص |
| `1591-wildlife-sightings.md` | 870 | 870 B | Markdown | نص |
| `1593-news-layer.md` | 2,142 | 2.1 KB | Markdown | نص |
| `1594-hebrew.md` | 324 | 324 B | Markdown | نص |
| `1598-f-collapses-data-layers.md` | 486 | 486 B | Markdown | نص |
| `1599-keyless-voice-key-hint.md` | 282 | 282 B | Markdown | نص |
| `1601-street-level-keyless-default.md` | 243 | 243 B | Markdown | نص |
| `1602-cctv-streetview-fallback-catalog.md` | 337 | 337 B | Markdown | نص |
| `1604-data-library.md` | 2,088 | 2.0 KB | Markdown | نص |
| `1609-traffic-lines-dots-toggles.md` | 297 | 297 B | Markdown | نص |
| `1611-fr-catalog-review.md` | 149 | 149 B | Markdown | نص |
| `1616-openai-chat-tool-patterns.md` | 271 | 271 B | Markdown | نص |
| `1617-cctv-iceland.md` | 926 | 926 B | Markdown | نص |
| `1619-giroc-camera-hls-segments.md` | 352 | 352 B | Markdown | نص |
| `1620-cctv-opening-camera.md` | 236 | 236 B | Markdown | نص |
| `1628-transit-more-cities.md` | 1,060 | 1.0 KB | Markdown | نص |
| `1630-swedish.md` | 206 | 206 B | Markdown | نص |
| `1633-usgs-event-types.md` | 198 | 198 B | Markdown | نص |
| `1634-layer-state-registered-only.md` | 182 | 182 B | Markdown | نص |
| `1636-draw-mark-actions.md` | 305 | 305 B | Markdown | نص |
| `1637-orbital-cockpit-followups.md` | 280 | 280 B | Markdown | نص |
| `1638-openai-realtime-tool-patterns.md` | 343 | 343 B | Markdown | نص |
| `1640-hud-sun-negative-zero.md` | 175 | 175 B | Markdown | نص |
| `1642-transit-floor-per-point.md` | 534 | 534 B | Markdown | نص |
| `1645-traffic-lines-one-build.md` | 190 | 190 B | Markdown | نص |
| `1647-planespotters-photo.md` | 464 | 464 B | Markdown | نص |
| `1650-firms-window-label.md` | 305 | 305 B | Markdown | نص |
| `1654-flight-trails-signal-lost.md` | 534 | 534 B | Markdown | نص |
| `1655-long-route-corridor.md` | 296 | 296 B | Markdown | نص |
| `1656-stalled-feed-dims-tracked.md` | 191 | 191 B | Markdown | نص |
| `1657-photo-without-credit.md` | 218 | 218 B | Markdown | نص |
| `1659-street-vehicle-occlusion.md` | 387 | 387 B | Markdown | نص |
| `1660-keyless-gemini-mic-hint.md` | 268 | 268 B | Markdown | نص |
| `1661-gemini-voice-message-locale.md` | 294 | 294 B | Markdown | نص |
| `1662-contacts-follow-world-clock.md` | 2,630 | 2.6 KB | Markdown | نص |
| `1665-weather-frame-source.md` | 274 | 274 B | Markdown | نص |
| `1675-rail-layer.md` | 1,788 | 1.7 KB | Markdown | نص |
| `1676-hud-altitude-km-rounding.md` | 188 | 188 B | Markdown | نص |
| `1677-news-world-clock.md` | 262 | 262 B | Markdown | نص |
| `1686-cockpit-subjects.md` | 893 | 893 B | Markdown | نص |
| `1688-transit-terrain-height-cache.md` | 398 | 398 B | Markdown | نص |
| `1691-shortcuts-ignore-modifier-chords.md` | 394 | 394 B | Markdown | نص |
| `1693-cctv-frame-no-flash.md` | 156 | 156 B | Markdown | نص |
| `1694-cctv-globe-plane-clamp.md` | 169 | 169 B | Markdown | نص |
| `1695-vessel-photos.md` | 183 | 183 B | Markdown | نص |
| `1696-i18n-entry.md` | 172 | 172 B | Markdown | نص |
| `1698-new-strings-translations.md` | 361 | 361 B | Markdown | نص |
| `1699-zh-hant-generated.md` | 279 | 279 B | Markdown | نص |
| `1700-i18n-plurals-context.md` | 518 | 518 B | Markdown | نص |
| `1701-recent-imagery-auto-successor.md` | 371 | 371 B | Markdown | نص |
| `1702-cctv-nearest-same-camera.md` | 342 | 342 B | Markdown | نص |
| `1704-camera-nadir-zoom-crash.md` | 127 | 127 B | Markdown | نص |
| `1705-traffic-road-load.md` | 181 | 181 B | Markdown | نص |
| `1706-alpr-anchor-sampling.md` | 340 | 340 B | Markdown | نص |
| `1707-cables-staged-landing-markers.md` | 190 | 190 B | Markdown | نص |
| `1708-flights-fleet-floor-lookups.md` | 174 | 174 B | Markdown | نص |
| `1709-radio-category-cache.md` | 197 | 197 B | Markdown | نص |
| `1710-cctv-still-render-hold.md` | 230 | 230 B | Markdown | نص |
| `1711-firms-cached-body.md` | 350 | 350 B | Markdown | نص |
| `1712-ais-store-prune.md` | 417 | 417 B | Markdown | نص |
| `1713-clouds-infrared-lut.md` | 115 | 115 B | Markdown | نص |
| `1714-fleet-models.md` | 559 | 559 B | Markdown | نص |
| `1715-vessel-typical-length.md` | 182 | 182 B | Markdown | نص |
| `1717-wind-server-decode.md` | 427 | 427 B | Markdown | نص |
| `1721-clouds-infrared-shader.md` | 214 | 214 B | Markdown | نص |
| `1723-cctv-panel-collapse-on-disable.md` | 321 | 321 B | Markdown | نص |
| `1724-stories.md` | 555 | 555 B | Markdown | نص |
| `1729-fleet-ground-vehicles.md` | 361 | 361 B | Markdown | نص |
| `1730-airport-vehicle-models.md` | 297 | 297 B | Markdown | نص |
| `1731-aircraft-mesh-colours.md` | 217 | 217 B | Markdown | نص |
| `1732-no-track-true-heading.md` | 245 | 245 B | Markdown | نص |
| `1733-buoy-models.md` | 842 | 842 B | Markdown | نص |
| `1734-transit-route-type-models.md` | 725 | 725 B | Markdown | نص |
| `1735-side-rails-edge.md` | 386 | 386 B | Markdown | نص |
| `1736-timeline-scrub-ages-cloud-gaps.md` | 675 | 675 B | Markdown | نص |
| `1737-placement-provider.md` | 485 | 485 B | Markdown | نص |
| `1738-visual-panel.md` | 298 | 298 B | Markdown | نص |
| `1739-cockpit-side-panels.md` | 278 | 278 B | Markdown | نص |
| `1740-layer-finder.md` | 220 | 220 B | Markdown | نص |
| `1741-message-overrides.md` | 369 | 369 B | Markdown | نص |
| `1743-wikidata-cities.md` | 200 | 200 B | Markdown | نص |
| `1744-weather-source-name.md` | 250 | 250 B | Markdown | نص |
| `1745-timeline-one-control-and-marks.md` | 3,690 | 3.6 KB | Markdown | نص |
| `1746-satellites-every-frame.md` | 375 | 375 B | Markdown | نص |
| `1747-vessels-every-frame.md` | 331 | 331 B | Markdown | نص |
| `1748-clouds-feed-detail.md` | 379 | 379 B | Markdown | نص |
| `1749-smooth-rewind.md` | 435 | 435 B | Markdown | نص |
| `1750-search-coordinate-formats.md` | 427 | 427 B | Markdown | نص |
| `1751-gnss-h3-cells.md` | 391 | 391 B | Markdown | نص |
| `1752-uncapped-frame-rate.md` | 498 | 498 B | Markdown | نص |
| `1753-course-from-fixes.md` | 327 | 327 B | Markdown | نص |
| `1755-vessel-playback-frames.md` | 439 | 439 B | Markdown | نص |
| `1758-ground-models-at-once.md` | 290 | 290 B | Markdown | نص |
| `1767-space-stations.md` | 2,890 | 2.8 KB | Markdown | نص |
| `1773-context-panel.md` | 347 | 347 B | Markdown | نص |
| `1774-card-previews.md` | 272 | 272 B | Markdown | نص |
| `1775-base-map-globe-port.md` | 323 | 323 B | Markdown | نص |
| `1778-clock-sources-on-destroy.md` | 209 | 209 B | Markdown | نص |
| `1781-earthquake-click-details.md` | 488 | 488 B | Markdown | نص |
| `1785-models-three-km-true-size.md` | 373 | 373 B | Markdown | نص |
| `1786-cockpit-ride-transit-rail.md` | 323 | 323 B | Markdown | نص |
| `1787-cockpit-subject-camera-hud.md` | 769 | 769 B | Markdown | نص |
| `1788-sprites-history-live.md` | 536 | 536 B | Markdown | نص |
| `1789-multi-part-fleet-models.md` | 345 | 345 B | Markdown | نص |
| `1790-vessels-toggle-without-feed.md` | 161 | 161 B | Markdown | نص |
| `1792-parts-check-while-spinning.md` | 148 | 148 B | Markdown | نص |
| `1793-panel-speed-reported.md` | 168 | 168 B | Markdown | نص |
| `1794-models-keep-paint.md` | 192 | 192 B | Markdown | نص |
| `1795-trail-follows-placed-aircraft.md` | 238 | 238 B | Markdown | نص |
| `1796-flights-feed-type.md` | 201 | 201 B | Markdown | نص |
| `1797-selection-keeps-colour.md` | 419 | 419 B | Markdown | نص |
| `1799-ground-types-plausible.md` | 175 | 175 B | Markdown | نص |
| `1800-live-aircraft-ground.md` | 180 | 180 B | Markdown | نص |
| `1801-logo-returns-to-start.md` | 224 | 224 B | Markdown | نص |
| `1802-bikeshare-coverage.md` | 160 | 160 B | Markdown | نص |
| `1803-shots-click-to-go-reorder.md` | 297 | 297 B | Markdown | نص |
| `1804-route-steps-export.md` | 199 | 199 B | Markdown | نص |
| `1805-timeline-real-time.md` | 180 | 180 B | Markdown | نص |
| `1806-renderer-engine-hook.md` | 187 | 187 B | Markdown | نص |
| `1807-library-server-routing.md` | 654 | 654 B | Markdown | نص |
| `1808-cctv-camera-counts.md` | 554 | 554 B | Markdown | نص |
| `1810-library-catalog-fetch.md` | 231 | 231 B | Markdown | نص |
| `1814-place-suggestions.md` | 433 | 433 B | Markdown | نص |
| `1815-library-off.md` | 183 | 183 B | Markdown | نص |
| `1816-wikidata-places.md` | 265 | 265 B | Markdown | نص |
| `1817-estimated-trail.md` | 306 | 306 B | Markdown | نص |
| `1818-line-reading.md` | 257 | 257 B | Markdown | نص |
| `1819-place-privacy.md` | 280 | 280 B | Markdown | نص |
| `1820-fleet-entry.md` | 392 | 392 B | Markdown | نص |
| `1822-firms-filter-export.md` | 210 | 210 B | Markdown | نص |
| `1824-omnibar.md` | 821 | 821 B | Markdown | نص |
| `1825-sonar-style.md` | 751 | 751 B | Markdown | نص |
| `1826-space-missions-panel.md` | 1,143 | 1.1 KB | Markdown | نص |
| `1827-three-step-welcome.md` | 391 | 391 B | Markdown | نص |
| `1828-firms-marker-stand-in.md` | 338 | 338 B | Markdown | نص |
| `1829-space-missions-fixes.md` | 643 | 643 B | Markdown | نص |
| `1830-place-privacy.md` | 505 | 505 B | Markdown | نص |
| `1831-omnibar-readings.md` | 493 | 493 B | Markdown | نص |
| `1832-firms-stand-in-focus-range.md` | 183 | 183 B | Markdown | نص |
| `1833-hud-credits-sonar-links.md` | 302 | 302 B | Markdown | نص |
| `1834-decoded-imagery.md` | 327 | 327 B | Markdown | نص |
| `1835-icon-near-plane-flicker.md` | 235 | 235 B | Markdown | نص |
| `1836-delayed-clock-test.md` | 170 | 170 B | Markdown | نص |
| `1837-rail-short-window.md` | 267 | 267 B | Markdown | نص |
| `1838-nearby-places-namesake.md` | 255 | 255 B | Markdown | نص |
| `1839-kit-standard-looks.md` | 242 | 242 B | Markdown | نص |
| `1840-kit-close-button.md` | 181 | 181 B | Markdown | نص |
| `1841-kit-search-field.md` | 184 | 184 B | Markdown | نص |
| `1842-kit-checkbox.md` | 267 | 267 B | Markdown | نص |
| `1843-kit-dialog.md` | 315 | 315 B | Markdown | نص |
| `1844-sfc-credits.md` | 196 | 196 B | Markdown | نص |
| `1845-sfc-quebec-cctv.md` | 219 | 219 B | Markdown | نص |
| `1846-sfc-omnibar-guide.md` | 202 | 202 B | Markdown | نص |
| `1847-kit-sweep-omnibar.md` | 150 | 150 B | Markdown | نص |
| `1848-kit-sweep-welcome.md` | 135 | 135 B | Markdown | نص |
| `1849-kit-sweep-display.md` | 135 | 135 B | Markdown | نص |
| `1850-kit-sweep-entity-card.md` | 134 | 134 B | Markdown | نص |
| `1851-kit-sweep-layer-finder.md` | 135 | 135 B | Markdown | نص |
| `1852-kit-sweep-stories.md` | 156 | 156 B | Markdown | نص |
| `1854-kit-doc-claims.md` | 173 | 173 B | Markdown | نص |
| `1855-kit-sweep-command-dock.md` | 169 | 169 B | Markdown | نص |
| `1856-kit-sweep-small-surfaces.md` | 224 | 224 B | Markdown | نص |
| `1857-zoom-freeze-under-icons.md` | 237 | 237 B | Markdown | نص |
| `1858-kit-sweep-cockpit.md` | 153 | 153 B | Markdown | نص |
| `1861-bare-address-defaults.md` | 230 | 230 B | Markdown | نص |
| `1862-kit-sweep-chat-voice.md` | 122 | 122 B | Markdown | نص |
| `1863-kit-sweep-draw.md` | 102 | 102 B | Markdown | نص |
| `1864-kit-sweep-missions-radio.md` | 154 | 154 B | Markdown | نص |
| `1865-kit-sweep-bhote-koshi.md` | 169 | 169 B | Markdown | نص |
| `1866-no-focus-zoom.md` | 186 | 186 B | Markdown | نص |
| `1867-start-layers.md` | 251 | 251 B | Markdown | نص |
| `1868-kit-sweep-photo-viewer.md` | 167 | 167 B | Markdown | نص |
| `1869-kit-sweep-final-scan.md` | 175 | 175 B | Markdown | نص |
| `1870-find-it.md` | 285 | 285 B | Markdown | نص |
| `1871-street-level-photo-followups.md` | 158 | 158 B | Markdown | نص |
| `1872-omnibar-centred.md` | 163 | 163 B | Markdown | نص |
| `1873-weather-texture-limit.md` | 294 | 294 B | Markdown | نص |
| `1875-imagery-shows.md` | 174 | 174 B | Markdown | نص |
| `1876-search-dock-above-timeline.md` | 128 | 128 B | Markdown | نص |
| `1877-landed-aircraft-on-ground.md` | 235 | 235 B | Markdown | نص |
| `1889-voice-cockpit-no-contacts.md` | 215 | 215 B | Markdown | نص |
| `1890-voice-selection-shows-context.md` | 202 | 202 B | Markdown | نص |
| `1891-jtwc-cyclones.md` | 352 | 352 B | Markdown | نص |
| `1892-line-age-fade.md` | 264 | 264 B | Markdown | نص |
| `1893-phone-context-no-contacts.md` | 131 | 131 B | Markdown | نص |
| `1894-line-time-window.md` | 313 | 313 B | Markdown | نص |
| `1895-line-breaks.md` | 339 | 339 B | Markdown | نص |
| `1898-hackrf-one-webusb.md` | 205 | 205 B | Markdown | نص |
| `1899-cctv-on-no-flight.md` | 142 | 142 B | Markdown | نص |
| `1901-cctv-plane-pick.md` | 212 | 212 B | Markdown | نص |
| `1902-terrain-fetch-tile.md` | 247 | 247 B | Markdown | نص |
| `1903-aircraft-angle-sprites.md` | 346 | 346 B | Markdown | نص |
| `1907-vessel-angle-sprites.md` | 726 | 726 B | Markdown | نص |
| `1908-context-nearby.md` | 627 | 627 B | Markdown | نص |
| `1909-opening-globe.md` | 703 | 703 B | Markdown | نص |
| `1910-perimeters-growth-age.md` | 572 | 572 B | Markdown | نص |
| `1911-page-root-classes.md` | 271 | 271 B | Markdown | نص |
| `1915-play-at-live.md` | 212 | 212 B | Markdown | نص |
| `1917-icon-guard.md` | 237 | 237 B | Markdown | نص |
| `1918-satellite-class-pills.md` | 249 | 249 B | Markdown | نص |
| `1919-moving-layers-redraw-pace.md` | 728 | 728 B | Markdown | نص |
| `1921-worldwide-air-quality.md` | 4,639 | 4.5 KB | Markdown | نص |
| `1922-perimeters-incremental-redraw.md` | 704 | 704 B | Markdown | نص |
| `1931-mac-command-drag.md` | 210 | 210 B | Markdown | نص |
| `1933-gnss-overlay.md` | 274 | 274 B | Markdown | نص |
| `1934-phone-search-dock.md` | 427 | 427 B | Markdown | نص |
| `1935-phone-tile-cache.md` | 343 | 343 B | Markdown | نص |
| `1937-search-shortcut-hidden-modal.md` | 200 | 200 B | Markdown | نص |
| `1938-click-selects-centres.md` | 1,007 | 1,007 B | Markdown | نص |
| `1939-frame-rate-setting.md` | 237 | 237 B | Markdown | نص |
| `1940-search-privacy-check-removed.md` | 425 | 425 B | Markdown | نص |
| `1941-opening-export.md` | 335 | 335 B | Markdown | نص |
| `1942-vector-map-layers.md` | 670 | 670 B | Markdown | نص |
| `1943-vessel-brackets.md` | 278 | 278 B | Markdown | نص |
| `1944-entity-lookup.md` | 785 | 785 B | Markdown | نص |
| `1945-phone-overlay-canvases.md` | 316 | 316 B | Markdown | نص |
| `1948-fly-to-bounds-ecef-centre.md` | 446 | 446 B | Markdown | نص |
| `1949-satellite-deselect-globe-view.md` | 339 | 339 B | Markdown | نص |
| `1951-airport-vehicle-sprite.md` | 364 | 364 B | Markdown | نص |
| `1953-panel-hidden-repaint.md` | 436 | 436 B | Markdown | نص |
| `1954-air-quality-timeline.md` | 421 | 421 B | Markdown | نص |
| `1955-lookup-at-time.md` | 353 | 353 B | Markdown | نص |
| `1956-cctv-frame-time.md` | 395 | 395 B | Markdown | نص |
| `1958-hidden-timeline-no-redraw.md` | 193 | 193 B | Markdown | نص |
| `1959-cable-name-card.md` | 440 | 440 B | Markdown | نص |
| `1960-detection-idle-allocation.md` | 446 | 446 B | Markdown | نص |
| `1963-orbits-behind-globe.md` | 149 | 149 B | Markdown | نص |
| `1964-layer-panel-interface.md` | 613 | 613 B | Markdown | نص |
| `1965-context-card-descriptions.md` | 396 | 396 B | Markdown | نص |
| `1966-locale-catalogs-on-demand.md` | 905 | 905 B | Markdown | نص |
| `1967-context-lists-cards-nearby.md` | 516 | 516 B | Markdown | نص |
| `1968-perimeter-analyst-fields.md` | 497 | 497 B | Markdown | نص |
| `1969-fire-perimeters-look.md` | 950 | 950 B | Markdown | نص |
| `1970-credits-google-only-on-map.md` | 387 | 387 B | Markdown | نص |
| `1971-esri-credit-once.md` | 128 | 128 B | Markdown | نص |
| `1972-wider-cables-wrapped-facts.md` | 188 | 188 B | Markdown | نص |
| `1974-whole-project-cleanup.md` | 1,306 | 1.3 KB | Markdown | نص |
| `1975-windows-test-path-separators.md` | 177 | 177 B | Markdown | نص |
| `1977-cable-tool-facts.md` | 123 | 123 B | Markdown | نص |
| `1981-vessel-sea-surface.md` | 388 | 388 B | Markdown | نص |
| `1984-flight-categories.md` | 1,647 | 1.6 KB | Markdown | نص |
| `1985-vessel-categories.md` | 1,868 | 1.8 KB | Markdown | نص |
| `1986-trail-on-ground.md` | 1,515 | 1.5 KB | Markdown | نص |
| `1989-sprite-over-trail-order.md` | 237 | 237 B | Markdown | نص |
| `1992-satellite-smooth-handoff-and-depth.md` | 308 | 308 B | Markdown | نص |
| `1993-true-size-3d-handoffs.md` | 274 | 274 B | Markdown | نص |
| `1994-unified-contextual-credits.md` | 562 | 562 B | Markdown | نص |
| `1995-orbital-swath-reach.md` | 1,249 | 1.2 KB | Markdown | نص |
| `1996-position-plausibility.md` | 877 | 877 B | Markdown | نص |
| `1998-satellite-view-sheet.md` | 255 | 255 B | Markdown | نص |
| `2000-place-pick-framing.md` | 516 | 516 B | Markdown | نص |
| `2002-place-city-node.md` | 236 | 236 B | Markdown | نص |
| `2003-keyhole-hud-styles.md` | 353 | 353 B | Markdown | نص |
| `2004-bikeshare-ground.md` | 292 | 292 B | Markdown | نص |
| `2014-hud-caret-timer.md` | 206 | 206 B | Markdown | نص |
| `2019-satellite-view-sheet.md` | 200 | 200 B | Markdown | نص |
| `2025-mesh-floor-spread.md` | 379 | 379 B | Markdown | نص |
| `2026-transit-view-sprites.md` | 492 | 492 B | Markdown | نص |
| `2027-rail-badge-path.md` | 226 | 226 B | Markdown | نص |
| `2029-aircraft-card-word.md` | 208 | 208 B | Markdown | نص |
| `2031-military-trail-ground.md` | 1,463 | 1.4 KB | Markdown | نص |
| `2033-feed-position-hold.md` | 522 | 522 B | Markdown | نص |
| `2034-imagery-video-ready.md` | 271 | 271 B | Markdown | نص |
| `2035-fleet-view-exports.md` | 181 | 181 B | Markdown | نص |
| `2037-true-size-all-fleets.md` | 431 | 431 B | Markdown | نص |
| `2039-flaky-tests.md` | 376 | 376 B | Markdown | نص |
| `2044-cleanup-follow-ups.md` | 382 | 382 B | Markdown | نص |
| `2045-air-quality-dots-over-terrain.md` | 349 | 349 B | Markdown | نص |
| `2046-context-app-sources.md` | 326 | 326 B | Markdown | نص |
| `2047-aid-mark-handoff.md` | 304 | 304 B | Markdown | نص |
| `2048-context-hazard-sources.md` | 313 | 313 B | Markdown | نص |
| `2049-voice-time-and-flight-filter.md` | 373 | 373 B | Markdown | نص |
| `2050-arrow-points.md` | 168 | 168 B | Markdown | نص |
| `2052-globe-jump.md` | 258 | 258 B | Markdown | نص |
| `2053-voice-camera-bloom.md` | 296 | 296 B | Markdown | نص |
| `2054-air-quality-placed-dots.md` | 350 | 350 B | Markdown | نص |
| `2056-voice-names-cockpit.md` | 1,186 | 1.2 KB | Markdown | نص |
| `2057-google3d-token-renewal.md` | 127 | 127 B | Markdown | نص |
| `2059-air-quality-fewer-ground-reads.md` | 268 | 268 B | Markdown | نص |
| `2064-analyst-followup-distance.md` | 264 | 264 B | Markdown | نص |
| `2065-context-cockpit-followup.md` | 1,613 | 1.6 KB | Markdown | نص |
| `2066-voice-calls-in-order.md` | 1,324 | 1.3 KB | Markdown | نص |
| `2074-voice-tools-answer-what-was-asked.md` | 418 | 418 B | Markdown | نص |
| `2075-voice-day-offset-and-location.md` | 163 | 163 B | Markdown | نص |
| `2079-voice-during-radio.md` | 184 | 184 B | Markdown | نص |
| `2080-radio-tool-facts.md` | 149 | 149 B | Markdown | نص |
| `2082-radio-no-scripted-line.md` | 123 | 123 B | Markdown | نص |
| `2084-street-level-cones-no-clamp.md` | 184 | 184 B | Markdown | نص |
| `2085-fly-by-name-radio-layer.md` | 168 | 168 B | Markdown | نص |
| `2086-radio-enable-time-error.md` | 127 | 127 B | Markdown | نص |
| `2087-aircraft-one-path.md` | 256 | 256 B | Markdown | نص |
| `2088-kartaview-photos-via-proxy.md` | 328 | 328 B | Markdown | نص |
| `210-contributor-docs-refresh.md` | 296 | 296 B | Markdown | نص |
| `2101-timeline-fixes-own-course.md` | 224 | 224 B | Markdown | نص |
| `685-opensky-track-credit-governor.md` | 1,500 | 1.5 KB | Markdown | نص |
| `689-adsbdb-cache-and-rate-limit.md` | 1,451 | 1.4 KB | Markdown | نص |
| `762-tile-budget-module.md` | 273 | 273 B | Markdown | نص |
| `766-node26-allocation-gates.md` | 220 | 220 B | Markdown | نص |
| `794-api-method-guard.md` | 290 | 290 B | Markdown | نص |
| `795-opensky-compress-cached-body.md` | 355 | 355 B | Markdown | نص |
| `808-cctv-focus-nearest-point.md` | 198 | 198 B | Markdown | نص |
| `835-viewport-escalation-reasons.md` | 495 | 495 B | Markdown | نص |
| `842-voice-outlines.md` | 3,547 | 3.5 KB | Markdown | نص |
| `846-voice-geometry.md` | 1,118 | 1.1 KB | Markdown | نص |
| `847-cyclone-shared-selection.md` | 225 | 225 B | Markdown | نص |
| `871-vessels-idle-render.md` | 527 | 527 B | Markdown | نص |
| `881-imagery-cancellation.md` | 328 | 328 B | Markdown | نص |
| `953-datacenters-norway-refresh.md` | 142 | 142 B | Markdown | نص |
| `956-a22-brennero-webcams.md` | 608 | 608 B | Markdown | نص |
| `980-codespaces-setup.md` | 187 | 187 B | Markdown | نص |
| `README.md` | 2,141 | 2.1 KB | Markdown | نص |

## `config/`
**المحتوى التراكمي:** 1,534,932 بايت (1.46 MB) — 6 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `cctv_sources.austin.json` | 3 | 3 B | JSON | نص |
| `cctv_sources.romania.json` | 956 | 956 B | JSON | نص |
| `cctv_sources.tallinn.json` | 172,173 | 168.1 KB | JSON | نص |
| `cctv_sources.warendorf.json` | 757 | 757 B | JSON | نص |
| `cctv_sources.world-image-cameras.json` | 1,360,822 | 1.30 MB | JSON | نص |
| `street-level-suggestion-coverage.json` | 221 | 221 B | JSON | نص |

## `dev/`
**المحتوى التراكمي:** 13,829 بايت (13.5 KB) — 3 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `conformance/` | 11,601 | 11.3 KB | 2 |
| `stub-app/` | 2,228 | 2.2 KB | 1 |

## `dev/conformance/`
**المحتوى التراكمي:** 11,601 بايت (11.3 KB) — 2 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `index.html` | 2,556 | 2.5 KB | HTML | نص |
| `main.js` | 9,045 | 8.8 KB | JavaScript | نص |

## `dev/stub-app/`
**المحتوى التراكمي:** 2,228 بايت (2.2 KB) — 1 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `main.js` | 2,228 | 2.2 KB | JavaScript | نص |

## `docs/`
**المحتوى التراكمي:** 9,449,109 بايت (9.01 MB) — 57 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `media/` | 7,893,035 | 7.53 MB | 15 |
| `translations/` | 128,619 | 125.6 KB | 13 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `APPLICATION.md` | 31,359 | 30.6 KB | Markdown | نص |
| `BLENDER-CAMERAS.md` | 7,491 | 7.3 KB | Markdown | نص |
| `CCTV_INTEGRATION.md` | 8,928 | 8.7 KB | Markdown | نص |
| `CODE-BOUNDARIES.md` | 51,299 | 50.1 KB | Markdown | نص |
| `CURRENT-STATE.md` | 1,018,918 | 995.0 KB | Markdown | نص |
| `DATA-LIBRARY.md` | 15,943 | 15.6 KB | Markdown | نص |
| `DIRECTOR-CAMERA.md` | 5,588 | 5.5 KB | Markdown | نص |
| `DIRECTOR-DATA-PACKS.md` | 6,646 | 6.5 KB | Markdown | نص |
| `DIRECTOR-INTERACTIONS.md` | 3,545 | 3.5 KB | Markdown | نص |
| `DIRECTOR-SHARING.md` | 5,166 | 5.0 KB | Markdown | نص |
| `DIRECTOR.md` | 8,317 | 8.1 KB | Markdown | نص |
| `I18N.md` | 15,243 | 14.9 KB | Markdown | نص |
| `INFRASTRUCTURE-LAYERS.md` | 5,530 | 5.4 KB | Markdown | نص |
| `KNOWN-ISSUES.md` | 10,508 | 10.3 KB | Markdown | نص |
| `LOCAL-RECEIVERS.md` | 4,221 | 4.1 KB | Markdown | نص |
| `MAINTAINER_WORKFLOW.md` | 9,309 | 9.1 KB | Markdown | نص |
| `MCP_SETUP.md` | 2,798 | 2.7 KB | Markdown | نص |
| `PERFORMANCE.md` | 7,570 | 7.4 KB | Markdown | نص |
| `PR_REVIEW_SANDBOX.md` | 14,256 | 13.9 KB | Markdown | نص |
| `RENDERER-CONTRACT.md` | 58,846 | 57.5 KB | Markdown | نص |
| `SCENE-DOCUMENT.md` | 6,507 | 6.4 KB | Markdown | نص |
| `SHARE-LINK-FORMAT.md` | 28,978 | 28.3 KB | Markdown | نص |
| `TOOLS.md` | 20,986 | 20.5 KB | Markdown | نص |
| `TRANSLATORS.md` | 5,520 | 5.4 KB | Markdown | نص |
| `UI-OWNERSHIP.md` | 5,585 | 5.5 KB | Markdown | نص |
| `VOICE-OWNERSHIP.md` | 4,441 | 4.3 KB | Markdown | نص |
| `VUE-MIGRATION.md` | 51,684 | 50.5 KB | Markdown | نص |
| `opensky-auth.md` | 2,168 | 2.1 KB | Markdown | نص |
| `panel-surfaces.md` | 10,105 | 9.9 KB | Markdown | نص |

## `docs/media/`
**المحتوى التراكمي:** 7,893,035 بايت (7.53 MB) — 15 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `site/` | 7,759,396 | 7.40 MB | 13 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `README.md` | 2,714 | 2.7 KB | Markdown | نص |
| `open-source-survey.png` | 130,925 | 127.9 KB | صورة PNG | ثنائي |

## `docs/media/site/`
**المحتوى التراكمي:** 7,759,396 بايت (7.40 MB) — 13 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `cameras.webp` | 478,258 | 467.0 KB | صورة WebP | ثنائي |
| `cockpit.webp` | 457,692 | 447.0 KB | صورة WebP | ثنائي |
| `director.webp` | 551,162 | 538.2 KB | صورة WebP | ثنائي |
| `flights.webp` | 680,362 | 664.4 KB | صورة WebP | ثنائي |
| `hero.webp` | 1,883,228 | 1.80 MB | صورة WebP | ثنائي |
| `imagery.webp` | 321,514 | 314.0 KB | صورة WebP | ثنائي |
| `mcp.webp` | 414,352 | 404.6 KB | صورة WebP | ثنائي |
| `radio.webp` | 463,744 | 452.9 KB | صورة WebP | ثنائي |
| `satellites.webp` | 311,654 | 304.3 KB | صورة WebP | ثنائي |
| `sdr.webp` | 305,706 | 298.5 KB | صورة WebP | ثنائي |
| `transit.webp` | 806,658 | 787.8 KB | صورة WebP | ثنائي |
| `voice.webp` | 378,720 | 369.8 KB | صورة WebP | ثنائي |
| `weather.webp` | 706,346 | 689.8 KB | صورة WebP | ثنائي |

## `docs/translations/`
**المحتوى التراكمي:** 128,619 بايت (125.6 KB) — 13 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `ar.md` | 15,367 | 15.0 KB | Markdown | نص |
| `de.md` | 13,602 | 13.3 KB | Markdown | نص |
| `es.md` | 7,513 | 7.3 KB | Markdown | نص |
| `fr.md` | 13,393 | 13.1 KB | Markdown | نص |
| `he.md` | 6,321 | 6.2 KB | Markdown | نص |
| `it.md` | 12,588 | 12.3 KB | Markdown | نص |
| `ja.md` | 11,517 | 11.2 KB | Markdown | نص |
| `pt.md` | 11,858 | 11.6 KB | Markdown | نص |
| `ru.md` | 6,678 | 6.5 KB | Markdown | نص |
| `sv.md` | 8,978 | 8.8 KB | Markdown | نص |
| `uk.md` | 12,653 | 12.4 KB | Markdown | نص |
| `zh-CN.md` | 5,694 | 5.6 KB | Markdown | نص |
| `zh-Hant.md` | 2,457 | 2.4 KB | Markdown | نص |

## `pinokio/`
**المحتوى التراكمي:** 8,351 بايت (8.2 KB) — 7 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `_ENVIRONMENT` | 1,545 | 1.5 KB | (بلا امتداد) | نص |
| `install.js` | 1,622 | 1.6 KB | JavaScript | نص |
| `package.json` | 25 | 25 B | JSON | نص |
| `pinokio.js` | 1,729 | 1.7 KB | JavaScript | نص |
| `reset.js` | 172 | 172 B | JavaScript | نص |
| `start.js` | 1,908 | 1.9 KB | JavaScript | نص |
| `update.js` | 1,350 | 1.3 KB | JavaScript | نص |

## `public/`
**المحتوى التراكمي:** 19,047,338 بايت (18.16 MB) — 148 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `events/` | 2,404,705 | 2.29 MB | 4 |
| `icons/` | 95,429 | 93.2 KB | 5 |
| `models/` | 5,689,137 | 5.43 MB | 127 |
| `sprites/` | 10,297,395 | 9.82 MB | 5 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `location.svg` | 325 | 325 B | SVG نصي | نص |
| `logo.svg` | 8,434 | 8.2 KB | SVG نصي | نص |
| `manifest.webmanifest` | 594 | 594 B | Web Manifest | نص |
| `mic.svg` | 498 | 498 B | SVG نصي | نص |
| `pin.svg` | 489 | 489 B | SVG نصي | نص |
| `quebec-cameras.json` | 549,981 | 537.1 KB | JSON | نص |
| `visual-presets.svg` | 351 | 351 B | SVG نصي | نص |

## `public/events/`
**المحتوى التراكمي:** 2,404,705 بايت (2.29 MB) — 4 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `bhote-koshi-2026/` | 2,404,705 | 2.29 MB | 4 |

## `public/events/bhote-koshi-2026/`
**المحتوى التراكمي:** 2,404,705 بايت (2.29 MB) — 4 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `README.md` | 3,816 | 3.7 KB | Markdown | نص |
| `event.json` | 42,175 | 41.2 KB | JSON | نص |
| `post.webp` | 1,004,808 | 981.3 KB | صورة WebP | ثنائي |
| `pre.webp` | 1,353,906 | 1.29 MB | صورة WebP | ثنائي |

## `public/icons/`
**المحتوى التراكمي:** 95,429 بايت (93.2 KB) — 5 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `icon-180.png` | 12,055 | 11.8 KB | صورة PNG | ثنائي |
| `icon-192.png` | 12,993 | 12.7 KB | صورة PNG | ثنائي |
| `icon-32.png` | 1,160 | 1.1 KB | صورة PNG | ثنائي |
| `icon-512-maskable.png` | 28,226 | 27.6 KB | صورة PNG | ثنائي |
| `icon-512.png` | 40,995 | 40.0 KB | صورة PNG | ثنائي |

## `public/models/`
**المحتوى التراكمي:** 5,689,137 بايت (5.43 MB) — 127 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `fleet/` | 2,336,410 | 2.23 MB | 124 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `README.md` | 7,887 | 7.7 KB | Markdown | نص |
| `iss.glb` | 2,953,520 | 2.82 MB | نموذج glTF ثنائي | ثنائي |
| `tiangong.glb` | 391,320 | 382.1 KB | نموذج glTF ثنائي | ثنائي |

## `public/models/fleet/`
**المحتوى التراكمي:** 2,336,410 بايت (2.23 MB) — 124 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `aircraft/` | 817,776 | 798.6 KB | 35 |
| `buoys/` | 136,972 | 133.8 KB | 24 |
| `helicopters/` | 183,992 | 179.7 KB | 12 |
| `other/` | 83,912 | 81.9 KB | 8 |
| `ships/` | 793,392 | 774.8 KB | 27 |
| `transit/` | 264,404 | 258.2 KB | 16 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `catalog.json` | 33,283 | 32.5 KB | JSON | نص |
| `types.json` | 22,679 | 22.1 KB | JSON | نص |

## `public/models/fleet/aircraft/`
**المحتوى التراكمي:** 817,776 بايت (798.6 KB) — 35 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `a320.glb` | 23,888 | 23.3 KB | نموذج glTF ثنائي | ثنائي |
| `a333.glb` | 23,680 | 23.1 KB | نموذج glTF ثنائي | ثنائي |
| `a343.glb` | 26,280 | 25.7 KB | نموذج glTF ثنائي | ثنائي |
| `a359.glb` | 23,712 | 23.2 KB | نموذج glTF ثنائي | ثنائي |
| `a388.glb` | 26,416 | 25.8 KB | نموذج glTF ثنائي | ثنائي |
| `at72.glb` | 24,428 | 23.9 KB | نموذج glTF ثنائي | ثنائي |
| `b738.glb` | 24,064 | 23.5 KB | نموذج glTF ثنائي | ثنائي |
| `b744.glb` | 27,676 | 27.0 KB | نموذج glTF ثنائي | ثنائي |
| `b763.glb` | 23,720 | 23.2 KB | نموذج glTF ثنائي | ثنائي |
| `b77w.glb` | 22,268 | 21.7 KB | نموذج glTF ثنائي | ثنائي |
| `b789.glb` | 22,328 | 21.8 KB | نموذج glTF ثنائي | ثنائي |
| `bcs3.glb` | 23,768 | 23.2 KB | نموذج glTF ثنائي | ثنائي |
| `be20.glb` | 24,104 | 23.5 KB | نموذج glTF ثنائي | ثنائي |
| `c17.glb` | 26,924 | 26.3 KB | نموذج glTF ثنائي | ثنائي |
| `c172.glb` | 19,552 | 19.1 KB | نموذج glTF ثنائي | ثنائي |
| `c30j.glb` | 28,676 | 28.0 KB | نموذج glTF ثنائي | ثنائي |
| `c56x.glb` | 22,960 | 22.4 KB | نموذج glTF ثنائي | ثنائي |
| `cl35.glb` | 25,144 | 24.6 KB | نموذج glTF ثنائي | ثنائي |
| `crj9.glb` | 23,648 | 23.1 KB | نموذج glTF ثنائي | ثنائي |
| `dh8d.glb` | 24,708 | 24.1 KB | نموذج glTF ثنائي | ثنائي |
| `e175.glb` | 23,776 | 23.2 KB | نموذج glTF ثنائي | ثنائي |
| `e55p.glb` | 24,776 | 24.2 KB | نموذج glTF ثنائي | ثنائي |
| `generic_plane.glb` | 22,192 | 21.7 KB | نموذج glTF ثنائي | ثنائي |
| `glf4.glb` | 25,644 | 25.0 KB | نموذج glTF ثنائي | ثنائي |
| `glider.glb` | 17,784 | 17.4 KB | نموذج glTF ثنائي | ثنائي |
| `k35r.glb` | 25,464 | 24.9 KB | نموذج glTF ثنائي | ثنائي |
| `md11.glb` | 24,948 | 24.4 KB | نموذج glTF ثنائي | ثنائي |
| `mq9.glb` | 18,340 | 17.9 KB | نموذج glTF ثنائي | ثنائي |
| `p28a.glb` | 19,092 | 18.6 KB | نموذج glTF ثنائي | ثنائي |
| `pc12.glb` | 23,192 | 22.6 KB | نموذج glTF ثنائي | ثنائي |
| `sr22.glb` | 21,056 | 20.6 KB | نموذج glTF ثنائي | ثنائي |
| `t38.glb` | 20,436 | 20.0 KB | نموذج glTF ثنائي | ثنائي |
| `tex2.glb` | 22,124 | 21.6 KB | نموذج glTF ثنائي | ثنائي |
| `ultralight.glb` | 18,140 | 17.7 KB | نموذج glTF ثنائي | ثنائي |
| `v22.glb` | 22,868 | 22.3 KB | نموذج glTF ثنائي | ثنائي |

## `public/models/fleet/buoys/`
**المحتوى التراكمي:** 136,972 بايت (133.8 KB) — 24 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `barrel_yellow.glb` | 2,956 | 2.9 KB | نموذج glTF ثنائي | ثنائي |
| `buoy_cardinal_east.glb` | 9,092 | 8.9 KB | نموذج glTF ثنائي | ثنائي |
| `buoy_cardinal_north.glb` | 8,376 | 8.2 KB | نموذج glTF ثنائي | ثنائي |
| `buoy_cardinal_south.glb` | 8,344 | 8.1 KB | نموذج glTF ثنائي | ثنائي |
| `buoy_cardinal_west.glb` | 9,124 | 8.9 KB | نموذج glTF ثنائي | ثنائي |
| `buoy_isolated_danger.glb` | 10,832 | 10.6 KB | نموذج glTF ثنائي | ثنائي |
| `buoy_lateral_port.glb` | 7,568 | 7.4 KB | نموذج glTF ثنائي | ثنائي |
| `buoy_lateral_starboard.glb` | 7,364 | 7.2 KB | نموذج glTF ثنائي | ثنائي |
| `buoy_safe_water.glb` | 8,664 | 8.5 KB | نموذج glTF ثنائي | ثنائي |
| `buoy_special.glb` | 7,280 | 7.1 KB | نموذج glTF ثنائي | ثنائي |
| `can_red.glb` | 4,192 | 4.1 KB | نموذج glTF ثنائي | ثنائي |
| `can_red_cylinder.glb` | 4,876 | 4.8 KB | نموذج glTF ثنائي | ثنائي |
| `conical_green.glb` | 3,848 | 3.8 KB | نموذج glTF ثنائي | ثنائي |
| `conical_green_cone.glb` | 4,352 | 4.2 KB | نموذج glTF ثنائي | ثنائي |
| `pile_green_cone.glb` | 3,556 | 3.5 KB | نموذج glTF ثنائي | ثنائي |
| `pile_red_cylinder.glb` | 3,768 | 3.7 KB | نموذج glTF ثنائي | ثنائي |
| `spar_lateral_port.glb` | 4,832 | 4.7 KB | نموذج glTF ثنائي | ثنائي |
| `spar_lateral_starboard.glb` | 4,740 | 4.6 KB | نموذج glTF ثنائي | ثنائي |
| `spherical_green.glb` | 4,500 | 4.4 KB | نموذج glTF ثنائي | ثنائي |
| `spherical_yellow.glb` | 4,504 | 4.4 KB | نموذج glTF ثنائي | ثنائي |
| `spherical_yellow_x.glb` | 5,004 | 4.9 KB | نموذج glTF ثنائي | ثنائي |
| `stake_green_cone.glb` | 2,988 | 2.9 KB | نموذج glTF ثنائي | ثنائي |
| `stake_red_cylinder.glb` | 3,208 | 3.1 KB | نموذج glTF ثنائي | ثنائي |
| `stake_yellow_x.glb` | 3,004 | 2.9 KB | نموذج glTF ثنائي | ثنائي |

## `public/models/fleet/helicopters/`
**المحتوى التراكمي:** 183,992 بايت (179.7 KB) — 12 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `a139.glb` | 15,872 | 15.5 KB | نموذج glTF ثنائي | ثنائي |
| `as50.glb` | 15,252 | 14.9 KB | نموذج glTF ثنائي | ثنائي |
| `b06.glb` | 14,932 | 14.6 KB | نموذج glTF ثنائي | ثنائي |
| `b407.glb` | 15,720 | 15.4 KB | نموذج glTF ثنائي | ثنائي |
| `ec35.glb` | 14,480 | 14.1 KB | نموذج glTF ثنائي | ثنائي |
| `ec45.glb` | 14,332 | 14.0 KB | نموذج glTF ثنائي | ثنائي |
| `generic_heli.glb` | 13,324 | 13.0 KB | نموذج glTF ثنائي | ثنائي |
| `h47.glb` | 15,408 | 15.0 KB | نموذج glTF ثنائي | ثنائي |
| `h60.glb` | 15,900 | 15.5 KB | نموذج glTF ثنائي | ثنائي |
| `h64.glb` | 20,376 | 19.9 KB | نموذج glTF ثنائي | ثنائي |
| `r44.glb` | 13,492 | 13.2 KB | نموذج glTF ثنائي | ثنائي |
| `s76.glb` | 14,904 | 14.6 KB | نموذج glTF ثنائي | ثنائي |

## `public/models/fleet/other/`
**المحتوى التراكمي:** 83,912 بايت (81.9 KB) — 8 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `balloon.glb` | 9,476 | 9.3 KB | نموذج glTF ثنائي | ثنائي |
| `blimp.glb` | 9,736 | 9.5 KB | نموذج glTF ثنائي | ثنائي |
| `car.glb` | 9,604 | 9.4 KB | نموذج glTF ثنائي | ثنائي |
| `fire_truck.glb` | 12,624 | 12.3 KB | نموذج glTF ثنائي | ثنائي |
| `pushback.glb` | 7,880 | 7.7 KB | نموذج glTF ثنائي | ثنائي |
| `radio_mast.glb` | 14,948 | 14.6 KB | نموذج glTF ثنائي | ثنائي |
| `tower.glb` | 9,916 | 9.7 KB | نموذج glTF ثنائي | ثنائي |
| `van.glb` | 9,728 | 9.5 KB | نموذج glTF ثنائي | ثنائي |

## `public/models/fleet/ships/`
**المحتوى التراكمي:** 793,392 بايت (774.8 KB) — 27 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `bulk_carrier.glb` | 24,424 | 23.9 KB | نموذج glTF ثنائي | ثنائي |
| `car_carrier.glb` | 31,584 | 30.8 KB | نموذج glTF ثنائي | ثنائي |
| `container_ship.glb` | 171,256 | 167.2 KB | نموذج glTF ثنائي | ثنائي |
| `cruise_ship.glb` | 33,544 | 32.8 KB | نموذج glTF ثنائي | ثنائي |
| `dredger.glb` | 19,596 | 19.1 KB | نموذج glTF ثنائي | ثنائي |
| `fast_ferry.glb` | 26,496 | 25.9 KB | نموذج glTF ثنائي | ثنائي |
| `feeder.glb` | 31,648 | 30.9 KB | نموذج glTF ثنائي | ثنائي |
| `ferry.glb` | 26,856 | 26.2 KB | نموذج glTF ثنائي | ثنائي |
| `fishing_boat.glb` | 26,116 | 25.5 KB | نموذج glTF ثنائي | ثنائي |
| `general_cargo.glb` | 22,064 | 21.5 KB | نموذج glTF ثنائي | ثنائي |
| `generic_vessel.glb` | 17,680 | 17.3 KB | نموذج glTF ثنائي | ثنائي |
| `inland_cargo.glb` | 26,332 | 25.7 KB | نموذج glTF ثنائي | ثنائي |
| `inland_tanker.glb` | 17,136 | 16.7 KB | نموذج glTF ثنائي | ثنائي |
| `lng_carrier.glb` | 22,696 | 22.2 KB | نموذج glTF ثنائي | ثنائي |
| `motor_yacht.glb` | 19,000 | 18.6 KB | نموذج glTF ثنائي | ثنائي |
| `patrol.glb` | 19,360 | 18.9 KB | نموذج glTF ثنائي | ثنائي |
| `pilot_boat.glb` | 24,688 | 24.1 KB | نموذج glTF ثنائي | ثنائي |
| `product_tanker.glb` | 22,920 | 22.4 KB | نموذج glTF ثنائي | ثنائي |
| `psv.glb` | 25,904 | 25.3 KB | نموذج glTF ثنائي | ثنائي |
| `river_cruise.glb` | 17,056 | 16.7 KB | نموذج glTF ثنائي | ثنائي |
| `sailboat.glb` | 18,928 | 18.5 KB | نموذج glTF ثنائي | ثنائي |
| `speedboat.glb` | 17,904 | 17.5 KB | نموذج glTF ثنائي | ثنائي |
| `superyacht.glb` | 20,464 | 20.0 KB | نموذج glTF ثنائي | ثنائي |
| `tanker.glb` | 26,420 | 25.8 KB | نموذج glTF ثنائي | ثنائي |
| `tour_boat.glb` | 18,796 | 18.4 KB | نموذج glTF ثنائي | ثنائي |
| `trawler.glb` | 29,440 | 28.8 KB | نموذج glTF ثنائي | ثنائي |
| `tug.glb` | 35,084 | 34.3 KB | نموذج glTF ثنائي | ثنائي |

## `public/models/fleet/transit/`
**المحتوى التراكمي:** 264,404 بايت (258.2 KB) — 16 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `articulated_bus.glb` | 11,028 | 10.8 KB | نموذج glTF ثنائي | ثنائي |
| `cable_tram.glb` | 8,000 | 7.8 KB | نموذج glTF ثنائي | ثنائي |
| `city_bus.glb` | 9,056 | 8.8 KB | نموذج glTF ثنائي | ثنائي |
| `coach.glb` | 9,540 | 9.3 KB | نموذج glTF ثنائي | ثنائي |
| `commuter_emu.glb` | 22,940 | 22.4 KB | نموذج glTF ثنائي | ثنائي |
| `double_decker.glb` | 9,236 | 9.0 KB | نموذج glTF ثنائي | ثنائي |
| `funicular.glb` | 7,324 | 7.2 KB | نموذج glTF ثنائي | ثنائي |
| `gondola.glb` | 7,732 | 7.6 KB | نموذج glTF ثنائي | ثنائي |
| `high_speed.glb` | 36,596 | 35.7 KB | نموذج glTF ثنائي | ثنائي |
| `intercity.glb` | 43,744 | 42.7 KB | نموذج glTF ثنائي | ثنائي |
| `light_rail.glb` | 14,108 | 13.8 KB | نموذج glTF ثنائي | ثنائي |
| `metro.glb` | 29,868 | 29.2 KB | نموذج glTF ثنائي | ثنائي |
| `monorail.glb` | 14,780 | 14.4 KB | نموذج glTF ثنائي | ثنائي |
| `regional_dmu.glb` | 13,812 | 13.5 KB | نموذج glTF ثنائي | ثنائي |
| `tram.glb` | 17,056 | 16.7 KB | نموذج glTF ثنائي | ثنائي |
| `trolleybus.glb` | 9,584 | 9.4 KB | نموذج glTF ثنائي | ثنائي |

## `public/sprites/`
**المحتوى التراكمي:** 10,297,395 بايت (9.82 MB) — 5 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `README.md` | 10,259 | 10.0 KB | Markdown | نص |
| `aircraft-views.webp` | 3,609,268 | 3.44 MB | صورة WebP | ثنائي |
| `satellite-views.webp` | 1,439,316 | 1.37 MB | صورة WebP | ثنائي |
| `transit-views.webp` | 3,261,028 | 3.11 MB | صورة WebP | ثنائي |
| `vessel-views.webp` | 1,977,524 | 1.89 MB | صورة WebP | ثنائي |

## `scripts/`
**المحتوى التراكمي:** 4,782,792 بايت (4.56 MB) — 192 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `fixtures/` | 923,614 | 902.0 KB | 7 |
| `voice-bench/` | 109,706 | 107.1 KB | 11 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `assemble-changelog.mjs` | 7,185 | 7.0 KB | JavaScript (ESM) | نص |
| `build-admin-packs.mjs` | 28,004 | 27.3 KB | JavaScript (ESM) | نص |
| `build-bright-stars.mjs` | 5,222 | 5.1 KB | JavaScript (ESM) | نص |
| `build-census-places.mjs` | 15,196 | 14.8 KB | JavaScript (ESM) | نص |
| `build-home-countries.mjs` | 4,623 | 4.5 KB | JavaScript (ESM) | نص |
| `build-military-names.py` | 4,043 | 3.9 KB | Python | نص |
| `build-milky-way.mjs` | 15,111 | 14.8 KB | JavaScript (ESM) | نص |
| `build-ourairports.mjs` | 6,791 | 6.6 KB | JavaScript (ESM) | نص |
| `build-owner-flags.mjs` | 3,397 | 3.3 KB | JavaScript (ESM) | نص |
| `build-panel.mjs` | 1,496 | 1.5 KB | JavaScript (ESM) | نص |
| `build-rail-paths.mjs` | 83,475 | 81.5 KB | JavaScript (ESM) | نص |
| `build-sf-neighborhoods.mjs` | 4,940 | 4.8 KB | JavaScript (ESM) | نص |
| `build-tiangong-model.py` | 66,935 | 65.4 KB | Python | نص |
| `build-ucs-satellites.py` | 4,465 | 4.4 KB | Python | نص |
| `build-wikidata-cities.mjs` | 19,744 | 19.3 KB | JavaScript (ESM) | نص |
| `build-wof-neighborhoods.py` | 19,652 | 19.2 KB | Python | نص |
| `check-import-directions.mjs` | 10,143 | 9.9 KB | JavaScript (ESM) | نص |
| `check-layer-state-tokens.mjs` | 2,440 | 2.4 KB | JavaScript (ESM) | نص |
| `check-package-boundaries.mjs` | 7,232 | 7.1 KB | JavaScript (ESM) | نص |
| `dev-cctv.sh` | 546 | 546 B | Shell | نص |
| `dev-fresh.sh` | 19,573 | 19.1 KB | Shell | نص |
| `dev-secure.sh` | 7,063 | 6.9 KB | Shell | نص |
| `docker-start.mjs` | 6,165 | 6.0 KB | JavaScript (ESM) | نص |
| `focus-allocation-check.mjs` | 4,055 | 4.0 KB | JavaScript (ESM) | نص |
| `format-runtime.json` | 33 | 33 B | JSON | نص |
| `format-scope.json` | 70,741 | 69.1 KB | JSON | نص |
| `format.mjs` | 4,683 | 4.6 KB | JavaScript (ESM) | نص |
| `generate-icons.mjs` | 2,509 | 2.5 KB | JavaScript (ESM) | نص |
| `generate-suggestion-coverage.mjs` | 1,415 | 1.4 KB | JavaScript (ESM) | نص |
| `i18n.mjs` | 29,487 | 28.8 KB | JavaScript (ESM) | نص |
| `library.mjs` | 12,319 | 12.0 KB | JavaScript (ESM) | نص |
| `measure-fleet-trail-anchors.mjs` | 2,037 | 2.0 KB | JavaScript (ESM) | نص |
| `military-names-files.json` | 11,202 | 10.9 KB | JSON | نص |
| `military-names.sql` | 491 | 491 B | SQL | نص |
| `module-analysis.mjs` | 2,589 | 2.5 KB | JavaScript (ESM) | نص |
| `next-layer-state-token.mjs` | 718 | 718 B | JavaScript (ESM) | نص |
| `opensky-import-client.sh` | 1,855 | 1.8 KB | Shell | نص |
| `pack_geometry.py` | 11,264 | 11.0 KB | Python | نص |
| `package-boundaries.json` | 334,216 | 326.4 KB | JSON | نص |
| `pinokio-environment.mjs` | 4,964 | 4.8 KB | JavaScript (ESM) | نص |
| `pinokio-install.mjs` | 2,444 | 2.4 KB | JavaScript (ESM) | نص |
| `pinokio-preflight.mjs` | 1,282 | 1.3 KB | JavaScript (ESM) | نص |
| `pinokio-reset.mjs` | 428 | 428 B | JavaScript (ESM) | نص |
| `pinokio-start.mjs` | 2,172 | 2.1 KB | JavaScript (ESM) | نص |
| `pinokio-update.mjs` | 9,323 | 9.1 KB | JavaScript (ESM) | نص |
| `precompute-cctv-heights.mjs` | 15,555 | 15.2 KB | JavaScript (ESM) | نص |
| `project-root.mjs` | 358 | 358 B | JavaScript (ESM) | نص |
| `qa-action-buttons.mjs` | 8,385 | 8.2 KB | JavaScript (ESM) | نص |
| `qa-admin-outlines.mjs` | 24,787 | 24.2 KB | JavaScript (ESM) | نص |
| `qa-air-quality.mjs` | 17,123 | 16.7 KB | JavaScript (ESM) | نص |
| `qa-aircraft-view-sheet.mjs` | 8,335 | 8.1 KB | JavaScript (ESM) | نص |
| `qa-aircraft-views.mjs` | 13,838 | 13.5 KB | JavaScript (ESM) | نص |
| `qa-alpr-journey.mjs` | 21,545 | 21.0 KB | JavaScript (ESM) | نص |
| `qa-anime-sky.mjs` | 5,237 | 5.1 KB | JavaScript (ESM) | نص |
| `qa-application.mjs` | 4,270 | 4.2 KB | JavaScript (ESM) | نص |
| `qa-attribution-b12.mjs` | 18,463 | 18.0 KB | JavaScript (ESM) | نص |
| `qa-browserEvidence.mjs` | 5,763 | 5.6 KB | JavaScript (ESM) | نص |
| `qa-cables-overlay.mjs` | 11,343 | 11.1 KB | JavaScript (ESM) | نص |
| `qa-cables-render-probe.mjs` | 4,529 | 4.4 KB | JavaScript (ESM) | نص |
| `qa-cables-shot.mjs` | 2,991 | 2.9 KB | JavaScript (ESM) | نص |
| `qa-camera-controls.mjs` | 15,831 | 15.5 KB | JavaScript (ESM) | نص |
| `qa-cctv-v2.mjs` | 93,244 | 91.1 KB | JavaScript (ESM) | نص |
| `qa-chrome.mjs` | 2,031 | 2.0 KB | JavaScript (ESM) | نص |
| `qa-cockpit-plates.mjs` | 24,665 | 24.1 KB | JavaScript (ESM) | نص |
| `qa-cockpit-utility.mjs` | 110,978 | 108.4 KB | JavaScript (ESM) | نص |
| `qa-conformance.mjs` | 4,143 | 4.0 KB | JavaScript (ESM) | نص |
| `qa-context-arrivals.mjs` | 26,527 | 25.9 KB | JavaScript (ESM) | نص |
| `qa-data-library.mjs` | 25,478 | 24.9 KB | JavaScript (ESM) | نص |
| `qa-directions.mjs` | 29,078 | 28.4 KB | JavaScript (ESM) | نص |
| `qa-director-camera.mjs` | 7,386 | 7.2 KB | JavaScript (ESM) | نص |
| `qa-director-interactions.mjs` | 12,177 | 11.9 KB | JavaScript (ESM) | نص |
| `qa-director-packs.mjs` | 11,569 | 11.3 KB | JavaScript (ESM) | نص |
| `qa-director-sharing.mjs` | 16,106 | 15.7 KB | JavaScript (ESM) | نص |
| `qa-director-timing.mjs` | 7,016 | 6.9 KB | JavaScript (ESM) | نص |
| `qa-draw-tool.mjs` | 44,028 | 43.0 KB | JavaScript (ESM) | نص |
| `qa-emergency-squawk.mjs` | 18,723 | 18.3 KB | JavaScript (ESM) | نص |
| `qa-enrich-ambient.mjs` | 29,566 | 28.9 KB | JavaScript (ESM) | نص |
| `qa-failstate-b10.mjs` | 25,068 | 24.5 KB | JavaScript (ESM) | نص |
| `qa-final-polish-credits.mjs` | 5,345 | 5.2 KB | JavaScript (ESM) | نص |
| `qa-firms.mjs` | 23,959 | 23.4 KB | JavaScript (ESM) | نص |
| `qa-firstrun-mutations.mjs` | 22,724 | 22.2 KB | JavaScript (ESM) | نص |
| `qa-firstrun.mjs` | 45,040 | 44.0 KB | JavaScript (ESM) | نص |
| `qa-floor-hold.mjs` | 12,911 | 12.6 KB | JavaScript (ESM) | نص |
| `qa-floor-verify.mjs` | 8,757 | 8.6 KB | JavaScript (ESM) | نص |
| `qa-floorhold-mutations.mjs` | 10,846 | 10.6 KB | JavaScript (ESM) | نص |
| `qa-floorhold-probe-cost.mjs` | 2,817 | 2.8 KB | JavaScript (ESM) | نص |
| `qa-floorhold-staircase.mjs` | 8,430 | 8.2 KB | JavaScript (ESM) | نص |
| `qa-flyroute-cinema.mjs` | 29,275 | 28.6 KB | JavaScript (ESM) | نص |
| `qa-flyroute-mutations.mjs` | 6,907 | 6.7 KB | JavaScript (ESM) | نص |
| `qa-focus-evidence.mjs` | 28,532 | 27.9 KB | JavaScript (ESM) | نص |
| `qa-form-fields.mjs` | 13,482 | 13.2 KB | JavaScript (ESM) | نص |
| `qa-gbfs-names.mjs` | 11,320 | 11.1 KB | JavaScript (ESM) | نص |
| `qa-geo-import-large.mjs` | 18,874 | 18.4 KB | JavaScript (ESM) | نص |
| `qa-geo-import-regressions.mjs` | 18,248 | 17.8 KB | JavaScript (ESM) | نص |
| `qa-geo-import.mjs` | 22,327 | 21.8 KB | JavaScript (ESM) | نص |
| `qa-ghostmaps.mjs` | 26,770 | 26.1 KB | JavaScript (ESM) | نص |
| `qa-gnss.mjs` | 37,742 | 36.9 KB | JavaScript (ESM) | نص |
| `qa-heading-b3.mjs` | 60,077 | 58.7 KB | JavaScript (ESM) | نص |
| `qa-height-datum.mjs` | 38,444 | 37.5 KB | JavaScript (ESM) | نص |
| `qa-infra-lod.mjs` | 15,305 | 14.9 KB | JavaScript (ESM) | نص |
| `qa-installation-navigation.mjs` | 14,316 | 14.0 KB | JavaScript (ESM) | نص |
| `qa-installation-polish.mjs` | 15,319 | 15.0 KB | JavaScript (ESM) | نص |
| `qa-journey-recorder.mjs` | 7,725 | 7.5 KB | JavaScript (ESM) | نص |
| `qa-l9-matrix.mjs` | 128,672 | 125.7 KB | JavaScript (ESM) | نص |
| `qa-label-readability.mjs` | 16,450 | 16.1 KB | JavaScript (ESM) | نص |
| `qa-labels.mjs` | 23,867 | 23.3 KB | JavaScript (ESM) | نص |
| `qa-layer-panel.mjs` | 5,492 | 5.4 KB | JavaScript (ESM) | نص |
| `qa-layer-token-twochar.mjs` | 11,352 | 11.1 KB | JavaScript (ESM) | نص |
| `qa-layer-visibility.mjs` | 4,173 | 4.1 KB | JavaScript (ESM) | نص |
| `qa-military-names.mjs` | 16,239 | 15.9 KB | JavaScript (ESM) | نص |
| `qa-nepal-media-playback.mjs` | 7,187 | 7.0 KB | JavaScript (ESM) | نص |
| `qa-openaq.mjs` | 12,101 | 11.8 KB | JavaScript (ESM) | نص |
| `qa-openfreemap-same-tile.mjs` | 29,376 | 28.7 KB | JavaScript (ESM) | نص |
| `qa-overlay-baseline.mjs` | 39,706 | 38.8 KB | JavaScript (ESM) | نص |
| `qa-overpass-offload.mjs` | 54,011 | 52.7 KB | JavaScript (ESM) | نص |
| `qa-perf.mjs` | 21,314 | 20.8 KB | JavaScript (ESM) | نص |
| `qa-perimeters-perf.mjs` | 8,150 | 8.0 KB | JavaScript (ESM) | نص |
| `qa-photo-stub.mjs` | 2,558 | 2.5 KB | JavaScript (ESM) | نص |
| `qa-radio.mjs` | 217,329 | 212.2 KB | JavaScript (ESM) | نص |
| `qa-recent-imagery.mjs` | 49,976 | 48.8 KB | JavaScript (ESM) | نص |
| `qa-scene-controls.mjs` | 17,487 | 17.1 KB | JavaScript (ESM) | نص |
| `qa-scene-dialog-file-drop.mjs` | 4,352 | 4.2 KB | JavaScript (ESM) | نص |
| `qa-scope-hud.mjs` | 22,710 | 22.2 KB | JavaScript (ESM) | نص |
| `qa-segmented-controls.mjs` | 12,410 | 12.1 KB | JavaScript (ESM) | نص |
| `qa-sky-model-lighting.mjs` | 5,400 | 5.3 KB | JavaScript (ESM) | نص |
| `qa-sprites-b5.mjs` | 30,906 | 30.2 KB | JavaScript (ESM) | نص |
| `qa-status-badges.mjs` | 8,374 | 8.2 KB | JavaScript (ESM) | نص |
| `qa-stories.mjs` | 5,473 | 5.3 KB | JavaScript (ESM) | نص |
| `qa-street-level.mjs` | 51,679 | 50.5 KB | JavaScript (ESM) | نص |
| `qa-stub-boot.mjs` | 15,967 | 15.6 KB | JavaScript (ESM) | نص |
| `qa-terrain-429.mjs` | 12,604 | 12.3 KB | JavaScript (ESM) | نص |
| `qa-traffic-baseline.mjs` | 24,289 | 23.7 KB | JavaScript (ESM) | نص |
| `qa-traffic-jamviz-ab.mjs` | 10,694 | 10.4 KB | JavaScript (ESM) | نص |
| `qa-traffic-motion.mjs` | 18,927 | 18.5 KB | JavaScript (ESM) | نص |
| `qa-traffic-navigation.mjs` | 4,500 | 4.4 KB | JavaScript (ESM) | نص |
| `qa-traffic-oblique.mjs` | 10,803 | 10.5 KB | JavaScript (ESM) | نص |
| `qa-traffic-preset-ab.mjs` | 12,380 | 12.1 KB | JavaScript (ESM) | نص |
| `qa-traffic.mjs` | 17,813 | 17.4 KB | JavaScript (ESM) | نص |
| `qa-trail-freeze.mjs` | 8,400 | 8.2 KB | JavaScript (ESM) | نص |
| `qa-transit-browser.mjs` | 28,041 | 27.4 KB | JavaScript (ESM) | نص |
| `qa-transit-controls.mjs` | 5,879 | 5.7 KB | JavaScript (ESM) | نص |
| `qa-transit-heading.mjs` | 5,907 | 5.8 KB | JavaScript (ESM) | نص |
| `qa-transit-recovery.mjs` | 11,117 | 10.9 KB | JavaScript (ESM) | نص |
| `qa-transit-scenes.mjs` | 40,130 | 39.2 KB | JavaScript (ESM) | نص |
| `qa-transit.mjs` | 78,550 | 76.7 KB | JavaScript (ESM) | نص |
| `qa-ui-disposal.mjs` | 10,057 | 9.8 KB | JavaScript (ESM) | نص |
| `qa-vessel-cards.mjs` | 17,868 | 17.4 KB | JavaScript (ESM) | نص |
| `qa-vessel-datum.mjs` | 11,071 | 10.8 KB | JavaScript (ESM) | نص |
| `qa-view-target-prewarm.mjs` | 15,812 | 15.4 KB | JavaScript (ESM) | نص |
| `qa-visual-effects.mjs` | 8,044 | 7.9 KB | JavaScript (ESM) | نص |
| `qa-visual-input.mjs` | 10,200 | 10.0 KB | JavaScript (ESM) | نص |
| `qa-voice-auth-focus.mjs` | 10,960 | 10.7 KB | JavaScript (ESM) | نص |
| `qa-voice-auth.mjs` | 9,966 | 9.7 KB | JavaScript (ESM) | نص |
| `qa-voice-bench.mjs` | 22,678 | 22.1 KB | JavaScript (ESM) | نص |
| `qa-voice-routing.mjs` | 113,442 | 110.8 KB | JavaScript (ESM) | نص |
| `qa-voice-wav.mjs` | 6,089 | 5.9 KB | JavaScript (ESM) | نص |
| `qa-weather-journey.mjs` | 14,505 | 14.2 KB | JavaScript (ESM) | نص |
| `qa-weather-perf.mjs` | 20,503 | 20.0 KB | JavaScript (ESM) | نص |
| `qa-weather-swap.mjs` | 6,844 | 6.7 KB | JavaScript (ESM) | نص |
| `qa-weather-teardown.mjs` | 13,590 | 13.3 KB | JavaScript (ESM) | نص |
| `qa-wind-canvas.mjs` | 3,107 | 3.0 KB | JavaScript (ESM) | نص |
| `qa-zoom-out-guard.mjs` | 13,366 | 13.1 KB | JavaScript (ESM) | نص |
| `qa-zoom-under-icon.mjs` | 9,932 | 9.7 KB | JavaScript (ESM) | نص |
| `read-dotenv-value.mjs` | 1,362 | 1.3 KB | JavaScript (ESM) | نص |
| `record-camera-goldens.mjs` | 1,166 | 1.1 KB | JavaScript (ESM) | نص |
| `run-perf-tests.mjs` | 1,906 | 1.9 KB | JavaScript (ESM) | نص |
| `run-unit-tests.mjs` | 4,893 | 4.8 KB | JavaScript (ESM) | نص |
| `setup-doctor.mjs` | 12,957 | 12.7 KB | JavaScript (ESM) | نص |
| `track-regression.mjs` | 250,515 | 244.6 KB | JavaScript (ESM) | نص |
| `traffic-fixtures.mjs` | 5,759 | 5.6 KB | JavaScript (ESM) | نص |
| `viewer-access-baseline.mjs` | 1,984 | 1.9 KB | JavaScript (ESM) | نص |
| `voice-turn-spans.mjs` | 3,837 | 3.7 KB | JavaScript (ESM) | نص |
| `wikidataPlaceTiles.mjs` | 6,907 | 6.7 KB | JavaScript (ESM) | نص |
| `wof-open-licenses.json` | 2,111 | 2.1 KB | JSON | نص |

## `scripts/fixtures/`
**المحتوى التراكمي:** 923,614 بايت (902.0 KB) — 7 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `street-level/` | 33,345 | 32.6 KB | 4 |
| `voice/` | 884,878 | 864.1 KB | 2 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `perimeterPeak.mjs` | 5,391 | 5.3 KB | JavaScript (ESM) | نص |

## `scripts/fixtures/street-level/`
**المحتوى التراكمي:** 33,345 بايت (32.6 KB) — 4 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `kartaView.mjs` | 12,560 | 12.3 KB | JavaScript (ESM) | نص |
| `mapillaryGraph.mjs` | 7,635 | 7.5 KB | JavaScript (ESM) | نص |
| `panoramax.mjs` | 9,453 | 9.2 KB | JavaScript (ESM) | نص |
| `street-640x320.jpg` | 3,697 | 3.6 KB | صورة JPEG | ثنائي |

## `scripts/fixtures/voice/`
**المحتوى التراكمي:** 884,878 بايت (864.1 KB) — 2 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `README.md` | 604 | 604 B | Markdown | نص |
| `full-globe-turn-on-radio.wav` | 884,274 | 863.5 KB | صوت WAV | ثنائي |

## `scripts/voice-bench/`
**المحتوى التراكمي:** 109,706 بايت (107.1 KB) — 11 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `adapters/` | 27,796 | 27.1 KB | 3 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `grade.mjs` | 12,887 | 12.6 KB | JavaScript (ESM) | نص |
| `keys.mjs` | 1,201 | 1.2 KB | JavaScript (ESM) | نص |
| `phrases.mjs` | 39,889 | 39.0 KB | JavaScript (ESM) | نص |
| `pricing.mjs` | 2,382 | 2.3 KB | JavaScript (ESM) | نص |
| `productionConfig.mjs` | 1,558 | 1.5 KB | JavaScript (ESM) | نص |
| `report.mjs` | 18,094 | 17.7 KB | JavaScript (ESM) | نص |
| `stub.mjs` | 839 | 839 B | JavaScript (ESM) | نص |
| `toolFormats.mjs` | 5,060 | 4.9 KB | JavaScript (ESM) | نص |

## `scripts/voice-bench/adapters/`
**المحتوى التراكمي:** 27,796 بايت (27.1 KB) — 3 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `geminiLive.mjs` | 7,746 | 7.6 KB | JavaScript (ESM) | نص |
| `localChat.mjs` | 12,712 | 12.4 KB | JavaScript (ESM) | نص |
| `openaiRealtime.mjs` | 7,338 | 7.2 KB | JavaScript (ESM) | نص |

## `server/`
**المحتوى التراكمي:** 2,647,240 بايت (2.52 MB) — 265 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `mcp/` | 17,106 | 16.7 KB | 5 |
| `providers/` | 2,581,929 | 2.46 MB | 250 |
| `standalone/` | 48,205 | 47.1 KB | 10 |

## `server/mcp/`
**المحتوى التراكمي:** 17,106 بايت (16.7 KB) — 5 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `panelKey.js` | 3,939 | 3.8 KB | JavaScript | نص |
| `plugin.js` | 5,004 | 4.9 KB | JavaScript | نص |
| `server.js` | 2,096 | 2.0 KB | JavaScript | نص |
| `services.js` | 2,075 | 2.0 KB | JavaScript | نص |
| `stdio.js` | 3,992 | 3.9 KB | JavaScript | نص |

## `server/providers/`
**المحتوى التراكمي:** 2,581,929 بايت (2.46 MB) — 250 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `aircraft/` | 68,640 | 67.0 KB | 5 |
| `cctv/` | 696,069 | 679.8 KB | 51 |
| `common/` | 135,170 | 132.0 KB | 21 |
| `gemini/` | 56,356 | 55.0 KB | 6 |
| `inaturalist/` | 91,444 | 89.3 KB | 11 |
| `mapillary/` | 10,680 | 10.4 KB | 2 |
| `military-installations/` | 10,920 | 10.7 KB | 3 |
| `news/` | 152,677 | 149.1 KB | 8 |
| `openai/` | 109,487 | 106.9 KB | 11 |
| `overpass/` | 80,238 | 78.4 KB | 9 |
| `places/` | 41,177 | 40.2 KB | 4 |
| `radio/` | 23,110 | 22.6 KB | 4 |
| `regional/` | 93,727 | 91.5 KB | 10 |
| `space/` | 47,256 | 46.1 KB | 5 |
| `vessels/` | 172,593 | 168.5 KB | 10 |
| `wind/` | 64,787 | 63.3 KB | 12 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `acartia.js` | 6,248 | 6.1 KB | JavaScript | نص |
| `acartia.test.mjs` | 12,966 | 12.7 KB | JavaScript (ESM) | نص |
| `airQualityField.js` | 7,093 | 6.9 KB | JavaScript | نص |
| `airQualityField.test.mjs` | 3,456 | 3.4 KB | JavaScript (ESM) | نص |
| `airQualityFieldBom.test.mjs` | 2,061 | 2.0 KB | JavaScript (ESM) | نص |
| `airQualityFieldRevalidation.test.mjs` | 2,646 | 2.6 KB | JavaScript (ESM) | نص |
| `airQualityFieldRunSwitch.test.mjs` | 3,254 | 3.2 KB | JavaScript (ESM) | نص |
| `airQualityRouteOrigin.test.mjs` | 1,109 | 1.1 KB | JavaScript (ESM) | نص |
| `cctv.js` | 32,430 | 31.7 KB | JavaScript | نص |
| `cyclones.js` | 16,925 | 16.5 KB | JavaScript | نص |
| `cyclones.test.mjs` | 20,431 | 20.0 KB | JavaScript (ESM) | نص |
| `droneAirspace.js` | 5,618 | 5.5 KB | JavaScript | نص |
| `droneAirspace.test.mjs` | 9,128 | 8.9 KB | JavaScript (ESM) | نص |
| `firePerimeters.js` | 8,509 | 8.3 KB | JavaScript | نص |
| `firePerimeters.test.mjs` | 13,527 | 13.2 KB | JavaScript (ESM) | نص |
| `firms.js` | 18,157 | 17.7 KB | JavaScript | نص |
| `firms.test.mjs` | 15,368 | 15.0 KB | JavaScript (ESM) | نص |
| `gbfs.js` | 10,391 | 10.1 KB | JavaScript | نص |
| `gbfs.test.mjs` | 11,223 | 11.0 KB | JavaScript (ESM) | نص |
| `gbfsRateLimit.test.mjs` | 5,294 | 5.2 KB | JavaScript (ESM) | نص |
| `gemini.js` | 789 | 789 B | JavaScript | نص |
| `geminiComposition.test.mjs` | 4,429 | 4.3 KB | JavaScript (ESM) | نص |
| `ghostMaps.js` | 13,400 | 13.1 KB | JavaScript | نص |
| `ghostMaps.test.mjs` | 9,972 | 9.7 KB | JavaScript (ESM) | نص |
| `gnssIntegrity.js` | 8,522 | 8.3 KB | JavaScript | نص |
| `gnssIntegrity.test.mjs` | 13,188 | 12.9 KB | JavaScript (ESM) | نص |
| `jtwc.js` | 16,611 | 16.2 KB | JavaScript | نص |
| `jtwc.test.mjs` | 11,525 | 11.3 KB | JavaScript (ESM) | نص |
| `library.js` | 3,383 | 3.3 KB | JavaScript | نص |
| `library.test.mjs` | 12,335 | 12.0 KB | JavaScript (ESM) | نص |
| `live.js` | 514 | 514 B | JavaScript | نص |
| `local-receivers.js` | 18,073 | 17.6 KB | JavaScript | نص |
| `local-receivers.test.mjs` | 16,243 | 15.9 KB | JavaScript (ESM) | نص |
| `local.js` | 4,216 | 4.1 KB | JavaScript | نص |
| `mapillary.js` | 3,747 | 3.7 KB | JavaScript | نص |
| `military-installations.js` | 9,772 | 9.5 KB | JavaScript | نص |
| `military-installations.test.mjs` | 15,386 | 15.0 KB | JavaScript (ESM) | نص |
| `news.js` | 6,690 | 6.5 KB | JavaScript | نص |
| `news.test.mjs` | 9,608 | 9.4 KB | JavaScript (ESM) | نص |
| `openAq.fixture.mjs` | 1,965 | 1.9 KB | JavaScript (ESM) | نص |
| `openAq.js` | 36,764 | 35.9 KB | JavaScript | نص |
| `openAq.test.mjs` | 34,913 | 34.1 KB | JavaScript (ESM) | نص |
| `openAqBudget.js` | 2,630 | 2.6 KB | JavaScript | نص |
| `openAqBudget.test.mjs` | 2,042 | 2.0 KB | JavaScript (ESM) | نص |
| `openAqCatalogMetadata.test.mjs` | 1,184 | 1.2 KB | JavaScript (ESM) | نص |
| `openAqCatalogRenewal.test.mjs` | 2,175 | 2.1 KB | JavaScript (ESM) | نص |
| `openAqColdOutage.test.mjs` | 4,493 | 4.4 KB | JavaScript (ESM) | نص |
| `openAqDeadlineProgress.test.mjs` | 1,574 | 1.5 KB | JavaScript (ESM) | نص |
| `openAqExpiredChecks.test.mjs` | 1,131 | 1.1 KB | JavaScript (ESM) | نص |
| `openAqObservationOrdering.test.mjs` | 1,616 | 1.6 KB | JavaScript (ESM) | نص |
| `openAqPartialStationFailure.test.mjs` | 2,533 | 2.5 KB | JavaScript (ESM) | نص |
| `openAqPastHour.test.mjs` | 8,612 | 8.4 KB | JavaScript (ESM) | نص |
| `openAqReplacementSensor.test.mjs` | 3,138 | 3.1 KB | JavaScript (ESM) | نص |
| `openAqStationBackoff.test.mjs` | 1,521 | 1.5 KB | JavaScript (ESM) | نص |
| `openAqViewShare.test.mjs` | 11,303 | 11.0 KB | JavaScript (ESM) | نص |
| `openai.js` | 2,210 | 2.2 KB | JavaScript | نص |
| `overpass.js` | 11,493 | 11.2 KB | JavaScript | نص |
| `overpass.test.mjs` | 26,056 | 25.4 KB | JavaScript (ESM) | نص |
| `places.js` | 512 | 512 B | JavaScript | نص |
| `radio.js` | 702 | 702 B | JavaScript | نص |
| `rail.js` | 10,071 | 9.8 KB | JavaScript | نص |
| `regional.js` | 339 | 339 B | JavaScript | نص |
| `regional.test.mjs` | 6,564 | 6.4 KB | JavaScript (ESM) | نص |
| `shipwrecks.js` | 7,830 | 7.6 KB | JavaScript | نص |
| `shipwrecks.test.mjs` | 10,740 | 10.5 KB | JavaScript (ESM) | نص |
| `space.js` | 248 | 248 B | JavaScript | نص |
| `tapAddress.js` | 2,811 | 2.7 KB | JavaScript | نص |
| `tapAddress.test.mjs` | 3,746 | 3.7 KB | JavaScript (ESM) | نص |
| `terrain.js` | 15,396 | 15.0 KB | JavaScript | نص |
| `terrainHeightsBounds.test.mjs` | 15,639 | 15.3 KB | JavaScript (ESM) | نص |
| `traffic.js` | 10,592 | 10.3 KB | JavaScript | نص |
| `transit.js` | 886 | 886 B | JavaScript | نص |
| `transitHistory.js` | 110 | 110 B | JavaScript | نص |
| `transitHistory.test.mjs` | 8,082 | 7.9 KB | JavaScript (ESM) | نص |
| `weather.js` | 21,774 | 21.3 KB | JavaScript | نص |
| `weather.test.mjs` | 39,415 | 38.5 KB | JavaScript (ESM) | نص |
| `wind.js` | 9,049 | 8.8 KB | JavaScript | نص |
| `wind.test.mjs` | 21,502 | 21.0 KB | JavaScript (ESM) | نص |

## `server/providers/aircraft/`
**المحتوى التراكمي:** 68,640 بايت (67.0 KB) — 5 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `adsb-lol.js` | 7,398 | 7.2 KB | JavaScript | نص |
| `enrichment.js` | 12,518 | 12.2 KB | JavaScript | نص |
| `opensky.js` | 33,870 | 33.1 KB | JavaScript | نص |
| `openskyCredentials.test.mjs` | 2,830 | 2.8 KB | JavaScript (ESM) | نص |
| `tracks.js` | 12,024 | 11.7 KB | JavaScript | نص |

## `server/providers/cctv/`
**المحتوى التراكمي:** 696,069 بايت (679.8 KB) — 51 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `a22.test.mjs` | 7,265 | 7.1 KB | JavaScript (ESM) | نص |
| `calgary.test.mjs` | 10,939 | 10.7 KB | JavaScript (ESM) | نص |
| `cap.js` | 4,430 | 4.3 KB | JavaScript | نص |
| `catalog.js` | 15,864 | 15.5 KB | JavaScript | نص |
| `catalogCap.test.mjs` | 15,107 | 14.8 KB | JavaScript (ESM) | نص |
| `catalogPair.js` | 1,870 | 1.8 KB | JavaScript | نص |
| `catalonia.test.mjs` | 22,178 | 21.7 KB | JavaScript (ESM) | نص |
| `constants.js` | 35,674 | 34.8 KB | JavaScript | نص |
| `displayCode.test.mjs` | 1,663 | 1.6 KB | JavaScript (ESM) | نص |
| `driveBc.test.mjs` | 9,269 | 9.1 KB | JavaScript (ESM) | نص |
| `estonia.test.mjs` | 13,714 | 13.4 KB | JavaScript (ESM) | نص |
| `estoniaBodyPhase.test.mjs` | 3,645 | 3.6 KB | JavaScript (ESM) | نص |
| `fintraffic.test.mjs` | 8,351 | 8.2 KB | JavaScript (ESM) | نص |
| `florida.test.mjs` | 12,568 | 12.3 KB | JavaScript (ESM) | نص |
| `groundHeights.js` | 2,714 | 2.7 KB | JavaScript | نص |
| `groundHeights.test.mjs` | 2,273 | 2.2 KB | JavaScript (ESM) | نص |
| `hk.test.mjs` | 12,666 | 12.4 KB | JavaScript (ESM) | نص |
| `hlsMiddleware.test.mjs` | 9,274 | 9.1 KB | JavaScript (ESM) | نص |
| `hlsStream.test.mjs` | 11,021 | 10.8 KB | JavaScript (ESM) | نص |
| `houston.test.mjs` | 11,663 | 11.4 KB | JavaScript (ESM) | نص |
| `iceland.test.mjs` | 14,881 | 14.5 KB | JavaScript (ESM) | نص |
| `kingCounty.test.mjs` | 12,698 | 12.4 KB | JavaScript (ESM) | نص |
| `lithuania.js` | 4,286 | 4.2 KB | JavaScript | نص |
| `lithuania.test.mjs` | 6,900 | 6.7 KB | JavaScript (ESM) | نص |
| `media.js` | 30,630 | 29.9 KB | JavaScript | نص |
| `mediaFeedType.test.mjs` | 19,083 | 18.6 KB | JavaScript (ESM) | نص |
| `mediaRange.test.mjs` | 22,465 | 21.9 KB | JavaScript (ESM) | نص |
| `missingNumbers.test.mjs` | 7,976 | 7.8 KB | JavaScript (ESM) | نص |
| `normalize.js` | 22,249 | 21.7 KB | JavaScript | نص |
| `nsw.test.mjs` | 6,176 | 6.0 KB | JavaScript (ESM) | نص |
| `nyc.test.mjs` | 11,124 | 10.9 KB | JavaScript (ESM) | نص |
| `ontario511.test.mjs` | 7,041 | 6.9 KB | JavaScript (ESM) | نص |
| `ottawa.js` | 6,342 | 6.2 KB | JavaScript | نص |
| `ottawa.test.mjs` | 8,982 | 8.8 KB | JavaScript (ESM) | نص |
| `proxy.test.mjs` | 20,300 | 19.8 KB | JavaScript (ESM) | نص |
| `quebec.js` | 4,570 | 4.5 KB | JavaScript | نص |
| `range.js` | 3,710 | 3.6 KB | JavaScript | نص |
| `refusedViewerBadge.test.mjs` | 3,094 | 3.0 KB | JavaScript (ESM) | نص |
| `sourcePins.test.mjs` | 4,126 | 4.0 KB | JavaScript (ESM) | نص |
| `sources.js` | 144,476 | 141.1 KB | JavaScript | نص |
| `stream.js` | 11,914 | 11.6 KB | JavaScript | نص |
| `streetViewDisconnect.test.mjs` | 2,816 | 2.8 KB | JavaScript (ESM) | نص |
| `taiwan.js` | 14,093 | 13.8 KB | JavaScript | نص |
| `taiwan.test.mjs` | 14,104 | 13.8 KB | JavaScript (ESM) | نص |
| `toronto.test.mjs` | 11,772 | 11.5 KB | JavaScript (ESM) | نص |
| `txdot.test.mjs` | 10,399 | 10.2 KB | JavaScript (ESM) | نص |
| `vegvesen.test.mjs` | 27,894 | 27.2 KB | JavaScript (ESM) | نص |
| `warendorf.test.mjs` | 2,289 | 2.2 KB | JavaScript (ESM) | نص |
| `worldCameras.js` | 4,084 | 4.0 KB | JavaScript | نص |
| `worldQuebec.test.mjs` | 13,266 | 13.0 KB | JavaScript (ESM) | نص |
| `wsdot.test.mjs` | 10,181 | 9.9 KB | JavaScript (ESM) | نص |

## `server/providers/common/`
**المحتوى التراكمي:** 135,170 بايت (132.0 KB) — 21 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `boundedCache.js` | 4,121 | 4.0 KB | JavaScript | نص |
| `compress.js` | 2,956 | 2.9 KB | JavaScript | نص |
| `costEndpointThrottle.test.mjs` | 13,511 | 13.2 KB | JavaScript (ESM) | نص |
| `geo.js` | 542 | 542 B | JavaScript | نص |
| `http.js` | 2,248 | 2.2 KB | JavaScript | نص |
| `layerCounts.js` | 5,731 | 5.6 KB | JavaScript | نص |
| `layerCounts.test.mjs` | 39,442 | 38.5 KB | JavaScript (ESM) | نص |
| `openSkyWarmNeedsToken.test.mjs` | 1,371 | 1.3 KB | JavaScript (ESM) | نص |
| `proxyErrorResponses.test.mjs` | 10,747 | 10.5 KB | JavaScript (ESM) | نص |
| `query.js` | 430 | 430 B | JavaScript | نص |
| `rate-limit.js` | 4,846 | 4.7 KB | JavaScript | نص |
| `rateLimitKeys.test.mjs` | 1,401 | 1.4 KB | JavaScript (ESM) | نص |
| `request.js` | 2,391 | 2.3 KB | JavaScript | نص |
| `request.test.mjs` | 4,900 | 4.8 KB | JavaScript (ESM) | نص |
| `same-site.js` | 3,796 | 3.7 KB | JavaScript | نص |
| `source-root.js` | 259 | 259 B | JavaScript | نص |
| `textChat.js` | 7,824 | 7.6 KB | JavaScript | نص |
| `textChatServer.test.mjs` | 25,098 | 24.5 KB | JavaScript (ESM) | نص |
| `textInstructions.js` | 1,518 | 1.5 KB | JavaScript | نص |
| `textTools.js` | 1,821 | 1.8 KB | JavaScript | نص |
| `userAgent.js` | 217 | 217 B | JavaScript | نص |

## `server/providers/gemini/`
**المحتوى التراكمي:** 56,356 بايت (55.0 KB) — 6 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `chat.js` | 6,228 | 6.1 KB | JavaScript | نص |
| `config.js` | 2,064 | 2.0 KB | JavaScript | نص |
| `geminiChatServer.test.mjs` | 4,811 | 4.7 KB | JavaScript (ESM) | نص |
| `geminiServer.test.mjs` | 33,107 | 32.3 KB | JavaScript (ESM) | نص |
| `realtime.js` | 7,831 | 7.6 KB | JavaScript | نص |
| `request.js` | 2,315 | 2.3 KB | JavaScript | نص |

## `server/providers/inaturalist/`
**المحتوى التراكمي:** 91,444 بايت (89.3 KB) — 11 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `client.js` | 12,677 | 12.4 KB | JavaScript | نص |
| `client.test.mjs` | 4,905 | 4.8 KB | JavaScript (ESM) | نص |
| `grid.fixture.mjs` | 1,570 | 1.5 KB | JavaScript (ESM) | نص |
| `grid.js` | 4,543 | 4.4 KB | JavaScript | نص |
| `grid.test.mjs` | 11,826 | 11.5 KB | JavaScript (ESM) | نص |
| `observations.js` | 10,813 | 10.6 KB | JavaScript | نص |
| `observations.test.mjs` | 29,380 | 28.7 KB | JavaScript (ESM) | نص |
| `proxy.fixture.mjs` | 1,825 | 1.8 KB | JavaScript (ESM) | نص |
| `queue.js` | 3,552 | 3.5 KB | JavaScript | نص |
| `queue.test.mjs` | 3,693 | 3.6 KB | JavaScript (ESM) | نص |
| `speed.test.mjs` | 6,660 | 6.5 KB | JavaScript (ESM) | نص |

## `server/providers/mapillary/`
**المحتوى التراكمي:** 10,680 بايت (10.4 KB) — 2 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `tiles.js` | 9,243 | 9.0 KB | JavaScript | نص |
| `trim.js` | 1,437 | 1.4 KB | JavaScript | نص |

## `server/providers/military-installations/`
**المحتوى التراكمي:** 10,920 بايت (10.7 KB) — 3 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `cache.js` | 5,586 | 5.5 KB | JavaScript | نص |
| `constants.js` | 2,406 | 2.3 KB | JavaScript | نص |
| `query.js` | 2,928 | 2.9 KB | JavaScript | نص |

## `server/providers/news/`
**المحتوى التراكمي:** 152,677 بايت (149.1 KB) — 8 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `areas.js` | 7,248 | 7.1 KB | JavaScript | نص |
| `categorize.js` | 23,996 | 23.4 KB | JavaScript | نص |
| `gdeltEvents.js` | 18,868 | 18.4 KB | JavaScript | نص |
| `gdeltEvents.test.mjs` | 13,092 | 12.8 KB | JavaScript (ESM) | نص |
| `gdeltFixtures.mjs` | 2,276 | 2.2 KB | JavaScript (ESM) | نص |
| `keyed.js` | 32,703 | 31.9 KB | JavaScript | نص |
| `keyed.test.mjs` | 45,331 | 44.3 KB | JavaScript (ESM) | نص |
| `upstream.js` | 9,163 | 8.9 KB | JavaScript | نص |

## `server/providers/openai/`
**المحتوى التراكمي:** 109,487 بايت (106.9 KB) — 11 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `chat.js` | 6,571 | 6.4 KB | JavaScript | نص |
| `codex-auth.js` | 11,258 | 11.0 KB | JavaScript | نص |
| `codexOauthRealtime.test.mjs` | 8,137 | 7.9 KB | JavaScript (ESM) | نص |
| `constants.js` | 1,108 | 1.1 KB | JavaScript | نص |
| `debug-log.js` | 6,099 | 6.0 KB | JavaScript | نص |
| `hud-summary.js` | 6,177 | 6.0 KB | JavaScript | نص |
| `instructions.js` | 21,113 | 20.6 KB | JavaScript | نص |
| `rate-limit.js` | 2,390 | 2.3 KB | JavaScript | نص |
| `realtime.js` | 12,503 | 12.2 KB | JavaScript | نص |
| `toolDescriptions.js` | 32,713 | 31.9 KB | JavaScript | نص |
| `tools.js` | 1,418 | 1.4 KB | JavaScript | نص |

## `server/providers/overpass/`
**المحتوى التراكمي:** 80,238 بايت (78.4 KB) — 9 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `cache.js` | 5,735 | 5.6 KB | JavaScript | نص |
| `constants.js` | 8,226 | 8.0 KB | JavaScript | نص |
| `geometry.js` | 3,250 | 3.2 KB | JavaScript | نص |
| `osmFeatures.js` | 7,384 | 7.2 KB | JavaScript | نص |
| `osmFeaturesRoute.js` | 9,067 | 8.9 KB | JavaScript | نص |
| `overpassOffload.test.mjs` | 15,836 | 15.5 KB | JavaScript (ESM) | نص |
| `query.js` | 7,419 | 7.2 KB | JavaScript | نص |
| `requestAdmission.test.mjs` | 15,399 | 15.0 KB | JavaScript (ESM) | نص |
| `transport.js` | 7,922 | 7.7 KB | JavaScript | نص |

## `server/providers/places/`
**المحتوى التراكمي:** 41,177 بايت (40.2 KB) — 4 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `google-key.js` | 2,412 | 2.4 KB | JavaScript | نص |
| `google.js` | 19,061 | 18.6 KB | JavaScript | نص |
| `googlePlacesCoordinates.test.mjs` | 5,114 | 5.0 KB | JavaScript (ESM) | نص |
| `routes.js` | 14,590 | 14.2 KB | JavaScript | نص |

## `server/providers/radio/`
**المحتوى التراكمي:** 23,110 بايت (22.6 KB) — 4 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `catalog.js` | 16,753 | 16.4 KB | JavaScript | نص |
| `constants.js` | 1,011 | 1,011 B | JavaScript | نص |
| `stations.js` | 191 | 191 B | JavaScript | نص |
| `transport.js` | 5,155 | 5.0 KB | JavaScript | نص |

## `server/providers/regional/`
**المحتوى التراكمي:** 93,727 بايت (91.5 KB) — 10 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `briefing.js` | 5,594 | 5.5 KB | JavaScript | نص |
| `http.js` | 1,992 | 1.9 KB | JavaScript | نص |
| `news.js` | 4,308 | 4.2 KB | JavaScript | نص |
| `nominatimCache.js` | 4,971 | 4.9 KB | JavaScript | نص |
| `nominatimGate.js` | 31,004 | 30.3 KB | JavaScript | نص |
| `outlineSelect.js` | 23,353 | 22.8 KB | JavaScript | نص |
| `place.js` | 16,467 | 16.1 KB | JavaScript | نص |
| `query.js` | 478 | 478 B | JavaScript | نص |
| `weather-effects.js` | 4,595 | 4.5 KB | JavaScript | نص |
| `weather.js` | 965 | 965 B | JavaScript | نص |

## `server/providers/space/`
**المحتوى التراكمي:** 47,256 بايت (46.1 KB) — 5 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `celestrak.js` | 11,541 | 11.3 KB | JavaScript | نص |
| `cooldown.js` | 532 | 532 B | JavaScript | نص |
| `issTelemetry.js` | 15,081 | 14.7 KB | JavaScript | نص |
| `issTelemetry.test.mjs` | 14,381 | 14.0 KB | JavaScript (ESM) | نص |
| `launch-library.js` | 5,721 | 5.6 KB | JavaScript | نص |

## `server/providers/vessels/`
**المحتوى التراكمي:** 172,593 بايت (168.5 KB) — 10 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `ais-live.js` | 15,446 | 15.1 KB | JavaScript | نص |
| `ais-store.js` | 21,129 | 20.6 KB | JavaScript | نص |
| `ais-store.test.mjs` | 29,403 | 28.7 KB | JavaScript (ESM) | نص |
| `ais-stream-adapter.js` | 19,036 | 18.6 KB | JavaScript | نص |
| `ais-stream-adapter.test.mjs` | 28,611 | 27.9 KB | JavaScript (ESM) | نص |
| `ais-watchdog-transport.test.mjs` | 5,800 | 5.7 KB | JavaScript (ESM) | نص |
| `ais-watchdog.js` | 18,700 | 18.3 KB | JavaScript | نص |
| `ais-watchdog.test.mjs` | 32,029 | 31.3 KB | JavaScript (ESM) | نص |
| `beaconAtRowCap.test.mjs` | 1,072 | 1.0 KB | JavaScript (ESM) | نص |
| `defaultSubscription.test.mjs` | 1,367 | 1.3 KB | JavaScript (ESM) | نص |

## `server/providers/wind/`
**المحتوى التراكمي:** 64,787 بايت (63.3 KB) — 12 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `catalog.js` | 1,328 | 1.3 KB | JavaScript | نص |
| `decode-worker.js` | 339 | 339 B | JavaScript | نص |
| `decode.js` | 2,256 | 2.2 KB | JavaScript | نص |
| `decode.test.mjs` | 599 | 599 B | JavaScript (ESM) | نص |
| `decoder.js` | 2,853 | 2.8 KB | JavaScript | نص |
| `decoder.test.mjs` | 22,094 | 21.6 KB | JavaScript (ESM) | نص |
| `gfs.js` | 8,957 | 8.7 KB | JavaScript | نص |
| `gfs.test.mjs` | 7,430 | 7.3 KB | JavaScript (ESM) | نص |
| `grid.js` | 5,726 | 5.6 KB | JavaScript | نص |
| `grid.test.mjs` | 3,645 | 3.6 KB | JavaScript (ESM) | نص |
| `ifs.js` | 5,309 | 5.2 KB | JavaScript | نص |
| `ifs.test.mjs` | 4,251 | 4.2 KB | JavaScript (ESM) | نص |

## `server/standalone/`
**المحتوى التراكمي:** 48,205 بايت (47.1 KB) — 10 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `api-not-found.js` | 508 | 508 B | JavaScript | نص |
| `conformance-references.js` | 2,007 | 2.0 KB | JavaScript | نص |
| `google-token-unavailable.js` | 737 | 737 B | JavaScript | نص |
| `key-setup-hardening.mjs` | 8,351 | 8.2 KB | JavaScript (ESM) | نص |
| `key-setup.js` | 15,454 | 15.1 KB | JavaScript | نص |
| `keySetupHardening.test.mjs` | 16,262 | 15.9 KB | JavaScript (ESM) | نص |
| `unwatched-cache.js` | 883 | 883 B | JavaScript | نص |
| `vite.config.js` | 2,592 | 2.5 KB | JavaScript | نص |
| `viteEnv.test.mjs` | 908 | 908 B | JavaScript (ESM) | نص |
| `voiceTools.js` | 503 | 503 B | JavaScript | نص |

## `src/`
**المحتوى التراكمي:** 99,423,499 بايت (94.82 MB) — 4,519 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `agent/` | 15,789 | 15.4 KB | 2 |
| `annotations/` | 672,200 | 656.4 KB | 28 |
| `app/` | 391,412 | 382.2 KB | 75 |
| `data/` | 64,794,284 | 61.79 MB | 1,562 |
| `director/` | 127,080 | 124.1 KB | 27 |
| `fleet/` | 22,454 | 21.9 KB | 3 |
| `geo/` | 150,490 | 147.0 KB | 30 |
| `i18n/` | 4,155,448 | 3.96 MB | 35 |
| `input/` | 62,225 | 60.8 KB | 4 |
| `layers/` | 9,784,599 | 9.33 MB | 921 |
| `library/` | 444,476 | 434.1 KB | 127 |
| `maps/` | 146,963 | 143.5 KB | 23 |
| `overlays/` | 383,909 | 374.9 KB | 13 |
| `queries/` | 18,606 | 18.2 KB | 2 |
| `render/` | 3,135,995 | 2.99 MB | 220 |
| `scenes/` | 396,984 | 387.7 KB | 31 |
| `sdr/` | 273,897 | 267.5 KB | 18 |
| `search/` | 115,004 | 112.3 KB | 24 |
| `services/` | 126,021 | 123.1 KB | 13 |
| `share/` | 156,156 | 152.5 KB | 9 |
| `sky/` | 11,750 | 11.5 KB | 5 |
| `sources/` | 417,180 | 407.4 KB | 63 |
| `standalone/` | 15,101 | 14.7 KB | 11 |
| `stories/` | 164,076 | 160.2 KB | 14 |
| `styles/` | 40,319 | 39.4 KB | 6 |
| `testSupport/` | 228,249 | 222.9 KB | 63 |
| `time/` | 94,538 | 92.3 KB | 10 |
| `tooling/` | 827,310 | 807.9 KB | 77 |
| `tools/` | 480,215 | 469.0 KB | 65 |
| `ui/` | 7,148,760 | 6.82 MB | 728 |
| `view/` | 37,165 | 36.3 KB | 2 |
| `voice/` | 2,606,578 | 2.49 MB | 144 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `adsbdbCacheGovernor.test.mjs` | 20,934 | 20.4 KB | JavaScript (ESM) | نص |
| `awarenessEcho.js` | 6,772 | 6.6 KB | JavaScript | نص |
| `awarenessEcho.test.mjs` | 5,846 | 5.7 KB | JavaScript (ESM) | نص |
| `bloom.js` | 3,147 | 3.1 KB | JavaScript | نص |
| `browserModuleBoundary.test.mjs` | 1,657 | 1.6 KB | JavaScript (ESM) | نص |
| `browserStorage.js` | 199 | 199 B | JavaScript | نص |
| `camera.js` | 808 | 808 B | JavaScript | نص |
| `cameraGlobeRotation.test.mjs` | 76,609 | 74.8 KB | JavaScript (ESM) | نص |
| `cameraGroundGuard.js` | 8,186 | 8.0 KB | JavaScript | نص |
| `cameraGroundGuard.test.mjs` | 11,292 | 11.0 KB | JavaScript (ESM) | نص |
| `cameraHandoff.test.mjs` | 19,302 | 18.8 KB | JavaScript (ESM) | نص |
| `cameraTilt.test.mjs` | 30,400 | 29.7 KB | JavaScript (ESM) | نص |
| `cameraVerbs.js` | 100,263 | 97.9 KB | JavaScript | نص |
| `cctvFocusRequest.js` | 1,949 | 1.9 KB | JavaScript | نص |
| `cctvFocusRequest.test.mjs` | 2,332 | 2.3 KB | JavaScript (ESM) | نص |
| `celestialRing.js` | 31,098 | 30.4 KB | JavaScript | نص |
| `celestialRing.test.mjs` | 6,151 | 6.0 KB | JavaScript (ESM) | نص |
| `celestialRingView.test.mjs` | 13,363 | 13.0 KB | JavaScript (ESM) | نص |
| `cityPois.js` | 10,694 | 10.4 KB | JavaScript | نص |
| `cityPresets.test.mjs` | 6,528 | 6.4 KB | JavaScript (ESM) | نص |
| `cockpitCloudEffects.js` | 18,614 | 18.2 KB | JavaScript | نص |
| `cockpitCloudEffects.test.mjs` | 1,449 | 1.4 KB | JavaScript (ESM) | نص |
| `cockpitLook.js` | 8,720 | 8.5 KB | JavaScript | نص |
| `cockpitLook.test.mjs` | 6,760 | 6.6 KB | JavaScript (ESM) | نص |
| `cockpitMarkup.test.mjs` | 14,335 | 14.0 KB | JavaScript (ESM) | نص |
| `cockpitMath.js` | 18,703 | 18.3 KB | JavaScript | نص |
| `cockpitMath.test.mjs` | 23,574 | 23.0 KB | JavaScript (ESM) | نص |
| `cockpitOrbital.js` | 29,667 | 29.0 KB | JavaScript | نص |
| `cockpitOrbital.test.mjs` | 23,138 | 22.6 KB | JavaScript (ESM) | نص |
| `cockpitOrbitalFocus.js` | 5,660 | 5.5 KB | JavaScript | نص |
| `cockpitOrbitalFocus.test.mjs` | 9,399 | 9.2 KB | JavaScript (ESM) | نص |
| `cockpitOrbitalSatellites.js` | 2,576 | 2.5 KB | JavaScript | نص |
| `cockpitOrbitalSatellites.test.mjs` | 2,618 | 2.6 KB | JavaScript (ESM) | نص |
| `cockpitProgress.js` | 6,188 | 6.0 KB | JavaScript | نص |
| `cockpitProgress.test.mjs` | 6,633 | 6.5 KB | JavaScript (ESM) | نص |
| `cockpitRadar.js` | 6,004 | 5.9 KB | JavaScript | نص |
| `cockpitRadar.test.mjs` | 4,725 | 4.6 KB | JavaScript (ESM) | نص |
| `cockpitSignalFocus.test.mjs` | 14,179 | 13.8 KB | JavaScript (ESM) | نص |
| `cockpitSubjectProviders.js` | 23,893 | 23.3 KB | JavaScript | نص |
| `cockpitSubjectProviders.test.mjs` | 24,569 | 24.0 KB | JavaScript (ESM) | نص |
| `cockpitSubjects.js` | 6,869 | 6.7 KB | JavaScript | نص |
| `cockpitSubjects.test.mjs` | 4,668 | 4.6 KB | JavaScript (ESM) | نص |
| `cockpitSwath.js` | 15,581 | 15.2 KB | JavaScript | نص |
| `cockpitSwath.test.mjs` | 17,057 | 16.7 KB | JavaScript (ESM) | نص |
| `cockpitTracking.js` | 3,568 | 3.5 KB | JavaScript | نص |
| `cockpitTracking.test.mjs` | 9,012 | 8.8 KB | JavaScript (ESM) | نص |
| `cockpitUtilityLayout.js` | 3,101 | 3.0 KB | JavaScript | نص |
| `cockpitUtilityLayout.test.mjs` | 3,317 | 3.2 KB | JavaScript (ESM) | نص |
| `cockpitVisionPolicy.js` | 1,896 | 1.9 KB | JavaScript | نص |
| `cockpitVisionPolicy.test.mjs` | 4,378 | 4.3 KB | JavaScript (ESM) | نص |
| `contactsDetectionPolicy.js` | 7,959 | 7.8 KB | JavaScript | نص |
| `contactsDetectionPolicy.test.mjs` | 16,570 | 16.2 KB | JavaScript (ESM) | نص |
| `contextModePolicy.js` | 14,031 | 13.7 KB | JavaScript | نص |
| `contextModePolicy.test.mjs` | 21,408 | 20.9 KB | JavaScript (ESM) | نص |
| `contextSessionOrdering.test.mjs` | 17,138 | 16.7 KB | JavaScript (ESM) | نص |
| `contextTabKeyboard.test.mjs` | 5,688 | 5.6 KB | JavaScript (ESM) | نص |
| `creditAttribution.test.mjs` | 37,753 | 36.9 KB | JavaScript (ESM) | نص |
| `cyberSonar.js` | 13,508 | 13.2 KB | JavaScript | نص |
| `cyberSonar.test.mjs` | 7,618 | 7.4 KB | JavaScript (ESM) | نص |
| `cyberSonarScene.js` | 4,798 | 4.7 KB | JavaScript | نص |
| `cyberSonarScene.test.mjs` | 10,593 | 10.3 KB | JavaScript (ESM) | نص |
| `exclusiveSurfaces.js` | 686 | 686 B | JavaScript | نص |
| `firstRunCopy.js` | 790 | 790 B | JavaScript | نص |
| `firstRunExperience.js` | 25,377 | 24.8 KB | JavaScript | نص |
| `firstRunExperience.test.mjs` | 48,388 | 47.3 KB | JavaScript (ESM) | نص |
| `firstRunLauncherView.test.mjs` | 15,847 | 15.5 KB | JavaScript (ESM) | نص |
| `geoDistance.js` | 5,421 | 5.3 KB | JavaScript | نص |
| `geoDistance.test.mjs` | 2,820 | 2.8 KB | JavaScript (ESM) | نص |
| `globeFlight.js` | 6,087 | 5.9 KB | JavaScript | نص |
| `globeInView.js` | 8,061 | 7.9 KB | JavaScript | نص |
| `globeJump.js` | 9,692 | 9.5 KB | JavaScript | نص |
| `globeJump.test.mjs` | 22,074 | 21.6 KB | JavaScript (ESM) | نص |
| `globeJumpFraming.test.mjs` | 5,527 | 5.4 KB | JavaScript (ESM) | نص |
| `globeJumpHandoff.test.mjs` | 11,071 | 10.8 KB | JavaScript (ESM) | نص |
| `homeCountry.js` | 1,547 | 1.5 KB | JavaScript | نص |
| `homeCountry.test.mjs` | 2,351 | 2.3 KB | JavaScript (ESM) | نص |
| `hud.js` | 55,137 | 53.8 KB | JavaScript | نص |
| `hudA11y.test.mjs` | 1,843 | 1.8 KB | JavaScript (ESM) | نص |
| `hudAltitudeDatum.test.mjs` | 25,484 | 24.9 KB | JavaScript (ESM) | نص |
| `hudDms.test.mjs` | 3,531 | 3.4 KB | JavaScript (ESM) | نص |
| `hudLayoutPolicy.js` | 638 | 638 B | JavaScript | نص |
| `hudLayouts.js` | 2,291 | 2.2 KB | JavaScript | نص |
| `hudLocality.js` | 2,692 | 2.6 KB | JavaScript | نص |
| `hudLocality.test.mjs` | 5,702 | 5.6 KB | JavaScript (ESM) | نص |
| `hudLocalityFormat.js` | 2,567 | 2.5 KB | JavaScript | نص |
| `hudPageVisibility.test.mjs` | 2,670 | 2.6 KB | JavaScript (ESM) | نص |
| `hudPlaceLookup.js` | 3,010 | 2.9 KB | JavaScript | نص |
| `hudReadouts.js` | 1,000 | 1,000 B | JavaScript | نص |
| `hudSummaryGate.test.mjs` | 6,555 | 6.4 KB | JavaScript (ESM) | نص |
| `hudSummaryLine.test.mjs` | 10,342 | 10.1 KB | JavaScript (ESM) | نص |
| `hudSummaryResponse.js` | 9,648 | 9.4 KB | JavaScript | نص |
| `hudSummaryResponse.test.mjs` | 15,819 | 15.4 KB | JavaScript (ESM) | نص |
| `keySetup.js` | 20,543 | 20.1 KB | JavaScript | نص |
| `keySetup.test.mjs` | 5,256 | 5.1 KB | JavaScript (ESM) | نص |
| `keySetupCore.mjs` | 23,978 | 23.4 KB | JavaScript (ESM) | نص |
| `keySetupCore.test.mjs` | 21,633 | 21.1 KB | JavaScript (ESM) | نص |
| `keySetupErrorLocale.test.mjs` | 4,377 | 4.3 KB | JavaScript (ESM) | نص |
| `keySetupOAuthFailure.test.mjs` | 2,025 | 2.0 KB | JavaScript (ESM) | نص |
| `keySetupOAuthI18n.test.mjs` | 2,568 | 2.5 KB | JavaScript (ESM) | نص |
| `keyboardFocusStyles.test.mjs` | 1,846 | 1.8 KB | JavaScript (ESM) | نص |
| `keylessGeocoder.js` | 19,688 | 19.2 KB | JavaScript | نص |
| `keylessGeocoder.test.mjs` | 34,679 | 33.9 KB | JavaScript (ESM) | نص |
| `loadingFeedback.js` | 16,858 | 16.5 KB | JavaScript | نص |
| `loadingFeedback.test.mjs` | 42,118 | 41.1 KB | JavaScript (ESM) | نص |
| `localRequestGate.mjs` | 6,399 | 6.2 KB | JavaScript (ESM) | نص |
| `localRequestGate.test.mjs` | 4,137 | 4.0 KB | JavaScript (ESM) | نص |
| `locations.js` | 41,355 | 40.4 KB | JavaScript | نص |
| `locations.test.mjs` | 42,511 | 41.5 KB | JavaScript (ESM) | نص |
| `logoGaze.js` | 5,410 | 5.3 KB | JavaScript | نص |
| `logoGaze.test.mjs` | 1,400 | 1.4 KB | JavaScript (ESM) | نص |
| `main.js` | 1,141 | 1.1 KB | JavaScript | نص |
| `mapStackChips.js` | 3,879 | 3.8 KB | JavaScript | نص |
| `mapStackChips.test.mjs` | 9,132 | 8.9 KB | JavaScript (ESM) | نص |
| `mapStackController.js` | 1,385 | 1.4 KB | JavaScript | نص |
| `mapStackUnavailableReason.test.mjs` | 1,044 | 1.0 KB | JavaScript (ESM) | نص |
| `mapStartup.js` | 64 | 64 B | JavaScript | نص |
| `mapStartup.test.mjs` | 11,137 | 10.9 KB | JavaScript (ESM) | نص |
| `materialSymbolsSubset.test.mjs` | 5,625 | 5.5 KB | JavaScript (ESM) | نص |
| `navigationPolicy.js` | 8,045 | 7.9 KB | JavaScript | نص |
| `navigationPolicy.test.mjs` | 10,335 | 10.1 KB | JavaScript (ESM) | نص |
| `navigationPolicyFrame.test.mjs` | 4,907 | 4.8 KB | JavaScript (ESM) | نص |
| `noCesiumLabels.test.mjs` | 6,079 | 5.9 KB | JavaScript (ESM) | نص |
| `nominatimGeocode.js` | 6,427 | 6.3 KB | JavaScript | نص |
| `nominatimGeocode.test.mjs` | 5,973 | 5.8 KB | JavaScript (ESM) | نص |
| `openSkyTrackGovernor.test.mjs` | 32,249 | 31.5 KB | JavaScript (ESM) | نص |
| `orbit.js` | 3,672 | 3.6 KB | JavaScript | نص |
| `panelEscape.test.mjs` | 8,854 | 8.6 KB | JavaScript (ESM) | نص |
| `panelStackLayout.js` | 5,968 | 5.8 KB | JavaScript | نص |
| `panelStackLayout.test.mjs` | 13,202 | 12.9 KB | JavaScript (ESM) | نص |
| `parameterDefaults.test.mjs` | 4,373 | 4.3 KB | JavaScript (ESM) | نص |
| `qaFixtureMmsis.test.mjs` | 1,008 | 1,008 B | JavaScript (ESM) | نص |
| `radioMarkup.test.mjs` | 24,385 | 23.8 KB | JavaScript (ESM) | نص |
| `reasonableDefaults.test.mjs` | 14,153 | 13.8 KB | JavaScript (ESM) | نص |
| `reducedMotion.js` | 302 | 302 B | JavaScript | نص |
| `renderGovernor.js` | 16,374 | 16.0 KB | JavaScript | نص |
| `renderGovernor.test.mjs` | 17,696 | 17.3 KB | JavaScript (ESM) | نص |
| `renderPace.js` | 7,709 | 7.5 KB | JavaScript | نص |
| `renderPace.test.mjs` | 7,022 | 6.9 KB | JavaScript (ESM) | نص |
| `rightRailLayout.test.mjs` | 5,028 | 4.9 KB | JavaScript (ESM) | نص |
| `routeCinematics.test.mjs` | 52,159 | 50.9 KB | JavaScript (ESM) | نص |
| `sceneCommandRelease.js` | 1,345 | 1.3 KB | JavaScript | نص |
| `sceneCommandRelease.test.mjs` | 2,559 | 2.5 KB | JavaScript (ESM) | نص |
| `scopeMask.js` | 21,877 | 21.4 KB | JavaScript | نص |
| `scopeMask.test.mjs` | 28,724 | 28.1 KB | JavaScript (ESM) | نص |
| `scopeMaskPolicy.js` | 420 | 420 B | JavaScript | نص |
| `sharelink.camera.test.mjs` | 2,295 | 2.2 KB | JavaScript (ESM) | نص |
| `sharelink.celestial.test.mjs` | 39,818 | 38.9 KB | JavaScript (ESM) | نص |
| `sharelink.js` | 36,262 | 35.4 KB | JavaScript | نص |
| `sharelink.lang.test.mjs` | 2,252 | 2.2 KB | JavaScript (ESM) | نص |
| `sharelink.navigation.test.mjs` | 20,751 | 20.3 KB | JavaScript (ESM) | نص |
| `splitFlap.js` | 10,986 | 10.7 KB | JavaScript | نص |
| `splitFlap.test.mjs` | 14,080 | 13.8 KB | JavaScript (ESM) | نص |
| `streetLevelLifecycle.test.mjs` | 9,421 | 9.2 KB | JavaScript (ESM) | نص |
| `streetLevelMarkup.test.mjs` | 3,860 | 3.8 KB | JavaScript (ESM) | نص |
| `streetLevelReplacement.test.mjs` | 14,464 | 14.1 KB | JavaScript (ESM) | نص |
| `viewFrameRate.js` | 2,656 | 2.6 KB | JavaScript | نص |
| `viewFrameRate.test.mjs` | 2,380 | 2.3 KB | JavaScript (ESM) | نص |
| `viewSky.js` | 2,819 | 2.8 KB | JavaScript | نص |
| `viewSky.test.mjs` | 2,746 | 2.7 KB | JavaScript (ESM) | نص |
| `weatherEffectsMath.d.ts` | 1,100 | 1.1 KB | TypeScript | نص |
| `weatherEffectsMath.js` | 3,050 | 3.0 KB | JavaScript | نص |
| `weatherEffectsMath.test.mjs` | 2,507 | 2.4 KB | JavaScript (ESM) | نص |
| `worldFocus.js` | 4,990 | 4.9 KB | JavaScript | نص |
| `worldFocus.test.mjs` | 10,683 | 10.4 KB | JavaScript (ESM) | نص |

## `src/agent/`
**المحتوى التراكمي:** 15,789 بايت (15.4 KB) — 2 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `worldPacket.js` | 5,555 | 5.4 KB | JavaScript | نص |
| `worldPacket.test.mjs` | 10,234 | 10.0 KB | JavaScript (ESM) | نص |

## `src/annotations/`
**المحتوى التراكمي:** 672,200 بايت (656.4 KB) — 28 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `adminOutline.test.mjs` | 10,718 | 10.5 KB | JavaScript (ESM) | نص |
| `annotationEngine.js` | 92,224 | 90.1 KB | JavaScript | نص |
| `annotationEngine.test.mjs` | 75,600 | 73.8 KB | JavaScript (ESM) | نص |
| `annotationResolver.js` | 433 | 433 B | JavaScript | نص |
| `annotationResolver.test.mjs` | 28,385 | 27.7 KB | JavaScript (ESM) | نص |
| `boundaryLabels.test.mjs` | 6,058 | 5.9 KB | JavaScript (ESM) | نص |
| `drawMarks.js` | 7,983 | 7.8 KB | JavaScript | نص |
| `drawMarks.test.mjs` | 6,187 | 6.0 KB | JavaScript (ESM) | نص |
| `drawMode.js` | 11,565 | 11.3 KB | JavaScript | نص |
| `drawMode.test.mjs` | 13,217 | 12.9 KB | JavaScript (ESM) | نص |
| `drawTool.js` | 23,110 | 22.6 KB | JavaScript | نص |
| `drawTool.test.mjs` | 7,921 | 7.7 KB | JavaScript (ESM) | نص |
| `drawToolBehaviour.test.mjs` | 31,690 | 30.9 KB | JavaScript (ESM) | نص |
| `farMatch.test.mjs` | 3,442 | 3.4 KB | JavaScript (ESM) | نص |
| `hybridAnnotationRenderer.js` | 10,767 | 10.5 KB | JavaScript | نص |
| `hybridAnnotationRenderer.test.mjs` | 32,597 | 31.8 KB | JavaScript (ESM) | نص |
| `index.js` | 788 | 788 B | JavaScript | نص |
| `outlineIdentity.test.mjs` | 5,057 | 4.9 KB | JavaScript (ESM) | نص |
| `outlineRungs.js` | 14,110 | 13.8 KB | JavaScript | نص |
| `outlineRungs.test.mjs` | 31,832 | 31.1 KB | JavaScript (ESM) | نص |
| `outlineRungsFallback.test.mjs` | 6,123 | 6.0 KB | JavaScript (ESM) | نص |
| `placeOutline.test.mjs` | 24,973 | 24.4 KB | JavaScript (ESM) | نص |
| `regionRing.test.mjs` | 8,959 | 8.7 KB | JavaScript (ESM) | نص |
| `resolver.js` | 108,415 | 105.9 KB | JavaScript | نص |
| `screenAnnotationRenderer.js` | 37,019 | 36.2 KB | JavaScript | نص |
| `screenAnnotationRenderer.test.mjs` | 41,329 | 40.4 KB | JavaScript (ESM) | نص |
| `worldAnnotationRenderer.js` | 21,340 | 20.8 KB | JavaScript | نص |
| `worldAnnotationRenderer.test.mjs` | 10,358 | 10.1 KB | JavaScript (ESM) | نص |

## `src/app/`
**المحتوى التراكمي:** 391,412 بايت (382.2 KB) — 75 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `layers/` | 69,400 | 67.8 KB | 34 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `application.js` | 5,057 | 4.9 KB | JavaScript | نص |
| `application.test.mjs` | 37,506 | 36.6 KB | JavaScript (ESM) | نص |
| `atmosphereCompat.js` | 7,286 | 7.1 KB | JavaScript | نص |
| `atmosphereCompat.test.mjs` | 6,904 | 6.7 KB | JavaScript (ESM) | نص |
| `catalog.js` | 2,131 | 2.1 KB | JavaScript | نص |
| `catalog.test.mjs` | 5,360 | 5.2 KB | JavaScript (ESM) | نص |
| `constructCatalog.js` | 11,834 | 11.6 KB | JavaScript | نص |
| `constructCatalog.test.mjs` | 11,689 | 11.4 KB | JavaScript (ESM) | نص |
| `controls.js` | 4,902 | 4.8 KB | JavaScript | نص |
| `controls.test.mjs` | 2,609 | 2.5 KB | JavaScript (ESM) | نص |
| `data.js` | 2,755 | 2.7 KB | JavaScript | نص |
| `embed.js` | 18,562 | 18.1 KB | JavaScript | نص |
| `embed.test.mjs` | 39,100 | 38.2 KB | JavaScript (ESM) | نص |
| `embedTerrainTakeover.test.mjs` | 5,487 | 5.4 KB | JavaScript (ESM) | نص |
| `errors.js` | 936 | 936 B | JavaScript | نص |
| `globeInViewRecovery.js` | 8,217 | 8.0 KB | JavaScript | نص |
| `globePanelRuntime.js` | 25,507 | 24.9 KB | JavaScript | نص |
| `globePanelRuntime.test.mjs` | 2,085 | 2.0 KB | JavaScript (ESM) | نص |
| `layerPresentation.js` | 3,052 | 3.0 KB | JavaScript | نص |
| `localGeojsonServices.js` | 627 | 627 B | JavaScript | نص |
| `mapLifecycle.test.mjs` | 1,864 | 1.8 KB | JavaScript (ESM) | نص |
| `mapStackEvents.js` | 414 | 414 B | JavaScript | نص |
| `openingIntro.js` | 12,672 | 12.4 KB | JavaScript | نص |
| `openingIntro.test.mjs` | 13,651 | 13.3 KB | JavaScript (ESM) | نص |
| `operations.js` | 2,222 | 2.2 KB | JavaScript | نص |
| `operations.test.mjs` | 8,604 | 8.4 KB | JavaScript (ESM) | نص |
| `panelRendering.js` | 2,849 | 2.8 KB | JavaScript | نص |
| `panelRendering.test.mjs` | 3,521 | 3.4 KB | JavaScript (ESM) | نص |
| `renderFailureInlineRetry.test.mjs` | 4,298 | 4.2 KB | JavaScript (ESM) | نص |
| `scene.js` | 10,252 | 10.0 KB | JavaScript | نص |
| `scene.test.mjs` | 6,224 | 6.1 KB | JavaScript (ESM) | نص |
| `sourceComposition.js` | 4,704 | 4.6 KB | JavaScript | نص |
| `sourceComposition.test.mjs` | 9,870 | 9.6 KB | JavaScript (ESM) | نص |
| `sources.js` | 1,796 | 1.8 KB | JavaScript | نص |
| `startupCamera.test.mjs` | 1,242 | 1.2 KB | JavaScript (ESM) | نص |
| `startupChrome.js` | 4,541 | 4.4 KB | JavaScript | نص |
| `startupChrome.test.mjs` | 8,413 | 8.2 KB | JavaScript (ESM) | نص |
| `stateChannel.js` | 3,294 | 3.2 KB | JavaScript | نص |
| `stateChannel.test.mjs` | 3,140 | 3.1 KB | JavaScript (ESM) | نص |
| `surfaceServices.js` | 1,363 | 1.3 KB | JavaScript | نص |
| `tools.js` | 15,472 | 15.1 KB | JavaScript | نص |

## `src/app/layers/`
**المحتوى التراكمي:** 69,400 بايت (67.8 KB) — 34 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `airQuality.js` | 572 | 572 B | JavaScript | نص |
| `aisLiveVessels.js` | 2,051 | 2.0 KB | JavaScript | نص |
| `alprCameras.js` | 1,113 | 1.1 KB | JavaScript | نص |
| `bikeshare.js` | 577 | 577 B | JavaScript | نص |
| `cctv.js` | 1,095 | 1.1 KB | JavaScript | نص |
| `directions.js` | 1,068 | 1.0 KB | JavaScript | نص |
| `droneAirspace.js` | 479 | 479 B | JavaScript | نص |
| `earthquakeRipples.js` | 15,045 | 14.7 KB | JavaScript | نص |
| `earthquakeRipples.test.mjs` | 14,124 | 13.8 KB | JavaScript (ESM) | نص |
| `earthquakes.js` | 1,713 | 1.7 KB | JavaScript | نص |
| `firms.js` | 885 | 885 B | JavaScript | نص |
| `fleetModels.js` | 1,000 | 1,000 B | JavaScript | نص |
| `flights.js` | 1,523 | 1.5 KB | JavaScript | نص |
| `ghostMaps.js` | 425 | 425 B | JavaScript | نص |
| `localAdsb.js` | 1,843 | 1.8 KB | JavaScript | نص |
| `militaryAwareness.js` | 582 | 582 B | JavaScript | نص |
| `militaryFlights.js` | 1,531 | 1.5 KB | JavaScript | نص |
| `militaryInstallations.js` | 828 | 828 B | JavaScript | نص |
| `overlayHost.js` | 799 | 799 B | JavaScript | نص |
| `perimeters.js` | 906 | 906 B | JavaScript | نص |
| `perimeters.test.mjs` | 3,001 | 2.9 KB | JavaScript (ESM) | نص |
| `radio.js` | 578 | 578 B | JavaScript | نص |
| `rail.js` | 2,100 | 2.1 KB | JavaScript | نص |
| `recentImagery.js` | 1,060 | 1.0 KB | JavaScript | نص |
| `rocketLaunches.js` | 572 | 572 B | JavaScript | نص |
| `satellites.js` | 889 | 889 B | JavaScript | نص |
| `shipwrecks.js` | 528 | 528 B | JavaScript | نص |
| `streetLevel.js` | 1,515 | 1.5 KB | JavaScript | نص |
| `streetLevel.test.mjs` | 3,444 | 3.4 KB | JavaScript (ESM) | نص |
| `submarineCables.js` | 476 | 476 B | JavaScript | نص |
| `traffic.js` | 501 | 501 B | JavaScript | نص |
| `transit.js` | 2,287 | 2.2 KB | JavaScript | نص |
| `transit.test.mjs` | 3,513 | 3.4 KB | JavaScript (ESM) | نص |
| `wildlifeSightings.js` | 777 | 777 B | JavaScript | نص |

## `src/data/`
**المحتوى التراكمي:** 64,794,284 بايت (61.79 MB) — 1,562 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `fixtures/` | 143,254 | 139.9 KB | 15 |
| `local_data/` | 58,598,932 | 55.88 MB | 1,059 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `a140Category.test.mjs` | 381 | 381 B | JavaScript (ESM) | نص |
| `adminBoundaries.js` | 31,791 | 31.0 KB | JavaScript | نص |
| `adminBoundaries.test.mjs` | 18,484 | 18.1 KB | JavaScript (ESM) | نص |
| `adsbLolFallback.js` | 5,289 | 5.2 KB | JavaScript | نص |
| `adsbLolFallback.test.mjs` | 4,043 | 3.9 KB | JavaScript (ESM) | نص |
| `adsbLolSurfaceCategory.test.mjs` | 1,298 | 1.3 KB | JavaScript (ESM) | نص |
| `ageFormat.js` | 530 | 530 B | JavaScript | نص |
| `aircraftClass.js` | 14,714 | 14.4 KB | JavaScript | نص |
| `aircraftClass.test.mjs` | 10,965 | 10.7 KB | JavaScript (ESM) | نص |
| `aircraftCountry.js` | 4,387 | 4.3 KB | JavaScript | نص |
| `aircraftCountry.test.mjs` | 2,218 | 2.2 KB | JavaScript (ESM) | نص |
| `aircraftEmergency.js` | 3,702 | 3.6 KB | JavaScript | نص |
| `aircraftEmergency.test.mjs` | 3,310 | 3.2 KB | JavaScript (ESM) | نص |
| `aircraftEmergencyAnalyst.test.mjs` | 17,327 | 16.9 KB | JavaScript (ESM) | نص |
| `aircraftIconArt.js` | 14,238 | 13.9 KB | JavaScript | نص |
| `aircraftIconLayer.js` | 54,483 | 53.2 KB | JavaScript | نص |
| `aircraftIconLayer.test.mjs` | 40,020 | 39.1 KB | JavaScript (ESM) | نص |
| `aircraftIcons.js` | 5,218 | 5.1 KB | JavaScript | نص |
| `aircraftIcons.test.mjs` | 1,500 | 1.5 KB | JavaScript (ESM) | نص |
| `aircraftLayerIds.js` | 111 | 111 B | JavaScript | نص |
| `aircraftMeta.js` | 701 | 701 B | JavaScript | نص |
| `aircraftMeta.test.mjs` | 881 | 881 B | JavaScript (ESM) | نص |
| `aircraftModelLayer.js` | 70,870 | 69.2 KB | JavaScript | نص |
| `aircraftModelLayer.test.mjs` | 35,252 | 34.4 KB | JavaScript (ESM) | نص |
| `aircraftModelLighting.js` | 2,046 | 2.0 KB | JavaScript | نص |
| `aircraftModelLighting.test.mjs` | 2,657 | 2.6 KB | JavaScript (ESM) | نص |
| `aircraftMotionRegime.js` | 12,848 | 12.5 KB | JavaScript | نص |
| `aircraftMotionRegime.test.mjs` | 2,082 | 2.0 KB | JavaScript (ESM) | نص |
| `aircraftNearbyPolicy.js` | 664 | 664 B | JavaScript | نص |
| `aircraftNearbyPolicy.test.mjs` | 517 | 517 B | JavaScript (ESM) | نص |
| `aircraftRecession.js` | 3,824 | 3.7 KB | JavaScript | نص |
| `aircraftRecession.test.mjs` | 3,805 | 3.7 KB | JavaScript (ESM) | نص |
| `aircraftViews.js` | 6,936 | 6.8 KB | JavaScript | نص |
| `aircraftViews.json` | 1,742 | 1.7 KB | JSON | نص |
| `aircraftViews.test.mjs` | 8,979 | 8.8 KB | JavaScript (ESM) | نص |
| `airports.js` | 13,117 | 12.8 KB | JavaScript | نص |
| `airports.test.mjs` | 15,824 | 15.5 KB | JavaScript (ESM) | نص |
| `aisLiveVessels.i18n.test.mjs` | 1,354 | 1.3 KB | JavaScript (ESM) | نص |
| `aisLiveVessels.js` | 657 | 657 B | JavaScript | نص |
| `aisLiveVessels.test.mjs` | 82,675 | 80.7 KB | JavaScript (ESM) | نص |
| `alprCameras.js` | 574 | 574 B | JavaScript | نص |
| `alprCameras.test.mjs` | 48,426 | 47.3 KB | JavaScript (ESM) | نص |
| `ambientLabelOverlay.js` | 1,299 | 1.3 KB | JavaScript | نص |
| `analystEngine.js` | 46,416 | 45.3 KB | JavaScript | نص |
| `analystEngine.perf.test.mjs` | 1,184 | 1.2 KB | JavaScript (ESM) | نص |
| `analystEngine.test.mjs` | 63,232 | 61.8 KB | JavaScript (ESM) | نص |
| `analystRecordLimit.js` | 332 | 332 B | JavaScript | نص |
| `approxDistance.js` | 621 | 621 B | JavaScript | نص |
| `approxDistance.test.mjs` | 866 | 866 B | JavaScript (ESM) | نص |
| `areaGeometry.js` | 12,372 | 12.1 KB | JavaScript | نص |
| `areaGeometry.test.mjs` | 5,852 | 5.7 KB | JavaScript (ESM) | نص |
| `areaResolver.js` | 22,796 | 22.3 KB | JavaScript | نص |
| `areaResolver.test.mjs` | 29,929 | 29.2 KB | JavaScript (ESM) | نص |
| `areaStore.js` | 6,335 | 6.2 KB | JavaScript | نص |
| `bhoteKoshiEmbeddedMedia.js` | 37,198 | 36.3 KB | JavaScript | نص |
| `bhoteKoshiEmbeddedMedia.test.mjs` | 25,510 | 24.9 KB | JavaScript (ESM) | نص |
| `bhoteKoshiEvent.js` | 136,242 | 133.0 KB | JavaScript | نص |
| `bhoteKoshiEvent.test.mjs` | 144,272 | 140.9 KB | JavaScript (ESM) | نص |
| `bhoteKoshiEvidenceFit.test.mjs` | 4,035 | 3.9 KB | JavaScript (ESM) | نص |
| `bhoteKoshiEvidencePublisher.test.mjs` | 2,400 | 2.3 KB | JavaScript (ESM) | نص |
| `bhoteKoshiFloodPath.js` | 614 | 614 B | JavaScript | نص |
| `bhoteKoshiFloodPath.json` | 11,635 | 11.4 KB | JSON | نص |
| `bhoteKoshiIncidentPlaces.js` | 2,259 | 2.2 KB | JavaScript | نص |
| `bhoteKoshiLocator.js` | 44,889 | 43.8 KB | JavaScript | نص |
| `bhoteKoshiLocator.test.mjs` | 37,653 | 36.8 KB | JavaScript (ESM) | نص |
| `bhoteKoshiRecords.test.mjs` | 4,143 | 4.0 KB | JavaScript (ESM) | نص |
| `bhoteKoshiShotPaths.js` | 3,442 | 3.4 KB | JavaScript | نص |
| `bhoteKoshiShotPaths.test.mjs` | 3,128 | 3.1 KB | JavaScript (ESM) | نص |
| `bikeshare.js` | 681 | 681 B | JavaScript | نص |
| `bundledJson.js` | 1,948 | 1.9 KB | JavaScript | نص |
| `bundledJson.test.mjs` | 2,726 | 2.7 KB | JavaScript (ESM) | نص |
| `cameraArrival.js` | 562 | 562 B | JavaScript | نص |
| `cameraFraming.js` | 1,281 | 1.3 KB | JavaScript | نص |
| `cameraFraming.test.mjs` | 1,469 | 1.4 KB | JavaScript (ESM) | نص |
| `cctv.js` | 4,090 | 4.0 KB | JavaScript | نص |
| `cctv.test.mjs` | 67,250 | 65.7 KB | JavaScript (ESM) | نص |
| `cctvCalibrationWords.js` | 454 | 454 B | JavaScript | نص |
| `cctvCameraDetails.test.mjs` | 3,610 | 3.5 KB | JavaScript (ESM) | نص |
| `cctvCards.js` | 13,589 | 13.3 KB | JavaScript | نص |
| `cctvCards.test.mjs` | 11,054 | 10.8 KB | JavaScript (ESM) | نص |
| `cctvCellCounts.js` | 8,506 | 8.3 KB | JavaScript | نص |
| `cctvCellCounts.test.mjs` | 7,079 | 6.9 KB | JavaScript (ESM) | نص |
| `cctvEstimatedHeading.test.mjs` | 1,318 | 1.3 KB | JavaScript (ESM) | نص |
| `cctvExplicitPickEndsOpening.test.mjs` | 4,433 | 4.3 KB | JavaScript (ESM) | نص |
| `cctvFootprint.js` | 6,626 | 6.5 KB | JavaScript | نص |
| `cctvFootprint.test.mjs` | 2,788 | 2.7 KB | JavaScript (ESM) | نص |
| `cctvGizmo.js` | 24,868 | 24.3 KB | JavaScript | نص |
| `cctvGizmo.test.mjs` | 14,282 | 13.9 KB | JavaScript (ESM) | نص |
| `cctvLod.js` | 19,775 | 19.3 KB | JavaScript | نص |
| `cctvLod.test.mjs` | 21,744 | 21.2 KB | JavaScript (ESM) | نص |
| `cctvSceneQuiet.test.mjs` | 3,127 | 3.1 KB | JavaScript (ESM) | نص |
| `cctvVideoOnlyRefresh.test.mjs` | 1,228 | 1.2 KB | JavaScript (ESM) | نص |
| `cctvViewPass.test.mjs` | 7,513 | 7.3 KB | JavaScript (ESM) | نص |
| `cctvViewThinning.test.mjs` | 44,992 | 43.9 KB | JavaScript (ESM) | نص |
| `cctvViewshed.js` | 3,536 | 3.5 KB | JavaScript | نص |
| `cctvViewshed.test.mjs` | 6,160 | 6.0 KB | JavaScript (ESM) | نص |
| `clickSelect.js` | 14,417 | 14.1 KB | JavaScript | نص |
| `clickSelect.test.mjs` | 12,879 | 12.6 KB | JavaScript (ESM) | نص |
| `cockpitAirBand.test.mjs` | 2,722 | 2.7 KB | JavaScript (ESM) | نص |
| `cockpitAirLod.js` | 1,437 | 1.4 KB | JavaScript | نص |
| `cockpitAirLod.test.mjs` | 1,051 | 1.0 KB | JavaScript (ESM) | نص |
| `cockpitContactDot.js` | 1,721 | 1.7 KB | JavaScript | نص |
| `cockpitDetectionSubjects.test.mjs` | 5,763 | 5.6 KB | JavaScript (ESM) | نص |
| `contactMatch.js` | 4,624 | 4.5 KB | JavaScript | نص |
| `contactMatch.test.mjs` | 5,622 | 5.5 KB | JavaScript (ESM) | نص |
| `contactPlayback.js` | 21,897 | 21.4 KB | JavaScript | نص |
| `contactPlayback.test.mjs` | 10,625 | 10.4 KB | JavaScript (ESM) | نص |
| `contactTrailRenderer.js` | 9,315 | 9.1 KB | JavaScript | نص |
| `contactTrailRenderer.test.mjs` | 11,106 | 10.8 KB | JavaScript (ESM) | نص |
| `contextGeometry.js` | 19,788 | 19.3 KB | JavaScript | نص |
| `contextGeometry.test.mjs` | 1,791 | 1.7 KB | JavaScript (ESM) | نص |
| `contextStore.js` | 7,257 | 7.1 KB | JavaScript | نص |
| `contextStore.test.mjs` | 7,410 | 7.2 KB | JavaScript (ESM) | نص |
| `courseFromFixes.js` | 2,593 | 2.5 KB | JavaScript | نص |
| `courseFromFixes.test.mjs` | 1,777 | 1.7 KB | JavaScript (ESM) | نص |
| `dataCredits.js` | 42,338 | 41.3 KB | JavaScript | نص |
| `dataCredits.test.mjs` | 13,584 | 13.3 KB | JavaScript (ESM) | نص |
| `designatorCoverage.test.mjs` | 1,614 | 1.6 KB | JavaScript (ESM) | نص |
| `detailedBeatsBroad.test.mjs` | 1,207 | 1.2 KB | JavaScript (ESM) | نص |
| `detection.js` | 64,659 | 63.1 KB | JavaScript | نص |
| `detectionAwarenessEcho.test.mjs` | 3,993 | 3.9 KB | JavaScript (ESM) | نص |
| `detectionCohort.js` | 4,195 | 4.1 KB | JavaScript | نص |
| `detectionCohort.test.mjs` | 2,258 | 2.2 KB | JavaScript (ESM) | نص |
| `detectionDraw.js` | 8,519 | 8.3 KB | JavaScript | نص |
| `detectionDraw.test.mjs` | 7,242 | 7.1 KB | JavaScript (ESM) | نص |
| `detectionHost.test.mjs` | 74,447 | 72.7 KB | JavaScript (ESM) | نص |
| `detectionOcclusion.js` | 18,863 | 18.4 KB | JavaScript | نص |
| `detectionOcclusion.test.mjs` | 30,539 | 29.8 KB | JavaScript (ESM) | نص |
| `detectionPolicy.js` | 9,263 | 9.0 KB | JavaScript | نص |
| `detectionPolicy.test.mjs` | 9,502 | 9.3 KB | JavaScript (ESM) | نص |
| `detectionPresentation.js` | 532 | 532 B | JavaScript | نص |
| `detectionPresentation.test.mjs` | 1,110 | 1.1 KB | JavaScript (ESM) | نص |
| `detectionRenderDemand.js` | 4,963 | 4.8 KB | JavaScript | نص |
| `detectionRenderDemand.test.mjs` | 19,869 | 19.4 KB | JavaScript (ESM) | نص |
| `directionText.js` | 2,268 | 2.2 KB | JavaScript | نص |
| `directionText.test.mjs` | 4,111 | 4.0 KB | JavaScript (ESM) | نص |
| `directions.test.mjs` | 33,904 | 33.1 KB | JavaScript (ESM) | نص |
| `displayDelay.js` | 6,628 | 6.5 KB | JavaScript | نص |
| `displayDelay.test.mjs` | 6,398 | 6.2 KB | JavaScript (ESM) | نص |
| `displayText.js` | 409 | 409 B | JavaScript | نص |
| `distanceFormat.js` | 1,806 | 1.8 KB | JavaScript | نص |
| `distanceFormat.test.mjs` | 1,901 | 1.9 KB | JavaScript (ESM) | نص |
| `earthquakes.test.mjs` | 16,523 | 16.1 KB | JavaScript (ESM) | نص |
| `entityContext.js` | 108,711 | 106.2 KB | JavaScript | نص |
| `entityContext.test.mjs` | 56,097 | 54.8 KB | JavaScript (ESM) | نص |
| `entityRecords.js` | 2,779 | 2.7 KB | JavaScript | نص |
| `entityRecords.test.mjs` | 1,824 | 1.8 KB | JavaScript (ESM) | نص |
| `feedState.js` | 1,977 | 1.9 KB | JavaScript | نص |
| `fireAnchors.js` | 326 | 326 B | JavaScript | نص |
| `fireAnchors.test.mjs` | 6,416 | 6.3 KB | JavaScript (ESM) | نص |
| `firms-calendar-validity.test.mjs` | 763 | 763 B | JavaScript (ESM) | نص |
| `firms-coordinate-evidence.test.mjs` | 1,866 | 1.8 KB | JavaScript (ESM) | نص |
| `firmsAdapt.js` | 3,820 | 3.7 KB | JavaScript | نص |
| `firmsAdapt.test.mjs` | 4,348 | 4.2 KB | JavaScript (ESM) | نص |
| `firmsCards.test.mjs` | 10,054 | 9.8 KB | JavaScript (ESM) | نص |
| `firmsCsv.js` | 9,128 | 8.9 KB | JavaScript | نص |
| `firmsCsv.test.mjs` | 8,436 | 8.2 KB | JavaScript (ESM) | نص |
| `firmsHeatRaster.js` | 7,115 | 6.9 KB | JavaScript | نص |
| `firmsHeatRaster.test.mjs` | 4,411 | 4.3 KB | JavaScript (ESM) | نص |
| `firmsHeatmap.test.mjs` | 6,362 | 6.2 KB | JavaScript (ESM) | نص |
| `firmsHorizonCull.test.mjs` | 26,405 | 25.8 KB | JavaScript (ESM) | نص |
| `firmsIntensity.js` | 7,409 | 7.2 KB | JavaScript | نص |
| `firmsIntensity.test.mjs` | 8,106 | 7.9 KB | JavaScript (ESM) | نص |
| `firmsInteraction.test.mjs` | 33,353 | 32.6 KB | JavaScript (ESM) | نص |
| `firmsLabels.js` | 2,294 | 2.2 KB | JavaScript | نص |
| `firmsLabels.test.mjs` | 1,834 | 1.8 KB | JavaScript (ESM) | نص |
| `fixCurve.js` | 10,321 | 10.1 KB | JavaScript | نص |
| `fixCurve.test.mjs` | 5,498 | 5.4 KB | JavaScript (ESM) | نص |
| `fixedStationLabels.test.mjs` | 824 | 824 B | JavaScript (ESM) | نص |
| `fleetModelDraw.js` | 2,375 | 2.3 KB | JavaScript | نص |
| `fleetModelInstances.js` | 27,238 | 26.6 KB | JavaScript | نص |
| `fleetModelInstances.test.mjs` | 36,249 | 35.4 KB | JavaScript (ESM) | نص |
| `fleetModels.js` | 24,327 | 23.8 KB | JavaScript | نص |
| `fleetModels.test.mjs` | 26,190 | 25.6 KB | JavaScript (ESM) | نص |
| `fleetTrailAnchors.js` | 3,024 | 3.0 KB | JavaScript | نص |
| `flights.js` | 476 | 476 B | JavaScript | نص |
| `flights.test.mjs` | 92,213 | 90.1 KB | JavaScript (ESM) | نص |
| `flowMatch.js` | 11,452 | 11.2 KB | JavaScript | نص |
| `flowMatch.test.mjs` | 8,553 | 8.4 KB | JavaScript (ESM) | نص |
| `fnv1a.js` | 262 | 262 B | JavaScript | نص |
| `focusAllocations.test.mjs` | 681 | 681 B | JavaScript (ESM) | نص |
| `focusDeemphasis.js` | 17,789 | 17.4 KB | JavaScript | نص |
| `focusDeemphasis.test.mjs` | 7,888 | 7.7 KB | JavaScript (ESM) | نص |
| `focusResumeGate.test.mjs` | 4,051 | 4.0 KB | JavaScript (ESM) | نص |
| `followed.js` | 5,694 | 5.6 KB | JavaScript | نص |
| `followed.test.mjs` | 4,507 | 4.4 KB | JavaScript (ESM) | نص |
| `gbfsSource.js` | 2,937 | 2.9 KB | JavaScript | نص |
| `geoFileImport.js` | 40,549 | 39.6 KB | JavaScript | نص |
| `geoFileImport.test.mjs` | 39,780 | 38.8 KB | JavaScript (ESM) | نص |
| `geoImportFeatures.js` | 22,351 | 21.8 KB | JavaScript | نص |
| `geoImportFeatures.test.mjs` | 12,606 | 12.3 KB | JavaScript (ESM) | نص |
| `geoImportImages.js` | 2,801 | 2.7 KB | JavaScript | نص |
| `geoImportPins.js` | 17,796 | 17.4 KB | JavaScript | نص |
| `geoImportPins.test.mjs` | 7,599 | 7.4 KB | JavaScript (ESM) | نص |
| `geoImportShared.js` | 1,903 | 1.9 KB | JavaScript | نص |
| `geoid.js` | 3,838 | 3.7 KB | JavaScript | نص |
| `geoid.test.mjs` | 6,006 | 5.9 KB | JavaScript (ESM) | نص |
| `geojsonPins.js` | 11,224 | 11.0 KB | JavaScript | نص |
| `geojsonPins.test.mjs` | 8,859 | 8.7 KB | JavaScript (ESM) | نص |
| `groundFloor.js` | 815 | 815 B | JavaScript | نص |
| `groundFloor.test.mjs` | 31,752 | 31.0 KB | JavaScript (ESM) | نص |
| `groundSnap.js` | 266 | 266 B | JavaScript | نص |
| `gtfsRealtime.js` | 10,788 | 10.5 KB | JavaScript | نص |
| `gtfsRealtime.test.mjs` | 11,563 | 11.3 KB | JavaScript (ESM) | نص |
| `headingDegrees.js` | 793 | 793 B | JavaScript | نص |
| `headingDegrees.test.mjs` | 1,678 | 1.6 KB | JavaScript (ESM) | نص |
| `homeCountries.js` | 19,588 | 19.1 KB | JavaScript | نص |
| `iconAtlas.js` | 8,168 | 8.0 KB | JavaScript | نص |
| `iconAtlas.test.mjs` | 997 | 997 B | JavaScript (ESM) | نص |
| `iconOrientation.js` | 8,235 | 8.0 KB | JavaScript | نص |
| `iconOrientation.test.mjs` | 31,335 | 30.6 KB | JavaScript (ESM) | نص |
| `iconSegment.d.ts` | 2,021 | 2.0 KB | TypeScript | نص |
| `iconSegment.js` | 14,168 | 13.8 KB | JavaScript | نص |
| `iconSegment.test.mjs` | 9,807 | 9.6 KB | JavaScript (ESM) | نص |
| `iconSet.js` | 26,945 | 26.3 KB | JavaScript | نص |
| `iconSet.test.mjs` | 15,703 | 15.3 KB | JavaScript (ESM) | نص |
| `iconTrueSize.d.ts` | 4,494 | 4.4 KB | TypeScript | نص |
| `iconTrueSize.js` | 12,255 | 12.0 KB | JavaScript | نص |
| `iconTrueSize.test.mjs` | 9,733 | 9.5 KB | JavaScript (ESM) | نص |
| `idSwitches.js` | 2,160 | 2.1 KB | JavaScript | نص |
| `imagingSensors.js` | 914 | 914 B | JavaScript | نص |
| `infrastructure.js` | 1,209 | 1.2 KB | JavaScript | نص |
| `infrastructure.test.mjs` | 9,378 | 9.2 KB | JavaScript (ESM) | نص |
| `infrastructureOverlayEntry.js` | 1,004 | 1,004 B | JavaScript | نص |
| `inputOwnership.js` | 7,188 | 7.0 KB | JavaScript | نص |
| `inputOwnership.test.mjs` | 9,959 | 9.7 KB | JavaScript (ESM) | نص |
| `insertRanked.js` | 397 | 397 B | JavaScript | نص |
| `installationFeedback.js` | 2,870 | 2.8 KB | JavaScript | نص |
| `installationFeedback.test.mjs` | 1,989 | 1.9 KB | JavaScript (ESM) | نص |
| `installationNames.js` | 986 | 986 B | JavaScript | نص |
| `irishRail.js` | 9,065 | 8.9 KB | JavaScript | نص |
| `irishRail.test.mjs` | 6,185 | 6.0 KB | JavaScript (ESM) | نص |
| `labelArbiter.js` | 41,544 | 40.6 KB | JavaScript | نص |
| `labelArbiter.test.mjs` | 23,809 | 23.3 KB | JavaScript (ESM) | نص |
| `labelArbiterDifferential.test.mjs` | 14,631 | 14.3 KB | JavaScript (ESM) | نص |
| `landingPlatformDock.test.mjs` | 648 | 648 B | JavaScript (ESM) | نص |
| `layerPanelContract.test.mjs` | 15,884 | 15.5 KB | JavaScript (ESM) | نص |
| `layerSnapshot.js` | 10,488 | 10.2 KB | JavaScript | نص |
| `layerSnapshot.test.mjs` | 9,034 | 8.8 KB | JavaScript (ESM) | نص |
| `layerState.js` | 40,692 | 39.7 KB | JavaScript | نص |
| `layerState.test.mjs` | 108,444 | 105.9 KB | JavaScript (ESM) | نص |
| `layerStateCoordinator.js` | 30,256 | 29.5 KB | JavaScript | نص |
| `layerStateTokenLedger.test.mjs` | 14,181 | 13.8 KB | JavaScript (ESM) | نص |
| `layerStateTokenReservations.json` | 991 | 991 B | JSON | نص |
| `layerSteps.js` | 1,043 | 1.0 KB | JavaScript | نص |
| `layerTracking.js` | 1,450 | 1.4 KB | JavaScript | نص |
| `libraryLayerIds.js` | 851 | 851 B | JavaScript | نص |
| `libraryRegistration.test.mjs` | 1,947 | 1.9 KB | JavaScript (ESM) | نص |
| `lifecycle.js` | 89,971 | 87.9 KB | JavaScript | نص |
| `lineLimbViewport.test.mjs` | 2,608 | 2.5 KB | JavaScript (ESM) | نص |
| `liveStreams.js` | 2,917 | 2.8 KB | JavaScript | نص |
| `liveStreams.test.mjs` | 2,751 | 2.7 KB | JavaScript (ESM) | نص |
| `localGeojson.analyst.test.mjs` | 32,247 | 31.5 KB | JavaScript (ESM) | نص |
| `localGeojson.test.mjs` | 53,764 | 52.5 KB | JavaScript (ESM) | نص |
| `localGeojsonCore.js` | 79,552 | 77.7 KB | JavaScript | نص |
| `localGeojsonDraw.test.mjs` | 15,473 | 15.1 KB | JavaScript (ESM) | نص |
| `localGeojsonLifecycle.test.mjs` | 8,448 | 8.2 KB | JavaScript (ESM) | نص |
| `localGeojsonLod.js` | 16,672 | 16.3 KB | JavaScript | نص |
| `localGeojsonLod.test.mjs` | 15,984 | 15.6 KB | JavaScript (ESM) | نص |
| `locate.js` | 3,911 | 3.8 KB | JavaScript | نص |
| `locate.test.mjs` | 3,745 | 3.7 KB | JavaScript (ESM) | نص |
| `lru.js` | 522 | 522 B | JavaScript | نص |
| `lru.test.mjs` | 803 | 803 B | JavaScript (ESM) | نص |
| `manager.test.mjs` | 115,419 | 112.7 KB | JavaScript (ESM) | نص |
| `managerPanel.test.mjs` | 30,228 | 29.5 KB | JavaScript (ESM) | نص |
| `meshFloorSampler.js` | 353 | 353 B | JavaScript | نص |
| `meshFloorSampler.test.mjs` | 26,028 | 25.4 KB | JavaScript (ESM) | نص |
| `militaryAwareness.test.mjs` | 128,254 | 125.2 KB | JavaScript (ESM) | نص |
| `militaryAwarenessEngine.js` | 9,873 | 9.6 KB | JavaScript | نص |
| `militaryAwarenessEngine.test.mjs` | 14,326 | 14.0 KB | JavaScript (ESM) | نص |
| `militaryFlights.js` | 2,214 | 2.2 KB | JavaScript | نص |
| `militaryFlights.test.mjs` | 27,691 | 27.0 KB | JavaScript (ESM) | نص |
| `militaryInstallationData.js` | 6,256 | 6.1 KB | JavaScript | نص |
| `militaryInstallationData.test.mjs` | 7,859 | 7.7 KB | JavaScript (ESM) | نص |
| `militaryInstallations.js` | 711 | 711 B | JavaScript | نص |
| `militaryInstallations.test.mjs` | 39,945 | 39.0 KB | JavaScript (ESM) | نص |
| `militaryNames.js` | 3,771 | 3.7 KB | JavaScript | نص |
| `militaryNames.test.mjs` | 6,962 | 6.8 KB | JavaScript (ESM) | نص |
| `militaryRegistry.js` | 816 | 816 B | JavaScript | نص |
| `militaryRegistry.test.mjs` | 2,346 | 2.3 KB | JavaScript (ESM) | نص |
| `missionsByTime.js` | 1,956 | 1.9 KB | JavaScript | نص |
| `modelEligibility.js` | 1,878 | 1.8 KB | JavaScript | نص |
| `modelEligibility.test.mjs` | 1,335 | 1.3 KB | JavaScript (ESM) | نص |
| `modelMatrix.test.mjs` | 3,094 | 3.0 KB | JavaScript (ESM) | نص |
| `modelPartDrivers.js` | 10,149 | 9.9 KB | JavaScript | نص |
| `modelPartDrivers.test.mjs` | 8,840 | 8.6 KB | JavaScript (ESM) | نص |
| `modelRecord.js` | 4,509 | 4.4 KB | JavaScript | نص |
| `modelRecord.test.mjs` | 1,724 | 1.7 KB | JavaScript (ESM) | نص |
| `modelScale.test.mjs` | 18,893 | 18.5 KB | JavaScript (ESM) | نص |
| `modelVisualAnchor.js` | 13,132 | 12.8 KB | JavaScript | نص |
| `motionModel.js` | 28,238 | 27.6 KB | JavaScript | نص |
| `motionModel.test.mjs` | 17,866 | 17.4 KB | JavaScript (ESM) | نص |
| `naturalEarthRegions.js` | 13,045 | 12.7 KB | JavaScript | نص |
| `naturalEarthRegions.test.mjs` | 10,666 | 10.4 KB | JavaScript (ESM) | نص |
| `nearbyModelHandoff.test.mjs` | 7,288 | 7.1 KB | JavaScript (ESM) | نص |
| `neighborhoodPolygons.js` | 7,272 | 7.1 KB | JavaScript | نص |
| `neighborhoodPolygons.test.mjs` | 4,867 | 4.8 KB | JavaScript (ESM) | نص |
| `openVesselPhoto.js` | 4,447 | 4.3 KB | JavaScript | نص |
| `openVesselPhoto.test.mjs` | 3,605 | 3.5 KB | JavaScript (ESM) | نص |
| `osmOverlays.js` | 5,779 | 5.6 KB | JavaScript | نص |
| `osmOverlays.test.mjs` | 5,913 | 5.8 KB | JavaScript (ESM) | نص |
| `osmPresets.js` | 11,433 | 11.2 KB | JavaScript | نص |
| `packGeometry.test.mjs` | 8,635 | 8.4 KB | JavaScript (ESM) | نص |
| `pickRegistry.js` | 8,038 | 7.8 KB | JavaScript | نص |
| `pickRegistry.test.mjs` | 10,094 | 9.9 KB | JavaScript (ESM) | نص |
| `pickedContext.js` | 4,841 | 4.7 KB | JavaScript | نص |
| `pickedContext.test.mjs` | 7,431 | 7.3 KB | JavaScript (ESM) | نص |
| `placeBelow.js` | 15,599 | 15.2 KB | JavaScript | نص |
| `placeBelow.test.mjs` | 10,469 | 10.2 KB | JavaScript (ESM) | نص |
| `placeBoundaries.js` | 21,249 | 20.8 KB | JavaScript | نص |
| `placeBoundaries.test.mjs` | 21,099 | 20.6 KB | JavaScript (ESM) | نص |
| `placeNames.js` | 1,534 | 1.5 KB | JavaScript | نص |
| `placePacksLoading.test.mjs` | 4,255 | 4.2 KB | JavaScript (ESM) | نص |
| `placeProviderPayloads.js` | 4,767 | 4.7 KB | JavaScript | نص |
| `placementProvider.js` | 4,921 | 4.8 KB | JavaScript | نص |
| `placementProvider.test.mjs` | 3,381 | 3.3 KB | JavaScript (ESM) | نص |
| `planespottersPhoto.js` | 4,050 | 4.0 KB | JavaScript | نص |
| `planespottersPhoto.test.mjs` | 5,777 | 5.6 KB | JavaScript (ESM) | نص |
| `positionPlausibility.js` | 11,766 | 11.5 KB | JavaScript | نص |
| `radio.js` | 3,587 | 3.5 KB | JavaScript | نص |
| `radio.test.mjs` | 75,193 | 73.4 KB | JavaScript (ESM) | نص |
| `radioCountry.js` | 3,995 | 3.9 KB | JavaScript | نص |
| `radioCountry.test.mjs` | 2,250 | 2.2 KB | JavaScript (ESM) | نص |
| `radioNextState.test.mjs` | 19,527 | 19.1 KB | JavaScript (ESM) | نص |
| `radioProxy.test.mjs` | 34,957 | 34.1 KB | JavaScript (ESM) | نص |
| `railFeeds.js` | 71,579 | 69.9 KB | JavaScript | نص |
| `railFeeds.test.mjs` | 19,919 | 19.5 KB | JavaScript (ESM) | نص |
| `railFeedsAsia.test.mjs` | 2,258 | 2.2 KB | JavaScript (ESM) | نص |
| `railFeedsDocs.test.mjs` | 2,002 | 2.0 KB | JavaScript (ESM) | نص |
| `railFeedsFrance.test.mjs` | 3,251 | 3.2 KB | JavaScript (ESM) | نص |
| `railFeedsNational.test.mjs` | 3,809 | 3.7 KB | JavaScript (ESM) | نص |
| `railFeedsUs.test.mjs` | 1,938 | 1.9 KB | JavaScript (ESM) | نص |
| `railFeedsUsNoTerms.test.mjs` | 2,518 | 2.5 KB | JavaScript (ESM) | نص |
| `railFeedsUsUrban.test.mjs` | 2,117 | 2.1 KB | JavaScript (ESM) | نص |
| `railIreland.test.mjs` | 5,358 | 5.2 KB | JavaScript (ESM) | نص |
| `railNoPositions.js` | 80,053 | 78.2 KB | JavaScript | نص |
| `railNoPositions.test.mjs` | 9,561 | 9.3 KB | JavaScript (ESM) | نص |
| `railPaths.js` | 9,705 | 9.5 KB | JavaScript | نص |
| `railPaths.test.mjs` | 5,622 | 5.5 KB | JavaScript (ESM) | نص |
| `railProxy.js` | 19,307 | 18.9 KB | JavaScript | نص |
| `railProxy.test.mjs` | 21,822 | 21.3 KB | JavaScript (ESM) | نص |
| `railSchedule.js` | 26,600 | 26.0 KB | JavaScript | نص |
| `railSchedule.test.mjs` | 14,858 | 14.5 KB | JavaScript (ESM) | نص |
| `railScheduleIndex.js` | 4,635 | 4.5 KB | JavaScript | نص |
| `railSiriVm.js` | 7,359 | 7.2 KB | JavaScript | نص |
| `railSiriVm.test.mjs` | 6,824 | 6.7 KB | JavaScript (ESM) | نص |
| `railTimeZones.js` | 5,246 | 5.1 KB | JavaScript | نص |
| `railTripUpdates.js` | 9,975 | 9.7 KB | JavaScript | نص |
| `railTripUpdates.test.mjs` | 8,837 | 8.6 KB | JavaScript (ESM) | نص |
| `regional-calendar-evidence.test.mjs` | 1,164 | 1.1 KB | JavaScript (ESM) | نص |
| `regionalBrief.js` | 957 | 957 B | JavaScript | نص |
| `regionalBrief.test.mjs` | 4,932 | 4.8 KB | JavaScript (ESM) | نص |
| `regionalJetCategory.test.mjs` | 821 | 821 B | JavaScript (ESM) | نص |
| `regionalModel.js` | 6,265 | 6.1 KB | JavaScript | نص |
| `regionalNewsWindow.js` | 2,210 | 2.2 KB | JavaScript | نص |
| `renderAltitude.js` | 4,791 | 4.7 KB | JavaScript | نص |
| `renderAltitude.test.mjs` | 7,846 | 7.7 KB | JavaScript (ESM) | نص |
| `renderedFrames.js` | 1,137 | 1.1 KB | JavaScript | نص |
| `renderedFrames.test.mjs` | 988 | 988 B | JavaScript (ESM) | نص |
| `retryableLoad.js` | 3,379 | 3.3 KB | JavaScript | نص |
| `retryableLoad.test.mjs` | 5,774 | 5.6 KB | JavaScript (ESM) | نص |
| `rioRouteNames.js` | 11,231 | 11.0 KB | JavaScript | نص |
| `rocketLaunches.js` | 915 | 915 B | JavaScript | نص |
| `rocketLaunches.test.mjs` | 58,607 | 57.2 KB | JavaScript (ESM) | نص |
| `rotorFrames.js` | 2,594 | 2.5 KB | JavaScript | نص |
| `rotorFrames.test.mjs` | 3,761 | 3.7 KB | JavaScript (ESM) | نص |
| `route-cap-truthfulness.test.mjs` | 911 | 911 B | JavaScript (ESM) | نص |
| `routePlausible.js` | 5,117 | 5.0 KB | JavaScript | نص |
| `routePlausible.test.mjs` | 2,681 | 2.6 KB | JavaScript (ESM) | نص |
| `routeSegment.test.mjs` | 6,075 | 5.9 KB | JavaScript (ESM) | نص |
| `routeSteps.js` | 8,290 | 8.1 KB | JavaScript | نص |
| `routeSteps.test.mjs` | 7,431 | 7.3 KB | JavaScript (ESM) | نص |
| `satelliteClass.js` | 8,910 | 8.7 KB | JavaScript | نص |
| `satelliteClass.test.mjs` | 23,672 | 23.1 KB | JavaScript (ESM) | نص |
| `satelliteClassMask.js` | 1,799 | 1.8 KB | JavaScript | نص |
| `satelliteDotArt.js` | 505 | 505 B | JavaScript | نص |
| `satellitePass.js` | 14,463 | 14.1 KB | JavaScript | نص |
| `satellitePass.test.mjs` | 9,275 | 9.1 KB | JavaScript (ESM) | نص |
| `satelliteViews.js` | 5,037 | 4.9 KB | JavaScript | نص |
| `satelliteViews.json` | 1,125 | 1.1 KB | JSON | نص |
| `satelliteViews.test.mjs` | 3,964 | 3.9 KB | JavaScript (ESM) | نص |
| `satellites.analyst.test.mjs` | 6,185 | 6.0 KB | JavaScript (ESM) | نص |
| `satellites.js` | 793 | 793 B | JavaScript | نص |
| `satellitesTrackedRefresh.test.mjs` | 14,238 | 13.9 KB | JavaScript (ESM) | نص |
| `satellitesVisibility.test.mjs` | 691 | 691 B | JavaScript (ESM) | نص |
| `scenePick.js` | 2,594 | 2.5 KB | JavaScript | نص |
| `scenePick.test.mjs` | 7,798 | 7.6 KB | JavaScript (ESM) | نص |
| `screenRotation.js` | 7,645 | 7.5 KB | JavaScript | نص |
| `sentenceCase.js` | 784 | 784 B | JavaScript | نص |
| `shipWordsNotDevices.test.mjs` | 807 | 807 B | JavaScript (ESM) | نص |
| `spaceProviderRequests.js` | 1,140 | 1.1 KB | JavaScript | نص |
| `spriteOrder.js` | 1,387 | 1.4 KB | JavaScript | نص |
| `spriteOrder.test.mjs` | 3,753 | 3.7 KB | JavaScript (ESM) | نص |
| `surfaceServices.js` | 431 | 431 B | JavaScript | نص |
| `telegeographySubmarineCables.test.mjs` | 52,579 | 51.3 KB | JavaScript (ESM) | نص |
| `terrainHeights.js` | 346 | 346 B | JavaScript | نص |
| `terrainHeights.test.mjs` | 15,882 | 15.5 KB | JavaScript (ESM) | نص |
| `terrainHeightsProxy.js` | 10,230 | 10.0 KB | JavaScript | نص |
| `terrainHeightsProxy.test.mjs` | 8,362 | 8.2 KB | JavaScript (ESM) | نص |
| `testTransmitterLabel.test.mjs` | 742 | 742 B | JavaScript (ESM) | نص |
| `tileBudget.js` | 1,865 | 1.8 KB | JavaScript | نص |
| `tileBudget.test.mjs` | 431 | 431 B | JavaScript (ESM) | نص |
| `timelineHistory.js` | 10,643 | 10.4 KB | JavaScript | نص |
| `timelineHistory.test.mjs` | 9,088 | 8.9 KB | JavaScript (ESM) | نص |
| `timelineTrailGround.test.mjs` | 14,205 | 13.9 KB | JavaScript (ESM) | نص |
| `tomtomTiles.js` | 4,971 | 4.9 KB | JavaScript | نص |
| `tomtomTiles.test.mjs` | 6,703 | 6.5 KB | JavaScript (ESM) | نص |
| `tr3bRegistry.js` | 4,686 | 4.6 KB | JavaScript | نص |
| `tr3bRegistry.test.mjs` | 18,935 | 18.5 KB | JavaScript (ESM) | نص |
| `trackedAircraftIcon.js` | 9,783 | 9.6 KB | JavaScript | نص |
| `trackedAircraftIcon.test.mjs` | 9,189 | 9.0 KB | JavaScript (ESM) | نص |
| `trackedCamera.js` | 2,961 | 2.9 KB | JavaScript | نص |
| `trackedCamera.test.mjs` | 5,339 | 5.2 KB | JavaScript (ESM) | نص |
| `trackedCardLocale.test.mjs` | 2,213 | 2.2 KB | JavaScript (ESM) | نص |
| `trackedModelForm.test.mjs` | 51,105 | 49.9 KB | JavaScript (ESM) | نص |
| `trackedReadout.js` | 10,632 | 10.4 KB | JavaScript | نص |
| `trackedReadout.test.mjs` | 13,337 | 13.0 KB | JavaScript (ESM) | نص |
| `trackedTransparentPick.test.mjs` | 1,997 | 2.0 KB | JavaScript (ESM) | نص |
| `trackingClickGesture.js` | 1,557 | 1.5 KB | JavaScript | نص |
| `trackingClickGesture.test.mjs` | 3,821 | 3.7 KB | JavaScript (ESM) | نص |
| `traffic.js` | 1,196 | 1.2 KB | JavaScript | نص |
| `traffic.test.mjs` | 9,424 | 9.2 KB | JavaScript (ESM) | نص |
| `trafficBounds.js` | 5,000 | 4.9 KB | JavaScript | نص |
| `trafficBounds.test.mjs` | 5,238 | 5.1 KB | JavaScript (ESM) | نص |
| `trafficFlowStyle.js` | 2,485 | 2.4 KB | JavaScript | نص |
| `trafficFlowStyle.test.mjs` | 3,583 | 3.5 KB | JavaScript (ESM) | نص |
| `trafficPresetStyle.js` | 6,185 | 6.0 KB | JavaScript | نص |
| `trafficPresetStyle.test.mjs` | 4,957 | 4.8 KB | JavaScript (ESM) | نص |
| `trafficQueue.js` | 3,079 | 3.0 KB | JavaScript | نص |
| `trafficQueue.test.mjs` | 3,199 | 3.1 KB | JavaScript (ESM) | نص |
| `trafficRadiusCost.perf.test.mjs` | 3,030 | 3.0 KB | JavaScript (ESM) | نص |
| `trafficTiming.test.mjs` | 17,769 | 17.4 KB | JavaScript (ESM) | نص |
| `trafficUnmatchedSearch.test.mjs` | 3,747 | 3.7 KB | JavaScript (ESM) | نص |
| `trailContinuity.js` | 19,747 | 19.3 KB | JavaScript | نص |
| `trailFloor.js` | 27,272 | 26.6 KB | JavaScript | نص |
| `trailFloorPolicy.js` | 947 | 947 B | JavaScript | نص |
| `trailGroundJoin.test.mjs` | 3,278 | 3.2 KB | JavaScript (ESM) | نص |
| `trailRenderer.js` | 12,503 | 12.2 KB | JavaScript | نص |
| `trailRenderer.test.mjs` | 8,229 | 8.0 KB | JavaScript (ESM) | نص |
| `trailReports.test.mjs` | 7,367 | 7.2 KB | JavaScript (ESM) | نص |
| `transit.js` | 1,738 | 1.7 KB | JavaScript | نص |
| `transit.test.mjs` | 6,541 | 6.4 KB | JavaScript (ESM) | نص |
| `transitFeeds.js` | 87,876 | 85.8 KB | JavaScript | نص |
| `transitFeeds.test.mjs` | 36,318 | 35.5 KB | JavaScript (ESM) | نص |
| `transitFeedsAustralia.test.mjs` | 3,352 | 3.3 KB | JavaScript (ESM) | نص |
| `transitIconArt.js` | 8,345 | 8.1 KB | JavaScript | نص |
| `transitIcons.js` | 8,281 | 8.1 KB | JavaScript | نص |
| `transitIcons.test.mjs` | 10,907 | 10.7 KB | JavaScript (ESM) | نص |
| `transitMovement.js` | 11,263 | 11.0 KB | JavaScript | نص |
| `transitMovement.test.mjs` | 8,022 | 7.8 KB | JavaScript (ESM) | نص |
| `transitPolicy.js` | 11,085 | 10.8 KB | JavaScript | نص |
| `transitPresetStyle.js` | 5,883 | 5.7 KB | JavaScript | نص |
| `transitPresetStyle.test.mjs` | 3,211 | 3.1 KB | JavaScript (ESM) | نص |
| `transitProxy.js` | 13,017 | 12.7 KB | JavaScript | نص |
| `transitProxy.test.mjs` | 15,104 | 14.8 KB | JavaScript (ESM) | نص |
| `transitSnapshot.js` | 2,090 | 2.0 KB | JavaScript | نص |
| `transitViews.js` | 7,218 | 7.0 KB | JavaScript | نص |
| `transitViews.json` | 1,959 | 1.9 KB | JSON | نص |
| `transitViews.test.mjs` | 5,905 | 5.8 KB | JavaScript (ESM) | نص |
| `ucsSatellites.js` | 2,220 | 2.2 KB | JavaScript | نص |
| `ucsSatellites.test.mjs` | 2,667 | 2.6 KB | JavaScript (ESM) | نص |
| `unavailableRetry.js` | 1,570 | 1.5 KB | JavaScript | نص |
| `units.js` | 259 | 259 B | JavaScript | نص |
| `unlistedTypeOther.test.mjs` | 631 | 631 B | JavaScript (ESM) | نص |
| `vesselCategoryLabels.js` | 1,441 | 1.4 KB | JavaScript | نص |
| `vesselFacts.js` | 6,481 | 6.3 KB | JavaScript | نص |
| `vesselFacts.test.mjs` | 5,005 | 4.9 KB | JavaScript (ESM) | نص |
| `vesselLabels.js` | 4,426 | 4.3 KB | JavaScript | نص |
| `vesselLabels.test.mjs` | 4,356 | 4.3 KB | JavaScript (ESM) | نص |
| `vesselSpriteArt.js` | 6,305 | 6.2 KB | JavaScript | نص |
| `vesselSprites.js` | 3,209 | 3.1 KB | JavaScript | نص |
| `vesselSprites.test.mjs` | 7,025 | 6.9 KB | JavaScript (ESM) | نص |
| `vesselTypeCardLabel.test.mjs` | 2,441 | 2.4 KB | JavaScript (ESM) | نص |
| `vesselTypes.js` | 22,003 | 21.5 KB | JavaScript | نص |
| `vesselTypes.test.mjs` | 18,450 | 18.0 KB | JavaScript (ESM) | نص |
| `vesselViews.js` | 5,158 | 5.0 KB | JavaScript | نص |
| `vesselViews.json` | 1,756 | 1.7 KB | JSON | نص |
| `vesselViews.test.mjs` | 7,290 | 7.1 KB | JavaScript (ESM) | نص |
| `viewSheet.js` | 4,016 | 3.9 KB | JavaScript | نص |
| `viewSheet.test.mjs` | 5,419 | 5.3 KB | JavaScript (ESM) | نص |
| `weather-missing-observations.test.mjs` | 817 | 817 B | JavaScript (ESM) | نص |
| `wikidataCities.js` | 13,949 | 13.6 KB | JavaScript | نص |
| `wikidataCities.test.mjs` | 11,854 | 11.6 KB | JavaScript (ESM) | نص |
| `wind.js` | 278 | 278 B | JavaScript | نص |
| `youtubeApi.js` | 2,149 | 2.1 KB | JavaScript | نص |
| `youtubeApi.test.mjs` | 2,779 | 2.7 KB | JavaScript (ESM) | نص |
| `youtubeLivePlayer.js` | 3,822 | 3.7 KB | JavaScript | نص |
| `youtubeLivePlayer.test.mjs` | 6,361 | 6.2 KB | JavaScript (ESM) | نص |

## `src/data/fixtures/`
**المحتوى التراكمي:** 143,254 بايت (139.9 KB) — 15 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `README.md` | 3,996 | 3.9 KB | Markdown | نص |
| `adsb-austin-capture-timed.json` | 39,995 | 39.1 KB | JSON | نص |
| `adsb-austin-dump1090-aircraft.json` | 990 | 990 B | JSON | نص |
| `adsb-austin-frames.txt` | 2,842 | 2.8 KB | نص | نص |
| `firms-csv-cases.json` | 1,482 | 1.4 KB | JSON | نص |
| `firms-viirs-noaa20-sample.csv` | 3,962 | 3.9 KB | CSV | نص |
| `ofm-austin-12-935-1686.pbf` | 1,084 | 1.1 KB | Vector Tile PBF | ثنائي |
| `ofm-austin-14-3743-6745.pbf` | 3,123 | 3.0 KB | Vector Tile PBF | ثنائي |
| `ofm-camp-mabry-12-935-1685.pbf` | 7,493 | 7.3 KB | Vector Tile PBF | ثنائي |
| `ofm-outlines-austin-14-3743-6745.pbf` | 19,128 | 18.7 KB | Vector Tile PBF | ثنائي |
| `ofm-outlines-austin-14-3743-6746.pbf` | 3,247 | 3.2 KB | Vector Tile PBF | ثنائي |
| `osm-alpr-austin-11-467-843.pbf` | 4,369 | 4.3 KB | Vector Tile PBF | ثنائي |
| `photon-moscow-search.json` | 2,407 | 2.4 KB | JSON | نص |
| `tomtom-flow-austin-12-935-1686.pbf` | 22,980 | 22.4 KB | Vector Tile PBF | ثنائي |
| `traffic-road-access.json` | 26,156 | 25.5 KB | JSON | نص |

## `src/data/local_data/`
**المحتوى التراكمي:** 58,598,932 بايت (55.88 MB) — 1,059 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `cctv_ground_heights/` | 1,992,896 | 1.90 MB | 2 |
| `dams/` | 735,416 | 718.2 KB | 2 |
| `datacenters/` | 2,563,651 | 2.44 MB | 2 |
| `imaging_sensors/` | 42,080 | 41.1 KB | 2 |
| `natural_earth/` | 7,468,378 | 7.12 MB | 7 |
| `neighborhoods/` | 225,034 | 219.8 KB | 2 |
| `osm_military_names/` | 3,857,848 | 3.68 MB | 3 |
| `ourairports/` | 549,501 | 536.6 KB | 2 |
| `owner_flags/` | 16,572 | 16.2 KB | 2 |
| `sky/` | 298,111 | 291.1 KB | 8 |
| `telegeography_submarine_cables/` | 1,090,150 | 1.04 MB | 4 |
| `ucs_satellites/` | 89,083 | 87.0 KB | 2 |
| `us_census_counties/` | 1,543,857 | 1.47 MB | 2 |
| `us_census_places/` | 11,965,797 | 11.41 MB | 59 |
| `wikidata_cities/` | 1,645,872 | 1.57 MB | 2 |
| `wikidata_places/` | 7,172,263 | 6.84 MB | 735 |
| `wof_neighborhoods/` | 17,342,423 | 16.54 MB | 223 |

## `src/data/local_data/cctv_ground_heights/`
**المحتوى التراكمي:** 1,992,896 بايت (1.90 MB) — 2 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `README.md` | 1,631 | 1.6 KB | Markdown | نص |
| `cctv_ground_heights.json` | 1,991,265 | 1.90 MB | JSON | نص |

## `src/data/local_data/dams/`
**المحتوى التراكمي:** 735,416 بايت (718.2 KB) — 2 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `README.md` | 1,219 | 1.2 KB | Markdown | نص |
| `dams.geojsonl` | 734,197 | 717.0 KB | GeoJSON Lines | نص |

## `src/data/local_data/datacenters/`
**المحتوى التراكمي:** 2,563,651 بايت (2.44 MB) — 2 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `README.md` | 1,142 | 1.1 KB | Markdown | نص |
| `datacenters.geojsonl` | 2,562,509 | 2.44 MB | GeoJSON Lines | نص |

## `src/data/local_data/imaging_sensors/`
**المحتوى التراكمي:** 42,080 بايت (41.1 KB) — 2 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `README.md` | 6,829 | 6.7 KB | Markdown | نص |
| `imaging_sensors.json` | 35,251 | 34.4 KB | JSON | نص |

## `src/data/local_data/natural_earth/`
**المحتوى التراكمي:** 7,468,378 بايت (7.12 MB) — 7 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `README.md` | 9,213 | 9.0 KB | Markdown | نص |
| `countries.json` | 945,843 | 923.7 KB | JSON | نص |
| `disputed_areas.json` | 14,504 | 14.2 KB | JSON | نص |
| `marine.json` | 633,342 | 618.5 KB | JSON | نص |
| `populated_places.json` | 229,461 | 224.1 KB | JSON | نص |
| `regions.json` | 1,987,099 | 1.90 MB | JSON | نص |
| `states_provinces.json` | 3,648,916 | 3.48 MB | JSON | نص |

## `src/data/local_data/neighborhoods/`
**المحتوى التراكمي:** 225,034 بايت (219.8 KB) — 2 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `SOURCE.md` | 2,867 | 2.8 KB | Markdown | نص |
| `san-francisco.json` | 222,167 | 217.0 KB | JSON | نص |

## `src/data/local_data/osm_military_names/`
**المحتوى التراكمي:** 3,857,848 بايت (3.68 MB) — 3 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `README.md` | 1,295 | 1.3 KB | Markdown | نص |
| `names.json` | 3,856,476 | 3.68 MB | JSON | نص |
| `names.sha256` | 77 | 77 B | بصمة SHA-256 | نص |

## `src/data/local_data/ourairports/`
**المحتوى التراكمي:** 549,501 بايت (536.6 KB) — 2 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `README.md` | 991 | 991 B | Markdown | نص |
| `airports.json` | 548,510 | 535.7 KB | JSON | نص |

## `src/data/local_data/owner_flags/`
**المحتوى التراكمي:** 16,572 بايت (16.2 KB) — 2 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `README.md` | 951 | 951 B | Markdown | نص |
| `owner_flags.png` | 15,621 | 15.3 KB | صورة PNG | ثنائي |

## `src/data/local_data/sky/`
**المحتوى التراكمي:** 298,111 بايت (291.1 KB) — 8 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `README.md` | 2,132 | 2.1 KB | Markdown | نص |
| `bright_stars.json` | 234,501 | 229.0 KB | JSON | نص |
| `milkyway_nx.webp` | 4,638 | 4.5 KB | صورة WebP | ثنائي |
| `milkyway_ny.webp` | 19,124 | 18.7 KB | صورة WebP | ثنائي |
| `milkyway_nz.webp` | 15,880 | 15.5 KB | صورة WebP | ثنائي |
| `milkyway_px.webp` | 3,434 | 3.4 KB | صورة WebP | ثنائي |
| `milkyway_py.webp` | 10,138 | 9.9 KB | صورة WebP | ثنائي |
| `milkyway_pz.webp` | 8,264 | 8.1 KB | صورة WebP | ثنائي |

## `src/data/local_data/telegeography_submarine_cables/`
**المحتوى التراكمي:** 1,090,150 بايت (1.04 MB) — 4 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `README.md` | 1,460 | 1.4 KB | Markdown | نص |
| `cable-geo.json` | 728,308 | 711.2 KB | JSON | نص |
| `landing-point-geo.json` | 359,269 | 350.8 KB | JSON | نص |
| `source.json` | 1,113 | 1.1 KB | JSON | نص |

## `src/data/local_data/ucs_satellites/`
**المحتوى التراكمي:** 89,083 بايت (87.0 KB) — 2 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `README.md` | 2,667 | 2.6 KB | Markdown | نص |
| `ucs_satellites.json` | 86,416 | 84.4 KB | JSON | نص |

## `src/data/local_data/us_census_counties/`
**المحتوى التراكمي:** 1,543,857 بايت (1.47 MB) — 2 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `README.md` | 2,393 | 2.3 KB | Markdown | نص |
| `counties.json` | 1,541,464 | 1.47 MB | JSON | نص |

## `src/data/local_data/us_census_places/`
**المحتوى التراكمي:** 11,965,797 بايت (11.41 MB) — 59 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `AK.json` | 289,585 | 282.8 KB | JSON | نص |
| `AL.json` | 420,232 | 410.4 KB | JSON | نص |
| `AR.json` | 215,048 | 210.0 KB | JSON | نص |
| `AS.json` | 15,653 | 15.3 KB | JSON | نص |
| `AZ.json` | 220,086 | 214.9 KB | JSON | نص |
| `CA.json` | 692,025 | 675.8 KB | JSON | نص |
| `CO.json` | 216,273 | 211.2 KB | JSON | نص |
| `CT.json` | 62,967 | 61.5 KB | JSON | نص |
| `DC.json` | 477 | 477 B | JSON | نص |
| `DE.json` | 28,733 | 28.1 KB | JSON | نص |
| `FL.json` | 451,112 | 440.5 KB | JSON | نص |
| `GA.json` | 374,016 | 365.2 KB | JSON | نص |
| `GU.json` | 12,787 | 12.5 KB | JSON | نص |
| `HI.json` | 56,680 | 55.4 KB | JSON | نص |
| `IA.json` | 222,816 | 217.6 KB | JSON | نص |
| `ID.json` | 89,215 | 87.1 KB | JSON | نص |
| `IL.json` | 552,887 | 539.9 KB | JSON | نص |
| `IN.json` | 272,008 | 265.6 KB | JSON | نص |
| `KS.json` | 183,286 | 179.0 KB | JSON | نص |
| `KY.json` | 238,283 | 232.7 KB | JSON | نص |
| `LA.json` | 183,216 | 178.9 KB | JSON | نص |
| `MA.json` | 79,997 | 78.1 KB | JSON | نص |
| `MD.json` | 193,782 | 189.2 KB | JSON | نص |
| `ME.json` | 52,300 | 51.1 KB | JSON | نص |
| `MI.json` | 192,298 | 187.8 KB | JSON | نص |
| `MN.json` | 237,436 | 231.9 KB | JSON | نص |
| `MO.json` | 322,415 | 314.9 KB | JSON | نص |
| `MP.json` | 27,701 | 27.1 KB | JSON | نص |
| `MS.json` | 125,575 | 122.6 KB | JSON | نص |
| `MT.json` | 169,218 | 165.3 KB | JSON | نص |
| `NC.json` | 495,539 | 483.9 KB | JSON | نص |
| `ND.json` | 79,786 | 77.9 KB | JSON | نص |
| `NE.json` | 131,511 | 128.4 KB | JSON | نص |
| `NH.json` | 31,149 | 30.4 KB | JSON | نص |
| `NJ.json` | 184,996 | 180.7 KB | JSON | نص |
| `NM.json` | 187,485 | 183.1 KB | JSON | نص |
| `NV.json` | 61,430 | 60.0 KB | JSON | نص |
| `NY.json` | 354,302 | 346.0 KB | JSON | نص |
| `OH.json` | 431,094 | 421.0 KB | JSON | نص |
| `OK.json` | 281,092 | 274.5 KB | JSON | نص |
| `OR.json` | 165,097 | 161.2 KB | JSON | نص |
| `PA.json` | 465,165 | 454.3 KB | JSON | نص |
| `PR.json` | 75,749 | 74.0 KB | JSON | نص |
| `README.md` | 2,733 | 2.7 KB | Markdown | نص |
| `RI.json` | 13,033 | 12.7 KB | JSON | نص |
| `SC.json` | 299,504 | 292.5 KB | JSON | نص |
| `SD.json` | 110,769 | 108.2 KB | JSON | نص |
| `TN.json` | 324,683 | 317.1 KB | JSON | نص |
| `TX.json` | 893,385 | 872.4 KB | JSON | نص |
| `UT.json` | 134,616 | 131.5 KB | JSON | نص |
| `VA.json` | 233,487 | 228.0 KB | JSON | نص |
| `VI.json` | 2,824 | 2.8 KB | JSON | نص |
| `VT.json` | 48,334 | 47.2 KB | JSON | نص |
| `WA.json` | 235,588 | 230.1 KB | JSON | نص |
| `WI.json` | 293,769 | 286.9 KB | JSON | نص |
| `WV.json` | 142,243 | 138.9 KB | JSON | نص |
| `WY.json` | 75,469 | 73.7 KB | JSON | نص |
| `files.js` | 3,022 | 3.0 KB | JavaScript | نص |
| `index.json` | 9,836 | 9.6 KB | JSON | نص |

## `src/data/local_data/wikidata_cities/`
**المحتوى التراكمي:** 1,645,872 بايت (1.57 MB) — 2 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `README.md` | 2,585 | 2.5 KB | Markdown | نص |
| `cities.json` | 1,643,287 | 1.57 MB | JSON | نص |

## `src/data/local_data/wikidata_places/`
**المحتوى التراكمي:** 7,172,263 بايت (6.84 MB) — 735 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `-10_-40.json` | 66 | 66 B | JSON | نص |
| `-10_-70.json` | 117 | 117 B | JSON | نص |
| `-10_-75.json` | 489 | 489 B | JSON | نص |
| `-10_-80.json` | 9,152 | 8.9 KB | JSON | نص |
| `-10_-85.json` | 412 | 412 B | JSON | نص |
| `-10_10.json` | 62 | 62 B | JSON | نص |
| `-10_105.json` | 1,948 | 1.9 KB | JSON | نص |
| `-10_110.json` | 353 | 353 B | JSON | نص |
| `-10_115.json` | 348 | 348 B | JSON | نص |
| `-10_120.json` | 262 | 262 B | JSON | نص |
| `-10_125.json` | 767 | 767 B | JSON | نص |
| `-10_140.json` | 98 | 98 B | JSON | نص |
| `-10_145.json` | 155 | 155 B | JSON | نص |
| `-10_155.json` | 152 | 152 B | JSON | نص |
| `-10_160.json` | 117 | 117 B | JSON | نص |
| `-10_175.json` | 58 | 58 B | JSON | نص |
| `-10_25.json` | 101 | 101 B | JSON | نص |
| `-10_30.json` | 517 | 517 B | JSON | نص |
| `-10_35.json` | 302 | 302 B | JSON | نص |
| `-15_-175.json` | 656 | 656 B | JSON | نص |
| `-15_-180.json` | 60 | 60 B | JSON | نص |
| `-15_-40.json` | 143 | 143 B | JSON | نص |
| `-15_-50.json` | 61 | 61 B | JSON | نص |
| `-15_-65.json` | 288 | 288 B | JSON | نص |
| `-15_-70.json` | 1,004 | 1,004 B | JSON | نص |
| `-15_-75.json` | 5,237 | 5.1 KB | JSON | نص |
| `-15_-80.json` | 4,771 | 4.7 KB | JSON | نص |
| `-15_105.json` | 67 | 67 B | JSON | نص |
| `-15_125.json` | 57 | 57 B | JSON | نص |
| `-15_130.json` | 2,779 | 2.7 KB | JSON | نص |
| `-15_135.json` | 165 | 165 B | JSON | نص |
| `-15_140.json` | 265 | 265 B | JSON | نص |
| `-15_165.json` | 55 | 55 B | JSON | نص |
| `-15_20.json` | 254 | 254 B | JSON | نص |
| `-15_25.json` | 350 | 350 B | JSON | نص |
| `-15_30.json` | 404 | 404 B | JSON | نص |
| `-15_35.json` | 157 | 157 B | JSON | نص |
| `-15_40.json` | 4,014 | 3.9 KB | JSON | نص |
| `-15_45.json` | 109 | 109 B | JSON | نص |
| `-20_-10.json` | 59 | 59 B | JSON | نص |
| `-20_-155.json` | 161 | 161 B | JSON | نص |
| `-20_-175.json` | 109 | 109 B | JSON | نص |
| `-20_-40.json` | 61 | 61 B | JSON | نص |
| `-20_-45.json` | 772 | 772 B | JSON | نص |
| `-20_-50.json` | 179 | 179 B | JSON | نص |
| `-20_-60.json` | 120 | 120 B | JSON | نص |
| `-20_-65.json` | 2,812 | 2.7 KB | JSON | نص |
| `-20_-70.json` | 3,054 | 3.0 KB | JSON | نص |
| `-20_-75.json` | 1,917 | 1.9 KB | JSON | نص |
| `-20_10.json` | 247 | 247 B | JSON | نص |
| `-20_120.json` | 320 | 320 B | JSON | نص |
| `-20_125.json` | 170 | 170 B | JSON | نص |
| `-20_130.json` | 63 | 63 B | JSON | نص |
| `-20_135.json` | 218 | 218 B | JSON | نص |
| `-20_140.json` | 113 | 113 B | JSON | نص |
| `-20_145.json` | 5,732 | 5.6 KB | JSON | نص |
| `-20_15.json` | 491 | 491 B | JSON | نص |
| `-20_165.json` | 256 | 256 B | JSON | نص |
| `-20_175.json` | 293 | 293 B | JSON | نص |
| `-20_20.json` | 347 | 347 B | JSON | نص |
| `-20_25.json` | 352 | 352 B | JSON | نص |
| `-20_30.json` | 255 | 255 B | JSON | نص |
| `-20_35.json` | 106 | 106 B | JSON | نص |
| `-20_55.json` | 65 | 65 B | JSON | نص |
| `-20_60.json` | 123 | 123 B | JSON | نص |
| `-25_-160.json` | 59 | 59 B | JSON | نص |
| `-25_-175.json` | 61 | 61 B | JSON | نص |
| `-25_-180.json` | 108 | 108 B | JSON | نص |
| `-25_-45.json` | 630 | 630 B | JSON | نص |
| `-25_-50.json` | 1,238 | 1.2 KB | JSON | نص |
| `-25_-55.json` | 373 | 373 B | JSON | نص |
| `-25_-60.json` | 732 | 732 B | JSON | نص |
| `-25_-65.json` | 872 | 872 B | JSON | نص |
| `-25_-70.json` | 1,041 | 1.0 KB | JSON | نص |
| `-25_-75.json` | 59 | 59 B | JSON | نص |
| `-25_10.json` | 203 | 203 B | JSON | نص |
| `-25_110.json` | 213 | 213 B | JSON | نص |
| `-25_115.json` | 678 | 678 B | JSON | نص |
| `-25_120.json` | 63 | 63 B | JSON | نص |
| `-25_130.json` | 419 | 419 B | JSON | نص |
| `-25_135.json` | 416 | 416 B | JSON | نص |
| `-25_140.json` | 161 | 161 B | JSON | نص |
| `-25_145.json` | 2,612 | 2.6 KB | JSON | نص |
| `-25_15.json` | 709 | 709 B | JSON | نص |
| `-25_150.json` | 3,721 | 3.6 KB | JSON | نص |
| `-25_20.json` | 203 | 203 B | JSON | نص |
| `-25_25.json` | 787 | 787 B | JSON | نص |
| `-25_30.json` | 257 | 257 B | JSON | نص |
| `-25_55.json` | 773 | 773 B | JSON | نص |
| `-30_-110.json` | 62 | 62 B | JSON | نص |
| `-30_-55.json` | 1,531 | 1.5 KB | JSON | نص |
| `-30_-60.json` | 3,382 | 3.3 KB | JSON | نص |
| `-30_-65.json` | 2,532 | 2.5 KB | JSON | نص |
| `-30_-70.json` | 2,303 | 2.2 KB | JSON | نص |
| `-30_-75.json` | 317 | 317 B | JSON | نص |
| `-30_110.json` | 1,041 | 1.0 KB | JSON | نص |
| `-30_130.json` | 63 | 63 B | JSON | نص |
| `-30_135.json` | 75 | 75 B | JSON | نص |
| `-30_145.json` | 407 | 407 B | JSON | نص |
| `-30_15.json` | 293 | 293 B | JSON | نص |
| `-30_150.json` | 31,602 | 30.9 KB | JSON | نص |
| `-30_20.json` | 101 | 101 B | JSON | نص |
| `-30_25.json` | 669 | 669 B | JSON | نص |
| `-30_30.json` | 400 | 400 B | JSON | نص |
| `-35_-55.json` | 1,997 | 2.0 KB | JSON | نص |
| `-35_-60.json` | 8,107 | 7.9 KB | JSON | نص |
| `-35_-65.json` | 5,081 | 5.0 KB | JSON | نص |
| `-35_-70.json` | 632 | 632 B | JSON | نص |
| `-35_-75.json` | 1,615 | 1.6 KB | JSON | نص |
| `-35_115.json` | 18,052 | 17.6 KB | JSON | نص |
| `-35_120.json` | 852 | 852 B | JSON | نص |
| `-35_130.json` | 108 | 108 B | JSON | نص |
| `-35_135.json` | 16,346 | 16.0 KB | JSON | نص |
| `-35_140.json` | 842 | 842 B | JSON | نص |
| `-35_145.json` | 2,996 | 2.9 KB | JSON | نص |
| `-35_15.json` | 1,597 | 1.6 KB | JSON | نص |
| `-35_150.json` | 49,700 | 48.5 KB | JSON | نص |
| `-35_170.json` | 63 | 63 B | JSON | نص |
| `-35_20.json` | 362 | 362 B | JSON | نص |
| `-35_25.json` | 56 | 56 B | JSON | نص |
| `-40_-60.json` | 596 | 596 B | JSON | نص |
| `-40_-65.json` | 1,796 | 1.8 KB | JSON | نص |
| `-40_-70.json` | 586 | 586 B | JSON | نص |
| `-40_-75.json` | 2,118 | 2.1 KB | JSON | نص |
| `-40_115.json` | 473 | 473 B | JSON | نص |
| `-40_135.json` | 4,772 | 4.7 KB | JSON | نص |
| `-40_140.json` | 14,874 | 14.5 KB | JSON | نص |
| `-40_145.json` | 23,166 | 22.6 KB | JSON | نص |
| `-40_150.json` | 1,474 | 1.4 KB | JSON | نص |
| `-40_170.json` | 2,543 | 2.5 KB | JSON | نص |
| `-40_175.json` | 2,600 | 2.5 KB | JSON | نص |
| `-45_-65.json` | 63 | 63 B | JSON | نص |
| `-45_-70.json` | 390 | 390 B | JSON | نص |
| `-45_-75.json` | 1,188 | 1.2 KB | JSON | نص |
| `-45_145.json` | 6,622 | 6.5 KB | JSON | نص |
| `-45_165.json` | 217 | 217 B | JSON | نص |
| `-45_170.json` | 2,144 | 2.1 KB | JSON | نص |
| `-45_175.json` | 854 | 854 B | JSON | نص |
| `-50_-70.json` | 78 | 78 B | JSON | نص |
| `-50_-75.json` | 547 | 547 B | JSON | نص |
| `-50_165.json` | 604 | 604 B | JSON | نص |
| `-50_170.json` | 366 | 366 B | JSON | نص |
| `-55_-60.json` | 57 | 57 B | JSON | نص |
| `-55_-70.json` | 173 | 173 B | JSON | نص |
| `-55_-75.json` | 111 | 111 B | JSON | نص |
| `-5_-40.json` | 66 | 66 B | JSON | نص |
| `-5_-50.json` | 57 | 57 B | JSON | نص |
| `-5_-60.json` | 63 | 63 B | JSON | نص |
| `-5_-70.json` | 126 | 126 B | JSON | نص |
| `-5_-75.json` | 386 | 386 B | JSON | نص |
| `-5_-80.json` | 2,763 | 2.7 KB | JSON | نص |
| `-5_-85.json` | 1,308 | 1.3 KB | JSON | نص |
| `-5_-90.json` | 74 | 74 B | JSON | نص |
| `-5_-95.json` | 121 | 121 B | JSON | نص |
| `-5_10.json` | 983 | 983 B | JSON | نص |
| `-5_100.json` | 212 | 212 B | JSON | نص |
| `-5_120.json` | 112 | 112 B | JSON | نص |
| `-5_125.json` | 63 | 63 B | JSON | نص |
| `-5_140.json` | 57 | 57 B | JSON | نص |
| `-5_15.json` | 107 | 107 B | JSON | نص |
| `-5_150.json` | 57 | 57 B | JSON | نص |
| `-5_25.json` | 869 | 869 B | JSON | نص |
| `-5_30.json` | 1,054 | 1.0 KB | JSON | نص |
| `-5_35.json` | 949 | 949 B | JSON | نص |
| `-5_40.json` | 94 | 94 B | JSON | نص |
| `-5_5.json` | 116 | 116 B | JSON | نص |
| `0_-10.json` | 108 | 108 B | JSON | نص |
| `0_-160.json` | 107 | 107 B | JSON | نص |
| `0_-55.json` | 301 | 301 B | JSON | نص |
| `0_-60.json` | 150 | 150 B | JSON | نص |
| `0_-65.json` | 157 | 157 B | JSON | نص |
| `0_-70.json` | 76 | 76 B | JSON | نص |
| `0_-75.json` | 108 | 108 B | JSON | نص |
| `0_-80.json` | 587 | 587 B | JSON | نص |
| `0_-85.json` | 57 | 57 B | JSON | نص |
| `0_10.json` | 714 | 714 B | JSON | نص |
| `0_100.json` | 315 | 315 B | JSON | نص |
| `0_110.json` | 6,568 | 6.4 KB | JSON | نص |
| `0_115.json` | 726 | 726 B | JSON | نص |
| `0_125.json` | 58 | 58 B | JSON | نص |
| `0_15.json` | 469 | 469 B | JSON | نص |
| `0_170.json` | 340 | 340 B | JSON | نص |
| `0_20.json` | 101 | 101 B | JSON | نص |
| `0_30.json` | 617 | 617 B | JSON | نص |
| `0_35.json` | 151 | 151 B | JSON | نص |
| `0_40.json` | 149 | 149 B | JSON | نص |
| `0_5.json` | 525 | 525 B | JSON | نص |
| `0_70.json` | 156 | 156 B | JSON | نص |
| `0_95.json` | 109 | 109 B | JSON | نص |
| `10_-10.json` | 396 | 396 B | JSON | نص |
| `10_-15.json` | 1,305 | 1.3 KB | JSON | نص |
| `10_-20.json` | 1,334 | 1.3 KB | JSON | نص |
| `10_-25.json` | 218 | 218 B | JSON | نص |
| `10_-5.json` | 662 | 662 B | JSON | نص |
| `10_-60.json` | 210 | 210 B | JSON | نص |
| `10_-65.json` | 1,904 | 1.9 KB | JSON | نص |
| `10_-70.json` | 732 | 732 B | JSON | نص |
| `10_-75.json` | 264 | 264 B | JSON | نص |
| `10_-80.json` | 66 | 66 B | JSON | نص |
| `10_-85.json` | 1,360 | 1.3 KB | JSON | نص |
| `10_-90.json` | 28,194 | 27.5 KB | JSON | نص |
| `10_-95.json` | 732 | 732 B | JSON | نص |
| `10_0.json` | 21,702 | 21.2 KB | JSON | نص |
| `10_10.json` | 1,410 | 1.4 KB | JSON | نص |
| `10_100.json` | 1,501 | 1.5 KB | JSON | نص |
| `10_105.json` | 113 | 113 B | JSON | نص |
| `10_115.json` | 1,997 | 2.0 KB | JSON | نص |
| `10_120.json` | 26,633 | 26.0 KB | JSON | نص |
| `10_125.json` | 1,501 | 1.5 KB | JSON | نص |
| `10_140.json` | 916 | 916 B | JSON | نص |
| `10_15.json` | 101 | 101 B | JSON | نص |
| `10_20.json` | 98 | 98 B | JSON | نص |
| `10_35.json` | 617 | 617 B | JSON | نص |
| `10_40.json` | 46,821 | 45.7 KB | JSON | نص |
| `10_45.json` | 2,607 | 2.5 KB | JSON | نص |
| `10_5.json` | 18,892 | 18.4 KB | JSON | نص |
| `10_50.json` | 107 | 107 B | JSON | نص |
| `10_70.json` | 102 | 102 B | JSON | نص |
| `10_75.json` | 140,075 | 136.8 KB | JSON | نص |
| `10_80.json` | 8,647 | 8.4 KB | JSON | نص |
| `10_90.json` | 59 | 59 B | JSON | نص |
| `10_95.json` | 221 | 221 B | JSON | نص |
| `15_-100.json` | 211,897 | 206.9 KB | JSON | نص |
| `15_-105.json` | 42,266 | 41.3 KB | JSON | نص |
| `15_-110.json` | 299 | 299 B | JSON | نص |
| `15_-15.json` | 377 | 377 B | JSON | نص |
| `15_-155.json` | 295 | 295 B | JSON | نص |
| `15_-160.json` | 1,294 | 1.3 KB | JSON | نص |
| `15_-25.json` | 920 | 920 B | JSON | نص |
| `15_-30.json` | 164 | 164 B | JSON | نص |
| `15_-5.json` | 55 | 55 B | JSON | نص |
| `15_-65.json` | 1,159 | 1.1 KB | JSON | نص |
| `15_-70.json` | 11,204 | 10.9 KB | JSON | نص |
| `15_-75.json` | 59 | 59 B | JSON | نص |
| `15_-80.json` | 518 | 518 B | JSON | نص |
| `15_-85.json` | 310 | 310 B | JSON | نص |
| `15_-90.json` | 10,524 | 10.3 KB | JSON | نص |
| `15_-95.json` | 43,389 | 42.4 KB | JSON | نص |
| `15_0.json` | 1,138 | 1.1 KB | JSON | نص |
| `15_10.json` | 55 | 55 B | JSON | نص |
| `15_100.json` | 740 | 740 B | JSON | نص |
| `15_105.json` | 1,075 | 1.0 KB | JSON | نص |
| `15_110.json` | 1,064 | 1.0 KB | JSON | نص |
| `15_115.json` | 2,132 | 2.1 KB | JSON | نص |
| `15_120.json` | 5,180 | 5.1 KB | JSON | نص |
| `15_145.json` | 53 | 53 B | JSON | نص |
| `15_35.json` | 379 | 379 B | JSON | نص |
| `15_40.json` | 30,969 | 30.2 KB | JSON | نص |
| `15_45.json` | 1,466 | 1.4 KB | JSON | نص |
| `15_5.json` | 2,018 | 2.0 KB | JSON | نص |
| `15_50.json` | 744 | 744 B | JSON | نص |
| `15_55.json` | 56 | 56 B | JSON | نص |
| `15_70.json` | 688 | 688 B | JSON | نص |
| `15_75.json` | 111,902 | 109.3 KB | JSON | نص |
| `15_80.json` | 249,132 | 243.3 KB | JSON | نص |
| `15_95.json` | 520 | 520 B | JSON | نص |
| `20_-100.json` | 49,181 | 48.0 KB | JSON | نص |
| `20_-105.json` | 68,952 | 67.3 KB | JSON | نص |
| `20_-110.json` | 10,600 | 10.4 KB | JSON | نص |
| `20_-115.json` | 469 | 469 B | JSON | نص |
| `20_-15.json` | 322 | 322 B | JSON | نص |
| `20_-160.json` | 4,131 | 4.0 KB | JSON | نص |
| `20_-20.json` | 206 | 206 B | JSON | نص |
| `20_-5.json` | 60 | 60 B | JSON | نص |
| `20_-75.json` | 252 | 252 B | JSON | نص |
| `20_-80.json` | 824 | 824 B | JSON | نص |
| `20_-85.json` | 543 | 543 B | JSON | نص |
| `20_-90.json` | 11,018 | 10.8 KB | JSON | نص |
| `20_-95.json` | 1,448 | 1.4 KB | JSON | نص |
| `20_0.json` | 62 | 62 B | JSON | نص |
| `20_10.json` | 54 | 54 B | JSON | نص |
| `20_100.json` | 2,945 | 2.9 KB | JSON | نص |
| `20_105.json` | 294 | 294 B | JSON | نص |
| `20_110.json` | 4,707 | 4.6 KB | JSON | نص |
| `20_115.json` | 7,167 | 7.0 KB | JSON | نص |
| `20_120.json` | 272,242 | 265.9 KB | JSON | نص |
| `20_15.json` | 55 | 55 B | JSON | نص |
| `20_30.json` | 163 | 163 B | JSON | نص |
| `20_35.json` | 260 | 260 B | JSON | نص |
| `20_40.json` | 213 | 213 B | JSON | نص |
| `20_45.json` | 148 | 148 B | JSON | نص |
| `20_5.json` | 57 | 57 B | JSON | نص |
| `20_55.json` | 111 | 111 B | JSON | نص |
| `20_65.json` | 153 | 153 B | JSON | نص |
| `20_70.json` | 773 | 773 B | JSON | نص |
| `20_75.json` | 513 | 513 B | JSON | نص |
| `20_80.json` | 299 | 299 B | JSON | نص |
| `20_85.json` | 721,069 | 704.2 KB | JSON | نص |
| `20_90.json` | 1,177 | 1.1 KB | JSON | نص |
| `20_95.json` | 1,124 | 1.1 KB | JSON | نص |
| `25_-10.json` | 3,688 | 3.6 KB | JSON | نص |
| `25_-100.json` | 14,103 | 13.8 KB | JSON | نص |
| `25_-105.json` | 9,801 | 9.6 KB | JSON | نص |
| `25_-110.json` | 14,343 | 14.0 KB | JSON | نص |
| `25_-115.json` | 2,978 | 2.9 KB | JSON | نص |
| `25_-120.json` | 60 | 60 B | JSON | نص |
| `25_-15.json` | 2,418 | 2.4 KB | JSON | نص |
| `25_-20.json` | 3,337 | 3.3 KB | JSON | نص |
| `25_-5.json` | 815 | 815 B | JSON | نص |
| `25_-80.json` | 286 | 286 B | JSON | نص |
| `25_-85.json` | 29,837 | 29.1 KB | JSON | نص |
| `25_-90.json` | 460 | 460 B | JSON | نص |
| `25_-95.json` | 6,061 | 5.9 KB | JSON | نص |
| `25_0.json` | 607 | 607 B | JSON | نص |
| `25_10.json` | 65 | 65 B | JSON | نص |
| `25_100.json` | 2,927 | 2.9 KB | JSON | نص |
| `25_105.json` | 10,303 | 10.1 KB | JSON | نص |
| `25_110.json` | 1,631 | 1.6 KB | JSON | نص |
| `25_115.json` | 2,418 | 2.4 KB | JSON | نص |
| `25_120.json` | 72,969 | 71.3 KB | JSON | نص |
| `25_125.json` | 1,146 | 1.1 KB | JSON | نص |
| `25_130.json` | 68 | 68 B | JSON | نص |
| `25_140.json` | 69 | 69 B | JSON | نص |
| `25_25.json` | 721 | 721 B | JSON | نص |
| `25_30.json` | 2,143 | 2.1 KB | JSON | نص |
| `25_35.json` | 162 | 162 B | JSON | نص |
| `25_40.json` | 597 | 597 B | JSON | نص |
| `25_45.json` | 715 | 715 B | JSON | نص |
| `25_50.json` | 12,049 | 11.8 KB | JSON | نص |
| `25_55.json` | 8,577 | 8.4 KB | JSON | نص |
| `25_60.json` | 2,688 | 2.6 KB | JSON | نص |
| `25_65.json` | 332 | 332 B | JSON | نص |
| `25_70.json` | 1,442 | 1.4 KB | JSON | نص |
| `25_75.json` | 2,922 | 2.9 KB | JSON | نص |
| `25_80.json` | 12,982 | 12.7 KB | JSON | نص |
| `25_85.json` | 197,254 | 192.6 KB | JSON | نص |
| `25_90.json` | 332 | 332 B | JSON | نص |
| `25_95.json` | 1,091 | 1.1 KB | JSON | نص |
| `30_-10.json` | 31,381 | 30.6 KB | JSON | نص |
| `30_-100.json` | 19,804 | 19.3 KB | JSON | نص |
| `30_-105.json` | 3,877 | 3.8 KB | JSON | نص |
| `30_-110.json` | 5,645 | 5.5 KB | JSON | نص |
| `30_-115.json` | 7,085 | 6.9 KB | JSON | نص |
| `30_-120.json` | 15,345 | 15.0 KB | JSON | نص |
| `30_-125.json` | 427 | 427 B | JSON | نص |
| `30_-20.json` | 172 | 172 B | JSON | نص |
| `30_-5.json` | 9,812 | 9.6 KB | JSON | نص |
| `30_-65.json` | 58 | 58 B | JSON | نص |
| `30_-80.json` | 5,396 | 5.3 KB | JSON | نص |
| `30_-85.json` | 23,793 | 23.2 KB | JSON | نص |
| `30_-90.json` | 22,167 | 21.6 KB | JSON | نص |
| `30_-95.json` | 17,800 | 17.4 KB | JSON | نص |
| `30_10.json` | 249 | 249 B | JSON | نص |
| `30_100.json` | 4,612 | 4.5 KB | JSON | نص |
| `30_105.json` | 17,556 | 17.1 KB | JSON | نص |
| `30_110.json` | 1,124 | 1.1 KB | JSON | نص |
| `30_120.json` | 329 | 329 B | JSON | نص |
| `30_125.json` | 1,847 | 1.8 KB | JSON | نص |
| `30_130.json` | 19,718 | 19.3 KB | JSON | نص |
| `30_135.json` | 4,022 | 3.9 KB | JSON | نص |
| `30_15.json` | 151 | 151 B | JSON | نص |
| `30_25.json` | 217 | 217 B | JSON | نص |
| `30_30.json` | 16,910 | 16.5 KB | JSON | نص |
| `30_35.json` | 25,089 | 24.5 KB | JSON | نص |
| `30_40.json` | 487 | 487 B | JSON | نص |
| `30_45.json` | 15,413 | 15.1 KB | JSON | نص |
| `30_50.json` | 17,305 | 16.9 KB | JSON | نص |
| `30_55.json` | 5,075 | 5.0 KB | JSON | نص |
| `30_60.json` | 2,030 | 2.0 KB | JSON | نص |
| `30_65.json` | 57 | 57 B | JSON | نص |
| `30_70.json` | 4,825 | 4.7 KB | JSON | نص |
| `30_75.json` | 4,140 | 4.0 KB | JSON | نص |
| `30_90.json` | 63 | 63 B | JSON | نص |
| `30_95.json` | 653 | 653 B | JSON | نص |
| `35_-10.json` | 19,043 | 18.6 KB | JSON | نص |
| `35_-100.json` | 20,243 | 19.8 KB | JSON | نص |
| `35_-105.json` | 7,580 | 7.4 KB | JSON | نص |
| `35_-110.json` | 9,505 | 9.3 KB | JSON | نص |
| `35_-115.json` | 4,128 | 4.0 KB | JSON | نص |
| `35_-120.json` | 6,617 | 6.5 KB | JSON | نص |
| `35_-125.json` | 19,891 | 19.4 KB | JSON | نص |
| `35_-30.json` | 302 | 302 B | JSON | نص |
| `35_-5.json` | 50,218 | 49.0 KB | JSON | نص |
| `35_-75.json` | 4,929 | 4.8 KB | JSON | نص |
| `35_-80.json` | 58,829 | 57.5 KB | JSON | نص |
| `35_-85.json` | 63,051 | 61.6 KB | JSON | نص |
| `35_-90.json` | 60,412 | 59.0 KB | JSON | نص |
| `35_-95.json` | 55,701 | 54.4 KB | JSON | نص |
| `35_0.json` | 8,601 | 8.4 KB | JSON | نص |
| `35_10.json` | 4,805 | 4.7 KB | JSON | نص |
| `35_100.json` | 8,261 | 8.1 KB | JSON | نص |
| `35_105.json` | 10,198 | 10.0 KB | JSON | نص |
| `35_110.json` | 15,047 | 14.7 KB | JSON | نص |
| `35_115.json` | 906 | 906 B | JSON | نص |
| `35_125.json` | 987 | 987 B | JSON | نص |
| `35_130.json` | 1,123 | 1.1 KB | JSON | نص |
| `35_135.json` | 14,042 | 13.7 KB | JSON | نص |
| `35_140.json` | 6,664 | 6.5 KB | JSON | نص |
| `35_15.json` | 1,664 | 1.6 KB | JSON | نص |
| `35_20.json` | 26,341 | 25.7 KB | JSON | نص |
| `35_25.json` | 68,769 | 67.2 KB | JSON | نص |
| `35_30.json` | 63,640 | 62.1 KB | JSON | نص |
| `35_35.json` | 66,237 | 64.7 KB | JSON | نص |
| `35_40.json` | 40,907 | 39.9 KB | JSON | نص |
| `35_45.json` | 35,861 | 35.0 KB | JSON | نص |
| `35_5.json` | 1,764 | 1.7 KB | JSON | نص |
| `35_50.json` | 20,507 | 20.0 KB | JSON | نص |
| `35_55.json` | 13,039 | 12.7 KB | JSON | نص |
| `35_60.json` | 2,935 | 2.9 KB | JSON | نص |
| `35_65.json` | 5,629 | 5.5 KB | JSON | نص |
| `35_70.json` | 1,343 | 1.3 KB | JSON | نص |
| `35_75.json` | 1,162 | 1.1 KB | JSON | نص |
| `35_80.json` | 264 | 264 B | JSON | نص |
| `35_85.json` | 403 | 403 B | JSON | نص |
| `35_90.json` | 280 | 280 B | JSON | نص |
| `35_95.json` | 1,872 | 1.8 KB | JSON | نص |
| `40_-10.json` | 10,293 | 10.1 KB | JSON | نص |
| `40_-100.json` | 14,300 | 14.0 KB | JSON | نص |
| `40_-105.json` | 3,924 | 3.8 KB | JSON | نص |
| `40_-110.json` | 2,308 | 2.3 KB | JSON | نص |
| `40_-115.json` | 6,343 | 6.2 KB | JSON | نص |
| `40_-120.json` | 1,623 | 1.6 KB | JSON | نص |
| `40_-125.json` | 7,317 | 7.1 KB | JSON | نص |
| `40_-5.json` | 30,832 | 30.1 KB | JSON | نص |
| `40_-65.json` | 157 | 157 B | JSON | نص |
| `40_-70.json` | 7,194 | 7.0 KB | JSON | نص |
| `40_-75.json` | 100,143 | 97.8 KB | JSON | نص |
| `40_-80.json` | 97,199 | 94.9 KB | JSON | نص |
| `40_-85.json` | 103,183 | 100.8 KB | JSON | نص |
| `40_-90.json` | 107,185 | 104.7 KB | JSON | نص |
| `40_-95.json` | 52,726 | 51.5 KB | JSON | نص |
| `40_0.json` | 35,022 | 34.2 KB | JSON | نص |
| `40_10.json` | 13,038 | 12.7 KB | JSON | نص |
| `40_100.json` | 59 | 59 B | JSON | نص |
| `40_105.json` | 111 | 111 B | JSON | نص |
| `40_110.json` | 1,452 | 1.4 KB | JSON | نص |
| `40_115.json` | 3,873 | 3.8 KB | JSON | نص |
| `40_120.json` | 70 | 70 B | JSON | نص |
| `40_130.json` | 4,994 | 4.9 KB | JSON | نص |
| `40_135.json` | 664 | 664 B | JSON | نص |
| `40_140.json` | 7,759 | 7.6 KB | JSON | نص |
| `40_145.json` | 513 | 513 B | JSON | نص |
| `40_15.json` | 26,618 | 26.0 KB | JSON | نص |
| `40_20.json` | 67,542 | 66.0 KB | JSON | نص |
| `40_25.json` | 88,967 | 86.9 KB | JSON | نص |
| `40_30.json` | 26,168 | 25.6 KB | JSON | نص |
| `40_35.json` | 28,500 | 27.8 KB | JSON | نص |
| `40_40.json` | 77,345 | 75.5 KB | JSON | نص |
| `40_45.json` | 84,793 | 82.8 KB | JSON | نص |
| `40_5.json` | 4,760 | 4.6 KB | JSON | نص |
| `40_50.json` | 1,527 | 1.5 KB | JSON | نص |
| `40_55.json` | 501 | 501 B | JSON | نص |
| `40_60.json` | 1,077 | 1.1 KB | JSON | نص |
| `40_65.json` | 21,705 | 21.2 KB | JSON | نص |
| `40_70.json` | 11,636 | 11.4 KB | JSON | نص |
| `40_75.json` | 15,104 | 14.8 KB | JSON | نص |
| `40_80.json` | 4,221 | 4.1 KB | JSON | نص |
| `40_85.json` | 3,858 | 3.8 KB | JSON | نص |
| `40_90.json` | 1,271 | 1.2 KB | JSON | نص |
| `40_95.json` | 1,237 | 1.2 KB | JSON | نص |
| `45_-10.json` | 110 | 110 B | JSON | نص |
| `45_-100.json` | 6,230 | 6.1 KB | JSON | نص |
| `45_-105.json` | 1,980 | 1.9 KB | JSON | نص |
| `45_-110.json` | 1,205 | 1.2 KB | JSON | نص |
| `45_-115.json` | 4,137 | 4.0 KB | JSON | نص |
| `45_-120.json` | 5,163 | 5.0 KB | JSON | نص |
| `45_-125.json` | 19,045 | 18.6 KB | JSON | نص |
| `45_-130.json` | 63 | 63 B | JSON | نص |
| `45_-5.json` | 2,309 | 2.3 KB | JSON | نص |
| `45_-55.json` | 405 | 405 B | JSON | نص |
| `45_-60.json` | 339 | 339 B | JSON | نص |
| `45_-65.json` | 922 | 922 B | JSON | نص |
| `45_-70.json` | 5,333 | 5.2 KB | JSON | نص |
| `45_-75.json` | 23,967 | 23.4 KB | JSON | نص |
| `45_-80.json` | 3,517 | 3.4 KB | JSON | نص |
| `45_-85.json` | 3,303 | 3.2 KB | JSON | نص |
| `45_-90.json` | 8,416 | 8.2 KB | JSON | نص |
| `45_-95.json` | 19,276 | 18.8 KB | JSON | نص |
| `45_0.json` | 1,151 | 1.1 KB | JSON | نص |
| `45_10.json` | 104,257 | 101.8 KB | JSON | نص |
| `45_100.json` | 59 | 59 B | JSON | نص |
| `45_105.json` | 105 | 105 B | JSON | نص |
| `45_110.json` | 108 | 108 B | JSON | نص |
| `45_115.json` | 215 | 215 B | JSON | نص |
| `45_120.json` | 185 | 185 B | JSON | نص |
| `45_125.json` | 826 | 826 B | JSON | نص |
| `45_130.json` | 4,157 | 4.1 KB | JSON | نص |
| `45_135.json` | 2,419 | 2.4 KB | JSON | نص |
| `45_140.json` | 2,200 | 2.1 KB | JSON | نص |
| `45_145.json` | 244 | 244 B | JSON | نص |
| `45_15.json` | 135,226 | 132.1 KB | JSON | نص |
| `45_20.json` | 120,547 | 117.7 KB | JSON | نص |
| `45_25.json` | 115,447 | 112.7 KB | JSON | نص |
| `45_30.json` | 39,981 | 39.0 KB | JSON | نص |
| `45_35.json` | 35,692 | 34.9 KB | JSON | نص |
| `45_40.json` | 22,333 | 21.8 KB | JSON | نص |
| `45_45.json` | 11,422 | 11.2 KB | JSON | نص |
| `45_5.json` | 53,581 | 52.3 KB | JSON | نص |
| `45_50.json` | 3,991 | 3.9 KB | JSON | نص |
| `45_55.json` | 1,471 | 1.4 KB | JSON | نص |
| `45_60.json` | 2,372 | 2.3 KB | JSON | نص |
| `45_65.json` | 521 | 521 B | JSON | نص |
| `45_70.json` | 2,063 | 2.0 KB | JSON | نص |
| `45_75.json` | 2,415 | 2.4 KB | JSON | نص |
| `45_80.json` | 6,219 | 6.1 KB | JSON | نص |
| `45_85.json` | 2,099 | 2.0 KB | JSON | نص |
| `45_90.json` | 154 | 154 B | JSON | نص |
| `50_-10.json` | 11,835 | 11.6 KB | JSON | نص |
| `50_-100.json` | 297 | 297 B | JSON | نص |
| `50_-105.json` | 769 | 769 B | JSON | نص |
| `50_-110.json` | 682 | 682 B | JSON | نص |
| `50_-115.json` | 6,035 | 5.9 KB | JSON | نص |
| `50_-120.json` | 887 | 887 B | JSON | نص |
| `50_-125.json` | 268 | 268 B | JSON | نص |
| `50_-130.json` | 165 | 165 B | JSON | نص |
| `50_-135.json` | 67 | 67 B | JSON | نص |
| `50_-15.json` | 59 | 59 B | JSON | نص |
| `50_-170.json` | 105 | 105 B | JSON | نص |
| `50_-5.json` | 201,119 | 196.4 KB | JSON | نص |
| `50_-60.json` | 64 | 64 B | JSON | نص |
| `50_-65.json` | 133 | 133 B | JSON | نص |
| `50_-70.json` | 259 | 259 B | JSON | نص |
| `50_-75.json` | 61 | 61 B | JSON | نص |
| `50_-85.json` | 128 | 128 B | JSON | نص |
| `50_-95.json` | 110 | 110 B | JSON | نص |
| `50_0.json` | 56,365 | 55.0 KB | JSON | نص |
| `50_10.json` | 76,106 | 74.3 KB | JSON | نص |
| `50_100.json` | 6,411 | 6.3 KB | JSON | نص |
| `50_105.json` | 13,702 | 13.4 KB | JSON | نص |
| `50_110.json` | 4,384 | 4.3 KB | JSON | نص |
| `50_115.json` | 1,843 | 1.8 KB | JSON | نص |
| `50_120.json` | 531 | 531 B | JSON | نص |
| `50_125.json` | 3,503 | 3.4 KB | JSON | نص |
| `50_130.json` | 822 | 822 B | JSON | نص |
| `50_135.json` | 1,262 | 1.2 KB | JSON | نص |
| `50_140.json` | 795 | 795 B | JSON | نص |
| `50_15.json` | 91,183 | 89.0 KB | JSON | نص |
| `50_155.json` | 678 | 678 B | JSON | نص |
| `50_20.json` | 64,376 | 62.9 KB | JSON | نص |
| `50_25.json` | 24,126 | 23.6 KB | JSON | نص |
| `50_30.json` | 23,961 | 23.4 KB | JSON | نص |
| `50_35.json` | 44,451 | 43.4 KB | JSON | نص |
| `50_40.json` | 23,614 | 23.1 KB | JSON | نص |
| `50_45.json` | 20,931 | 20.4 KB | JSON | نص |
| `50_5.json` | 50,665 | 49.5 KB | JSON | نص |
| `50_50.json` | 14,075 | 13.7 KB | JSON | نص |
| `50_55.json` | 16,474 | 16.1 KB | JSON | نص |
| `50_60.json` | 9,270 | 9.1 KB | JSON | نص |
| `50_65.json` | 6,065 | 5.9 KB | JSON | نص |
| `50_70.json` | 7,329 | 7.2 KB | JSON | نص |
| `50_75.json` | 7,319 | 7.1 KB | JSON | نص |
| `50_80.json` | 25,330 | 24.7 KB | JSON | نص |
| `50_85.json` | 10,516 | 10.3 KB | JSON | نص |
| `50_90.json` | 5,152 | 5.0 KB | JSON | نص |
| `50_95.json` | 924 | 924 B | JSON | نص |
| `55_-10.json` | 1,592 | 1.6 KB | JSON | نص |
| `55_-100.json` | 60 | 60 B | JSON | نص |
| `55_-110.json` | 111 | 111 B | JSON | نص |
| `55_-115.json` | 323 | 323 B | JSON | نص |
| `55_-120.json` | 1,376 | 1.3 KB | JSON | نص |
| `55_-125.json` | 118 | 118 B | JSON | نص |
| `55_-135.json` | 257 | 257 B | JSON | نص |
| `55_-140.json` | 150 | 150 B | JSON | نص |
| `55_-155.json` | 370 | 370 B | JSON | نص |
| `55_-160.json` | 60 | 60 B | JSON | نص |
| `55_-5.json` | 25,609 | 25.0 KB | JSON | نص |
| `55_-65.json` | 56 | 56 B | JSON | نص |
| `55_10.json` | 23,998 | 23.4 KB | JSON | نص |
| `55_100.json` | 1,265 | 1.2 KB | JSON | نص |
| `55_105.json` | 599 | 599 B | JSON | نص |
| `55_110.json` | 1,183 | 1.2 KB | JSON | نص |
| `55_115.json` | 275 | 275 B | JSON | نص |
| `55_120.json` | 460 | 460 B | JSON | نص |
| `55_125.json` | 540 | 540 B | JSON | نص |
| `55_135.json` | 102 | 102 B | JSON | نص |
| `55_140.json` | 154 | 154 B | JSON | نص |
| `55_15.json` | 13,468 | 13.2 KB | JSON | نص |
| `55_150.json` | 191 | 191 B | JSON | نص |
| `55_155.json` | 321 | 321 B | JSON | نص |
| `55_160.json` | 252 | 252 B | JSON | نص |
| `55_165.json` | 78 | 78 B | JSON | نص |
| `55_20.json` | 10,864 | 10.6 KB | JSON | نص |
| `55_25.json` | 15,428 | 15.1 KB | JSON | نص |
| `55_30.json` | 14,625 | 14.3 KB | JSON | نص |
| `55_35.json` | 31,470 | 30.7 KB | JSON | نص |
| `55_40.json` | 20,134 | 19.7 KB | JSON | نص |
| `55_45.json` | 16,355 | 16.0 KB | JSON | نص |
| `55_5.json` | 4,846 | 4.7 KB | JSON | نص |
| `55_50.json` | 12,522 | 12.2 KB | JSON | نص |
| `55_55.json` | 12,192 | 11.9 KB | JSON | نص |
| `55_60.json` | 9,357 | 9.1 KB | JSON | نص |
| `55_65.json` | 5,215 | 5.1 KB | JSON | نص |
| `55_70.json` | 2,906 | 2.8 KB | JSON | نص |
| `55_75.json` | 1,049 | 1.0 KB | JSON | نص |
| `55_80.json` | 2,837 | 2.8 KB | JSON | نص |
| `55_85.json` | 3,752 | 3.7 KB | JSON | نص |
| `55_90.json` | 5,620 | 5.5 KB | JSON | نص |
| `55_95.json` | 2,309 | 2.3 KB | JSON | نص |
| `5_-10.json` | 4,118 | 4.0 KB | JSON | نص |
| `5_-15.json` | 300 | 300 B | JSON | نص |
| `5_-5.json` | 4,988 | 4.9 KB | JSON | نص |
| `5_-55.json` | 288 | 288 B | JSON | نص |
| `5_-60.json` | 699 | 699 B | JSON | نص |
| `5_-65.json` | 168 | 168 B | JSON | نص |
| `5_-70.json` | 557 | 557 B | JSON | نص |
| `5_-75.json` | 151 | 151 B | JSON | نص |
| `5_-80.json` | 212 | 212 B | JSON | نص |
| `5_-85.json` | 572 | 572 B | JSON | نص |
| `5_0.json` | 7,225 | 7.1 KB | JSON | نص |
| `5_10.json` | 143 | 143 B | JSON | نص |
| `5_100.json` | 111 | 111 B | JSON | نص |
| `5_115.json` | 2,863 | 2.8 KB | JSON | نص |
| `5_120.json` | 7,630 | 7.5 KB | JSON | نص |
| `5_125.json` | 1,409 | 1.4 KB | JSON | نص |
| `5_130.json` | 103 | 103 B | JSON | نص |
| `5_15.json` | 389 | 389 B | JSON | نص |
| `5_150.json` | 99 | 99 B | JSON | نص |
| `5_155.json` | 102 | 102 B | JSON | نص |
| `5_165.json` | 61 | 61 B | JSON | نص |
| `5_170.json` | 208 | 208 B | JSON | نص |
| `5_20.json` | 197 | 197 B | JSON | نص |
| `5_25.json` | 138 | 138 B | JSON | نص |
| `5_30.json` | 97 | 97 B | JSON | نص |
| `5_35.json` | 1,281 | 1.3 KB | JSON | نص |
| `5_40.json` | 943 | 943 B | JSON | نص |
| `5_45.json` | 149 | 149 B | JSON | نص |
| `5_5.json` | 307 | 307 B | JSON | نص |
| `5_70.json` | 158 | 158 B | JSON | نص |
| `5_75.json` | 491 | 491 B | JSON | نص |
| `5_80.json` | 110 | 110 B | JSON | نص |
| `5_90.json` | 170 | 170 B | JSON | نص |
| `5_95.json` | 437 | 437 B | JSON | نص |
| `60_-10.json` | 584 | 584 B | JSON | نص |
| `60_-100.json` | 61 | 61 B | JSON | نص |
| `60_-115.json` | 62 | 62 B | JSON | نص |
| `60_-120.json` | 114 | 114 B | JSON | نص |
| `60_-140.json` | 63 | 63 B | JSON | نص |
| `60_-145.json` | 56 | 56 B | JSON | نص |
| `60_-150.json` | 1,715 | 1.7 KB | JSON | نص |
| `60_-155.json` | 504 | 504 B | JSON | نص |
| `60_-165.json` | 57 | 57 B | JSON | نص |
| `60_-170.json` | 101 | 101 B | JSON | نص |
| `60_-175.json` | 64 | 64 B | JSON | نص |
| `60_-20.json` | 55 | 55 B | JSON | نص |
| `60_-25.json` | 914 | 914 B | JSON | نص |
| `60_-5.json` | 106 | 106 B | JSON | نص |
| `60_-50.json` | 200 | 200 B | JSON | نص |
| `60_-70.json` | 56 | 56 B | JSON | نص |
| `60_-80.json` | 59 | 59 B | JSON | نص |
| `60_-95.json` | 110 | 110 B | JSON | نص |
| `60_0.json` | 63 | 63 B | JSON | نص |
| `60_10.json` | 5,569 | 5.4 KB | JSON | نص |
| `60_100.json` | 103 | 103 B | JSON | نص |
| `60_105.json` | 63 | 63 B | JSON | نص |
| `60_110.json` | 257 | 257 B | JSON | نص |
| `60_115.json` | 539 | 539 B | JSON | نص |
| `60_120.json` | 1,319 | 1.3 KB | JSON | نص |
| `60_125.json` | 1,683 | 1.6 KB | JSON | نص |
| `60_130.json` | 1,477 | 1.4 KB | JSON | نص |
| `60_135.json` | 263 | 263 B | JSON | نص |
| `60_140.json` | 260 | 260 B | JSON | نص |
| `60_145.json` | 518 | 518 B | JSON | نص |
| `60_15.json` | 5,272 | 5.1 KB | JSON | نص |
| `60_150.json` | 486 | 486 B | JSON | نص |
| `60_155.json` | 154 | 154 B | JSON | نص |
| `60_165.json` | 155 | 155 B | JSON | نص |
| `60_170.json` | 59 | 59 B | JSON | نص |
| `60_175.json` | 241 | 241 B | JSON | نص |
| `60_20.json` | 9,603 | 9.4 KB | JSON | نص |
| `60_25.json` | 7,602 | 7.4 KB | JSON | نص |
| `60_30.json` | 10,366 | 10.1 KB | JSON | نص |
| `60_35.json` | 2,277 | 2.2 KB | JSON | نص |
| `60_40.json` | 3,552 | 3.5 KB | JSON | نص |
| `60_45.json` | 2,341 | 2.3 KB | JSON | نص |
| `60_5.json` | 4,794 | 4.7 KB | JSON | نص |
| `60_50.json` | 2,820 | 2.8 KB | JSON | نص |
| `60_55.json` | 1,052 | 1.0 KB | JSON | نص |
| `60_60.json` | 567 | 567 B | JSON | نص |
| `60_65.json` | 629 | 629 B | JSON | نص |
| `60_70.json` | 562 | 562 B | JSON | نص |
| `60_75.json` | 203 | 203 B | JSON | نص |
| `60_90.json` | 288 | 288 B | JSON | نص |
| `60_95.json` | 108 | 108 B | JSON | نص |
| `65_-110.json` | 65 | 65 B | JSON | نص |
| `65_-120.json` | 61 | 61 B | JSON | نص |
| `65_-135.json` | 58 | 58 B | JSON | نص |
| `65_-15.json` | 223 | 223 B | JSON | نص |
| `65_-165.json` | 59 | 59 B | JSON | نص |
| `65_-175.json` | 109 | 109 B | JSON | نص |
| `65_-180.json` | 115 | 115 B | JSON | نص |
| `65_-20.json` | 272 | 272 B | JSON | نص |
| `65_-25.json` | 122 | 122 B | JSON | نص |
| `65_-40.json` | 60 | 60 B | JSON | نص |
| `65_-55.json` | 249 | 249 B | JSON | نص |
| `65_-70.json` | 62 | 62 B | JSON | نص |
| `65_-85.json` | 59 | 59 B | JSON | نص |
| `65_-90.json` | 59 | 59 B | JSON | نص |
| `65_10.json` | 729 | 729 B | JSON | نص |
| `65_110.json` | 150 | 150 B | JSON | نص |
| `65_120.json` | 61 | 61 B | JSON | نص |
| `65_130.json` | 179 | 179 B | JSON | نص |
| `65_135.json` | 62 | 62 B | JSON | نص |
| `65_140.json` | 57 | 57 B | JSON | نص |
| `65_145.json` | 111 | 111 B | JSON | نص |
| `65_15.json` | 1,150 | 1.1 KB | JSON | نص |
| `65_150.json` | 177 | 177 B | JSON | نص |
| `65_160.json` | 58 | 58 B | JSON | نص |
| `65_165.json` | 230 | 230 B | JSON | نص |
| `65_170.json` | 261 | 261 B | JSON | نص |
| `65_175.json` | 89 | 89 B | JSON | نص |
| `65_20.json` | 1,515 | 1.5 KB | JSON | نص |
| `65_25.json` | 462 | 462 B | JSON | نص |
| `65_30.json` | 3,585 | 3.5 KB | JSON | نص |
| `65_35.json` | 253 | 253 B | JSON | نص |
| `65_40.json` | 287 | 287 B | JSON | نص |
| `65_50.json` | 822 | 822 B | JSON | نص |
| `65_55.json` | 446 | 446 B | JSON | نص |
| `65_60.json` | 610 | 610 B | JSON | نص |
| `65_65.json` | 231 | 231 B | JSON | نص |
| `65_70.json` | 531 | 531 B | JSON | نص |
| `65_75.json` | 299 | 299 B | JSON | نص |
| `65_80.json` | 62 | 62 B | JSON | نص |
| `65_85.json` | 205 | 205 B | JSON | نص |
| `70_-150.json` | 64 | 64 B | JSON | نص |
| `70_-160.json` | 60 | 60 B | JSON | نص |
| `70_-55.json` | 107 | 107 B | JSON | نص |
| `70_-60.json` | 60 | 60 B | JSON | نص |
| `70_-80.json` | 61 | 61 B | JSON | نص |
| `70_100.json` | 60 | 60 B | JSON | نص |
| `70_110.json` | 251 | 251 B | JSON | نص |
| `70_125.json` | 168 | 168 B | JSON | نص |
| `70_135.json` | 60 | 60 B | JSON | نص |
| `70_140.json` | 59 | 59 B | JSON | نص |
| `70_145.json` | 131 | 131 B | JSON | نص |
| `70_20.json` | 204 | 204 B | JSON | نص |
| `70_25.json` | 107 | 107 B | JSON | نص |
| `70_30.json` | 56 | 56 B | JSON | نص |
| `70_50.json` | 62 | 62 B | JSON | نص |
| `70_70.json` | 58 | 58 B | JSON | نص |
| `70_75.json` | 55 | 55 B | JSON | نص |
| `70_80.json` | 230 | 230 B | JSON | نص |
| `75_15.json` | 61 | 61 B | JSON | نص |
| `README.md` | 4,911 | 4.8 KB | Markdown | نص |
| `files.js` | 44,555 | 43.5 KB | JavaScript | نص |
| `index.json` | 8,843 | 8.6 KB | JSON | نص |

## `src/data/local_data/wof_neighborhoods/`
**المحتوى التراكمي:** 17,342,423 بايت (16.54 MB) — 223 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `0.json` | 143,369 | 140.0 KB | JSON | نص |
| `11.json` | 50,855 | 49.7 KB | JSON | نص |
| `12.json` | 40,889 | 39.9 KB | JSON | نص |
| `13110.json` | 4,952 | 4.8 KB | JSON | نص |
| `13111.json` | 110,500 | 107.9 KB | JSON | نص |
| `13113.json` | 161,119 | 157.3 KB | JSON | نص |
| `132.json` | 165,134 | 161.3 KB | JSON | نص |
| `200.json` | 24,631 | 24.1 KB | JSON | نص |
| `201.json` | 63,372 | 61.9 KB | JSON | نص |
| `2030.json` | 41,707 | 40.7 KB | JSON | نص |
| `20312.json` | 60,549 | 59.1 KB | JSON | نص |
| `203130.json` | 136,000 | 132.8 KB | JSON | نص |
| `203131.json` | 120,935 | 118.1 KB | JSON | نص |
| `203132.json` | 113,841 | 111.2 KB | JSON | نص |
| `203210.json` | 124,377 | 121.5 KB | JSON | نص |
| `203211.json` | 62,113 | 60.7 KB | JSON | نص |
| `20321201.json` | 60,346 | 58.9 KB | JSON | نص |
| `20321202.json` | 48,450 | 47.3 KB | JSON | نص |
| `20321203.json` | 198,387 | 193.7 KB | JSON | نص |
| `2032122.json` | 28,598 | 27.9 KB | JSON | نص |
| `20330.json` | 3,057 | 3.0 KB | JSON | نص |
| `20331.json` | 76,489 | 74.7 KB | JSON | نص |
| `20332.json` | 121,849 | 119.0 KB | JSON | نص |
| `20333.json` | 41,102 | 40.1 KB | JSON | نص |
| `21200.json` | 95,124 | 92.9 KB | JSON | نص |
| `21202.json` | 179,377 | 175.2 KB | JSON | نص |
| `212200.json` | 102,236 | 99.8 KB | JSON | نص |
| `212201.json` | 113,566 | 110.9 KB | JSON | نص |
| `212202.json` | 54,635 | 53.4 KB | JSON | نص |
| `212210.json` | 44,759 | 43.7 KB | JSON | نص |
| `212212.json` | 164,872 | 161.0 KB | JSON | نص |
| `212220.json` | 118,543 | 115.8 KB | JSON | نص |
| `212221.json` | 120,433 | 117.6 KB | JSON | نص |
| `212222.json` | 64,964 | 63.4 KB | JSON | نص |
| `212223.json` | 162,576 | 158.8 KB | JSON | نص |
| `2122300.json` | 6,844 | 6.7 KB | JSON | نص |
| `2122301.json` | 179,092 | 174.9 KB | JSON | نص |
| `2122303.json` | 43,536 | 42.5 KB | JSON | نص |
| `212231.json` | 13,606 | 13.3 KB | JSON | نص |
| `212232.json` | 315 | 315 B | JSON | نص |
| `212233.json` | 43,900 | 42.9 KB | JSON | نص |
| `213.json` | 106,119 | 103.6 KB | JSON | نص |
| `221010.json` | 116,386 | 113.7 KB | JSON | نص |
| `221012.json` | 110,992 | 108.4 KB | JSON | نص |
| `221031.json` | 85,492 | 83.5 KB | JSON | نص |
| `221033.json` | 115,687 | 113.0 KB | JSON | نص |
| `2211.json` | 92,247 | 90.1 KB | JSON | نص |
| `230010.json` | 171,544 | 167.5 KB | JSON | نص |
| `230011.json` | 35,281 | 34.5 KB | JSON | نص |
| `23111.json` | 158,501 | 154.8 KB | JSON | نص |
| `231130.json` | 17,819 | 17.4 KB | JSON | نص |
| `23113111.json` | 3,221 | 3.1 KB | JSON | نص |
| `23113112.json` | 27,784 | 27.1 KB | JSON | نص |
| `2311311310.json` | 8,176 | 8.0 KB | JSON | نص |
| `2311311311.json` | 86,629 | 84.6 KB | JSON | نص |
| `2311311312.json` | 10,242 | 10.0 KB | JSON | نص |
| `2311311313.json` | 95,668 | 93.4 KB | JSON | نص |
| `231131133.json` | 1,365 | 1.3 KB | JSON | نص |
| `2311312.json` | 15,764 | 15.4 KB | JSON | نص |
| `2311313.json` | 43,271 | 42.3 KB | JSON | نص |
| `231133.json` | 94,603 | 92.4 KB | JSON | نص |
| `300.json` | 54,946 | 53.7 KB | JSON | نص |
| `30112.json` | 191,446 | 187.0 KB | JSON | نص |
| `30113.json` | 51,113 | 49.9 KB | JSON | نص |
| `3013010.json` | 34,369 | 33.6 KB | JSON | نص |
| `3013011.json` | 103,118 | 100.7 KB | JSON | نص |
| `3013012.json` | 30,603 | 29.9 KB | JSON | نص |
| `3013013.json` | 193,437 | 188.9 KB | JSON | نص |
| `301303.json` | 25,502 | 24.9 KB | JSON | نص |
| `301310.json` | 190,132 | 185.7 KB | JSON | نص |
| `301312.json` | 35,847 | 35.0 KB | JSON | نص |
| `301320.json` | 119,073 | 116.3 KB | JSON | نص |
| `301321.json` | 169,420 | 165.4 KB | JSON | نص |
| `301322.json` | 39,168 | 38.2 KB | JSON | نص |
| `301323.json` | 35,952 | 35.1 KB | JSON | نص |
| `301330.json` | 61,520 | 60.1 KB | JSON | نص |
| `301331.json` | 11,624 | 11.4 KB | JSON | نص |
| `301332.json` | 62,616 | 61.1 KB | JSON | نص |
| `3013330.json` | 127,657 | 124.7 KB | JSON | نص |
| `3013332.json` | 61,028 | 59.6 KB | JSON | نص |
| `30133330.json` | 13,930 | 13.6 KB | JSON | نص |
| `30133332.json` | 183,833 | 179.5 KB | JSON | نص |
| `30133333.json` | 9,562 | 9.3 KB | JSON | نص |
| `3021.json` | 99,724 | 97.4 KB | JSON | نص |
| `3022.json` | 185,820 | 181.5 KB | JSON | نص |
| `30230.json` | 27,810 | 27.2 KB | JSON | نص |
| `302321.json` | 196,296 | 191.7 KB | JSON | نص |
| `302322.json` | 6,815 | 6.7 KB | JSON | نص |
| `303000.json` | 47,371 | 46.3 KB | JSON | نص |
| `303001.json` | 76,757 | 75.0 KB | JSON | نص |
| `303002.json` | 47,300 | 46.2 KB | JSON | نص |
| `303003.json` | 38,242 | 37.3 KB | JSON | نص |
| `30301.json` | 152,625 | 149.0 KB | JSON | نص |
| `30302.json` | 18,318 | 17.9 KB | JSON | نص |
| `303100.json` | 50,276 | 49.1 KB | JSON | نص |
| `303101.json` | 49,173 | 48.0 KB | JSON | نص |
| `303102.json` | 2,294 | 2.2 KB | JSON | نص |
| `303103.json` | 167,949 | 164.0 KB | JSON | نص |
| `303110.json` | 158,614 | 154.9 KB | JSON | نص |
| `3031110.json` | 70,627 | 69.0 KB | JSON | نص |
| `303111100.json` | 30,078 | 29.4 KB | JSON | نص |
| `303111101.json` | 158,021 | 154.3 KB | JSON | نص |
| `303111102.json` | 9,103 | 8.9 KB | JSON | نص |
| `303111103.json` | 38,230 | 37.3 KB | JSON | نص |
| `30311111.json` | 51,079 | 49.9 KB | JSON | نص |
| `30311112.json` | 54,322 | 53.0 KB | JSON | نص |
| `30311113.json` | 13,109 | 12.8 KB | JSON | نص |
| `3031112.json` | 195,433 | 190.9 KB | JSON | نص |
| `30311130.json` | 100,435 | 98.1 KB | JSON | نص |
| `30311131.json` | 22,711 | 22.2 KB | JSON | نص |
| `30311132.json` | 75,372 | 73.6 KB | JSON | نص |
| `30311133.json` | 4,864 | 4.8 KB | JSON | نص |
| `3031120.json` | 60,360 | 58.9 KB | JSON | نص |
| `30311210.json` | 184,293 | 180.0 KB | JSON | نص |
| `30311211.json` | 155,089 | 151.5 KB | JSON | نص |
| `30311212.json` | 121,297 | 118.5 KB | JSON | نص |
| `303112130.json` | 66,812 | 65.2 KB | JSON | نص |
| `303112131.json` | 59,568 | 58.2 KB | JSON | نص |
| `303112132.json` | 70,708 | 69.1 KB | JSON | نص |
| `303112133.json` | 67,150 | 65.6 KB | JSON | نص |
| `3031122.json` | 68,643 | 67.0 KB | JSON | نص |
| `30311230.json` | 50,284 | 49.1 KB | JSON | نص |
| `30311231.json` | 178,149 | 174.0 KB | JSON | نص |
| `30311232.json` | 10,038 | 9.8 KB | JSON | نص |
| `30311233.json` | 4,210 | 4.1 KB | JSON | نص |
| `30311300.json` | 147,171 | 143.7 KB | JSON | نص |
| `30311301.json` | 160,087 | 156.3 KB | JSON | نص |
| `303113020.json` | 108,756 | 106.2 KB | JSON | نص |
| `303113021.json` | 29,242 | 28.6 KB | JSON | نص |
| `303113022.json` | 74,816 | 73.1 KB | JSON | نص |
| `303113023.json` | 29,953 | 29.3 KB | JSON | نص |
| `30311303.json` | 127,241 | 124.3 KB | JSON | نص |
| `30311310.json` | 175,312 | 171.2 KB | JSON | نص |
| `30311311.json` | 12,527 | 12.2 KB | JSON | نص |
| `30311312.json` | 96,008 | 93.8 KB | JSON | نص |
| `30311313.json` | 61,610 | 60.2 KB | JSON | نص |
| `3031132.json` | 52,433 | 51.2 KB | JSON | نص |
| `3031133.json` | 7,810 | 7.6 KB | JSON | نص |
| `303120.json` | 293 | 293 B | JSON | نص |
| `3031210.json` | 6,498 | 6.3 KB | JSON | نص |
| `3031211.json` | 184,550 | 180.2 KB | JSON | نص |
| `3031212.json` | 8,637 | 8.4 KB | JSON | نص |
| `3031213.json` | 96,986 | 94.7 KB | JSON | نص |
| `303122.json` | 49,972 | 48.8 KB | JSON | نص |
| `303123.json` | 73,049 | 71.3 KB | JSON | نص |
| `30313.json` | 57,979 | 56.6 KB | JSON | نص |
| `3033.json` | 13,223 | 12.9 KB | JSON | نص |
| `310.json` | 176,993 | 172.8 KB | JSON | نص |
| `312000.json` | 112,297 | 109.7 KB | JSON | نص |
| `31200200.json` | 5,780 | 5.6 KB | JSON | نص |
| `31200201.json` | 2,448 | 2.4 KB | JSON | نص |
| `312002020.json` | 41,603 | 40.6 KB | JSON | نص |
| `312002021.json` | 83,410 | 81.5 KB | JSON | نص |
| `312002022.json` | 10,551 | 10.3 KB | JSON | نص |
| `312002023.json` | 75,017 | 73.3 KB | JSON | نص |
| `312002030.json` | 48,174 | 47.0 KB | JSON | نص |
| `312002031.json` | 49,223 | 48.1 KB | JSON | نص |
| `312002032.json` | 49,737 | 48.6 KB | JSON | نص |
| `312002033.json` | 60,616 | 59.2 KB | JSON | نص |
| `3120021.json` | 65,275 | 63.7 KB | JSON | نص |
| `3120022.json` | 20,443 | 20.0 KB | JSON | نص |
| `3120023.json` | 151,851 | 148.3 KB | JSON | نص |
| `312003.json` | 3,680 | 3.6 KB | JSON | نص |
| `3121010.json` | 72,535 | 70.8 KB | JSON | نص |
| `3121012.json` | 32,770 | 32.0 KB | JSON | نص |
| `3121013.json` | 100,497 | 98.1 KB | JSON | نص |
| `31212.json` | 13,287 | 13.0 KB | JSON | نص |
| `3123.json` | 76,496 | 74.7 KB | JSON | نص |
| `313.json` | 2,382 | 2.3 KB | JSON | نص |
| `320000.json` | 70,399 | 68.7 KB | JSON | نص |
| `320001.json` | 93,461 | 91.3 KB | JSON | نص |
| `320002.json` | 161,258 | 157.5 KB | JSON | نص |
| `320003.json` | 43,909 | 42.9 KB | JSON | نص |
| `32001.json` | 167,815 | 163.9 KB | JSON | نص |
| `3200200.json` | 54,420 | 53.1 KB | JSON | نص |
| `32002010.json` | 39,966 | 39.0 KB | JSON | نص |
| `32002011.json` | 38,075 | 37.2 KB | JSON | نص |
| `32002012.json` | 166,828 | 162.9 KB | JSON | نص |
| `320020130.json` | 111,703 | 109.1 KB | JSON | نص |
| `320020131.json` | 172,450 | 168.4 KB | JSON | نص |
| `3200201320.json` | 58,625 | 57.3 KB | JSON | نص |
| `3200201321.json` | 72,818 | 71.1 KB | JSON | نص |
| `3200201322.json` | 115,916 | 113.2 KB | JSON | نص |
| `3200201323.json` | 66,790 | 65.2 KB | JSON | نص |
| `320020133.json` | 199,611 | 194.9 KB | JSON | نص |
| `32002030.json` | 1,545 | 1.5 KB | JSON | نص |
| `3200203100.json` | 88,059 | 86.0 KB | JSON | نص |
| `3200203101.json` | 52,836 | 51.6 KB | JSON | نص |
| `3200203102.json` | 15,123 | 14.8 KB | JSON | نص |
| `3200203103.json` | 61,270 | 59.8 KB | JSON | نص |
| `3200203110.json` | 70,069 | 68.4 KB | JSON | نص |
| `3200203111.json` | 76,403 | 74.6 KB | JSON | نص |
| `3200203112.json` | 73,501 | 71.8 KB | JSON | نص |
| `3200203113.json` | 27,217 | 26.6 KB | JSON | نص |
| `320020312.json` | 117,727 | 115.0 KB | JSON | نص |
| `320020313.json` | 85,362 | 83.4 KB | JSON | نص |
| `32002033.json` | 113,998 | 111.3 KB | JSON | نص |
| `32002100.json` | 199,240 | 194.6 KB | JSON | نص |
| `320021020.json` | 104,565 | 102.1 KB | JSON | نص |
| `320021022.json` | 176,042 | 171.9 KB | JSON | نص |
| `320021023.json` | 34,358 | 33.6 KB | JSON | نص |
| `320021200.json` | 122,657 | 119.8 KB | JSON | نص |
| `320021201.json` | 130,968 | 127.9 KB | JSON | نص |
| `320021202.json` | 123,276 | 120.4 KB | JSON | نص |
| `320021203.json` | 81,454 | 79.5 KB | JSON | نص |
| `32002121.json` | 1,661 | 1.6 KB | JSON | نص |
| `320021220.json` | 72,324 | 70.6 KB | JSON | نص |
| `320021221.json` | 116,614 | 113.9 KB | JSON | نص |
| `320021222.json` | 108,003 | 105.5 KB | JSON | نص |
| `320021223.json` | 143,150 | 139.8 KB | JSON | نص |
| `32002123.json` | 29,412 | 28.7 KB | JSON | نص |
| `3200213.json` | 6,783 | 6.6 KB | JSON | نص |
| `320023.json` | 78,503 | 76.7 KB | JSON | نص |
| `32003.json` | 109,620 | 107.1 KB | JSON | نص |
| `3201.json` | 49,751 | 48.6 KB | JSON | نص |
| `3202.json` | 165,982 | 162.1 KB | JSON | نص |
| `3203.json` | 173,642 | 169.6 KB | JSON | نص |
| `ATTRIBUTION.md` | 16,800 | 16.4 KB | Markdown | نص |
| `README.md` | 3,101 | 3.0 KB | Markdown | نص |
| `files.js` | 13,610 | 13.3 KB | JavaScript | نص |
| `index.json` | 38,135 | 37.2 KB | JSON | نص |
| `quattroshapes-LICENSE.md` | 3,962 | 3.9 KB | Markdown | نص |
| `whosonfirst-LICENSE.md` | 33,383 | 32.6 KB | Markdown | نص |

## `src/director/`
**المحتوى التراكمي:** 127,080 بايت (124.1 KB) — 27 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `interactions/` | 15,626 | 15.3 KB | 3 |
| `packs/` | 27,049 | 26.4 KB | 6 |
| `sharing/` | 18,143 | 17.7 KB | 4 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `authoring.js` | 1,749 | 1.7 KB | JavaScript | نص |
| `camera.js` | 1,888 | 1.8 KB | JavaScript | نص |
| `camera.test.mjs` | 4,328 | 4.2 KB | JavaScript (ESM) | نص |
| `cameraDocument.js` | 2,973 | 2.9 KB | JavaScript | نص |
| `clock.js` | 8,856 | 8.6 KB | JavaScript | نص |
| `clock.test.mjs` | 5,944 | 5.8 KB | JavaScript (ESM) | نص |
| `director-dateline-seek.test.mjs` | 1,887 | 1.8 KB | JavaScript (ESM) | نص |
| `document.js` | 7,529 | 7.4 KB | JavaScript | نص |
| `document.test.mjs` | 6,468 | 6.3 KB | JavaScript (ESM) | نص |
| `documentFields.js` | 3,411 | 3.3 KB | JavaScript | نص |
| `playback.js` | 5,293 | 5.2 KB | JavaScript | نص |
| `playback.test.mjs` | 7,841 | 7.7 KB | JavaScript (ESM) | نص |
| `timeline.js` | 4,953 | 4.8 KB | JavaScript | نص |
| `timeline.test.mjs` | 3,142 | 3.1 KB | JavaScript (ESM) | نص |

## `src/director/interactions/`
**المحتوى التراكمي:** 15,626 بايت (15.3 KB) — 3 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `document.js` | 3,495 | 3.4 KB | JavaScript | نص |
| `interactions.test.mjs` | 10,253 | 10.0 KB | JavaScript (ESM) | نص |
| `session.js` | 1,878 | 1.8 KB | JavaScript | نص |

## `src/director/packs/`
**المحتوى التراكمي:** 27,049 بايت (26.4 KB) — 6 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `asset-stream-cancellation.test.mjs` | 2,426 | 2.4 KB | JavaScript (ESM) | نص |
| `geojson.js` | 2,084 | 2.0 KB | JavaScript | نص |
| `manifest.js` | 4,369 | 4.3 KB | JavaScript | نص |
| `packs.test.mjs` | 10,863 | 10.6 KB | JavaScript (ESM) | نص |
| `session.js` | 5,162 | 5.0 KB | JavaScript | نص |
| `source.js` | 2,145 | 2.1 KB | JavaScript | نص |

## `src/director/sharing/`
**المحتوى التراكمي:** 18,143 بايت (17.7 KB) — 4 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `bundle.js` | 7,418 | 7.2 KB | JavaScript | نص |
| `lifetime.js` | 800 | 800 B | JavaScript | نص |
| `preview.js` | 1,591 | 1.6 KB | JavaScript | نص |
| `sharing.test.mjs` | 8,334 | 8.1 KB | JavaScript (ESM) | نص |

## `src/fleet/`
**المحتوى التراكمي:** 22,454 بايت (21.9 KB) — 3 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `index.d.ts` | 16,350 | 16.0 KB | TypeScript | نص |
| `index.js` | 2,600 | 2.5 KB | JavaScript | نص |
| `index.test.mjs` | 3,504 | 3.4 KB | JavaScript (ESM) | نص |

## `src/geo/`
**المحتوى التراكمي:** 150,490 بايت (147.0 KB) — 30 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `celestial.js` | 20,931 | 20.4 KB | JavaScript | نص |
| `celestial.test.mjs` | 5,697 | 5.6 KB | JavaScript (ESM) | نص |
| `ellipsoid.js` | 9,147 | 8.9 KB | JavaScript | نص |
| `eyeMoves.js` | 3,452 | 3.4 KB | JavaScript | نص |
| `frames.js` | 5,427 | 5.3 KB | JavaScript | نص |
| `frustum.js` | 4,682 | 4.6 KB | JavaScript | نص |
| `frustum.test.mjs` | 6,166 | 6.0 KB | JavaScript (ESM) | نص |
| `geo.test.mjs` | 10,834 | 10.6 KB | JavaScript (ESM) | نص |
| `geodesic.js` | 7,634 | 7.5 KB | JavaScript | نص |
| `geodesic.test.mjs` | 2,750 | 2.7 KB | JavaScript (ESM) | نص |
| `horizon.js` | 3,103 | 3.0 KB | JavaScript | نص |
| `horizon.test.mjs` | 3,322 | 3.2 KB | JavaScript (ESM) | نص |
| `index.js` | 619 | 619 B | JavaScript | نص |
| `julian.js` | 10,220 | 10.0 KB | JavaScript | نص |
| `julian.test.mjs` | 3,471 | 3.4 KB | JavaScript (ESM) | نص |
| `lowPrecisionSun.js` | 1,010 | 1,010 B | JavaScript | نص |
| `polyline.js` | 1,978 | 1.9 KB | JavaScript | نص |
| `polyline.test.mjs` | 1,166 | 1.1 KB | JavaScript (ESM) | نص |
| `quaternion.js` | 5,241 | 5.1 KB | JavaScript | نص |
| `quaternion.test.mjs` | 6,696 | 6.5 KB | JavaScript (ESM) | نص |
| `rectangle.js` | 813 | 813 B | JavaScript | نص |
| `rectangle.test.mjs` | 2,208 | 2.2 KB | JavaScript (ESM) | نص |
| `rhumb.js` | 6,899 | 6.7 KB | JavaScript | نص |
| `rhumb.test.mjs` | 2,426 | 2.4 KB | JavaScript (ESM) | نص |
| `screenCluster.d.ts` | 1,083 | 1.1 KB | TypeScript | نص |
| `screenCluster.js` | 6,543 | 6.4 KB | JavaScript | نص |
| `screenCluster.test.mjs` | 6,150 | 6.0 KB | JavaScript (ESM) | نص |
| `sphere.js` | 4,028 | 3.9 KB | JavaScript | نص |
| `sphere.test.mjs` | 2,261 | 2.2 KB | JavaScript (ESM) | نص |
| `vector.js` | 4,533 | 4.4 KB | JavaScript | نص |

## `src/i18n/`
**المحتوى التراكمي:** 4,155,448 بايت (3.96 MB) — 35 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `locales/` | 4,019,117 | 3.83 MB | 13 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `ar-display.test.mjs` | 6,214 | 6.1 KB | JavaScript (ESM) | نص |
| `catalog.test.mjs` | 14,316 | 14.0 KB | JavaScript (ESM) | نص |
| `catalogLoading.test.mjs` | 9,840 | 9.6 KB | JavaScript (ESM) | نص |
| `empty-translation.test.mjs` | 1,844 | 1.8 KB | JavaScript (ESM) | نص |
| `firms-live-zh.test.mjs` | 1,446 | 1.4 KB | JavaScript (ESM) | نص |
| `i18n.test.mjs` | 12,320 | 12.0 KB | JavaScript (ESM) | نص |
| `index.js` | 20,727 | 20.2 KB | JavaScript | نص |
| `ja-display.test.mjs` | 976 | 976 B | JavaScript (ESM) | نص |
| `kartaviewMessages.test.mjs` | 2,374 | 2.3 KB | JavaScript (ESM) | نص |
| `layerStatusText.test.mjs` | 2,770 | 2.7 KB | JavaScript (ESM) | نص |
| `locale.js` | 4,101 | 4.0 KB | JavaScript | نص |
| `marker.js` | 719 | 719 B | JavaScript | نص |
| `messageOverrides.test.mjs` | 3,280 | 3.2 KB | JavaScript (ESM) | نص |
| `page.js` | 4,945 | 4.8 KB | JavaScript | نص |
| `page.test.mjs` | 3,386 | 3.3 KB | JavaScript (ESM) | نص |
| `plural-english.test.mjs` | 2,579 | 2.5 KB | JavaScript (ESM) | نص |
| `same-as-english.json` | 31,163 | 30.4 KB | JSON | نص |
| `shippedLocales.js` | 243 | 243 B | JavaScript | نص |
| `stale-index.test.mjs` | 1,716 | 1.7 KB | JavaScript (ESM) | نص |
| `zh-CN-display.test.mjs` | 3,989 | 3.9 KB | JavaScript (ESM) | نص |
| `zh-Hant-display.test.mjs` | 2,499 | 2.4 KB | JavaScript (ESM) | نص |
| `zh-hant-cli.test.mjs` | 4,884 | 4.8 KB | JavaScript (ESM) | نص |

## `src/i18n/locales/`
**المحتوى التراكمي:** 4,019,117 بايت (3.83 MB) — 13 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `ar.json` | 361,018 | 352.6 KB | JSON | نص |
| `de.json` | 286,033 | 279.3 KB | JSON | نص |
| `es.json` | 294,592 | 287.7 KB | JSON | نص |
| `fr.json` | 298,206 | 291.2 KB | JSON | نص |
| `he.json` | 322,821 | 315.3 KB | JSON | نص |
| `it.json` | 290,367 | 283.6 KB | JSON | نص |
| `ja.json` | 307,447 | 300.2 KB | JSON | نص |
| `pt.json` | 292,201 | 285.4 KB | JSON | نص |
| `ru.json` | 385,132 | 376.1 KB | JSON | نص |
| `sv.json` | 278,696 | 272.2 KB | JSON | نص |
| `uk.json` | 383,834 | 374.8 KB | JSON | نص |
| `zh-CN.json` | 259,385 | 253.3 KB | JSON | نص |
| `zh-Hant.json` | 259,385 | 253.3 KB | JSON | نص |

## `src/input/`
**المحتوى التراكمي:** 62,225 بايت (60.8 KB) — 4 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `dispatcher.js` | 23,453 | 22.9 KB | JavaScript | نص |
| `dispatcher.test.mjs` | 30,661 | 29.9 KB | JavaScript (ESM) | نص |
| `sensorPick.js` | 2,009 | 2.0 KB | JavaScript | نص |
| `testDoubles.mjs` | 6,102 | 6.0 KB | JavaScript (ESM) | نص |

## `src/layers/`
**المحتوى التراكمي:** 9,784,599 بايت (9.33 MB) — 921 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `airQuality/` | 679,486 | 663.6 KB | 80 |
| `aircraft/` | 10,406 | 10.2 KB | 3 |
| `alpr/` | 175,178 | 171.1 KB | 19 |
| `awareness/` | 238,167 | 232.6 KB | 26 |
| `bikeshare/` | 158,530 | 154.8 KB | 21 |
| `cctv/` | 521,767 | 509.5 KB | 52 |
| `cyclones/` | 118,967 | 116.2 KB | 9 |
| `directions/` | 68,971 | 67.4 KB | 4 |
| `droneAirspace/` | 46,589 | 45.5 KB | 9 |
| `earthquakes/` | 103,594 | 101.2 KB | 7 |
| `firms/` | 129,038 | 126.0 KB | 22 |
| `flights/` | 712,327 | 695.6 KB | 44 |
| `ghostMaps/` | 95,415 | 93.2 KB | 8 |
| `gnss/` | 92,756 | 90.6 KB | 9 |
| `installations/` | 144,991 | 141.6 KB | 26 |
| `launches/` | 312,596 | 305.3 KB | 35 |
| `localAdsb/` | 177,968 | 173.8 KB | 16 |
| `military/` | 343,450 | 335.4 KB | 26 |
| `news/` | 210,516 | 205.6 KB | 10 |
| `osmPlaces/` | 13,840 | 13.5 KB | 3 |
| `perimeters/` | 242,281 | 236.6 KB | 37 |
| `radio/` | 204,997 | 200.2 KB | 30 |
| `rail/` | 390,714 | 381.6 KB | 32 |
| `recentImagery/` | 293,928 | 287.0 KB | 15 |
| `satellites/` | 786,735 | 768.3 KB | 61 |
| `shipwrecks/` | 74,744 | 73.0 KB | 12 |
| `streetLevel/` | 1,006,485 | 982.9 KB | 83 |
| `submarineCables/` | 87,338 | 85.3 KB | 16 |
| `traffic/` | 464,281 | 453.4 KB | 41 |
| `transit/` | 426,600 | 416.6 KB | 26 |
| `vessels/` | 432,557 | 422.4 KB | 47 |
| `weather/` | 359,687 | 351.3 KB | 21 |
| `wildlifeSightings/` | 473,523 | 462.4 KB | 42 |
| `wind/` | 180,670 | 176.4 KB | 28 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `enrichmentRateLimitRetry.test.mjs` | 5,507 | 5.4 KB | JavaScript (ESM) | نص |

## `src/layers/airQuality/`
**المحتوى التراكمي:** 679,486 بايت (663.6 KB) — 80 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `fixtures/` | 90,523 | 88.4 KB | 30 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `airQualityLocale.test.mjs` | 9,689 | 9.5 KB | JavaScript (ESM) | نص |
| `analyst_comparable_value.test.mjs` | 939 | 939 B | JavaScript (ESM) | نص |
| `aqPendingBorder.test.mjs` | 1,538 | 1.5 KB | JavaScript (ESM) | نص |
| `aqViewPopulation.test.mjs` | 2,891 | 2.8 KB | JavaScript (ESM) | نص |
| `aqiAnalystAvailability.test.mjs` | 2,294 | 2.2 KB | JavaScript (ESM) | نص |
| `aqiContextDisplay.test.mjs` | 2,472 | 2.4 KB | JavaScript (ESM) | نص |
| `aqiPortugueseModerate.test.mjs` | 2,515 | 2.5 KB | JavaScript (ESM) | نص |
| `card.test.mjs` | 59,306 | 57.9 KB | JavaScript (ESM) | نص |
| `cluster_partition.test.mjs` | 523 | 523 B | JavaScript (ESM) | نص |
| `field.js` | 24,799 | 24.2 KB | JavaScript | نص |
| `field.test.mjs` | 70,042 | 68.4 KB | JavaScript (ESM) | نص |
| `fieldDrawing.js` | 9,509 | 9.3 KB | JavaScript | نص |
| `fieldSource.js` | 5,497 | 5.4 KB | JavaScript | نص |
| `fieldSource.test.mjs` | 7,681 | 7.5 KB | JavaScript (ESM) | نص |
| `field_credit_length.test.mjs` | 883 | 883 B | JavaScript (ESM) | نص |
| `field_half_cell.test.mjs` | 1,623 | 1.6 KB | JavaScript (ESM) | نص |
| `field_lon_bounds.test.mjs` | 2,528 | 2.5 KB | JavaScript (ESM) | نص |
| `field_paint_cost.perf.test.mjs` | 4,060 | 4.0 KB | JavaScript (ESM) | نص |
| `field_run_timezone.test.mjs` | 2,010 | 2.0 KB | JavaScript (ESM) | نص |
| `groups.js` | 10,775 | 10.5 KB | JavaScript | نص |
| `groups.test.mjs` | 7,343 | 7.2 KB | JavaScript (ESM) | نص |
| `hostMigrationNotes.test.mjs` | 1,838 | 1.8 KB | JavaScript (ESM) | نص |
| `hourly_coverage_threshold.test.mjs` | 668 | 668 B | JavaScript (ESM) | نص |
| `index.js` | 123,525 | 120.6 KB | JavaScript | نص |
| `interpretation.js` | 5,307 | 5.2 KB | JavaScript | نص |
| `interpretation.test.mjs` | 9,526 | 9.3 KB | JavaScript (ESM) | نص |
| `late_answers.test.mjs` | 4,904 | 4.8 KB | JavaScript (ESM) | نص |
| `merge.js` | 10,456 | 10.2 KB | JavaScript | نص |
| `merge.test.mjs` | 10,226 | 10.0 KB | JavaScript (ESM) | نص |
| `merge_one_to_one.test.mjs` | 868 | 868 B | JavaScript (ESM) | نص |
| `model.js` | 6,472 | 6.3 KB | JavaScript | نص |
| `model.test.mjs` | 3,787 | 3.7 KB | JavaScript (ESM) | نص |
| `nowcast.js` | 10,056 | 9.8 KB | JavaScript | نص |
| `nowcast.test.mjs` | 9,654 | 9.4 KB | JavaScript (ESM) | نص |
| `openAq.js` | 7,985 | 7.8 KB | JavaScript | نص |
| `openAq.test.mjs` | 9,007 | 8.8 KB | JavaScript (ESM) | نص |
| `openAqViewport.test.mjs` | 7,704 | 7.5 KB | JavaScript (ESM) | نص |
| `openaq_null_hour.test.mjs` | 1,107 | 1.1 KB | JavaScript (ESM) | نص |
| `ownership.test.mjs` | 42,172 | 41.2 KB | JavaScript (ESM) | نص |
| `pm10_dust_storm.test.mjs` | 652 | 652 B | JavaScript (ESM) | نص |
| `pm_spread_order.test.mjs` | 1,088 | 1.1 KB | JavaScript (ESM) | نص |
| `providers.js` | 13,253 | 12.9 KB | JavaScript | نص |
| `source.js` | 1,016 | 1,016 B | JavaScript | نص |
| `source.test.mjs` | 4,964 | 4.8 KB | JavaScript (ESM) | نص |
| `stations_follow_timeline.test.mjs` | 8,713 | 8.5 KB | JavaScript (ESM) | نص |
| `units.js` | 1,929 | 1.9 KB | JavaScript | نص |
| `usAqi.js` | 26,477 | 25.9 KB | JavaScript | نص |
| `usAqi.test.mjs` | 29,741 | 29.0 KB | JavaScript (ESM) | نص |
| `valueAt.test.mjs` | 5,856 | 5.7 KB | JavaScript (ESM) | نص |
| `wrapped_budget.test.mjs` | 1,095 | 1.1 KB | JavaScript (ESM) | نص |

## `src/layers/airQuality/fixtures/`
**المحتوى التراكمي:** 90,523 بايت (88.4 KB) — 30 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `field/` | 90,523 | 88.4 KB | 30 |

## `src/layers/airQuality/fixtures/field/`
**المحتوى التراكمي:** 90,523 بايت (88.4 KB) — 30 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `europe/` | 70,000 | 68.4 KB | 14 |
| `global/` | 18,928 | 18.5 KB | 14 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `NOTICE` | 619 | 619 B | (بلا امتداد) | نص |
| `manifest.json` | 976 | 976 B | JSON | نص |

## `src/layers/airQuality/fixtures/field/europe/`
**المحتوى التراكمي:** 70,000 بايت (68.4 KB) — 14 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `000/` | 35,000 | 34.2 KB | 7 |
| `024/` | 35,000 | 34.2 KB | 7 |

## `src/layers/airQuality/fixtures/field/europe/000/`
**المحتوى التراكمي:** 35,000 بايت (34.2 KB) — 7 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `aqi.u16` | 5,000 | 4.9 KB | شبكة Uint16 | ثنائي |
| `co.u16` | 5,000 | 4.9 KB | شبكة Uint16 | ثنائي |
| `no2.u16` | 5,000 | 4.9 KB | شبكة Uint16 | ثنائي |
| `o3.u16` | 5,000 | 4.9 KB | شبكة Uint16 | ثنائي |
| `pm10.u16` | 5,000 | 4.9 KB | شبكة Uint16 | ثنائي |
| `pm25.u16` | 5,000 | 4.9 KB | شبكة Uint16 | ثنائي |
| `so2.u16` | 5,000 | 4.9 KB | شبكة Uint16 | ثنائي |

## `src/layers/airQuality/fixtures/field/europe/024/`
**المحتوى التراكمي:** 35,000 بايت (34.2 KB) — 7 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `aqi.u16` | 5,000 | 4.9 KB | شبكة Uint16 | ثنائي |
| `co.u16` | 5,000 | 4.9 KB | شبكة Uint16 | ثنائي |
| `no2.u16` | 5,000 | 4.9 KB | شبكة Uint16 | ثنائي |
| `o3.u16` | 5,000 | 4.9 KB | شبكة Uint16 | ثنائي |
| `pm10.u16` | 5,000 | 4.9 KB | شبكة Uint16 | ثنائي |
| `pm25.u16` | 5,000 | 4.9 KB | شبكة Uint16 | ثنائي |
| `so2.u16` | 5,000 | 4.9 KB | شبكة Uint16 | ثنائي |

## `src/layers/airQuality/fixtures/field/global/`
**المحتوى التراكمي:** 18,928 بايت (18.5 KB) — 14 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `000/` | 9,464 | 9.2 KB | 7 |
| `024/` | 9,464 | 9.2 KB | 7 |

## `src/layers/airQuality/fixtures/field/global/000/`
**المحتوى التراكمي:** 9,464 بايت (9.2 KB) — 7 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `aqi.u16` | 1,352 | 1.3 KB | شبكة Uint16 | ثنائي |
| `co.u16` | 1,352 | 1.3 KB | شبكة Uint16 | ثنائي |
| `no2.u16` | 1,352 | 1.3 KB | شبكة Uint16 | ثنائي |
| `o3.u16` | 1,352 | 1.3 KB | شبكة Uint16 | ثنائي |
| `pm10.u16` | 1,352 | 1.3 KB | شبكة Uint16 | ثنائي |
| `pm25.u16` | 1,352 | 1.3 KB | شبكة Uint16 | ثنائي |
| `so2.u16` | 1,352 | 1.3 KB | شبكة Uint16 | ثنائي |

## `src/layers/airQuality/fixtures/field/global/024/`
**المحتوى التراكمي:** 9,464 بايت (9.2 KB) — 7 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `aqi.u16` | 1,352 | 1.3 KB | شبكة Uint16 | ثنائي |
| `co.u16` | 1,352 | 1.3 KB | شبكة Uint16 | ثنائي |
| `no2.u16` | 1,352 | 1.3 KB | شبكة Uint16 | ثنائي |
| `o3.u16` | 1,352 | 1.3 KB | شبكة Uint16 | ثنائي |
| `pm10.u16` | 1,352 | 1.3 KB | شبكة Uint16 | ثنائي |
| `pm25.u16` | 1,352 | 1.3 KB | شبكة Uint16 | ثنائي |
| `so2.u16` | 1,352 | 1.3 KB | شبكة Uint16 | ثنائي |

## `src/layers/aircraft/`
**المحتوى التراكمي:** 10,406 بايت (10.2 KB) — 3 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `classification.js` | 5,509 | 5.4 KB | JavaScript | نص |
| `classification.test.mjs` | 4,054 | 4.0 KB | JavaScript (ESM) | نص |
| `index.js` | 843 | 843 B | JavaScript | نص |

## `src/layers/alpr/`
**المحتوى التراكمي:** 175,178 بايت (171.1 KB) — 19 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `assets/` | 28,193 | 27.5 KB | 3 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `floors.js` | 2,280 | 2.2 KB | JavaScript | نص |
| `index.js` | 16,742 | 16.3 KB | JavaScript | نص |
| `markerState.js` | 5,493 | 5.4 KB | JavaScript | نص |
| `model.js` | 648 | 648 B | JavaScript | نص |
| `modelSpecs.js` | 8,176 | 8.0 KB | JavaScript | نص |
| `modelSpecs.test.mjs` | 5,519 | 5.4 KB | JavaScript (ESM) | نص |
| `overlay.js` | 20,176 | 19.7 KB | JavaScript | نص |
| `overlay.test.mjs` | 28,341 | 27.7 KB | JavaScript (ESM) | نص |
| `policy.js` | 3,071 | 3.0 KB | JavaScript | نص |
| `presentation.js` | 20,163 | 19.7 KB | JavaScript | نص |
| `presentation.test.mjs` | 5,466 | 5.3 KB | JavaScript (ESM) | نص |
| `records.js` | 5,425 | 5.3 KB | JavaScript | نص |
| `source.js` | 9,232 | 9.0 KB | JavaScript | نص |
| `source.test.mjs` | 9,276 | 9.1 KB | JavaScript (ESM) | نص |
| `tileRecords.js` | 1,539 | 1.5 KB | JavaScript | نص |
| `visuals.js` | 5,438 | 5.3 KB | JavaScript | نص |

## `src/layers/alpr/assets/`
**المحتوى التراكمي:** 28,193 بايت (27.5 KB) — 3 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `alpr-marker-normal.png` | 13,199 | 12.9 KB | صورة PNG | ثنائي |
| `alpr-marker-selected-brackets.png` | 4,733 | 4.6 KB | صورة PNG | ثنائي |
| `alpr-marker-selected.png` | 10,261 | 10.0 KB | صورة PNG | ثنائي |

## `src/layers/awareness/`
**المحتوى التراكمي:** 238,167 بايت (232.6 KB) — 26 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `analystRecords.test.mjs` | 4,614 | 4.5 KB | JavaScript (ESM) | نص |
| `anchor.test.mjs` | 2,112 | 2.1 KB | JavaScript (ESM) | نص |
| `controls.js` | 8,491 | 8.3 KB | JavaScript | نص |
| `dependencies.js` | 5,530 | 5.4 KB | JavaScript | نص |
| `directionOverlay.test.mjs` | 7,001 | 6.8 KB | JavaScript (ESM) | نص |
| `focus.js` | 6,615 | 6.5 KB | JavaScript | نص |
| `history.js` | 7,008 | 6.8 KB | JavaScript | نص |
| `index.js` | 1,989 | 1.9 KB | JavaScript | نص |
| `lifecycle.js` | 13,711 | 13.4 KB | JavaScript | نص |
| `model.js` | 7,110 | 6.9 KB | JavaScript | نص |
| `navigation.js` | 6,564 | 6.4 KB | JavaScript | نص |
| `panel.js` | 9,916 | 9.7 KB | JavaScript | نص |
| `panel.test.mjs` | 7,018 | 6.9 KB | JavaScript (ESM) | نص |
| `policy.js` | 8,343 | 8.1 KB | JavaScript | نص |
| `presentation.js` | 347 | 347 B | JavaScript | نص |
| `presentation.test.mjs` | 496 | 496 B | JavaScript (ESM) | نص |
| `queries.js` | 6,866 | 6.7 KB | JavaScript | نص |
| `queries.test.mjs` | 5,327 | 5.2 KB | JavaScript (ESM) | نص |
| `rangeRing.js` | 28,498 | 27.8 KB | JavaScript | نص |
| `rangeRing.test.mjs` | 55,096 | 53.8 KB | JavaScript (ESM) | نص |
| `rendering.js` | 10,251 | 10.0 KB | JavaScript | نص |
| `selectedVessel.test.mjs` | 3,455 | 3.4 KB | JavaScript (ESM) | نص |
| `staleAfterLoading.test.mjs` | 6,079 | 5.9 KB | JavaScript (ESM) | نص |
| `state.js` | 2,545 | 2.5 KB | JavaScript | نص |
| `subject.js` | 22,212 | 21.7 KB | JavaScript | نص |
| `testing.js` | 973 | 973 B | JavaScript | نص |

## `src/layers/bikeshare/`
**المحتوى التراكمي:** 158,530 بايت (154.8 KB) — 21 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `citySystems.test.mjs` | 12,138 | 11.9 KB | JavaScript (ESM) | نص |
| `controls.js` | 4,919 | 4.8 KB | JavaScript | نص |
| `coverage.test.mjs` | 4,846 | 4.7 KB | JavaScript (ESM) | نص |
| `failureReporting.test.mjs` | 12,009 | 11.7 KB | JavaScript (ESM) | نص |
| `ground.test.mjs` | 7,696 | 7.5 KB | JavaScript (ESM) | نص |
| `index.js` | 1,472 | 1.4 KB | JavaScript | نص |
| `ingestion.js` | 7,034 | 6.9 KB | JavaScript | نص |
| `lifecycle.js` | 4,675 | 4.6 KB | JavaScript | نص |
| `policy.js` | 4,155 | 4.1 KB | JavaScript | نص |
| `proxyRoute.test.mjs` | 16,777 | 16.4 KB | JavaScript (ESM) | نص |
| `queries.js` | 2,795 | 2.7 KB | JavaScript | نص |
| `registry.js` | 23,453 | 22.9 KB | JavaScript | نص |
| `registry.test.mjs` | 1,912 | 1.9 KB | JavaScript (ESM) | نص |
| `rendering.js` | 15,609 | 15.2 KB | JavaScript | نص |
| `rowRepaint.test.mjs` | 11,431 | 11.2 KB | JavaScript (ESM) | نص |
| `selection.js` | 7,121 | 7.0 KB | JavaScript | نص |
| `selection.test.mjs` | 6,011 | 5.9 KB | JavaScript (ESM) | نص |
| `source.js` | 935 | 935 B | JavaScript | نص |
| `source.test.mjs` | 1,415 | 1.4 KB | JavaScript (ESM) | نص |
| `state.js` | 2,216 | 2.2 KB | JavaScript | نص |
| `viewport.js` | 9,911 | 9.7 KB | JavaScript | نص |

## `src/layers/cctv/`
**المحتوى التراكمي:** 521,767 بايت (509.5 KB) — 52 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `calibration.js` | 12,594 | 12.3 KB | JavaScript | نص |
| `cameraSteps.test.mjs` | 9,195 | 9.0 KB | JavaScript (ESM) | نص |
| `cards.js` | 15,009 | 14.7 KB | JavaScript | نص |
| `catalog.js` | 9,911 | 9.7 KB | JavaScript | نص |
| `controls.js` | 24,275 | 23.7 KB | JavaScript | نص |
| `countMarkers.js` | 14,598 | 14.3 KB | JavaScript | نص |
| `countMarkers.test.mjs` | 5,187 | 5.1 KB | JavaScript (ESM) | نص |
| `count_click_framing.test.mjs` | 8,056 | 7.9 KB | JavaScript (ESM) | نص |
| `count_click_overlay.test.mjs` | 1,909 | 1.9 KB | JavaScript (ESM) | نص |
| `count_hud_pan.test.mjs` | 3,807 | 3.7 KB | JavaScript (ESM) | نص |
| `count_over_quake_disc.test.mjs` | 2,061 | 2.0 KB | JavaScript (ESM) | نص |
| `drawSets.js` | 5,877 | 5.7 KB | JavaScript | نص |
| `drawSets.test.mjs` | 4,461 | 4.4 KB | JavaScript (ESM) | نص |
| `frames.js` | 16,232 | 15.9 KB | JavaScript | نص |
| `frames.test.mjs` | 8,419 | 8.2 KB | JavaScript (ESM) | نص |
| `geometry.js` | 28,722 | 28.0 KB | JavaScript | نص |
| `geometry.test.mjs` | 5,857 | 5.7 KB | JavaScript (ESM) | نص |
| `geometryQueue.js` | 16,896 | 16.5 KB | JavaScript | نص |
| `ground.js` | 18,204 | 17.8 KB | JavaScript | نص |
| `ground.test.mjs` | 1,834 | 1.8 KB | JavaScript (ESM) | نص |
| `headingConfidence.js` | 2,028 | 2.0 KB | JavaScript | نص |
| `headingConfidence.test.mjs` | 2,402 | 2.3 KB | JavaScript (ESM) | نص |
| `health.js` | 1,441 | 1.4 KB | JavaScript | نص |
| `hover.js` | 4,477 | 4.4 KB | JavaScript | نص |
| `index.js` | 7,215 | 7.0 KB | JavaScript | نص |
| `ingestion.js` | 2,344 | 2.3 KB | JavaScript | نص |
| `lifecycle.js` | 25,143 | 24.6 KB | JavaScript | نص |
| `lifecycle.test.mjs` | 13,828 | 13.5 KB | JavaScript (ESM) | نص |
| `model.js` | 14,647 | 14.3 KB | JavaScript | نص |
| `modelSpecs.js` | 20,463 | 20.0 KB | JavaScript | نص |
| `modelSpecs.test.mjs` | 15,192 | 14.8 KB | JavaScript (ESM) | نص |
| `navigation.js` | 15,932 | 15.6 KB | JavaScript | نص |
| `navigation.test.mjs` | 3,133 | 3.1 KB | JavaScript (ESM) | نص |
| `pickIds.js` | 559 | 559 B | JavaScript | نص |
| `pickIds.test.mjs` | 2,108 | 2.1 KB | JavaScript (ESM) | نص |
| `policy.js` | 16,977 | 16.6 KB | JavaScript | نص |
| `presentation.i18n.test.mjs` | 1,833 | 1.8 KB | JavaScript (ESM) | نص |
| `presentation.js` | 16,047 | 15.7 KB | JavaScript | نص |
| `projection.js` | 17,337 | 16.9 KB | JavaScript | نص |
| `projectionLoop.test.mjs` | 5,983 | 5.8 KB | JavaScript (ESM) | نص |
| `rendering.js` | 46,510 | 45.4 KB | JavaScript | نص |
| `rendering.test.mjs` | 16,262 | 15.9 KB | JavaScript (ESM) | نص |
| `selection.js` | 11,942 | 11.7 KB | JavaScript | نص |
| `selection.test.mjs` | 7,339 | 7.2 KB | JavaScript (ESM) | نص |
| `source.js` | 3,017 | 2.9 KB | JavaScript | نص |
| `source.test.mjs` | 6,834 | 6.7 KB | JavaScript (ESM) | نص |
| `sourcePolicy.js` | 316 | 316 B | JavaScript | نص |
| `state.js` | 8,684 | 8.5 KB | JavaScript | نص |
| `testing.js` | 6,370 | 6.2 KB | JavaScript | نص |
| `videoPlayback.js` | 4,056 | 4.0 KB | JavaScript | نص |
| `videoPlayback.test.mjs` | 3,871 | 3.8 KB | JavaScript (ESM) | نص |
| `videoRate.test.mjs` | 4,373 | 4.3 KB | JavaScript (ESM) | نص |

## `src/layers/cyclones/`
**المحتوى التراكمي:** 118,967 بايت (116.2 KB) — 9 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `coverage.test.mjs` | 3,735 | 3.6 KB | JavaScript (ESM) | نص |
| `index.js` | 21,613 | 21.1 KB | JavaScript | نص |
| `index.test.mjs` | 35,035 | 34.2 KB | JavaScript (ESM) | نص |
| `labels.js` | 6,353 | 6.2 KB | JavaScript | نص |
| `labels.test.mjs` | 7,161 | 7.0 KB | JavaScript (ESM) | نص |
| `rendering.js` | 10,991 | 10.7 KB | JavaScript | نص |
| `rendering.test.mjs` | 16,609 | 16.2 KB | JavaScript (ESM) | نص |
| `source.js` | 9,071 | 8.9 KB | JavaScript | نص |
| `source.test.mjs` | 8,399 | 8.2 KB | JavaScript (ESM) | نص |

## `src/layers/directions/`
**المحتوى التراكمي:** 68,971 بايت (67.4 KB) — 4 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `index.js` | 60,900 | 59.5 KB | JavaScript | نص |
| `source.js` | 1,922 | 1.9 KB | JavaScript | نص |
| `source.test.mjs` | 2,560 | 2.5 KB | JavaScript (ESM) | نص |
| `statusLocale.test.mjs` | 3,589 | 3.5 KB | JavaScript (ESM) | نص |

## `src/layers/droneAirspace/`
**المحتوى التراكمي:** 46,589 بايت (45.5 KB) — 9 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `airspaceInView.test.mjs` | 2,725 | 2.7 KB | JavaScript (ESM) | نص |
| `cards.js` | 2,938 | 2.9 KB | JavaScript | نص |
| `cards.test.mjs` | 1,994 | 1.9 KB | JavaScript (ESM) | نص |
| `index.js` | 12,629 | 12.3 KB | JavaScript | نص |
| `ownership.test.mjs` | 12,920 | 12.6 KB | JavaScript (ESM) | نص |
| `records.js` | 4,703 | 4.6 KB | JavaScript | نص |
| `records.test.mjs` | 4,912 | 4.8 KB | JavaScript (ESM) | نص |
| `source.js` | 533 | 533 B | JavaScript | نص |
| `source.test.mjs` | 3,235 | 3.2 KB | JavaScript (ESM) | نص |

## `src/layers/earthquakes/`
**المحتوى التراكمي:** 103,594 بايت (101.2 KB) — 7 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `index.js` | 23,220 | 22.7 KB | JavaScript | نص |
| `model.js` | 16,404 | 16.0 KB | JavaScript | نص |
| `ownership.test.mjs` | 7,393 | 7.2 KB | JavaScript (ESM) | نص |
| `records.js` | 2,341 | 2.3 KB | JavaScript | نص |
| `records.test.mjs` | 8,124 | 7.9 KB | JavaScript (ESM) | نص |
| `selection.test.mjs` | 45,309 | 44.2 KB | JavaScript (ESM) | نص |
| `source.js` | 803 | 803 B | JavaScript | نص |

## `src/layers/firms/`
**المحتوى التراكمي:** 129,038 بايت (126.0 KB) — 22 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `anchors.js` | 4,063 | 4.0 KB | JavaScript | نص |
| `cards.js` | 5,499 | 5.4 KB | JavaScript | نص |
| `cells.test.mjs` | 7,148 | 7.0 KB | JavaScript (ESM) | نص |
| `heatImagery.js` | 3,505 | 3.4 KB | JavaScript | نص |
| `heatImagery.test.mjs` | 4,433 | 4.3 KB | JavaScript (ESM) | نص |
| `heatVisibility.test.mjs` | 1,383 | 1.4 KB | JavaScript (ESM) | نص |
| `index.js` | 2,020 | 2.0 KB | JavaScript | نص |
| `ingestion.js` | 5,515 | 5.4 KB | JavaScript | نص |
| `lifecycle.js` | 5,891 | 5.8 KB | JavaScript | نص |
| `model.js` | 21,354 | 20.9 KB | JavaScript | نص |
| `model.test.mjs` | 1,530 | 1.5 KB | JavaScript (ESM) | نص |
| `policy.js` | 4,192 | 4.1 KB | JavaScript | نص |
| `queries.js` | 14,509 | 14.2 KB | JavaScript | نص |
| `rendering.js` | 19,063 | 18.6 KB | JavaScript | نص |
| `selection.js` | 9,142 | 8.9 KB | JavaScript | نص |
| `selection.test.mjs` | 2,745 | 2.7 KB | JavaScript (ESM) | نص |
| `source.js` | 874 | 874 B | JavaScript | نص |
| `source.test.mjs` | 1,447 | 1.4 KB | JavaScript (ESM) | نص |
| `state.js` | 3,503 | 3.4 KB | JavaScript | نص |
| `viewport.js` | 7,121 | 7.0 KB | JavaScript | نص |
| `windowLabel.js` | 619 | 619 B | JavaScript | نص |
| `windowLabel.test.mjs` | 3,482 | 3.4 KB | JavaScript (ESM) | نص |

## `src/layers/flights/`
**المحتوى التراكمي:** 712,327 بايت (695.6 KB) — 44 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `categories.js` | 15,045 | 14.7 KB | JavaScript | نص |
| `categories.test.mjs` | 24,104 | 23.5 KB | JavaScript (ESM) | نص |
| `categoryClasses.test.mjs` | 9,225 | 9.0 KB | JavaScript (ESM) | نص |
| `categoryReconcile.test.mjs` | 17,215 | 16.8 KB | JavaScript (ESM) | نص |
| `clickSelect.test.mjs` | 11,573 | 11.3 KB | JavaScript (ESM) | نص |
| `clockFollow.js` | 3,695 | 3.6 KB | JavaScript | نص |
| `clockFollow.test.mjs` | 8,618 | 8.4 KB | JavaScript (ESM) | نص |
| `enrichment.js` | 14,153 | 13.8 KB | JavaScript | نص |
| `enrichmentQueue.js` | 4,046 | 4.0 KB | JavaScript | نص |
| `evidence.js` | 6,247 | 6.1 KB | JavaScript | نص |
| `feedLatency.test.mjs` | 328 | 328 B | JavaScript (ESM) | نص |
| `feedPositionHold.test.mjs` | 12,638 | 12.3 KB | JavaScript (ESM) | نص |
| `hiddenLookup.test.mjs` | 5,056 | 4.9 KB | JavaScript (ESM) | نص |
| `icons.js` | 5,711 | 5.6 KB | JavaScript | نص |
| `icons.test.mjs` | 15,501 | 15.1 KB | JavaScript (ESM) | نص |
| `index.js` | 3,751 | 3.7 KB | JavaScript | نص |
| `ingestion.js` | 8,030 | 7.8 KB | JavaScript | نص |
| `ingestion.test.mjs` | 5,851 | 5.7 KB | JavaScript (ESM) | نص |
| `lifecycle.js` | 11,481 | 11.2 KB | JavaScript | نص |
| `liveHandover.test.mjs` | 8,556 | 8.4 KB | JavaScript (ESM) | نص |
| `modelSpec.js` | 4,023 | 3.9 KB | JavaScript | نص |
| `motion.js` | 51,455 | 50.2 KB | JavaScript | نص |
| `motion.test.mjs` | 14,969 | 14.6 KB | JavaScript (ESM) | نص |
| `ownership.test.mjs` | 22,903 | 22.4 KB | JavaScript (ESM) | نص |
| `placed.js` | 4,906 | 4.8 KB | JavaScript | نص |
| `policy.js` | 23,723 | 23.2 KB | JavaScript | نص |
| `positionPlausibility.test.mjs` | 20,324 | 19.8 KB | JavaScript (ESM) | نص |
| `queries.js` | 50,648 | 49.5 KB | JavaScript | نص |
| `queries.test.mjs` | 10,346 | 10.1 KB | JavaScript (ESM) | نص |
| `recordPolicy.js` | 641 | 641 B | JavaScript | نص |
| `records.js` | 33,196 | 32.4 KB | JavaScript | نص |
| `records.test.mjs` | 27,325 | 26.7 KB | JavaScript (ESM) | نص |
| `rendering.js` | 4,912 | 4.8 KB | JavaScript | نص |
| `rendering.test.mjs` | 1,501 | 1.5 KB | JavaScript (ESM) | نص |
| `snapshotRenderer.js` | 19,289 | 18.8 KB | JavaScript | نص |
| `snapshotStale.test.mjs` | 13,918 | 13.6 KB | JavaScript (ESM) | نص |
| `staleHold.test.mjs` | 13,794 | 13.5 KB | JavaScript (ESM) | نص |
| `state.js` | 18,351 | 17.9 KB | JavaScript | نص |
| `stationModels.test.mjs` | 4,453 | 4.3 KB | JavaScript (ESM) | نص |
| `testing.js` | 10,961 | 10.7 KB | JavaScript | نص |
| `tracking.js` | 64,061 | 62.6 KB | JavaScript | نص |
| `trail.test.mjs` | 62,983 | 61.5 KB | JavaScript (ESM) | نص |
| `trailLiveGround.test.mjs` | 10,878 | 10.6 KB | JavaScript (ESM) | نص |
| `trailRecord.test.mjs` | 31,943 | 31.2 KB | JavaScript (ESM) | نص |

## `src/layers/ghostMaps/`
**المحتوى التراكمي:** 95,415 بايت (93.2 KB) — 8 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `catalog.js` | 8,075 | 7.9 KB | JavaScript | نص |
| `catalog.test.mjs` | 5,809 | 5.7 KB | JavaScript (ESM) | نص |
| `index.js` | 31,196 | 30.5 KB | JavaScript | نص |
| `kml.js` | 6,589 | 6.4 KB | JavaScript | نص |
| `lifecycle.test.mjs` | 25,891 | 25.3 KB | JavaScript (ESM) | نص |
| `records.js` | 8,115 | 7.9 KB | JavaScript | نص |
| `records.test.mjs` | 7,053 | 6.9 KB | JavaScript (ESM) | نص |
| `source.js` | 2,687 | 2.6 KB | JavaScript | نص |

## `src/layers/gnss/`
**المحتوى التراكمي:** 92,756 بايت (90.6 KB) — 9 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `gnssHeadline.test.mjs` | 1,751 | 1.7 KB | JavaScript (ESM) | نص |
| `index.js` | 18,496 | 18.1 KB | JavaScript | نص |
| `ownership.test.mjs` | 24,205 | 23.6 KB | JavaScript (ESM) | نص |
| `records.js` | 13,825 | 13.5 KB | JavaScript | نص |
| `records.test.mjs` | 19,253 | 18.8 KB | JavaScript (ESM) | نص |
| `source.js` | 2,605 | 2.5 KB | JavaScript | نص |
| `source.test.mjs` | 3,579 | 3.5 KB | JavaScript (ESM) | نص |
| `sourceErrorLocale.test.mjs` | 1,690 | 1.7 KB | JavaScript (ESM) | نص |
| `valueAt.test.mjs` | 7,352 | 7.2 KB | JavaScript (ESM) | نص |

## `src/layers/installations/`
**المحتوى التراكمي:** 144,991 بايت (141.6 KB) — 26 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `classLabel.js` | 1,782 | 1.7 KB | JavaScript | نص |
| `classLabel.packClasses.test.mjs` | 1,046 | 1.0 KB | JavaScript (ESM) | نص |
| `controls.js` | 12,121 | 11.8 KB | JavaScript | نص |
| `index.js` | 1,448 | 1.4 KB | JavaScript | نص |
| `ingestion.js` | 11,588 | 11.3 KB | JavaScript | نص |
| `ingestion.test.mjs` | 3,090 | 3.0 KB | JavaScript (ESM) | نص |
| `installationFeedbackLocale.test.mjs` | 3,447 | 3.4 KB | JavaScript (ESM) | نص |
| `labelBoxClick.test.mjs` | 2,523 | 2.5 KB | JavaScript (ESM) | نص |
| `lifecycle.js` | 3,074 | 3.0 KB | JavaScript | نص |
| `lifecycle.test.mjs` | 1,402 | 1.4 KB | JavaScript (ESM) | نص |
| `model.js` | 4,079 | 4.0 KB | JavaScript | نص |
| `namedMarkers.js` | 11,023 | 10.8 KB | JavaScript | نص |
| `namedMarkers.test.mjs` | 11,733 | 11.5 KB | JavaScript (ESM) | نص |
| `namesLoading.test.mjs` | 4,524 | 4.4 KB | JavaScript (ESM) | نص |
| `navigation.test.mjs` | 6,641 | 6.5 KB | JavaScript (ESM) | نص |
| `policy.js` | 660 | 660 B | JavaScript | نص |
| `rendering.js` | 16,092 | 15.7 KB | JavaScript | نص |
| `rowControls.test.mjs` | 2,359 | 2.3 KB | JavaScript (ESM) | نص |
| `selection.js` | 4,699 | 4.6 KB | JavaScript | نص |
| `selection.test.mjs` | 11,628 | 11.4 KB | JavaScript (ESM) | نص |
| `selectionFill.test.mjs` | 5,092 | 5.0 KB | JavaScript (ESM) | نص |
| `source.js` | 9,372 | 9.2 KB | JavaScript | نص |
| `source.test.mjs` | 8,231 | 8.0 KB | JavaScript (ESM) | نص |
| `state.js` | 1,590 | 1.6 KB | JavaScript | نص |
| `unnamedInstallationTitle.test.mjs` | 2,789 | 2.7 KB | JavaScript (ESM) | نص |
| `viewport.js` | 2,958 | 2.9 KB | JavaScript | نص |

## `src/layers/launches/`
**المحتوى التراكمي:** 312,596 بايت (305.3 KB) — 35 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `camera.js` | 11,459 | 11.2 KB | JavaScript | نص |
| `clickYield.test.mjs` | 3,733 | 3.6 KB | JavaScript (ESM) | نص |
| `controls.js` | 6,282 | 6.1 KB | JavaScript | نص |
| `failedEntry.test.mjs` | 34,468 | 33.7 KB | JavaScript (ESM) | نص |
| `hover.test.mjs` | 8,030 | 7.8 KB | JavaScript (ESM) | نص |
| `index.js` | 2,380 | 2.3 KB | JavaScript | نص |
| `ingestion.js` | 12,101 | 11.8 KB | JavaScript | نص |
| `ingestion.test.mjs` | 10,615 | 10.4 KB | JavaScript (ESM) | نص |
| `labelClick.test.mjs` | 8,330 | 8.1 KB | JavaScript (ESM) | نص |
| `launchPad.js` | 6,124 | 6.0 KB | JavaScript | نص |
| `lifecycle.js` | 15,694 | 15.3 KB | JavaScript | نص |
| `missionCycler.test.mjs` | 7,998 | 7.8 KB | JavaScript (ESM) | نص |
| `missionStatus.i18n.test.mjs` | 3,921 | 3.8 KB | JavaScript (ESM) | نص |
| `model.js` | 9,263 | 9.0 KB | JavaScript | نص |
| `orbitRendering.js` | 6,754 | 6.6 KB | JavaScript | نص |
| `overlays.js` | 19,562 | 19.1 KB | JavaScript | نص |
| `padFlights.test.mjs` | 1,720 | 1.7 KB | JavaScript (ESM) | نص |
| `panel.js` | 19,292 | 18.8 KB | JavaScript | نص |
| `panel.test.mjs` | 10,356 | 10.1 KB | JavaScript (ESM) | نص |
| `paths.js` | 18,130 | 17.7 KB | JavaScript | نص |
| `policy.js` | 2,881 | 2.8 KB | JavaScript | نص |
| `policyHelpers.js` | 7,880 | 7.7 KB | JavaScript | نص |
| `rendering.js` | 26,808 | 26.2 KB | JavaScript | نص |
| `replay.js` | 16,336 | 16.0 KB | JavaScript | نص |
| `replay.test.mjs` | 1,288 | 1.3 KB | JavaScript (ESM) | نص |
| `replayOverlay.test.mjs` | 6,738 | 6.6 KB | JavaScript (ESM) | نص |
| `satelliteIntents.js` | 5,404 | 5.3 KB | JavaScript | نص |
| `satelliteIntents.test.mjs` | 5,868 | 5.7 KB | JavaScript (ESM) | نص |
| `selection.js` | 7,344 | 7.2 KB | JavaScript | نص |
| `selectionFollow.test.mjs` | 3,290 | 3.2 KB | JavaScript (ESM) | نص |
| `source.js` | 1,411 | 1.4 KB | JavaScript | نص |
| `source.test.mjs` | 1,820 | 1.8 KB | JavaScript (ESM) | نص |
| `state.js` | 3,951 | 3.9 KB | JavaScript | نص |
| `testing.js` | 299 | 299 B | JavaScript | نص |
| `worldTime.test.mjs` | 5,066 | 4.9 KB | JavaScript (ESM) | نص |

## `src/layers/localAdsb/`
**المحتوى التراكمي:** 177,968 بايت (173.8 KB) — 16 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `card.i18n.test.mjs` | 3,322 | 3.2 KB | JavaScript (ESM) | نص |
| `card.js` | 6,000 | 5.9 KB | JavaScript | نص |
| `enrichment.js` | 4,581 | 4.5 KB | JavaScript | نص |
| `enrichment.test.mjs` | 3,281 | 3.2 KB | JavaScript (ESM) | نص |
| `feedNames.js` | 803 | 803 B | JavaScript | نص |
| `feeds.js` | 6,776 | 6.6 KB | JavaScript | نص |
| `feeds.test.mjs` | 8,432 | 8.2 KB | JavaScript (ESM) | نص |
| `index.js` | 36,072 | 35.2 KB | JavaScript | نص |
| `index.test.mjs` | 59,585 | 58.2 KB | JavaScript (ESM) | نص |
| `models.js` | 12,598 | 12.3 KB | JavaScript | نص |
| `motion.js` | 14,984 | 14.6 KB | JavaScript | نص |
| `motion.test.mjs` | 8,329 | 8.1 KB | JavaScript (ESM) | نص |
| `policy.js` | 658 | 658 B | JavaScript | نص |
| `proxyRetry.test.mjs` | 3,739 | 3.7 KB | JavaScript (ESM) | نص |
| `status.js` | 5,569 | 5.4 KB | JavaScript | نص |
| `statusLocale.test.mjs` | 3,239 | 3.2 KB | JavaScript (ESM) | نص |

## `src/layers/military/`
**المحتوى التراكمي:** 343,450 بايت (335.4 KB) — 26 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `clockFollow.js` | 3,577 | 3.5 KB | JavaScript | نص |
| `clockFollow.test.mjs` | 2,954 | 2.9 KB | JavaScript (ESM) | نص |
| `feedLatency.test.mjs` | 329 | 329 B | JavaScript (ESM) | نص |
| `icons.js` | 676 | 676 B | JavaScript | نص |
| `index.js` | 3,318 | 3.2 KB | JavaScript | نص |
| `ingestion.js` | 1,428 | 1.4 KB | JavaScript | نص |
| `ingestion.test.mjs` | 3,467 | 3.4 KB | JavaScript (ESM) | نص |
| `lifecycle.js` | 10,242 | 10.0 KB | JavaScript | نص |
| `liveHandover.test.mjs` | 5,656 | 5.5 KB | JavaScript (ESM) | نص |
| `motion.js` | 28,616 | 27.9 KB | JavaScript | نص |
| `ownership.test.mjs` | 11,714 | 11.4 KB | JavaScript (ESM) | نص |
| `policy.js` | 10,229 | 10.0 KB | JavaScript | نص |
| `queries.js` | 36,433 | 35.6 KB | JavaScript | نص |
| `records.js` | 17,533 | 17.1 KB | JavaScript | نص |
| `records.test.mjs` | 21,766 | 21.3 KB | JavaScript (ESM) | نص |
| `rendering.js` | 3,242 | 3.2 KB | JavaScript | نص |
| `snapshotRenderer.js` | 16,200 | 15.8 KB | JavaScript | نص |
| `snapshotRenderer.test.mjs` | 7,447 | 7.3 KB | JavaScript (ESM) | نص |
| `snapshotStale.test.mjs` | 12,706 | 12.4 KB | JavaScript (ESM) | نص |
| `staleHold.test.mjs` | 6,272 | 6.1 KB | JavaScript (ESM) | نص |
| `state.js` | 14,099 | 13.8 KB | JavaScript | نص |
| `testing.js` | 8,675 | 8.5 KB | JavaScript | نص |
| `tracking.js` | 58,808 | 57.4 KB | JavaScript | نص |
| `trail.test.mjs` | 9,029 | 8.8 KB | JavaScript (ESM) | نص |
| `trailFloor.test.mjs` | 22,628 | 22.1 KB | JavaScript (ESM) | نص |
| `trailRecord.test.mjs` | 26,406 | 25.8 KB | JavaScript (ESM) | نص |

## `src/layers/news/`
**المحتوى التراكمي:** 210,516 بايت (205.6 KB) — 10 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `cards.js` | 7,658 | 7.5 KB | JavaScript | نص |
| `cards.test.mjs` | 3,843 | 3.8 KB | JavaScript (ESM) | نص |
| `index.js` | 63,281 | 61.8 KB | JavaScript | نص |
| `layer.test.mjs` | 51,176 | 50.0 KB | JavaScript (ESM) | نص |
| `model.js` | 27,873 | 27.2 KB | JavaScript | نص |
| `model.test.mjs` | 24,194 | 23.6 KB | JavaScript (ESM) | نص |
| `records.js` | 11,850 | 11.6 KB | JavaScript | نص |
| `source.js` | 7,624 | 7.4 KB | JavaScript | نص |
| `source.test.mjs` | 8,301 | 8.1 KB | JavaScript (ESM) | نص |
| `sprites.js` | 4,716 | 4.6 KB | JavaScript | نص |

## `src/layers/osmPlaces/`
**المحتوى التراكمي:** 13,840 بايت (13.5 KB) — 3 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `index.js` | 5,718 | 5.6 KB | JavaScript | نص |
| `index.test.mjs` | 4,673 | 4.6 KB | JavaScript (ESM) | نص |
| `model.js` | 3,449 | 3.4 KB | JavaScript | نص |

## `src/layers/perimeters/`
**المحتوى التراكمي:** 242,281 بايت (236.6 KB) — 37 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `cards.i18n.test.mjs` | 4,365 | 4.3 KB | JavaScript (ESM) | نص |
| `cards.js` | 8,042 | 7.9 KB | JavaScript | نص |
| `cards.test.mjs` | 6,877 | 6.7 KB | JavaScript (ESM) | نص |
| `collinearGrowth.test.mjs` | 1,801 | 1.8 KB | JavaScript (ESM) | نص |
| `context_anchor.test.mjs` | 5,304 | 5.2 KB | JavaScript (ESM) | نص |
| `drawing.js` | 24,959 | 24.4 KB | JavaScript | نص |
| `edgeGroupGrowth.test.mjs` | 1,449 | 1.4 KB | JavaScript (ESM) | نص |
| `edgeWalkBounds.test.mjs` | 2,762 | 2.7 KB | JavaScript (ESM) | نص |
| `edges.js` | 12,067 | 11.8 KB | JavaScript | نص |
| `edges.test.mjs` | 2,275 | 2.2 KB | JavaScript (ESM) | نص |
| `fillBudgetReplacements.test.mjs` | 2,094 | 2.0 KB | JavaScript (ESM) | نص |
| `filteredSnapshot.test.mjs` | 2,062 | 2.0 KB | JavaScript (ESM) | نص |
| `followup_scope_positions.test.mjs` | 2,259 | 2.2 KB | JavaScript (ESM) | نص |
| `id-encoding.test.mjs` | 2,230 | 2.2 KB | JavaScript (ESM) | نص |
| `inciweb.js` | 5,447 | 5.3 KB | JavaScript | نص |
| `inciweb.test.mjs` | 10,057 | 9.8 KB | JavaScript (ESM) | نص |
| `incremental.test.mjs` | 15,104 | 14.8 KB | JavaScript (ESM) | نص |
| `index.js` | 26,446 | 25.8 KB | JavaScript | نص |
| `interrupted-read-lifecycle.test.mjs` | 2,136 | 2.1 KB | JavaScript (ESM) | نص |
| `labelBudget.test.mjs` | 3,623 | 3.5 KB | JavaScript (ESM) | نص |
| `labelIncumbents.test.mjs` | 1,556 | 1.5 KB | JavaScript (ESM) | نص |
| `labelLocale.test.mjs` | 1,850 | 1.8 KB | JavaScript (ESM) | نص |
| `labelReenable.test.mjs` | 1,375 | 1.3 KB | JavaScript (ESM) | نص |
| `markers.test.mjs` | 6,245 | 6.1 KB | JavaScript (ESM) | نص |
| `ownership.test.mjs` | 42,635 | 41.6 KB | JavaScript (ESM) | نص |
| `pick-during-swap.test.mjs` | 2,132 | 2.1 KB | JavaScript (ESM) | نص |
| `pointer_scope_counts_drawn_fire.test.mjs` | 1,601 | 1.6 KB | JavaScript (ESM) | نص |
| `radius_followup_distance.test.mjs` | 1,567 | 1.5 KB | JavaScript (ESM) | نص |
| `records.js` | 9,031 | 8.8 KB | JavaScript | نص |
| `records.test.mjs` | 13,708 | 13.4 KB | JavaScript (ESM) | نص |
| `seamOldMidpoint.test.mjs` | 2,092 | 2.0 KB | JavaScript (ESM) | نص |
| `source.js` | 983 | 983 B | JavaScript | نص |
| `source.test.mjs` | 5,500 | 5.4 KB | JavaScript (ESM) | نص |
| `staged-state.test.mjs` | 3,108 | 3.0 KB | JavaScript (ESM) | نص |
| `subdividedEdge.test.mjs` | 2,914 | 2.8 KB | JavaScript (ESM) | نص |
| `view_scope_counts_drawn_fire.test.mjs` | 2,251 | 2.2 KB | JavaScript (ESM) | نص |
| `withoutSetDrawn.test.mjs` | 2,374 | 2.3 KB | JavaScript (ESM) | نص |

## `src/layers/radio/`
**المحتوى التراكمي:** 204,997 بايت (200.2 KB) — 30 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `catalogModel.js` | 3,334 | 3.3 KB | JavaScript | نص |
| `categories.js` | 4,422 | 4.3 KB | JavaScript | نص |
| `categories.test.mjs` | 5,027 | 4.9 KB | JavaScript (ESM) | نص |
| `clustering.js` | 9,110 | 8.9 KB | JavaScript | نص |
| `controls.js` | 6,891 | 6.7 KB | JavaScript | نص |
| `index.js` | 6,685 | 6.5 KB | JavaScript | نص |
| `ingestion.js` | 8,081 | 7.9 KB | JavaScript | نص |
| `ingestionErrors.i18n.test.mjs` | 2,678 | 2.6 KB | JavaScript (ESM) | نص |
| `interaction.js` | 4,292 | 4.2 KB | JavaScript | نص |
| `interaction.test.mjs` | 3,851 | 3.8 KB | JavaScript (ESM) | نص |
| `labels.js` | 6,970 | 6.8 KB | JavaScript | نص |
| `lifecycle.js` | 5,139 | 5.0 KB | JavaScript | نص |
| `lifecycle.test.mjs` | 4,039 | 3.9 KB | JavaScript (ESM) | نص |
| `localReceiver.test.mjs` | 10,528 | 10.3 KB | JavaScript (ESM) | نص |
| `model.js` | 4,823 | 4.7 KB | JavaScript | نص |
| `navigation.js` | 11,771 | 11.5 KB | JavaScript | نص |
| `pinnedStream.test.mjs` | 14,717 | 14.4 KB | JavaScript (ESM) | نص |
| `playback.js` | 14,118 | 13.8 KB | JavaScript | نص |
| `policy.js` | 4,507 | 4.4 KB | JavaScript | نص |
| `presentation.js` | 4,835 | 4.7 KB | JavaScript | نص |
| `queries.js` | 4,840 | 4.7 KB | JavaScript | نص |
| `rendering.js` | 21,097 | 20.6 KB | JavaScript | نص |
| `rendering.test.mjs` | 4,653 | 4.5 KB | JavaScript (ESM) | نص |
| `selection.js` | 13,572 | 13.3 KB | JavaScript | نص |
| `source.js` | 1,104 | 1.1 KB | JavaScript | نص |
| `source.test.mjs` | 3,217 | 3.1 KB | JavaScript (ESM) | نص |
| `state.js` | 2,933 | 2.9 KB | JavaScript | نص |
| `tuning.js` | 7,758 | 7.6 KB | JavaScript | نص |
| `tuningNoise.js` | 5,360 | 5.2 KB | JavaScript | نص |
| `volume.js` | 4,645 | 4.5 KB | JavaScript | نص |

## `src/layers/rail/`
**المحتوى التراكمي:** 390,714 بايت (381.6 KB) — 32 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `analystRecords.test.mjs` | 1,604 | 1.6 KB | JavaScript (ESM) | نص |
| `cockpitSubject.js` | 12,155 | 11.9 KB | JavaScript | نص |
| `cockpitSubject.test.mjs` | 24,378 | 23.8 KB | JavaScript (ESM) | نص |
| `controls.js` | 8,692 | 8.5 KB | JavaScript | نص |
| `dedupe.js` | 14,148 | 13.8 KB | JavaScript | نص |
| `dedupe.test.mjs` | 13,823 | 13.5 KB | JavaScript (ESM) | نص |
| `focus.js` | 1,892 | 1.8 KB | JavaScript | نص |
| `focus.test.mjs` | 14,283 | 13.9 KB | JavaScript (ESM) | نص |
| `groundHeight.test.mjs` | 18,736 | 18.3 KB | JavaScript (ESM) | نص |
| `index.js` | 9,093 | 8.9 KB | JavaScript | نص |
| `ingestion.js` | 17,741 | 17.3 KB | JavaScript | نص |
| `layerStats.test.mjs` | 4,132 | 4.0 KB | JavaScript (ESM) | نص |
| `lifecycle.js` | 5,108 | 5.0 KB | JavaScript | نص |
| `liveOnly.test.mjs` | 13,865 | 13.5 KB | JavaScript (ESM) | نص |
| `pathBinding.js` | 10,791 | 10.5 KB | JavaScript | نص |
| `pathBinding.test.mjs` | 15,723 | 15.4 KB | JavaScript (ESM) | نص |
| `policy.js` | 13,670 | 13.3 KB | JavaScript | نص |
| `policy.test.mjs` | 15,524 | 15.2 KB | JavaScript (ESM) | نص |
| `railBadgeArt.js` | 545 | 545 B | JavaScript | نص |
| `rendering.js` | 41,411 | 40.4 KB | JavaScript | نص |
| `routeDisplay.js` | 23,482 | 22.9 KB | JavaScript | نص |
| `routeLines.js` | 11,681 | 11.4 KB | JavaScript | نص |
| `routeLines.test.mjs` | 12,694 | 12.4 KB | JavaScript (ESM) | نص |
| `schedules.js` | 17,251 | 16.8 KB | JavaScript | نص |
| `schedules.test.mjs` | 19,442 | 19.0 KB | JavaScript (ESM) | نص |
| `selection.js` | 7,601 | 7.4 KB | JavaScript | نص |
| `source.js` | 2,442 | 2.4 KB | JavaScript | نص |
| `source.test.mjs` | 6,629 | 6.5 KB | JavaScript (ESM) | نص |
| `stopLabels.js` | 9,530 | 9.3 KB | JavaScript | نص |
| `stopLabels.test.mjs` | 9,087 | 8.9 KB | JavaScript (ESM) | نص |
| `viewport.js` | 10,054 | 9.8 KB | JavaScript | نص |
| `views.test.mjs` | 3,507 | 3.4 KB | JavaScript (ESM) | نص |

## `src/layers/recentImagery/`
**المحتوى التراكمي:** 293,928 بايت (287.0 KB) — 15 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `catalog.js` | 7,462 | 7.3 KB | JavaScript | نص |
| `catalog.test.mjs` | 11,828 | 11.6 KB | JavaScript (ESM) | نص |
| `display.js` | 1,870 | 1.8 KB | JavaScript | نص |
| `index.js` | 54,028 | 52.8 KB | JavaScript | نص |
| `index.test.mjs` | 78,128 | 76.3 KB | JavaScript (ESM) | نص |
| `model.js` | 25,598 | 25.0 KB | JavaScript | نص |
| `model.test.mjs` | 19,425 | 19.0 KB | JavaScript (ESM) | نص |
| `rendering.js` | 14,095 | 13.8 KB | JavaScript | نص |
| `rendering.test.mjs` | 18,302 | 17.9 KB | JavaScript (ESM) | نص |
| `source.js` | 5,979 | 5.8 KB | JavaScript | نص |
| `source.test.mjs` | 10,089 | 9.9 KB | JavaScript (ESM) | نص |
| `testDoubles.mjs` | 10,031 | 9.8 KB | JavaScript (ESM) | نص |
| `thumbnails.js` | 10,902 | 10.6 KB | JavaScript | نص |
| `thumbnails.test.mjs` | 19,094 | 18.6 KB | JavaScript (ESM) | نص |
| `valueAt.test.mjs` | 7,097 | 6.9 KB | JavaScript (ESM) | نص |

## `src/layers/satellites/`
**المحتوى التراكمي:** 786,735 بايت (768.3 KB) — 61 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `catalog.js` | 9,945 | 9.7 KB | JavaScript | نص |
| `classes.js` | 22,012 | 21.5 KB | JavaScript | نص |
| `classes.test.mjs` | 16,867 | 16.5 KB | JavaScript (ESM) | نص |
| `clickSelect.test.mjs` | 18,106 | 17.7 KB | JavaScript (ESM) | نص |
| `cockpitSubject.js` | 16,994 | 16.6 KB | JavaScript | نص |
| `cockpitSubject.test.mjs` | 34,412 | 33.6 KB | JavaScript (ESM) | نص |
| `controls.js` | 31,019 | 30.3 KB | JavaScript | نص |
| `index.js` | 3,574 | 3.5 KB | JavaScript | نص |
| `ingestion.js` | 16,143 | 15.8 KB | JavaScript | نص |
| `ingestion.test.mjs` | 11,584 | 11.3 KB | JavaScript (ESM) | نص |
| `interaction.js` | 6,159 | 6.0 KB | JavaScript | نص |
| `interaction.test.mjs` | 2,273 | 2.2 KB | JavaScript (ESM) | نص |
| `issArticulation.js` | 26,533 | 25.9 KB | JavaScript | نص |
| `issArticulation.test.mjs` | 8,160 | 8.0 KB | JavaScript (ESM) | نص |
| `issCommand.js` | 4,068 | 4.0 KB | JavaScript | نص |
| `issCommand.test.mjs` | 5,418 | 5.3 KB | JavaScript (ESM) | نص |
| `issModel.js` | 3,583 | 3.5 KB | JavaScript | نص |
| `issModel.test.mjs` | 5,731 | 5.6 KB | JavaScript (ESM) | نص |
| `issMounts.js` | 9,834 | 9.6 KB | JavaScript | نص |
| `issMounts.test.mjs` | 7,682 | 7.5 KB | JavaScript (ESM) | نص |
| `issStation.js` | 6,819 | 6.7 KB | JavaScript | نص |
| `issTelemetry.js` | 10,845 | 10.6 KB | JavaScript | نص |
| `issTelemetry.test.mjs` | 17,286 | 16.9 KB | JavaScript (ESM) | نص |
| `labels.js` | 4,362 | 4.3 KB | JavaScript | نص |
| `lifecycle.js` | 8,619 | 8.4 KB | JavaScript | نص |
| `motion.js` | 2,851 | 2.8 KB | JavaScript | نص |
| `motion.test.mjs` | 2,645 | 2.6 KB | JavaScript (ESM) | نص |
| `nearestPositions.test.mjs` | 2,931 | 2.9 KB | JavaScript (ESM) | نص |
| `offCesium.test.mjs` | 19,952 | 19.5 KB | JavaScript (ESM) | نص |
| `orbits.js` | 16,150 | 15.8 KB | JavaScript | نص |
| `orbitsBehindEarth.test.mjs` | 5,769 | 5.6 KB | JavaScript (ESM) | نص |
| `policy.js` | 15,816 | 15.4 KB | JavaScript | نص |
| `reckon.test.mjs` | 5,415 | 5.3 KB | JavaScript (ESM) | نص |
| `records.js` | 7,998 | 7.8 KB | JavaScript | نص |
| `rendering.js` | 49,207 | 48.1 KB | JavaScript | نص |
| `sensors.js` | 6,935 | 6.8 KB | JavaScript | نص |
| `sensors.test.mjs` | 12,180 | 11.9 KB | JavaScript (ESM) | نص |
| `source.js` | 2,571 | 2.5 KB | JavaScript | نص |
| `source.test.mjs` | 5,694 | 5.6 KB | JavaScript (ESM) | نص |
| `stale.test.mjs` | 11,644 | 11.4 KB | JavaScript (ESM) | نص |
| `state.js` | 6,814 | 6.7 KB | JavaScript | نص |
| `stationModel.js` | 38,292 | 37.4 KB | JavaScript | نص |
| `stationModel.test.mjs` | 40,729 | 39.8 KB | JavaScript (ESM) | نص |
| `stationModels.js` | 3,766 | 3.7 KB | JavaScript | نص |
| `stationModels.test.mjs` | 3,322 | 3.2 KB | JavaScript (ESM) | نص |
| `stationPanel.js` | 12,487 | 12.2 KB | JavaScript | نص |
| `stationPanel.test.mjs` | 12,284 | 12.0 KB | JavaScript (ESM) | نص |
| `stationResume.test.mjs` | 3,797 | 3.7 KB | JavaScript (ESM) | نص |
| `testing.js` | 9,191 | 9.0 KB | JavaScript | نص |
| `tiangongArticulation.js` | 16,991 | 16.6 KB | JavaScript | نص |
| `tiangongArticulation.test.mjs` | 9,052 | 8.8 KB | JavaScript (ESM) | نص |
| `tiangongJoints.js` | 6,625 | 6.5 KB | JavaScript | نص |
| `tiangongModel.js` | 2,662 | 2.6 KB | JavaScript | نص |
| `tiangongModel.test.mjs` | 4,493 | 4.4 KB | JavaScript (ESM) | نص |
| `tiangongMounts.js` | 5,084 | 5.0 KB | JavaScript | نص |
| `tiangongMounts.test.mjs` | 5,308 | 5.2 KB | JavaScript (ESM) | نص |
| `tiangongStation.js` | 3,368 | 3.3 KB | JavaScript | نص |
| `tiangongStation.test.mjs` | 5,862 | 5.7 KB | JavaScript (ESM) | نص |
| `tracking.js` | 28,490 | 27.8 KB | JavaScript | نص |
| `viewSprites.js` | 51,999 | 50.8 KB | JavaScript | نص |
| `viewSprites.test.mjs` | 40,333 | 39.4 KB | JavaScript (ESM) | نص |

## `src/layers/shipwrecks/`
**المحتوى التراكمي:** 74,744 بايت (73.0 KB) — 12 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `cards.js` | 4,358 | 4.3 KB | JavaScript | نص |
| `cards.test.mjs` | 2,219 | 2.2 KB | JavaScript (ESM) | نص |
| `eras.js` | 682 | 682 B | JavaScript | نص |
| `eras.test.mjs` | 525 | 525 B | JavaScript (ESM) | نص |
| `index.js` | 17,977 | 17.6 KB | JavaScript | نص |
| `index.test.mjs` | 15,173 | 14.8 KB | JavaScript (ESM) | نص |
| `period.js` | 2,764 | 2.7 KB | JavaScript | نص |
| `period.test.mjs` | 1,987 | 1.9 KB | JavaScript (ESM) | نص |
| `records.js` | 16,124 | 15.7 KB | JavaScript | نص |
| `records.test.mjs` | 10,307 | 10.1 KB | JavaScript (ESM) | نص |
| `source.js` | 1,664 | 1.6 KB | JavaScript | نص |
| `source.test.mjs` | 964 | 964 B | JavaScript (ESM) | نص |

## `src/layers/streetLevel/`
**المحتوى التراكمي:** 1,006,485 بايت (982.9 KB) — 83 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `providers/` | 475,821 | 464.7 KB | 37 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `cameraFraming.js` | 3,233 | 3.2 KB | JavaScript | نص |
| `cameraFraming.test.mjs` | 5,525 | 5.4 KB | JavaScript (ESM) | نص |
| `credits.js` | 1,117 | 1.1 KB | JavaScript | نص |
| `filter.js` | 1,955 | 1.9 KB | JavaScript | نص |
| `filter.test.mjs` | 3,140 | 3.1 KB | JavaScript (ESM) | نص |
| `glyphs.js` | 2,377 | 2.3 KB | JavaScript | نص |
| `groundClick.js` | 1,760 | 1.7 KB | JavaScript | نص |
| `groundClick.test.mjs` | 4,757 | 4.6 KB | JavaScript (ESM) | نص |
| `imageSize.js` | 2,370 | 2.3 KB | JavaScript | نص |
| `imageSize.test.mjs` | 2,586 | 2.5 KB | JavaScript (ESM) | نص |
| `index.js` | 57,638 | 56.3 KB | JavaScript | نص |
| `index.test.mjs` | 89,114 | 87.0 KB | JavaScript (ESM) | نص |
| `limiter.js` | 1,174 | 1.1 KB | JavaScript | نص |
| `limiter.test.mjs` | 2,909 | 2.8 KB | JavaScript (ESM) | نص |
| `lineCoverage.js` | 29,989 | 29.3 KB | JavaScript | نص |
| `lineCoverage.test.mjs` | 39,916 | 39.0 KB | JavaScript (ESM) | نص |
| `marker.js` | 3,564 | 3.5 KB | JavaScript | نص |
| `marker.test.mjs` | 5,103 | 5.0 KB | JavaScript (ESM) | نص |
| `panorama.js` | 7,262 | 7.1 KB | JavaScript | نص |
| `panorama.test.mjs` | 5,445 | 5.3 KB | JavaScript (ESM) | نص |
| `params.js` | 1,798 | 1.8 KB | JavaScript | نص |
| `params.test.mjs` | 2,041 | 2.0 KB | JavaScript (ESM) | نص |
| `photoViewer.js` | 43,015 | 42.0 KB | JavaScript | نص |
| `photoViewer.test.mjs` | 37,449 | 36.6 KB | JavaScript (ESM) | نص |
| `photoViewers.js` | 3,716 | 3.6 KB | JavaScript | نص |
| `photoViewers.test.mjs` | 7,192 | 7.0 KB | JavaScript (ESM) | نص |
| `photos.js` | 4,711 | 4.6 KB | JavaScript | نص |
| `policy.js` | 2,579 | 2.5 KB | JavaScript | نص |
| `providerSwitches.test.mjs` | 4,656 | 4.5 KB | JavaScript (ESM) | نص |
| `registry.js` | 11,815 | 11.5 KB | JavaScript | نص |
| `registry.test.mjs` | 3,678 | 3.6 KB | JavaScript (ESM) | نص |
| `selection.js` | 4,301 | 4.2 KB | JavaScript | نص |
| `selection.test.mjs` | 17,076 | 16.7 KB | JavaScript (ESM) | نص |
| `sequenceCones.js` | 13,294 | 13.0 KB | JavaScript | نص |
| `sequenceCones.test.mjs` | 15,802 | 15.4 KB | JavaScript (ESM) | نص |
| `state.js` | 2,412 | 2.4 KB | JavaScript | نص |
| `tileCache.js` | 1,011 | 1,011 B | JavaScript | نص |
| `tileCache.test.mjs` | 1,394 | 1.4 KB | JavaScript (ESM) | نص |
| `tileMath.js` | 5,040 | 4.9 KB | JavaScript | نص |
| `tileMath.test.mjs` | 6,468 | 6.3 KB | JavaScript (ESM) | نص |
| `uiState.js` | 4,001 | 3.9 KB | JavaScript | نص |
| `uiState.test.mjs` | 6,609 | 6.5 KB | JavaScript (ESM) | نص |
| `view.js` | 6,976 | 6.8 KB | JavaScript | نص |
| `view.test.mjs` | 9,030 | 8.8 KB | JavaScript (ESM) | نص |
| `viewerHost.js` | 15,318 | 15.0 KB | JavaScript | نص |
| `viewerHost.test.mjs` | 28,348 | 27.7 KB | JavaScript (ESM) | نص |

## `src/layers/streetLevel/providers/`
**المحتوى التراكمي:** 475,821 بايت (464.7 KB) — 37 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `google/` | 76,301 | 74.5 KB | 7 |
| `kartaview/` | 180,175 | 176.0 KB | 10 |
| `mapillary/` | 72,049 | 70.4 KB | 10 |
| `panoramax/` | 147,296 | 143.8 KB | 10 |

## `src/layers/streetLevel/providers/google/`
**المحتوى التراكمي:** 76,301 بايت (74.5 KB) — 7 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `index.js` | 5,782 | 5.6 KB | JavaScript | نص |
| `mapsLoader.js` | 2,994 | 2.9 KB | JavaScript | نص |
| `mapsLoader.test.mjs` | 5,931 | 5.8 KB | JavaScript (ESM) | نص |
| `policy.js` | 2,602 | 2.5 KB | JavaScript | نص |
| `provider.test.mjs` | 10,813 | 10.6 KB | JavaScript (ESM) | نص |
| `viewer.js` | 16,611 | 16.2 KB | JavaScript | نص |
| `viewer.test.mjs` | 31,568 | 30.8 KB | JavaScript (ESM) | نص |

## `src/layers/streetLevel/providers/kartaview/`
**المحتوى التراكمي:** 180,175 بايت (176.0 KB) — 10 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `decode.js` | 6,355 | 6.2 KB | JavaScript | نص |
| `decode.test.mjs` | 6,212 | 6.1 KB | JavaScript (ESM) | نص |
| `index.js` | 22,079 | 21.6 KB | JavaScript | نص |
| `policy.js` | 15,762 | 15.4 KB | JavaScript | نص |
| `policy.test.mjs` | 12,603 | 12.3 KB | JavaScript (ESM) | نص |
| `provider.test.mjs` | 40,056 | 39.1 KB | JavaScript (ESM) | نص |
| `source.js` | 14,588 | 14.2 KB | JavaScript | نص |
| `source.test.mjs` | 22,775 | 22.2 KB | JavaScript (ESM) | نص |
| `viewer.js` | 3,550 | 3.5 KB | JavaScript | نص |
| `viewer.test.mjs` | 36,195 | 35.3 KB | JavaScript (ESM) | نص |

## `src/layers/streetLevel/providers/mapillary/`
**المحتوى التراكمي:** 72,049 بايت (70.4 KB) — 10 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `coverageFixture.mjs` | 3,549 | 3.5 KB | JavaScript (ESM) | نص |
| `decode.js` | 1,870 | 1.8 KB | JavaScript | نص |
| `decode.test.mjs` | 4,932 | 4.8 KB | JavaScript (ESM) | نص |
| `index.js` | 9,907 | 9.7 KB | JavaScript | نص |
| `policy.js` | 3,596 | 3.5 KB | JavaScript | نص |
| `provider.test.mjs` | 12,792 | 12.5 KB | JavaScript (ESM) | نص |
| `replacePlay.test.mjs` | 7,787 | 7.6 KB | JavaScript (ESM) | نص |
| `source.js` | 6,048 | 5.9 KB | JavaScript | نص |
| `source.test.mjs` | 8,940 | 8.7 KB | JavaScript (ESM) | نص |
| `viewer.js` | 12,628 | 12.3 KB | JavaScript | نص |

## `src/layers/streetLevel/providers/panoramax/`
**المحتوى التراكمي:** 147,296 بايت (143.8 KB) — 10 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `decode.js` | 7,460 | 7.3 KB | JavaScript | نص |
| `decode.test.mjs` | 7,953 | 7.8 KB | JavaScript (ESM) | نص |
| `index.js` | 20,117 | 19.6 KB | JavaScript | نص |
| `policy.js` | 11,732 | 11.5 KB | JavaScript | نص |
| `policy.test.mjs` | 10,210 | 10.0 KB | JavaScript (ESM) | نص |
| `provider.test.mjs` | 44,340 | 43.3 KB | JavaScript (ESM) | نص |
| `source.js` | 10,758 | 10.5 KB | JavaScript | نص |
| `source.test.mjs` | 18,420 | 18.0 KB | JavaScript (ESM) | نص |
| `viewer.js` | 3,653 | 3.6 KB | JavaScript | نص |
| `viewer.test.mjs` | 12,653 | 12.4 KB | JavaScript (ESM) | نص |

## `src/layers/submarineCables/`
**المحتوى التراكمي:** 87,338 بايت (85.3 KB) — 16 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `bundledSource.js` | 1,484 | 1.4 KB | JavaScript | نص |
| `bundledSource.test.mjs` | 953 | 953 B | JavaScript (ESM) | نص |
| `geometry.js` | 3,098 | 3.0 KB | JavaScript | نص |
| `index.js` | 1,601 | 1.6 KB | JavaScript | نص |
| `ingestion.js` | 3,456 | 3.4 KB | JavaScript | نص |
| `interaction.js` | 1,766 | 1.7 KB | JavaScript | نص |
| `interaction.test.mjs` | 2,424 | 2.4 KB | JavaScript (ESM) | نص |
| `lifecycle.js` | 5,430 | 5.3 KB | JavaScript | نص |
| `overlay.js` | 11,384 | 11.1 KB | JavaScript | نص |
| `pin.js` | 2,595 | 2.5 KB | JavaScript | نص |
| `policy.js` | 3,426 | 3.3 KB | JavaScript | نص |
| `records.js` | 8,917 | 8.7 KB | JavaScript | نص |
| `records.test.mjs` | 15,008 | 14.7 KB | JavaScript (ESM) | نص |
| `rendering.js` | 21,720 | 21.2 KB | JavaScript | نص |
| `state.js` | 2,401 | 2.3 KB | JavaScript | نص |
| `surface.js` | 1,675 | 1.6 KB | JavaScript | نص |

## `src/layers/traffic/`
**المحتوى التراكمي:** 464,281 بايت (453.4 KB) — 41 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `animation.js` | 14,121 | 13.8 KB | JavaScript | نص |
| `controls.js` | 19,697 | 19.2 KB | JavaScript | نص |
| `deadline.test.mjs` | 15,431 | 15.1 KB | JavaScript (ESM) | نص |
| `feedPresentation.i18n.test.mjs` | 848 | 848 B | JavaScript (ESM) | نص |
| `flow.js` | 23,630 | 23.1 KB | JavaScript | نص |
| `flowDecode.js` | 3,127 | 3.1 KB | JavaScript | نص |
| `flowSource.js` | 5,510 | 5.4 KB | JavaScript | نص |
| `footprint.js` | 5,845 | 5.7 KB | JavaScript | نص |
| `footprint.test.mjs` | 4,093 | 4.0 KB | JavaScript (ESM) | نص |
| `heatLines.test.mjs` | 6,287 | 6.1 KB | JavaScript (ESM) | نص |
| `hostModes.test.mjs` | 11,435 | 11.2 KB | JavaScript (ESM) | نص |
| `index.js` | 2,413 | 2.4 KB | JavaScript | نص |
| `ingestion.js` | 24,279 | 23.7 KB | JavaScript | نص |
| `lifecycle.js` | 8,054 | 7.9 KB | JavaScript | نص |
| `meshFloorAtReplacement.test.mjs` | 4,154 | 4.1 KB | JavaScript (ESM) | نص |
| `model.js` | 18,973 | 18.5 KB | JavaScript | نص |
| `motion.test.mjs` | 31,196 | 30.5 KB | JavaScript (ESM) | نص |
| `navigation.test.mjs` | 19,848 | 19.4 KB | JavaScript (ESM) | نص |
| `policy.js` | 6,651 | 6.5 KB | JavaScript | نص |
| `records.js` | 4,643 | 4.5 KB | JavaScript | نص |
| `records.test.mjs` | 7,015 | 6.9 KB | JavaScript (ESM) | نص |
| `renderDemand.test.mjs` | 1,484 | 1.4 KB | JavaScript (ESM) | نص |
| `rendering.js` | 12,634 | 12.3 KB | JavaScript | نص |
| `retention.js` | 10,855 | 10.6 KB | JavaScript | نص |
| `roadLoadCost.test.mjs` | 13,943 | 13.6 KB | JavaScript (ESM) | نص |
| `roadModes.js` | 13,108 | 12.8 KB | JavaScript | نص |
| `roadModes.test.mjs` | 27,612 | 27.0 KB | JavaScript (ESM) | نص |
| `roadStatus.i18n.test.mjs` | 4,612 | 4.5 KB | JavaScript (ESM) | نص |
| `snapshotSurfaceIsolation.test.mjs` | 3,609 | 3.5 KB | JavaScript (ESM) | نص |
| `source.js` | 17,878 | 17.5 KB | JavaScript | نص |
| `source.test.mjs` | 36,556 | 35.7 KB | JavaScript (ESM) | نص |
| `state.js` | 10,888 | 10.6 KB | JavaScript | نص |
| `streaming.test.mjs` | 5,648 | 5.5 KB | JavaScript (ESM) | نص |
| `style.js` | 6,137 | 6.0 KB | JavaScript | نص |
| `style.test.mjs` | 3,168 | 3.1 KB | JavaScript (ESM) | نص |
| `surface.js` | 16,242 | 15.9 KB | JavaScript | نص |
| `surface.test.mjs` | 14,283 | 13.9 KB | JavaScript (ESM) | نص |
| `timing.js` | 14,053 | 13.7 KB | JavaScript | نص |
| `timing.test.mjs` | 2,861 | 2.8 KB | JavaScript (ESM) | نص |
| `viewport.js` | 8,430 | 8.2 KB | JavaScript | نص |
| `warmDemAtReplacement.test.mjs` | 3,030 | 3.0 KB | JavaScript (ESM) | نص |

## `src/layers/transit/`
**المحتوى التراكمي:** 426,600 بايت (416.6 KB) — 26 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `clickSelect.test.mjs` | 4,824 | 4.7 KB | JavaScript (ESM) | نص |
| `cockpitSubject.js` | 8,230 | 8.0 KB | JavaScript | نص |
| `height.js` | 15,741 | 15.4 KB | JavaScript | نص |
| `height.test.mjs` | 35,786 | 34.9 KB | JavaScript (ESM) | نص |
| `index.js` | 3,182 | 3.1 KB | JavaScript | نص |
| `ingestion.js` | 17,450 | 17.0 KB | JavaScript | نص |
| `lifecycle.js` | 7,470 | 7.3 KB | JavaScript | نص |
| `lifecycle.test.mjs` | 163,754 | 159.9 KB | JavaScript (ESM) | نص |
| `policy.js` | 18,318 | 17.9 KB | JavaScript | نص |
| `qaMetrics.js` | 12,445 | 12.2 KB | JavaScript | نص |
| `qaMetrics.test.mjs` | 12,315 | 12.0 KB | JavaScript (ESM) | نص |
| `queries.js` | 12,093 | 11.8 KB | JavaScript | نص |
| `queries.test.mjs` | 1,354 | 1.3 KB | JavaScript (ESM) | نص |
| `refreshErrorRepaint.test.mjs` | 3,323 | 3.2 KB | JavaScript (ESM) | نص |
| `rendering.js` | 46,982 | 45.9 KB | JavaScript | نص |
| `selection.js` | 8,776 | 8.6 KB | JavaScript | نص |
| `selectionCopy.i18n.test.mjs` | 2,559 | 2.5 KB | JavaScript (ESM) | نص |
| `source.js` | 1,728 | 1.7 KB | JavaScript | نص |
| `source.test.mjs` | 1,408 | 1.4 KB | JavaScript (ESM) | نص |
| `state.js` | 5,839 | 5.7 KB | JavaScript | نص |
| `testing.js` | 11,726 | 11.5 KB | JavaScript | نص |
| `trails.js` | 12,731 | 12.4 KB | JavaScript | نص |
| `trails.test.mjs` | 3,209 | 3.1 KB | JavaScript (ESM) | نص |
| `viewport.js` | 5,295 | 5.2 KB | JavaScript | نص |
| `views.test.mjs` | 6,314 | 6.2 KB | JavaScript (ESM) | نص |
| `vocabulary.test.mjs` | 3,748 | 3.7 KB | JavaScript (ESM) | نص |

## `src/layers/vessels/`
**المحتوى التراكمي:** 432,557 بايت (422.4 KB) — 47 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `cameraArea.js` | 878 | 878 B | JavaScript | نص |
| `cameraArea.test.mjs` | 2,325 | 2.3 KB | JavaScript (ESM) | نص |
| `cards.js` | 10,094 | 9.9 KB | JavaScript | نص |
| `cards.test.mjs` | 2,712 | 2.6 KB | JavaScript (ESM) | نص |
| `categories.test.mjs` | 16,676 | 16.3 KB | JavaScript (ESM) | نص |
| `categoryCounts.test.mjs` | 5,547 | 5.4 KB | JavaScript (ESM) | نص |
| `clickSelect.test.mjs` | 8,650 | 8.4 KB | JavaScript (ESM) | نص |
| `clockFollow.test.mjs` | 10,364 | 10.1 KB | JavaScript (ESM) | نص |
| `cockpitSubject.js` | 5,175 | 5.1 KB | JavaScript | نص |
| `cockpitSubject.test.mjs` | 4,419 | 4.3 KB | JavaScript (ESM) | نص |
| `controls.js` | 3,125 | 3.1 KB | JavaScript | نص |
| `evidence.js` | 1,893 | 1.8 KB | JavaScript | نص |
| `hiddenCategoryBridgeRelease.test.mjs` | 1,483 | 1.4 KB | JavaScript (ESM) | نص |
| `hiddenCategoryRefresh.test.mjs` | 2,829 | 2.8 KB | JavaScript (ESM) | نص |
| `hiddenCategorySelection.test.mjs` | 3,001 | 2.9 KB | JavaScript (ESM) | نص |
| `index.js` | 4,059 | 4.0 KB | JavaScript | نص |
| `ingestion.js` | 13,681 | 13.4 KB | JavaScript | نص |
| `ingestion.test.mjs` | 5,730 | 5.6 KB | JavaScript (ESM) | نص |
| `legacyContactIds.test.mjs` | 1,126 | 1.1 KB | JavaScript (ESM) | نص |
| `lifecycle.js` | 9,936 | 9.7 KB | JavaScript | نص |
| `motion.js` | 6,314 | 6.2 KB | JavaScript | نص |
| `motion.test.mjs` | 4,182 | 4.1 KB | JavaScript (ESM) | نص |
| `motionSegments.test.mjs` | 19,004 | 18.6 KB | JavaScript (ESM) | نص |
| `overGround.test.mjs` | 21,097 | 20.6 KB | JavaScript (ESM) | نص |
| `ownership.test.mjs` | 22,594 | 22.1 KB | JavaScript (ESM) | نص |
| `photos.js` | 2,116 | 2.1 KB | JavaScript | نص |
| `photos.test.mjs` | 2,961 | 2.9 KB | JavaScript (ESM) | نص |
| `placement.test.mjs` | 5,511 | 5.4 KB | JavaScript (ESM) | نص |
| `policy.js` | 4,315 | 4.2 KB | JavaScript | نص |
| `queries.js` | 39,970 | 39.0 KB | JavaScript | نص |
| `radarContacts.test.mjs` | 5,877 | 5.7 KB | JavaScript (ESM) | نص |
| `radarHiddenCategories.test.mjs` | 1,079 | 1.1 KB | JavaScript (ESM) | نص |
| `recordPolicy.js` | 313 | 313 B | JavaScript | نص |
| `records.js` | 9,393 | 9.2 KB | JavaScript | نص |
| `records.test.mjs` | 7,226 | 7.1 KB | JavaScript (ESM) | نص |
| `renderGovernor.test.mjs` | 27,936 | 27.3 KB | JavaScript (ESM) | نص |
| `rendering.js` | 79,816 | 77.9 KB | JavaScript | نص |
| `selection.js` | 13,214 | 12.9 KB | JavaScript | نص |
| `selection.test.mjs` | 2,709 | 2.6 KB | JavaScript (ESM) | نص |
| `snapshotRenderer.js` | 3,498 | 3.4 KB | JavaScript | نص |
| `state.js` | 4,481 | 4.4 KB | JavaScript | نص |
| `testing.js` | 5,135 | 5.0 KB | JavaScript | نص |
| `tracking.js` | 12,386 | 12.1 KB | JavaScript | نص |
| `tracking.test.mjs` | 9,986 | 9.8 KB | JavaScript (ESM) | نص |
| `vesselLayerFixture.mjs` | 5,117 | 5.0 KB | JavaScript (ESM) | نص |
| `viewArea.js` | 1,358 | 1.3 KB | JavaScript | نص |
| `viewArea.test.mjs` | 1,266 | 1.2 KB | JavaScript (ESM) | نص |

## `src/layers/weather/`
**المحتوى التراكمي:** 359,687 بايت (351.3 KB) — 21 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `clock.js` | 12,657 | 12.4 KB | JavaScript | نص |
| `clock.test.mjs` | 19,830 | 19.4 KB | JavaScript (ESM) | نص |
| `display.js` | 5,199 | 5.1 KB | JavaScript | نص |
| `display.test.mjs` | 20,073 | 19.6 KB | JavaScript (ESM) | نص |
| `imageryOrder.js` | 765 | 765 B | JavaScript | نص |
| `imageryOrder.test.mjs` | 1,894 | 1.8 KB | JavaScript (ESM) | نص |
| `index.js` | 30,842 | 30.1 KB | JavaScript | نص |
| `infraredAlpha.js` | 1,326 | 1.3 KB | JavaScript | نص |
| `infraredAlpha.test.mjs` | 3,754 | 3.7 KB | JavaScript (ESM) | نص |
| `infraredImage.js` | 4,726 | 4.6 KB | JavaScript | نص |
| `infraredImage.test.mjs` | 9,433 | 9.2 KB | JavaScript (ESM) | نص |
| `rasterTiles.js` | 3,797 | 3.7 KB | JavaScript | نص |
| `rasterTiles.test.mjs` | 8,658 | 8.5 KB | JavaScript (ESM) | نص |
| `rendering.js` | 27,656 | 27.0 KB | JavaScript | نص |
| `shellFixture.mjs` | 5,885 | 5.7 KB | JavaScript (ESM) | نص |
| `shellPlacement.js` | 2,399 | 2.3 KB | JavaScript | نص |
| `shellRendering.js` | 24,448 | 23.9 KB | JavaScript | نص |
| `shellRendering.test.mjs` | 45,230 | 44.2 KB | JavaScript (ESM) | نص |
| `source.js` | 9,106 | 8.9 KB | JavaScript | نص |
| `source.test.mjs` | 9,925 | 9.7 KB | JavaScript (ESM) | نص |
| `weather.test.mjs` | 112,084 | 109.5 KB | JavaScript (ESM) | نص |

## `src/layers/wildlifeSightings/`
**المحتوى التراكمي:** 473,523 بايت (462.4 KB) — 42 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `acartiaTaxa.js` | 4,118 | 4.0 KB | JavaScript | نص |
| `acartiaTaxa.test.mjs` | 1,324 | 1.3 KB | JavaScript (ESM) | نص |
| `acquisition.test.mjs` | 41,419 | 40.4 KB | JavaScript (ESM) | نص |
| `analystRecords.test.mjs` | 2,304 | 2.2 KB | JavaScript (ESM) | نص |
| `billboardModel.js` | 3,677 | 3.6 KB | JavaScript | نص |
| `bounds.js` | 1,625 | 1.6 KB | JavaScript | نص |
| `cache.integration.test.mjs` | 3,390 | 3.3 KB | JavaScript (ESM) | نص |
| `cards.js` | 10,095 | 9.9 KB | JavaScript | نص |
| `cards.test.mjs` | 21,189 | 20.7 KB | JavaScript (ESM) | نص |
| `controls.js` | 12,082 | 11.8 KB | JavaScript | نص |
| `density.js` | 15,594 | 15.2 KB | JavaScript | نص |
| `density.test.mjs` | 17,163 | 16.8 KB | JavaScript (ESM) | نص |
| `gridViewport.js` | 6,130 | 6.0 KB | JavaScript | نص |
| `gridViewport.test.mjs` | 4,485 | 4.4 KB | JavaScript (ESM) | نص |
| `iconCollection.js` | 3,324 | 3.2 KB | JavaScript | نص |
| `index.js` | 3,574 | 3.5 KB | JavaScript | نص |
| `lifecycle.js` | 29,524 | 28.8 KB | JavaScript | نص |
| `model.js` | 6,468 | 6.3 KB | JavaScript | نص |
| `model.perf.test.mjs` | 2,645 | 2.6 KB | JavaScript (ESM) | نص |
| `model.test.mjs` | 4,615 | 4.5 KB | JavaScript (ESM) | نص |
| `ownership.test.mjs` | 73,331 | 71.6 KB | JavaScript (ESM) | نص |
| `performance.js` | 3,550 | 3.5 KB | JavaScript | نص |
| `performance.test.mjs` | 9,160 | 8.9 KB | JavaScript (ESM) | نص |
| `photoText.js` | 994 | 994 B | JavaScript | نص |
| `photos.js` | 4,995 | 4.9 KB | JavaScript | نص |
| `photos.test.mjs` | 4,269 | 4.2 KB | JavaScript (ESM) | نص |
| `policy.js` | 4,218 | 4.1 KB | JavaScript | نص |
| `records.js` | 12,297 | 12.0 KB | JavaScript | نص |
| `records.test.mjs` | 17,570 | 17.2 KB | JavaScript (ESM) | نص |
| `render.perf.test.mjs` | 6,754 | 6.6 KB | JavaScript (ESM) | نص |
| `renderPerformanceFixtures.mjs` | 5,529 | 5.4 KB | JavaScript (ESM) | نص |
| `rendering.js` | 20,365 | 19.9 KB | JavaScript | نص |
| `rendering.test.mjs` | 16,574 | 16.2 KB | JavaScript (ESM) | نص |
| `selection.js` | 18,287 | 17.9 KB | JavaScript | نص |
| `selection.test.mjs` | 13,652 | 13.3 KB | JavaScript (ESM) | نص |
| `source.js` | 22,257 | 21.7 KB | JavaScript | نص |
| `source.test.mjs` | 28,326 | 27.7 KB | JavaScript (ESM) | نص |
| `sprites.js` | 4,350 | 4.2 KB | JavaScript | نص |
| `sprites.test.mjs` | 5,927 | 5.8 KB | JavaScript (ESM) | نص |
| `view.js` | 561 | 561 B | JavaScript | نص |
| `viewport.js` | 1,717 | 1.7 KB | JavaScript | نص |
| `viewport.test.mjs` | 4,095 | 4.0 KB | JavaScript (ESM) | نص |

## `src/layers/wind/`
**المحتوى التراكمي:** 180,670 بايت (176.4 KB) — 28 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `fieldUnavailableLocale.test.mjs` | 600 | 600 B | JavaScript (ESM) | نص |
| `fields.js` | 5,382 | 5.3 KB | JavaScript | نص |
| `fields.test.mjs` | 4,260 | 4.2 KB | JavaScript (ESM) | نص |
| `gpuRendering.js` | 5,113 | 5.0 KB | JavaScript | نص |
| `gpuRendering.test.mjs` | 5,762 | 5.6 KB | JavaScript (ESM) | نص |
| `index.js` | 18,147 | 17.7 KB | JavaScript | نص |
| `index.test.mjs` | 18,796 | 18.4 KB | JavaScript (ESM) | نص |
| `inspection.js` | 3,774 | 3.7 KB | JavaScript | نص |
| `inspection.test.mjs` | 2,124 | 2.1 KB | JavaScript (ESM) | نص |
| `inspectionMarker.js` | 2,671 | 2.6 KB | JavaScript | نص |
| `inspectionMarker.test.mjs` | 4,420 | 4.3 KB | JavaScript (ESM) | نص |
| `model.js` | 2,206 | 2.2 KB | JavaScript | نص |
| `model.test.mjs` | 942 | 942 B | JavaScript (ESM) | نص |
| `presentation.js` | 4,372 | 4.3 KB | JavaScript | نص |
| `presentation.test.mjs` | 1,723 | 1.7 KB | JavaScript (ESM) | نص |
| `relief.js` | 2,376 | 2.3 KB | JavaScript | نص |
| `relief.test.mjs` | 3,195 | 3.1 KB | JavaScript (ESM) | نص |
| `rendering.js` | 26,868 | 26.2 KB | JavaScript | نص |
| `rendering.test.mjs` | 36,580 | 35.7 KB | JavaScript (ESM) | نص |
| `source.js` | 4,545 | 4.4 KB | JavaScript | نص |
| `source.test.mjs` | 7,665 | 7.5 KB | JavaScript (ESM) | نص |
| `staleInfo.test.mjs` | 1,295 | 1.3 KB | JavaScript (ESM) | نص |
| `streamlines.d.ts` | 1,246 | 1.2 KB | TypeScript | نص |
| `streamlines.js` | 5,645 | 5.5 KB | JavaScript | نص |
| `streamlines.test.mjs` | 4,011 | 3.9 KB | JavaScript (ESM) | نص |
| `valueAt.test.mjs` | 2,316 | 2.3 KB | JavaScript (ESM) | نص |
| `windProblemLocale.test.mjs` | 1,745 | 1.7 KB | JavaScript (ESM) | نص |
| `windUpstreamReason.test.mjs` | 2,891 | 2.8 KB | JavaScript (ESM) | نص |

## `src/library/`
**المحتوى التراكمي:** 444,476 بايت (434.1 KB) — 127 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `entries/` | 132,306 | 129.2 KB | 96 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `camera.js` | 2,440 | 2.4 KB | JavaScript | نص |
| `camera.test.mjs` | 1,976 | 1.9 KB | JavaScript (ESM) | نص |
| `catalog.js` | 11,750 | 11.5 KB | JavaScript | نص |
| `catalog.test.mjs` | 1,692 | 1.7 KB | JavaScript (ESM) | نص |
| `controller.js` | 20,248 | 19.8 KB | JavaScript | نص |
| `controller.test.mjs` | 27,361 | 26.7 KB | JavaScript (ESM) | نص |
| `datasetLayer.test.mjs` | 13,261 | 13.0 KB | JavaScript (ESM) | نص |
| `extent.js` | 3,523 | 3.4 KB | JavaScript | نص |
| `extent.test.mjs` | 1,920 | 1.9 KB | JavaScript (ESM) | نص |
| `formats.js` | 16,084 | 15.7 KB | JavaScript | نص |
| `formats.test.mjs` | 9,331 | 9.1 KB | JavaScript (ESM) | نص |
| `layers.js` | 32,866 | 32.1 KB | JavaScript | نص |
| `ledger.json` | 2,997 | 2.9 KB | JSON | نص |
| `libraryLocationHistory.test.mjs` | 4,429 | 4.3 KB | JavaScript (ESM) | نص |
| `manifest.js` | 28,540 | 27.9 KB | JavaScript | نص |
| `manifest.test.mjs` | 8,088 | 7.9 KB | JavaScript (ESM) | نص |
| `outlines.js` | 3,939 | 3.8 KB | JavaScript | نص |
| `outlines.test.mjs` | 2,941 | 2.9 KB | JavaScript (ESM) | نص |
| `parquet.js` | 11,930 | 11.7 KB | JavaScript | نص |
| `parquet.test.mjs` | 14,885 | 14.5 KB | JavaScript (ESM) | نص |
| `proxy.js` | 19,479 | 19.0 KB | JavaScript | نص |
| `proxy.test.mjs` | 8,223 | 8.0 KB | JavaScript (ESM) | نص |
| `relief.js` | 4,132 | 4.0 KB | JavaScript | نص |
| `relief.test.mjs` | 3,171 | 3.1 KB | JavaScript (ESM) | نص |
| `selection.js` | 4,723 | 4.6 KB | JavaScript | نص |
| `selection.test.mjs` | 2,974 | 2.9 KB | JavaScript (ESM) | نص |
| `source.js` | 21,228 | 20.7 KB | JavaScript | نص |
| `source.test.mjs` | 3,281 | 3.2 KB | JavaScript (ESM) | نص |
| `tileLayer.test.mjs` | 8,671 | 8.5 KB | JavaScript (ESM) | نص |
| `viewLayer.test.mjs` | 10,299 | 10.1 KB | JavaScript (ESM) | نص |
| `warningIdentity.test.mjs` | 5,788 | 5.7 KB | JavaScript (ESM) | نص |

## `src/library/entries/`
**المحتوى التراكمي:** 132,306 بايت (129.2 KB) — 96 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `ak-statewide-imagery.json` | 1,416 | 1.4 KB | JSON | نص |
| `amsterdam-traffic-cameras.json` | 1,440 | 1.4 KB | JSON | نص |
| `ar-statewide-imagery.json` | 1,370 | 1.3 KB | JSON | نص |
| `az-statewide-imagery.json` | 1,230 | 1.2 KB | JSON | نص |
| `bayern-dop40.json` | 1,411 | 1.4 KB | JSON | نص |
| `bismarck-mandan-nd.json` | 1,458 | 1.4 KB | JSON | نص |
| `bkg-topplus-open.json` | 913 | 913 B | JSON | نص |
| `cctv-florida-fl511.json` | 836 | 836 B | JSON | نص |
| `cctv-lithuania.json` | 886 | 886 B | JSON | نص |
| `cctv-nyc-dot.json` | 867 | 867 B | JSON | نص |
| `ct-statewide-imagery.json` | 1,455 | 1.4 KB | JSON | نص |
| `dakota-county-mn.json` | 1,433 | 1.4 KB | JSON | نص |
| `dc-statewide-imagery.json` | 1,359 | 1.3 KB | JSON | نص |
| `de-statewide-imagery.json` | 1,569 | 1.5 KB | JSON | نص |
| `ee-maa-amet-ortofoto.json` | 1,327 | 1.3 KB | JSON | نص |
| `eia-power-plants.json` | 2,017 | 2.0 KB | JSON | نص |
| `epa-superfund-sites.json` | 1,173 | 1.1 KB | JSON | نص |
| `epa-toxic-release-facilities.json` | 1,392 | 1.4 KB | JSON | نص |
| `epc-england-wales.json` | 2,234 | 2.2 KB | JSON | نص |
| `fema-usa-structures.json` | 2,105 | 2.1 KB | JSON | نص |
| `gbif-occurrence-density.json` | 1,498 | 1.5 KB | JSON | نص |
| `gdacs-disaster-alerts.json` | 1,461 | 1.4 KB | JSON | نص |
| `grand-forks-nd.json` | 1,490 | 1.5 KB | JSON | نص |
| `gsi-japan-map.json` | 915 | 915 B | JSON | نص |
| `gsi-japan-photo.json` | 1,316 | 1.3 KB | JSON | نص |
| `gvp-holocene-volcanoes.json` | 1,453 | 1.4 KB | JSON | نص |
| `ia-statewide-imagery.json` | 1,398 | 1.4 KB | JSON | نص |
| `id-statewide-imagery.json` | 1,431 | 1.4 KB | JSON | نص |
| `ign-orthophotos-france.json` | 1,380 | 1.3 KB | JSON | نص |
| `il-statewide-imagery.json` | 1,388 | 1.4 KB | JSON | نص |
| `imf-portwatch-chokepoints.json` | 1,319 | 1.3 KB | JSON | نص |
| `imf-portwatch-disruptions.json` | 1,632 | 1.6 KB | JSON | نص |
| `in-statewide-imagery.json` | 1,448 | 1.4 KB | JSON | نص |
| `jrc-surface-water.json` | 1,283 | 1.3 KB | JSON | نص |
| `kartverket-admin-units.json` | 1,333 | 1.3 KB | JSON | نص |
| `kartverket-cadastre.json` | 1,141 | 1.1 KB | JSON | نص |
| `kartverket-depth.json` | 2,573 | 2.5 KB | JSON | نص |
| `kartverket-hillshade.json` | 1,101 | 1.1 KB | JSON | نص |
| `kartverket-nautical-charts.json` | 1,000 | 1,000 B | JSON | نص |
| `kartverket-terrain-relief.json` | 1,106 | 1.1 KB | JSON | نص |
| `kartverket-topo-grey.json` | 987 | 987 B | JSON | نص |
| `kartverket-topo.json` | 977 | 977 B | JSON | نص |
| `kartverket-toporaster.json` | 986 | 986 B | JSON | نص |
| `ks-statewide-imagery.json` | 1,356 | 1.3 KB | JSON | نص |
| `ky-statewide-imagery.json` | 1,371 | 1.3 KB | JSON | نص |
| `lake-county-in.json` | 1,370 | 1.3 KB | JSON | نص |
| `lawrence-ks.json` | 1,388 | 1.4 KB | JSON | نص |
| `lee-county-fl.json` | 1,461 | 1.4 KB | JSON | نص |
| `loudoun-county-va.json` | 1,457 | 1.4 KB | JSON | نص |
| `louisville-lojic-ky.json` | 1,426 | 1.4 KB | JSON | نص |
| `ma-statewide-imagery.json` | 1,305 | 1.3 KB | JSON | نص |
| `macrostrat-geology.json` | 1,966 | 1.9 KB | JSON | نص |
| `mapterhorn-terrain.json` | 1,030 | 1.0 KB | JSON | نص |
| `maris-ms.json` | 1,318 | 1.3 KB | JSON | نص |
| `md-statewide-imagery.json` | 1,361 | 1.3 KB | JSON | نص |
| `me-statewide-imagery.json` | 1,361 | 1.3 KB | JSON | نص |
| `mi-statewide-imagery.json` | 1,442 | 1.4 KB | JSON | نص |
| `mountain-village-co.json` | 1,416 | 1.4 KB | JSON | نص |
| `ms-statewide-imagery.json` | 1,244 | 1.2 KB | JSON | نص |
| `mt-statewide-imagery.json` | 1,355 | 1.3 KB | JSON | نص |
| `naip.json` | 1,361 | 1.3 KB | JSON | نص |
| `nasa-black-marble.json` | 1,085 | 1.1 KB | JSON | نص |
| `nasa-eonet-events.json` | 1,568 | 1.5 KB | JSON | نص |
| `nc-statewide-imagery.json` | 1,390 | 1.4 KB | JSON | نص |
| `nctcog-tx.json` | 1,442 | 1.4 KB | JSON | نص |
| `nd-statewide-imagery.json` | 1,354 | 1.3 KB | JSON | نص |
| `new-orleans-rpc-la.json` | 1,518 | 1.5 KB | JSON | نص |
| `nh-statewide-imagery.json` | 1,370 | 1.3 KB | JSON | نص |
| `nj-statewide-imagery.json` | 1,486 | 1.5 KB | JSON | نص |
| `noaa-tide-stations.json` | 1,197 | 1.2 KB | JSON | نص |
| `nrw-dop.json` | 1,431 | 1.4 KB | JSON | نص |
| `nsw-imagery.json` | 1,279 | 1.2 KB | JSON | نص |
| `ntad-national-bridges.json` | 1,684 | 1.6 KB | JSON | نص |
| `nwa-benton-washington-ar.json` | 1,445 | 1.4 KB | JSON | نص |
| `nws-active-alerts.json` | 1,439 | 1.4 KB | JSON | نص |
| `ny-statewide-imagery.json` | 1,262 | 1.2 KB | JSON | نص |
| `oakland-county-mi.json` | 1,470 | 1.4 KB | JSON | نص |
| `oh-statewide-imagery.json` | 1,265 | 1.2 KB | JSON | نص |
| `or-statewide-imagery.json` | 1,362 | 1.3 KB | JSON | نص |
| `pa-statewide-imagery.json` | 1,390 | 1.4 KB | JSON | نص |
| `pl-ortofotomapa.json` | 1,463 | 1.4 KB | JSON | نص |
| `pnoa-ma.json` | 1,475 | 1.4 KB | JSON | نص |
| `portland-metro-or.json` | 1,425 | 1.4 KB | JSON | نص |
| `pt-dgt-ortos.json` | 1,384 | 1.4 KB | JSON | نص |
| `ri-statewide-imagery.json` | 1,251 | 1.2 KB | JSON | نص |
| `swisstopo-swissimage.json` | 1,620 | 1.6 KB | JSON | نص |
| `tx-statewide-imagery.json` | 1,357 | 1.3 KB | JSON | نص |
| `union-county-oh.json` | 1,513 | 1.5 KB | JSON | نص |
| `usgs-hydrography.json` | 1,037 | 1.0 KB | JSON | نص |
| `usgs-topo.json` | 1,026 | 1.0 KB | JSON | نص |
| `va-statewide-imagery.json` | 1,310 | 1.3 KB | JSON | نص |
| `vt-statewide-imagery.json` | 1,370 | 1.3 KB | JSON | نص |
| `wallonie-ortho.json` | 1,402 | 1.4 KB | JSON | نص |
| `wi-statewide-imagery.json` | 1,388 | 1.4 KB | JSON | نص |
| `wri-global-power-plants.json` | 1,910 | 1.9 KB | JSON | نص |
| `wv-statewide-imagery.json` | 1,443 | 1.4 KB | JSON | نص |

## `src/maps/`
**المحتوى التراكمي:** 146,963 بايت (143.5 KB) — 23 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `attribution.js` | 2,337 | 2.3 KB | JavaScript | نص |
| `availability.js` | 939 | 939 B | JavaScript | نص |
| `catalog.js` | 1,089 | 1.1 KB | JavaScript | نص |
| `controller.js` | 24,636 | 24.1 KB | JavaScript | نص |
| `controller.test.mjs` | 47,970 | 46.8 KB | JavaScript (ESM) | نص |
| `credits.js` | 825 | 825 B | JavaScript | نص |
| `credits.test.mjs` | 944 | 944 B | JavaScript (ESM) | نص |
| `defaultSources.js` | 2,922 | 2.9 KB | JavaScript | نص |
| `engine.js` | 1,800 | 1.8 KB | JavaScript | نص |
| `globeEngine.js` | 12,318 | 12.0 KB | JavaScript | نص |
| `globeEngine.test.mjs` | 16,446 | 16.1 KB | JavaScript (ESM) | نص |
| `googleTokens.js` | 2,133 | 2.1 KB | JavaScript | نص |
| `googleTokens.test.mjs` | 3,002 | 2.9 KB | JavaScript (ESM) | نص |
| `imageryComparison.js` | 4,200 | 4.1 KB | JavaScript | نص |
| `imageryHost.js` | 1,899 | 1.9 KB | JavaScript | نص |
| `imageryHost.test.mjs` | 2,755 | 2.7 KB | JavaScript (ESM) | نص |
| `keylessTerrain.js` | 342 | 342 B | JavaScript | نص |
| `labelNames.js` | 532 | 532 B | JavaScript | نص |
| `map-subscription-ownership.test.mjs` | 2,702 | 2.6 KB | JavaScript (ESM) | نص |
| `registry.js` | 745 | 745 B | JavaScript | نص |
| `startupRoute.js` | 602 | 602 B | JavaScript | نص |
| `terrainRetry.js` | 5,556 | 5.4 KB | JavaScript | نص |
| `terrainRetry.test.mjs` | 10,269 | 10.0 KB | JavaScript (ESM) | نص |

## `src/overlays/`
**المحتوى التراكمي:** 383,909 بايت (374.9 KB) — 13 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `canvasPixelRatio.js` | 2,788 | 2.7 KB | JavaScript | نص |
| `canvasPixelRatio.test.mjs` | 2,806 | 2.7 KB | JavaScript (ESM) | نص |
| `wildlifeSightingOverlay.test.mjs` | 5,633 | 5.5 KB | JavaScript (ESM) | نص |
| `worldOverlay.js` | 108,942 | 106.4 KB | JavaScript | نص |
| `worldOverlay.test.mjs` | 117,214 | 114.5 KB | JavaScript (ESM) | نص |
| `worldOverlayActionsView.test.mjs` | 4,078 | 4.0 KB | JavaScript (ESM) | نص |
| `worldOverlayAllocation.test.mjs` | 18,349 | 17.9 KB | JavaScript (ESM) | نص |
| `worldOverlayAllocation.worker.mjs` | 43,522 | 42.5 KB | JavaScript (ESM) | نص |
| `worldOverlayChrome.js` | 1,029 | 1.0 KB | JavaScript | نص |
| `worldOverlayDraw.js` | 41,107 | 40.1 KB | JavaScript | نص |
| `worldOverlayDraw.test.mjs` | 27,622 | 27.0 KB | JavaScript (ESM) | نص |
| `worldOverlayTokens.js` | 9,776 | 9.5 KB | JavaScript | نص |
| `worldOverlayTokens.test.mjs` | 1,043 | 1.0 KB | JavaScript (ESM) | نص |

## `src/queries/`
**المحتوى التراكمي:** 18,606 بايت (18.2 KB) — 2 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `heights.js` | 7,825 | 7.6 KB | JavaScript | نص |
| `heights.test.mjs` | 10,781 | 10.5 KB | JavaScript (ESM) | نص |

## `src/render/`
**المحتوى التراكمي:** 3,135,995 بايت (2.99 MB) — 220 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `camera/` | 16,116 | 15.7 KB | 5 |
| `cesium/` | 1,939,197 | 1.85 MB | 122 |
| `conformance/` | 641,006 | 626.0 KB | 30 |
| `contract/` | 158,105 | 154.4 KB | 16 |
| `input/` | 16,723 | 16.3 KB | 4 |
| `motion/` | 32,019 | 31.3 KB | 5 |
| `occlusion/` | 32,713 | 31.9 KB | 3 |
| `stub/` | 131,938 | 128.8 KB | 9 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `applicationHooks.js` | 3,104 | 3.0 KB | JavaScript | نص |
| `baseTilesets.js` | 953 | 953 B | JavaScript | نص |
| `cesiumAllowList.json` | 3 | 3 B | JSON | نص |
| `color.js` | 6,833 | 6.7 KB | JavaScript | نص |
| `color.test.mjs` | 2,566 | 2.5 KB | JavaScript (ESM) | نص |
| `creditMarkup.js` | 4,263 | 4.2 KB | JavaScript | نص |
| `creditMarkup.test.mjs` | 2,658 | 2.6 KB | JavaScript (ESM) | نص |
| `horizonCull.js` | 2,989 | 2.9 KB | JavaScript | نص |
| `horizonCull.test.mjs` | 4,819 | 4.7 KB | JavaScript (ESM) | نص |
| `modelParts.d.ts` | 3,495 | 3.4 KB | TypeScript | نص |
| `modelParts.js` | 23,591 | 23.0 KB | JavaScript | نص |
| `modelParts.test.mjs` | 19,516 | 19.1 KB | JavaScript (ESM) | نص |
| `neutralExports.test.mjs` | 5,998 | 5.9 KB | JavaScript (ESM) | نص |
| `noCesiumOutsideRender.test.mjs` | 17,444 | 17.0 KB | JavaScript (ESM) | نص |
| `recession.d.ts` | 1,930 | 1.9 KB | TypeScript | نص |
| `recession.js` | 6,193 | 6.0 KB | JavaScript | نص |
| `recession.test.mjs` | 3,257 | 3.2 KB | JavaScript (ESM) | نص |
| `rendererOf.js` | 18,843 | 18.4 KB | JavaScript | نص |
| `rendererOf.test.mjs` | 10,472 | 10.2 KB | JavaScript (ESM) | نص |
| `unboundCamera.test.mjs` | 19,509 | 19.1 KB | JavaScript (ESM) | نص |
| `viewCentre.js` | 929 | 929 B | JavaScript | نص |
| `viewerAccess.test.mjs` | 5,788 | 5.7 KB | JavaScript (ESM) | نص |
| `viewerAccessAllowList.json` | 3 | 3 B | JSON | نص |
| `weather.d.ts` | 485 | 485 B | TypeScript | نص |
| `weather.js` | 1,500 | 1.5 KB | JavaScript | نص |
| `weather.test.mjs` | 1,037 | 1.0 KB | JavaScript (ESM) | نص |

## `src/render/camera/`
**المحتوى التراكمي:** 16,116 بايت (15.7 KB) — 5 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `events.js` | 7,147 | 7.0 KB | JavaScript | نص |
| `events.test.mjs` | 3,049 | 3.0 KB | JavaScript (ESM) | نص |
| `followTransition.js` | 3,851 | 3.8 KB | JavaScript | نص |
| `poseSignature.js` | 752 | 752 B | JavaScript | نص |
| `poseSignature.test.mjs` | 1,317 | 1.3 KB | JavaScript (ESM) | نص |

## `src/render/cesium/`
**المحتوى التراكمي:** 1,939,197 بايت (1.85 MB) — 122 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `fixtures/` | 11,895 | 11.6 KB | 1 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `appRenderer.js` | 9,061 | 8.8 KB | JavaScript | نص |
| `appRenderer.test.mjs` | 13,469 | 13.2 KB | JavaScript (ESM) | نص |
| `application.js` | 520 | 520 B | JavaScript | نص |
| `applicationViewer.js` | 6,215 | 6.1 KB | JavaScript | نص |
| `applicationViewer.test.mjs` | 4,683 | 4.6 KB | JavaScript (ESM) | نص |
| `camera.js` | 26,391 | 25.8 KB | JavaScript | نص |
| `cameraControls.js` | 11,952 | 11.7 KB | JavaScript | نص |
| `cameraControls.test.mjs` | 10,622 | 10.4 KB | JavaScript (ESM) | نص |
| `cameraGoldens.js` | 14,002 | 13.7 KB | JavaScript | نص |
| `cameraGoldens.test.mjs` | 3,679 | 3.6 KB | JavaScript (ESM) | نص |
| `cameraInput.js` | 4,136 | 4.0 KB | JavaScript | نص |
| `cameraInput.test.mjs` | 1,806 | 1.8 KB | JavaScript (ESM) | نص |
| `cameraPort.test.mjs` | 22,393 | 21.9 KB | JavaScript (ESM) | نص |
| `cardPreviews.js` | 28,107 | 27.4 KB | JavaScript | نص |
| `commandDrag.js` | 3,119 | 3.0 KB | JavaScript | نص |
| `commandDrag.test.mjs` | 4,092 | 4.0 KB | JavaScript (ESM) | نص |
| `common.js` | 6,334 | 6.2 KB | JavaScript | نص |
| `common.test.mjs` | 4,444 | 4.3 KB | JavaScript (ESM) | نص |
| `controlledCamera.js` | 7,705 | 7.5 KB | JavaScript | نص |
| `controlledCamera.test.mjs` | 12,251 | 12.0 KB | JavaScript (ESM) | نص |
| `creditKeyboard.js` | 3,182 | 3.1 KB | JavaScript | نص |
| `creditKeyboard.test.mjs` | 8,749 | 8.5 KB | JavaScript (ESM) | نص |
| `credits.js` | 12,586 | 12.3 KB | JavaScript | نص |
| `credits.test.mjs` | 14,484 | 14.1 KB | JavaScript (ESM) | نص |
| `ctrlWheelZoom.js` | 2,347 | 2.3 KB | JavaScript | نص |
| `draw.js` | 244,666 | 238.9 KB | JavaScript | نص |
| `draw.test.mjs` | 346,417 | 338.3 KB | JavaScript (ESM) | نص |
| `drawFields.js` | 24,547 | 24.0 KB | JavaScript | نص |
| `drawFields.test.mjs` | 25,381 | 24.8 KB | JavaScript (ESM) | نص |
| `drawHit.js` | 1,003 | 1,003 B | JavaScript | نص |
| `drawIconMoves.test.mjs` | 2,193 | 2.1 KB | JavaScript (ESM) | نص |
| `drawLineAges.test.mjs` | 13,812 | 13.5 KB | JavaScript (ESM) | نص |
| `drawLineBreaks.test.mjs` | 11,472 | 11.2 KB | JavaScript (ESM) | نص |
| `drawMeshes.js` | 6,046 | 5.9 KB | JavaScript | نص |
| `drawModels.js` | 48,396 | 47.3 KB | JavaScript | نص |
| `drawModels.test.mjs` | 6,034 | 5.9 KB | JavaScript (ESM) | نص |
| `drawQuads.js` | 12,781 | 12.5 KB | JavaScript | نص |
| `drawStreamlines.js` | 16,058 | 15.7 KB | JavaScript | نص |
| `drawStreamlines.test.mjs` | 17,478 | 17.1 KB | JavaScript (ESM) | نص |
| `edgeGroupHandoff.test.mjs` | 2,888 | 2.8 KB | JavaScript (ESM) | نص |
| `edgeHandoffCrossMove.test.mjs` | 3,419 | 3.3 KB | JavaScript (ESM) | نص |
| `edgeHandoffRepeatRead.test.mjs` | 3,028 | 3.0 KB | JavaScript (ESM) | نص |
| `effects.js` | 15,233 | 14.9 KB | JavaScript | نص |
| `effects.test.mjs` | 14,168 | 13.8 KB | JavaScript (ESM) | نص |
| `fillHandoffRepeatRead.test.mjs` | 3,830 | 3.7 KB | JavaScript (ESM) | نص |
| `fillHandoffReversedOrder.test.mjs` | 2,887 | 2.8 KB | JavaScript (ESM) | نص |
| `fillHandoffTwoSets.test.mjs` | 3,552 | 3.5 KB | JavaScript (ESM) | نص |
| `fillReleaseOneWrite.test.mjs` | 2,488 | 2.4 KB | JavaScript (ESM) | نص |
| `follow.js` | 15,534 | 15.2 KB | JavaScript | نص |
| `follow.test.mjs` | 10,582 | 10.3 KB | JavaScript (ESM) | نص |
| `frame.js` | 12,242 | 12.0 KB | JavaScript | نص |
| `frame.test.mjs` | 8,650 | 8.4 KB | JavaScript (ESM) | نص |
| `freeLookLimit.js` | 2,219 | 2.2 KB | JavaScript | نص |
| `globe.js` | 25,890 | 25.3 KB | JavaScript | نص |
| `globe.test.mjs` | 28,711 | 28.0 KB | JavaScript (ESM) | نص |
| `globeJumpNadirRoll.test.mjs` | 3,542 | 3.5 KB | JavaScript (ESM) | نص |
| `google3d.js` | 9,161 | 8.9 KB | JavaScript | نص |
| `google3d.test.mjs` | 10,135 | 9.9 KB | JavaScript (ESM) | نص |
| `gpuIcons.js` | 39,762 | 38.8 KB | JavaScript | نص |
| `gpuIcons.test.mjs` | 55,592 | 54.3 KB | JavaScript (ESM) | نص |
| `harness.js` | 9,250 | 9.0 KB | JavaScript | نص |
| `heights.js` | 7,172 | 7.0 KB | JavaScript | نص |
| `heights.test.mjs` | 6,649 | 6.5 KB | JavaScript (ESM) | نص |
| `iconOrientation.js` | 7,396 | 7.2 KB | JavaScript | نص |
| `iconSetPrimitive.js` | 54,630 | 53.3 KB | JavaScript | نص |
| `iconSetPrimitive.test.mjs` | 12,105 | 11.8 KB | JavaScript (ESM) | نص |
| `imagery.js` | 33,314 | 32.5 KB | JavaScript | نص |
| `imageryFrames.js` | 19,346 | 18.9 KB | JavaScript | نص |
| `imageryFrames.test.mjs` | 18,229 | 17.8 KB | JavaScript (ESM) | نص |
| `imageryLookAhead.js` | 12,049 | 11.8 KB | JavaScript | نص |
| `imageryLookAhead.test.mjs` | 9,593 | 9.4 KB | JavaScript (ESM) | نص |
| `input.js` | 18,354 | 17.9 KB | JavaScript | نص |
| `input.test.mjs` | 16,821 | 16.4 KB | JavaScript (ESM) | نص |
| `internals.js` | 10,245 | 10.0 KB | JavaScript | نص |
| `internals.test.mjs` | 11,382 | 11.1 KB | JavaScript (ESM) | نص |
| `mapEngine.js` | 3,753 | 3.7 KB | JavaScript | نص |
| `mapImagery.js` | 2,469 | 2.4 KB | JavaScript | نص |
| `mapSources.test.mjs` | 12,695 | 12.4 KB | JavaScript (ESM) | نص |
| `mapTerrain.js` | 2,462 | 2.4 KB | JavaScript | نص |
| `nativeClick.js` | 5,199 | 5.1 KB | JavaScript | نص |
| `nativeClick.test.mjs` | 6,499 | 6.3 KB | JavaScript (ESM) | نص |
| `pending-sheet.test.mjs` | 1,865 | 1.8 KB | JavaScript (ESM) | نص |
| `perimeterFillMigration.test.mjs` | 2,570 | 2.5 KB | JavaScript (ESM) | نص |
| `perimeterMarkerOrder.test.mjs` | 2,322 | 2.3 KB | JavaScript (ESM) | نص |
| `pickMemo.js` | 1,530 | 1.5 KB | JavaScript | نص |
| `plugin.js` | 437 | 437 B | JavaScript | نص |
| `ports.js` | 32,070 | 31.3 KB | JavaScript | نص |
| `ports.test.mjs` | 37,959 | 37.1 KB | JavaScript (ESM) | نص |
| `quality.js` | 15,327 | 15.0 KB | JavaScript | نص |
| `quality.test.mjs` | 13,254 | 12.9 KB | JavaScript (ESM) | نص |
| `query.js` | 18,804 | 18.4 KB | JavaScript | نص |
| `query.test.mjs` | 10,274 | 10.0 KB | JavaScript (ESM) | نص |
| `railRouteOrder.test.mjs` | 2,115 | 2.1 KB | JavaScript (ESM) | نص |
| `renderFailure.js` | 6,079 | 5.9 KB | JavaScript | نص |
| `renderFailure.test.mjs` | 17,880 | 17.5 KB | JavaScript (ESM) | نص |
| `renderLoopFixture.mjs` | 2,291 | 2.2 KB | JavaScript (ESM) | نص |
| `route_paused_update.test.mjs` | 4,598 | 4.5 KB | JavaScript (ESM) | نص |
| `route_reduced_motion_tiles.test.mjs` | 1,122 | 1.1 KB | JavaScript (ESM) | نص |
| `sceneCommandRelease.js` | 2,496 | 2.4 KB | JavaScript | نص |
| `sceneCommandRelease.test.mjs` | 3,598 | 3.5 KB | JavaScript (ESM) | نص |
| `sceneOcclusionProbe.js` | 5,591 | 5.5 KB | JavaScript | نص |
| `sceneOcclusionProbe.test.mjs` | 23,637 | 23.1 KB | JavaScript (ESM) | نص |
| `sceneRenderer.js` | 4,624 | 4.5 KB | JavaScript | نص |
| `screenModulation.js` | 24,395 | 23.8 KB | JavaScript | نص |
| `screenModulation.test.mjs` | 20,195 | 19.7 KB | JavaScript (ESM) | نص |
| `setBlend.js` | 7,921 | 7.7 KB | JavaScript | نص |
| `setBlend.test.mjs` | 10,817 | 10.6 KB | JavaScript (ESM) | نص |
| `starrySky.js` | 14,732 | 14.4 KB | JavaScript | نص |
| `starrySky.test.mjs` | 8,532 | 8.3 KB | JavaScript (ESM) | نص |
| `terrainTiles.js` | 4,947 | 4.8 KB | JavaScript | نص |
| `terrainTiles.test.mjs` | 5,472 | 5.3 KB | JavaScript (ESM) | نص |
| `tileRequests.js` | 2,006 | 2.0 KB | JavaScript | نص |
| `tileRequests.test.mjs` | 2,117 | 2.1 KB | JavaScript (ESM) | نص |
| `unbound.js` | 694 | 694 B | JavaScript | نص |
| `unboundFlameMotion.test.mjs` | 2,105 | 2.1 KB | JavaScript (ESM) | نص |
| `uploadProbe.js` | 3,097 | 3.0 KB | JavaScript | نص |
| `uploadProbe.test.mjs` | 3,039 | 3.0 KB | JavaScript (ESM) | نص |
| `viewSheetSubscribers.test.mjs` | 6,723 | 6.6 KB | JavaScript (ESM) | نص |
| `viewers.js` | 1,158 | 1.1 KB | JavaScript | نص |
| `zoomOutGuard.js` | 9,305 | 9.1 KB | JavaScript | نص |
| `zoomOutGuard.test.mjs` | 23,866 | 23.3 KB | JavaScript (ESM) | نص |

## `src/render/cesium/fixtures/`
**المحتوى التراكمي:** 11,895 بايت (11.6 KB) — 1 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `fakeDepthScene.mjs` | 11,895 | 11.6 KB | JavaScript (ESM) | نص |

## `src/render/conformance/`
**المحتوى التراكمي:** 641,006 بايت (626.0 KB) — 30 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `checks/` | 292,693 | 285.8 KB | 2 |
| `goldens/` | 260,429 | 254.3 KB | 17 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `cameraRunner.js` | 8,746 | 8.5 KB | JavaScript | نص |
| `cameraRunner.test.mjs` | 1,631 | 1.6 KB | JavaScript (ESM) | نص |
| `cameraScripts.js` | 16,925 | 16.5 KB | JavaScript | نص |
| `expect.js` | 2,414 | 2.4 KB | JavaScript | نص |
| `index.d.ts` | 7,273 | 7.1 KB | TypeScript | نص |
| `index.js` | 5,766 | 5.6 KB | JavaScript | نص |
| `partsModel.js` | 8,119 | 7.9 KB | JavaScript | نص |
| `scenes.js` | 17,514 | 17.1 KB | JavaScript | نص |
| `scenes.test.mjs` | 7,852 | 7.7 KB | JavaScript (ESM) | نص |
| `vectorTileFixture.js` | 2,837 | 2.8 KB | JavaScript | نص |
| `visual.js` | 8,807 | 8.6 KB | JavaScript | نص |

## `src/render/conformance/checks/`
**المحتوى التراكمي:** 292,693 بايت (285.8 KB) — 2 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `camera.js` | 34,014 | 33.2 KB | JavaScript | نص |
| `ports.js` | 258,679 | 252.6 KB | JavaScript | نص |

## `src/render/conformance/goldens/`
**المحتوى التراكمي:** 260,429 بايت (254.3 KB) — 17 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `visual/` | 176,038 | 171.9 KB | 16 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `camera.json` | 84,391 | 82.4 KB | JSON | نص |

## `src/render/conformance/goldens/visual/`
**المحتوى التراكمي:** 176,038 بايت (171.9 KB) — 16 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `city-city.png` | 15,073 | 14.7 KB | صورة PNG | ثنائي |
| `city-orbit.png` | 9,715 | 9.5 KB | صورة PNG | ثنائي |
| `city-street.png` | 8,832 | 8.6 KB | صورة PNG | ثنائي |
| `fields-regional.png` | 5,365 | 5.2 KB | صورة PNG | ثنائي |
| `icons-tilted.png` | 24,159 | 23.6 KB | صورة PNG | ثنائي |
| `icons-top.png` | 25,534 | 24.9 KB | صورة PNG | ثنائي |
| `lines-tilted.png` | 10,142 | 9.9 KB | صورة PNG | ثنائي |
| `lines-top.png` | 10,929 | 10.7 KB | صورة PNG | ثنائي |
| `manifest.json` | 455 | 455 B | JSON | نص |
| `meshes-oblique.png` | 5,785 | 5.6 KB | صورة PNG | ثنائي |
| `models-oblique.png` | 12,776 | 12.5 KB | صورة PNG | ثنائي |
| `points-top.png` | 17,195 | 16.8 KB | صورة PNG | ثنائي |
| `quads-oblique.png` | 8,475 | 8.3 KB | صورة PNG | ثنائي |
| `shapes-lit-tilted.png` | 7,015 | 6.9 KB | صورة PNG | ثنائي |
| `shapes-tilted.png` | 8,853 | 8.6 KB | صورة PNG | ثنائي |
| `shapes-top.png` | 5,735 | 5.6 KB | صورة PNG | ثنائي |

## `src/render/contract/`
**المحتوى التراكمي:** 158,105 بايت (154.4 KB) — 16 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `camera.d.ts` | 15,589 | 15.2 KB | TypeScript | نص |
| `common.d.ts` | 7,710 | 7.5 KB | TypeScript | نص |
| `contract.test.mjs` | 7,969 | 7.8 KB | JavaScript (ESM) | نص |
| `credits.d.ts` | 1,321 | 1.3 KB | TypeScript | نص |
| `draw.d.ts` | 35,603 | 34.8 KB | TypeScript | نص |
| `effects.d.ts` | 4,425 | 4.3 KB | TypeScript | نص |
| `flyToBoundsCentre.test.mjs` | 27,129 | 26.5 KB | JavaScript (ESM) | نص |
| `frame.d.ts` | 4,351 | 4.2 KB | TypeScript | نص |
| `globe.d.ts` | 16,652 | 16.3 KB | TypeScript | نص |
| `index.d.ts` | 1,501 | 1.5 KB | TypeScript | نص |
| `index.js` | 8,970 | 8.8 KB | JavaScript | نص |
| `input.d.ts` | 5,439 | 5.3 KB | TypeScript | نص |
| `legacyDrawSet.test.mjs` | 2,092 | 2.0 KB | JavaScript (ESM) | نص |
| `quality.d.ts` | 3,202 | 3.1 KB | TypeScript | نص |
| `query.d.ts` | 6,441 | 6.3 KB | TypeScript | نص |
| `renderer.d.ts` | 9,711 | 9.5 KB | TypeScript | نص |

## `src/render/input/`
**المحتوى التراكمي:** 16,723 بايت (16.3 KB) — 4 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `router.d.ts` | 1,506 | 1.5 KB | TypeScript | نص |
| `router.js` | 8,737 | 8.5 KB | JavaScript | نص |
| `router.test.mjs` | 5,290 | 5.2 KB | JavaScript (ESM) | نص |
| `wheel.js` | 1,190 | 1.2 KB | JavaScript | نص |

## `src/render/motion/`
**المحتوى التراكمي:** 32,019 بايت (31.3 KB) — 5 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `iconBook.js` | 5,512 | 5.4 KB | JavaScript | نص |
| `iconBook.test.mjs` | 6,356 | 6.2 KB | JavaScript (ESM) | نص |
| `iconMotion.d.ts` | 1,944 | 1.9 KB | TypeScript | نص |
| `iconMotion.js` | 9,528 | 9.3 KB | JavaScript | نص |
| `iconMotion.test.mjs` | 8,679 | 8.5 KB | JavaScript (ESM) | نص |

## `src/render/occlusion/`
**المحتوى التراكمي:** 32,713 بايت (31.9 KB) — 3 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `depthProbe.js` | 27,882 | 27.2 KB | JavaScript | نص |
| `depthProbe.test.mjs` | 4,560 | 4.5 KB | JavaScript (ESM) | نص |
| `index.js` | 271 | 271 B | JavaScript | نص |

## `src/render/stub/`
**المحتوى التراكمي:** 131,938 بايت (128.8 KB) — 9 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `camera.d.ts` | 1,707 | 1.7 KB | TypeScript | نص |
| `camera.js` | 25,031 | 24.4 KB | JavaScript | نص |
| `harness.d.ts` | 208 | 208 B | TypeScript | نص |
| `harness.js` | 1,929 | 1.9 KB | JavaScript | نص |
| `index.js` | 80,388 | 78.5 KB | JavaScript | نص |
| `math.js` | 1,890 | 1.8 KB | JavaScript | نص |
| `stub.test.mjs` | 15,225 | 14.9 KB | JavaScript (ESM) | نص |
| `viewRectangle.d.ts` | 323 | 323 B | TypeScript | نص |
| `viewRectangle.js` | 5,237 | 5.1 KB | JavaScript | نص |

## `src/scenes/`
**المحتوى التراكمي:** 396,984 بايت (387.7 KB) — 31 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `dataPacks/` | 27,464 | 26.8 KB | 5 |
| `packs/` | 4,096 | 4.0 KB | 4 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `cameraMotion.js` | 2,794 | 2.7 KB | JavaScript | نص |
| `cameraMotion.test.mjs` | 2,594 | 2.5 KB | JavaScript (ESM) | نص |
| `director.js` | 109,495 | 106.9 KB | JavaScript | نص |
| `director.test.mjs` | 115,429 | 112.7 KB | JavaScript (ESM) | نص |
| `directorStorageNotices.test.mjs` | 1,450 | 1.4 KB | JavaScript (ESM) | نص |
| `interactions.js` | 5,021 | 4.9 KB | JavaScript | نص |
| `interactionsView.test.mjs` | 8,768 | 8.6 KB | JavaScript (ESM) | نص |
| `nepalEvidencePack.js` | 10,219 | 10.0 KB | JavaScript | نص |
| `playbackAdapter.js` | 4,191 | 4.1 KB | JavaScript | نص |
| `project.js` | 15,095 | 14.7 KB | JavaScript | نص |
| `recipes.js` | 27,774 | 27.1 KB | JavaScript | نص |
| `scenePolicy.js` | 4,147 | 4.0 KB | JavaScript | نص |
| `scenePolicy.test.mjs` | 8,400 | 8.2 KB | JavaScript (ESM) | نص |
| `sceneSaveError.js` | 2,057 | 2.0 KB | JavaScript | نص |
| `sceneSaveError.test.mjs` | 2,829 | 2.8 KB | JavaScript (ESM) | نص |
| `sceneTitleDisplay.test.mjs` | 6,635 | 6.5 KB | JavaScript (ESM) | نص |
| `sharing.js` | 13,864 | 13.5 KB | JavaScript | نص |
| `sharingDialogs.test.mjs` | 6,280 | 6.1 KB | JavaScript (ESM) | نص |
| `shotPresentation.js` | 6,558 | 6.4 KB | JavaScript | نص |
| `storyTags.js` | 1,017 | 1,017 B | JavaScript | نص |
| `storyThumb.js` | 5,442 | 5.3 KB | JavaScript | نص |
| `storyThumb.test.mjs` | 5,365 | 5.2 KB | JavaScript (ESM) | نص |

## `src/scenes/dataPacks/`
**المحتوى التراكمي:** 27,464 بايت (26.8 KB) — 5 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `controller.js` | 858 | 858 B | JavaScript | نص |
| `geometry.js` | 2,399 | 2.3 KB | JavaScript | نص |
| `presentation.js` | 8,408 | 8.2 KB | JavaScript | نص |
| `presentation.test.mjs` | 10,409 | 10.2 KB | JavaScript (ESM) | نص |
| `presentationView.test.mjs` | 5,390 | 5.3 KB | JavaScript (ESM) | نص |

## `src/scenes/packs/`
**المحتوى التراكمي:** 4,096 بايت (4.0 KB) — 4 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `defaults.js` | 408 | 408 B | JavaScript | نص |
| `nepal.js` | 1,013 | 1,013 B | JavaScript | نص |
| `registry.js` | 831 | 831 B | JavaScript | نص |
| `registry.test.mjs` | 1,844 | 1.8 KB | JavaScript (ESM) | نص |

## `src/sdr/`
**المحتوى التراكمي:** 273,897 بايت (267.5 KB) — 18 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `adsbDecoder.js` | 21,017 | 20.5 KB | JavaScript | نص |
| `adsbDecoder.test.mjs` | 23,797 | 23.2 KB | JavaScript (ESM) | نص |
| `controller.js` | 71,764 | 70.1 KB | JavaScript | نص |
| `controller.test.mjs` | 72,701 | 71.0 KB | JavaScript (ESM) | نص |
| `gain.js` | 4,554 | 4.4 KB | JavaScript | نص |
| `gain.test.mjs` | 2,932 | 2.9 KB | JavaScript (ESM) | نص |
| `hackrfOne.js` | 5,828 | 5.7 KB | JavaScript | نص |
| `hackrfOne.test.mjs` | 3,023 | 3.0 KB | JavaScript (ESM) | نص |
| `sdr.worker.js` | 6,048 | 5.9 KB | JavaScript | نص |
| `sdrAudioWorklet.js` | 5,152 | 5.0 KB | JavaScript | نص |
| `sdrAudioWorklet.test.mjs` | 7,843 | 7.7 KB | JavaScript (ESM) | نص |
| `sdrLocaleSwitch.test.mjs` | 1,500 | 1.5 KB | JavaScript (ESM) | نص |
| `sdrSeekLocalized.test.mjs` | 2,715 | 2.7 KB | JavaScript (ESM) | نص |
| `spectrum.js` | 5,784 | 5.6 KB | JavaScript | نص |
| `spectrum.test.mjs` | 3,811 | 3.7 KB | JavaScript (ESM) | نص |
| `usbDevices.js` | 8,072 | 7.9 KB | JavaScript | نص |
| `usbDevices.test.mjs` | 6,838 | 6.7 KB | JavaScript (ESM) | نص |
| `workerAdmission.test.mjs` | 20,518 | 20.0 KB | JavaScript (ESM) | نص |

## `src/search/`
**المحتوى التراكمي:** 115,004 بايت (112.3 KB) — 24 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `alpsGeocoder.js` | 1,838 | 1.8 KB | JavaScript | نص |
| `coordinate-empty-components.test.mjs` | 518 | 518 B | JavaScript (ESM) | نص |
| `coordinateGeocoder.js` | 1,762 | 1.7 KB | JavaScript | نص |
| `coordinateParser.js` | 7,233 | 7.1 KB | JavaScript | نص |
| `coordinateParser.test.mjs` | 7,378 | 7.2 KB | JavaScript (ESM) | نص |
| `defaults.js` | 5,130 | 5.0 KB | JavaScript | نص |
| `geospatial.js` | 2,792 | 2.7 KB | JavaScript | نص |
| `geospatial.test.mjs` | 7,404 | 7.2 KB | JavaScript (ESM) | نص |
| `google.js` | 2,260 | 2.2 KB | JavaScript | نص |
| `gridReference.js` | 9,786 | 9.6 KB | JavaScript | نص |
| `gridReference.test.mjs` | 12,486 | 12.2 KB | JavaScript (ESM) | نص |
| `http.js` | 4,197 | 4.1 KB | JavaScript | نص |
| `index.js` | 584 | 584 B | JavaScript | نص |
| `nominatim.js` | 1,419 | 1.4 KB | JavaScript | نص |
| `nominatim.test.mjs` | 6,389 | 6.2 KB | JavaScript (ESM) | نص |
| `offlineGeocoders.test.mjs` | 8,184 | 8.0 KB | JavaScript (ESM) | نص |
| `photonSetting.js` | 280 | 280 B | JavaScript | نص |
| `photonSetting.test.mjs` | 2,875 | 2.8 KB | JavaScript (ESM) | نص |
| `placeSearch.js` | 2,213 | 2.2 KB | JavaScript | نص |
| `placeSearch.test.mjs` | 5,247 | 5.1 KB | JavaScript (ESM) | نص |
| `placeSuggestions.js` | 9,028 | 8.8 KB | JavaScript | نص |
| `placeSuggestions.test.mjs` | 9,833 | 9.6 KB | JavaScript (ESM) | نص |
| `plusCode.js` | 3,061 | 3.0 KB | JavaScript | نص |
| `presetGeocoder.js` | 3,107 | 3.0 KB | JavaScript | نص |

## `src/services/`
**المحتوى التراكمي:** 126,021 بايت (123.1 KB) — 13 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `application.js` | 2,086 | 2.0 KB | JavaScript | نص |
| `boundary-probe-recovery.test.mjs` | 1,348 | 1.3 KB | JavaScript (ESM) | نص |
| `fixedIndex.js` | 1,047 | 1.0 KB | JavaScript | نص |
| `groundFloor.js` | 30,581 | 29.9 KB | JavaScript | نص |
| `groundFloor.test.mjs` | 7,613 | 7.4 KB | JavaScript (ESM) | نص |
| `groundSnap.js` | 14,747 | 14.4 KB | JavaScript | نص |
| `groundSnap.test.mjs` | 9,170 | 9.0 KB | JavaScript (ESM) | نص |
| `meshFloorSampler.js` | 14,602 | 14.3 KB | JavaScript | نص |
| `requests.js` | 8,728 | 8.5 KB | JavaScript | نص |
| `requests.test.mjs` | 11,529 | 11.3 KB | JavaScript (ESM) | نص |
| `signedZeroDedupe.test.mjs` | 1,125 | 1.1 KB | JavaScript (ESM) | نص |
| `terrainHeights.js` | 15,237 | 14.9 KB | JavaScript | نص |
| `terrainHeights.test.mjs` | 8,208 | 8.0 KB | JavaScript (ESM) | نص |

## `src/share/`
**المحتوى التراكمي:** 156,156 بايت (152.5 KB) — 9 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `follow.js` | 5,962 | 5.8 KB | JavaScript | نص |
| `legacyShareState.js` | 3,551 | 3.5 KB | JavaScript | نص |
| `legacyShareState.test.mjs` | 12,447 | 12.2 KB | JavaScript (ESM) | نص |
| `shareLinkPath.js` | 1,885 | 1.8 KB | JavaScript | نص |
| `shareLinkPath.test.mjs` | 1,517 | 1.5 KB | JavaScript (ESM) | نص |
| `viewCodec.js` | 56,347 | 55.0 KB | JavaScript | نص |
| `viewCodec.test.mjs` | 60,495 | 59.1 KB | JavaScript (ESM) | نص |
| `wire.js` | 8,191 | 8.0 KB | JavaScript | نص |
| `wire.test.mjs` | 5,761 | 5.6 KB | JavaScript (ESM) | نص |

## `src/sky/`
**المحتوى التراكمي:** 11,750 بايت (11.5 KB) — 5 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `assets.js` | 1,440 | 1.4 KB | JavaScript | نص |
| `icrf.js` | 912 | 912 B | JavaScript | نص |
| `index.js` | 521 | 521 B | JavaScript | نص |
| `stars.js` | 4,354 | 4.3 KB | JavaScript | نص |
| `stars.test.mjs` | 4,523 | 4.4 KB | JavaScript (ESM) | نص |

## `src/sources/`
**المحتوى التراكمي:** 417,180 بايت (407.4 KB) — 63 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `live/` | 57,968 | 56.6 KB | 7 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `adsbFields.js` | 2,437 | 2.4 KB | JavaScript | نص |
| `adsbFields.test.mjs` | 904 | 904 B | JavaScript (ESM) | نص |
| `adsbRecords.js` | 15,380 | 15.0 KB | JavaScript | نص |
| `adsbRecords.test.mjs` | 10,969 | 10.7 KB | JavaScript (ESM) | نص |
| `capability.js` | 737 | 737 B | JavaScript | نص |
| `cctvTypes.js` | 836 | 836 B | JavaScript | نص |
| `eventPacks.js` | 751 | 751 B | JavaScript | نص |
| `featureGeometry.js` | 10,770 | 10.5 KB | JavaScript | نص |
| `featureGeometry.test.mjs` | 1,118 | 1.1 KB | JavaScript (ESM) | نص |
| `featureSource.js` | 574 | 574 B | JavaScript | نص |
| `gbfsStations.js` | 6,562 | 6.4 KB | JavaScript | نص |
| `gbfsStations.test.mjs` | 8,928 | 8.7 KB | JavaScript (ESM) | نص |
| `httpBody.js` | 4,228 | 4.1 KB | JavaScript | نص |
| `httpBody.test.mjs` | 4,758 | 4.6 KB | JavaScript (ESM) | نص |
| `httpUrl.js` | 1,719 | 1.7 KB | JavaScript | نص |
| `infrastructureData.js` | 5,480 | 5.4 KB | JavaScript | نص |
| `militaryTileGeometry.js` | 11,038 | 10.8 KB | JavaScript | نص |
| `militaryTileGeometry.test.mjs` | 12,091 | 11.8 KB | JavaScript (ESM) | نص |
| `nominatim.js` | 3,991 | 3.9 KB | JavaScript | نص |
| `nominatimOutlines.js` | 5,990 | 5.8 KB | JavaScript | نص |
| `nominatimOutlines.test.mjs` | 7,517 | 7.3 KB | JavaScript (ESM) | نص |
| `nominatimStatus.js` | 1,405 | 1.4 KB | JavaScript | نص |
| `openFreeMap.js` | 12,436 | 12.1 KB | JavaScript | نص |
| `openFreeMap.test.mjs` | 12,831 | 12.5 KB | JavaScript (ESM) | نص |
| `openFreeMapCardMap.js` | 5,301 | 5.2 KB | JavaScript | نص |
| `openFreeMapOutlines.js` | 22,899 | 22.4 KB | JavaScript | نص |
| `openFreeMapOutlines.test.mjs` | 11,516 | 11.2 KB | JavaScript (ESM) | نص |
| `openFreeMapOutlinesEdges.test.mjs` | 14,577 | 14.2 KB | JavaScript (ESM) | نص |
| `osmFeatures.js` | 1,939 | 1.9 KB | JavaScript | نص |
| `osmFeatures.test.mjs` | 3,038 | 3.0 KB | JavaScript (ESM) | نص |
| `overpass.js` | 1,305 | 1.3 KB | JavaScript | نص |
| `overpassFeatures.js` | 8,525 | 8.3 KB | JavaScript | نص |
| `overpassFeatures.test.mjs` | 10,692 | 10.4 KB | JavaScript (ESM) | نص |
| `overpassFeaturesRecords.js` | 2,775 | 2.7 KB | JavaScript | نص |
| `overpassRoads.js` | 768 | 768 B | JavaScript | نص |
| `phaseTiming.js` | 1,332 | 1.3 KB | JavaScript | نص |
| `phaseTiming.test.mjs` | 1,376 | 1.3 KB | JavaScript (ESM) | نص |
| `protocols.test.mjs` | 3,747 | 3.7 KB | JavaScript (ESM) | نص |
| `proxyRows.js` | 1,165 | 1.1 KB | JavaScript | نص |
| `radioBrowser.js` | 3,779 | 3.7 KB | JavaScript | نص |
| `railService.js` | 36,070 | 35.2 KB | JavaScript | نص |
| `rateLimit.js` | 1,177 | 1.1 KB | JavaScript | نص |
| `rateLimit.test.mjs` | 630 | 630 B | JavaScript (ESM) | نص |
| `reference.js` | 1,987 | 1.9 KB | JavaScript | نص |
| `reference.test.mjs` | 1,780 | 1.7 KB | JavaScript (ESM) | نص |
| `reference_unqualified.test.mjs` | 1,118 | 1.1 KB | JavaScript (ESM) | نص |
| `requestDeadline.js` | 1,531 | 1.5 KB | JavaScript | نص |
| `retryAfter.js` | 1,229 | 1.2 KB | JavaScript | نص |
| `sourceSlot.js` | 1,587 | 1.5 KB | JavaScript | نص |
| `tle.js` | 2,920 | 2.9 KB | JavaScript | نص |
| `transitHistory.js` | 2,973 | 2.9 KB | JavaScript | نص |
| `transitHistoryStore.js` | 15,692 | 15.3 KB | JavaScript | نص |
| `transitService.js` | 14,355 | 14.0 KB | JavaScript | نص |
| `vectorTiles.js` | 20,260 | 19.8 KB | JavaScript | نص |
| `vectorTiles.test.mjs` | 16,494 | 16.1 KB | JavaScript (ESM) | نص |
| `windBody.js` | 1,225 | 1.2 KB | JavaScript | نص |

## `src/sources/live/`
**المحتوى التراكمي:** 57,968 بايت (56.6 KB) — 7 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `aircraft.js` | 9,654 | 9.4 KB | JavaScript | نص |
| `contract.js` | 7,699 | 7.5 KB | JavaScript | نص |
| `contract.test.mjs` | 23,207 | 22.7 KB | JavaScript (ESM) | نص |
| `index.js` | 473 | 473 B | JavaScript | نص |
| `standalone.js` | 10,325 | 10.1 KB | JavaScript | نص |
| `standalone.test.mjs` | 814 | 814 B | JavaScript (ESM) | نص |
| `vessels.js` | 5,796 | 5.7 KB | JavaScript | نص |

## `src/standalone/`
**المحتوى التراكمي:** 15,101 بايت (14.7 KB) — 11 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `application.js` | 4,231 | 4.1 KB | JavaScript | نص |
| `catalog.js` | 1,252 | 1.2 KB | JavaScript | نص |
| `controls.js` | 572 | 572 B | JavaScript | نص |
| `data.js` | 271 | 271 B | JavaScript | نص |
| `layerSources.js` | 4,333 | 4.2 KB | JavaScript | نص |
| `layerSources.test.mjs` | 1,488 | 1.5 KB | JavaScript (ESM) | نص |
| `placeSearch.js` | 97 | 97 B | JavaScript | نص |
| `scene.js` | 377 | 377 B | JavaScript | نص |
| `startupChrome.js` | 691 | 691 B | JavaScript | نص |
| `toolCatalog.js` | 926 | 926 B | JavaScript | نص |
| `tools.js` | 863 | 863 B | JavaScript | نص |

## `src/stories/`
**المحتوى التراكمي:** 164,076 بايت (160.2 KB) — 14 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `boot.js` | 4,720 | 4.6 KB | JavaScript | نص |
| `boot.test.mjs` | 7,034 | 6.9 KB | JavaScript (ESM) | نص |
| `catalog.js` | 10,898 | 10.6 KB | JavaScript | نص |
| `controller.js` | 48,307 | 47.2 KB | JavaScript | نص |
| `controller.test.mjs` | 50,874 | 49.7 KB | JavaScript (ESM) | نص |
| `format.js` | 2,790 | 2.7 KB | JavaScript | نص |
| `gevLogo.js` | 8,060 | 7.9 KB | JavaScript | نص |
| `gevPlayer.js` | 5,556 | 5.4 KB | JavaScript | نص |
| `gevPlayer.test.mjs` | 9,757 | 9.5 KB | JavaScript (ESM) | نص |
| `keyboard.js` | 1,675 | 1.6 KB | JavaScript | نص |
| `keyboard.test.mjs` | 2,877 | 2.8 KB | JavaScript (ESM) | نص |
| `storyMeta.js` | 4,180 | 4.1 KB | JavaScript | نص |
| `thumbs.js` | 4,499 | 4.4 KB | JavaScript | نص |
| `thumbs.test.mjs` | 2,849 | 2.8 KB | JavaScript (ESM) | نص |

## `src/styles/`
**المحتوى التراكمي:** 40,319 بايت (39.4 KB) — 6 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `anime.js` | 2,756 | 2.7 KB | JavaScript | نص |
| `noir.js` | 2,041 | 2.0 KB | JavaScript | نص |
| `retro.js` | 8,149 | 8.0 KB | JavaScript | نص |
| `styleStages.js` | 1,096 | 1.1 KB | JavaScript | نص |
| `surveillance.js` | 11,893 | 11.6 KB | JavaScript | نص |
| `thermal.js` | 14,384 | 14.0 KB | JavaScript | نص |

## `src/testSupport/`
**المحتوى التراكمي:** 228,249 بايت (222.9 KB) — 63 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `airQualityViewer.mjs` | 2,442 | 2.4 KB | JavaScript (ESM) | نص |
| `aircraftFeedLatency.mjs` | 7,536 | 7.4 KB | JavaScript (ESM) | نص |
| `aircraftFeedSim.mjs` | 15,855 | 15.5 KB | JavaScript (ESM) | نص |
| `applicationHtml.mjs` | 1,504 | 1.5 KB | JavaScript (ESM) | نص |
| `cctvPackFixture.mjs` | 3,221 | 3.1 KB | JavaScript (ESM) | نص |
| `cctvProviderHarness.mjs` | 2,810 | 2.7 KB | JavaScript (ESM) | نص |
| `clickCamera.mjs` | 4,113 | 4.0 KB | JavaScript (ESM) | نص |
| `dataLayerManager.mjs` | 660 | 660 B | JavaScript (ESM) | نص |
| `demGround.mjs` | 733 | 733 B | JavaScript (ESM) | نص |
| `domAssert.mjs` | 627 | 627 B | JavaScript (ESM) | نص |
| `fakeCameraPort.mjs` | 10,725 | 10.5 KB | JavaScript (ESM) | نص |
| `fakeCesiumScene.mjs` | 10,379 | 10.1 KB | JavaScript (ESM) | نص |
| `fakeCreditsPort.mjs` | 1,120 | 1.1 KB | JavaScript (ESM) | نص |
| `fakeDrawPort.mjs` | 3,809 | 3.7 KB | JavaScript (ESM) | نص |
| `fakeDrawScene.mjs` | 1,250 | 1.2 KB | JavaScript (ESM) | نص |
| `fakeFramePort.mjs` | 2,105 | 2.1 KB | JavaScript (ESM) | نص |
| `fakeGlobePort.mjs` | 3,260 | 3.2 KB | JavaScript (ESM) | نص |
| `fakeGroundRenderer.mjs` | 7,353 | 7.2 KB | JavaScript (ESM) | نص |
| `fakeOverlayPorts.mjs` | 2,494 | 2.4 KB | JavaScript (ESM) | نص |
| `fakeResizeObserver.mjs` | 1,264 | 1.2 KB | JavaScript (ESM) | نص |
| `fakeSceneSurface.mjs` | 5,841 | 5.7 KB | JavaScript (ESM) | نص |
| `firmsLayer.mjs` | 774 | 774 B | JavaScript (ESM) | نص |
| `fleetGlb.mjs` | 11,324 | 11.1 KB | JavaScript (ESM) | نص |
| `fleetModelFakes.mjs` | 2,043 | 2.0 KB | JavaScript (ESM) | نص |
| `geminiIntegrationFixture.mjs` | 11,653 | 11.4 KB | JavaScript (ESM) | نص |
| `geminiNativeHarness.mjs` | 6,601 | 6.4 KB | JavaScript (ESM) | نص |
| `globeJump.mjs` | 2,803 | 2.7 KB | JavaScript (ESM) | نص |
| `googleStreetViewFakes.mjs` | 4,950 | 4.8 KB | JavaScript (ESM) | نص |
| `holdAirportPack.mjs` | 551 | 551 B | JavaScript (ESM) | نص |
| `hudReadouts.mjs` | 963 | 963 B | JavaScript (ESM) | نص |
| `inLocale.mjs` | 239 | 239 B | JavaScript (ESM) | نص |
| `kartaViewFakes.mjs` | 8,183 | 8.0 KB | JavaScript (ESM) | نص |
| `loadCatalogs.mjs` | 536 | 536 B | JavaScript (ESM) | نص |
| `memoryStorage.mjs` | 335 | 335 B | JavaScript (ESM) | نص |
| `panelState.mjs` | 775 | 775 B | JavaScript (ESM) | نص |
| `panoramaxFixtures.mjs` | 4,593 | 4.5 KB | JavaScript (ESM) | نص |
| `pausedRoute.mjs` | 2,649 | 2.6 KB | JavaScript (ESM) | نص |
| `perimeterCesiumScene.mjs` | 1,442 | 1.4 KB | JavaScript (ESM) | نص |
| `perimeterLayerHarness.mjs` | 3,364 | 3.3 KB | JavaScript (ESM) | نص |
| `pictureCredit.mjs` | 1,001 | 1,001 B | JavaScript (ESM) | نص |
| `radioLayerHarness.mjs` | 3,256 | 3.2 KB | JavaScript (ESM) | نص |
| `railLayerHarness.mjs` | 16,940 | 16.5 KB | JavaScript (ESM) | نص |
| `readLayerSource.mjs` | 1,472 | 1.4 KB | JavaScript (ESM) | نص |
| `readRealtimeSource.mjs` | 587 | 587 B | JavaScript (ESM) | نص |
| `readShellSource.mjs` | 1,754 | 1.7 KB | JavaScript (ESM) | نص |
| `readStylesheet.mjs` | 666 | 666 B | JavaScript (ESM) | نص |
| `registerDom.mjs` | 215 | 215 B | JavaScript (ESM) | نص |
| `rng.mjs` | 343 | 343 B | JavaScript (ESM) | نص |
| `shareViewFixtures.mjs` | 2,050 | 2.0 KB | JavaScript (ESM) | نص |
| `shellServices.mjs` | 1,594 | 1.6 KB | JavaScript (ESM) | نص |
| `streetLevelFakes.mjs` | 15,949 | 15.6 KB | JavaScript (ESM) | نص |
| `stubMgrs.mjs` | 703 | 703 B | JavaScript (ESM) | نص |
| `styleFixture.mjs` | 695 | 695 B | JavaScript (ESM) | نص |
| `viewerAccess.mjs` | 9,302 | 9.1 KB | JavaScript (ESM) | نص |
| `voiceRunnerFakes.mjs` | 1,572 | 1.5 KB | JavaScript (ESM) | نص |
| `voiceUi.mjs` | 575 | 575 B | JavaScript (ESM) | نص |
| `voiceView.mjs` | 1,429 | 1.4 KB | JavaScript (ESM) | نص |
| `voiceWorkflowHarness.mjs` | 6,666 | 6.5 KB | JavaScript (ESM) | نص |
| `vueDom.mjs` | 363 | 363 B | JavaScript (ESM) | نص |
| `wildlifeBillboardModel.mjs` | 2,213 | 2.2 KB | JavaScript (ESM) | نص |
| `wildlifeViewer.mjs` | 3,207 | 3.1 KB | JavaScript (ESM) | نص |
| `windProxyHarness.mjs` | 906 | 906 B | JavaScript (ESM) | نص |
| `zip.mjs` | 1,912 | 1.9 KB | JavaScript (ESM) | نص |

## `src/time/`
**المحتوى التراكمي:** 94,538 بايت (92.3 KB) — 10 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `frameWait.js` | 1,189 | 1.2 KB | JavaScript | نص |
| `frameWait.test.mjs` | 1,350 | 1.3 KB | JavaScript (ESM) | نص |
| `snapshotTimeline.js` | 19,916 | 19.4 KB | JavaScript | نص |
| `snapshotTimeline.test.mjs` | 22,801 | 22.3 KB | JavaScript (ESM) | نص |
| `timelineFixes.js` | 6,020 | 5.9 KB | JavaScript | نص |
| `timelineFixes.test.mjs` | 2,992 | 2.9 KB | JavaScript (ESM) | نص |
| `viewerClock.js` | 1,815 | 1.8 KB | JavaScript | نص |
| `viewerClock.test.mjs` | 1,663 | 1.6 KB | JavaScript (ESM) | نص |
| `worldClock.js` | 19,751 | 19.3 KB | JavaScript | نص |
| `worldClock.test.mjs` | 17,041 | 16.6 KB | JavaScript (ESM) | نص |

## `src/tooling/`
**المحتوى التراكمي:** 827,310 بايت (807.9 KB) — 77 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `allowedHosts.test.mjs` | 4,631 | 4.5 KB | JavaScript (ESM) | نص |
| `applicationHtml.test.mjs` | 1,517 | 1.5 KB | JavaScript (ESM) | نص |
| `blenderCamera.js` | 15,284 | 14.9 KB | JavaScript | نص |
| `blenderCamera.test.mjs` | 24,883 | 24.3 KB | JavaScript (ESM) | نص |
| `blenderCameraCli.test.mjs` | 6,291 | 6.1 KB | JavaScript (ESM) | نص |
| `boundedCache.test.mjs` | 2,778 | 2.7 KB | JavaScript (ESM) | نص |
| `buildRailPaths.test.mjs` | 20,685 | 20.2 KB | JavaScript (ESM) | نص |
| `buildRailPathsCli.test.mjs` | 9,849 | 9.6 KB | JavaScript (ESM) | نص |
| `buildRailPathsLocal.test.mjs` | 5,577 | 5.4 KB | JavaScript (ESM) | نص |
| `buildRailPathsRoutes.test.mjs` | 3,782 | 3.7 KB | JavaScript (ESM) | نص |
| `buildRailPathsTripEnds.test.mjs` | 4,542 | 4.4 KB | JavaScript (ESM) | نص |
| `buildRailPathsUnlocated.test.mjs` | 5,594 | 5.5 KB | JavaScript (ESM) | نص |
| `buildRailPathsWrite.test.mjs` | 11,377 | 11.1 KB | JavaScript (ESM) | نص |
| `changelogFragments.test.mjs` | 10,745 | 10.5 KB | JavaScript (ESM) | نص |
| `devCctv.test.mjs` | 5,532 | 5.4 KB | JavaScript (ESM) | نص |
| `devFreshDotenv.test.mjs` | 6,675 | 6.5 KB | JavaScript (ESM) | نص |
| `dockerLauncher.test.mjs` | 3,957 | 3.9 KB | JavaScript (ESM) | نص |
| `dockerTrustedPeers.test.mjs` | 6,609 | 6.5 KB | JavaScript (ESM) | نص |
| `environmentProviders.test.mjs` | 25,305 | 24.7 KB | JavaScript (ESM) | نص |
| `fixtureRoot.mjs` | 893 | 893 B | JavaScript (ESM) | نص |
| `fixtureRoot.test.mjs` | 2,079 | 2.0 KB | JavaScript (ESM) | نص |
| `format.test.mjs` | 5,683 | 5.5 KB | JavaScript (ESM) | نص |
| `googleGeocodeProxy.test.mjs` | 8,459 | 8.3 KB | JavaScript (ESM) | نص |
| `googlePlacesKeyless.test.mjs` | 3,561 | 3.5 KB | JavaScript (ESM) | نص |
| `googleServerKey.test.mjs` | 6,057 | 5.9 KB | JavaScript (ESM) | نص |
| `googleTokenUnavailable.test.mjs` | 3,007 | 2.9 KB | JavaScript (ESM) | نص |
| `importDirections.test.mjs` | 8,028 | 7.8 KB | JavaScript (ESM) | نص |
| `liveProviders.test.mjs` | 34,693 | 33.9 KB | JavaScript (ESM) | نص |
| `ll2Integration.test.mjs` | 7,559 | 7.4 KB | JavaScript (ESM) | نص |
| `localServices.test.mjs` | 47,395 | 46.3 KB | JavaScript (ESM) | نص |
| `localeChunks.test.mjs` | 3,418 | 3.3 KB | JavaScript (ESM) | نص |
| `mapillaryProvider.test.mjs` | 24,972 | 24.4 KB | JavaScript (ESM) | نص |
| `mediaProviders.test.mjs` | 6,310 | 6.2 KB | JavaScript (ESM) | نص |
| `nominatimGuardLifecycle.test.mjs` | 30,931 | 30.2 KB | JavaScript (ESM) | نص |
| `nominatimLockOwnership.test.mjs` | 7,664 | 7.5 KB | JavaScript (ESM) | نص |
| `nominatimOutlineRoute.test.mjs` | 45,598 | 44.5 KB | JavaScript (ESM) | نص |
| `nominatimSearchRoute.test.mjs` | 14,988 | 14.6 KB | JavaScript (ESM) | نص |
| `osmFeaturesRoute.test.mjs` | 17,601 | 17.2 KB | JavaScript (ESM) | نص |
| `packageBoundaries.test.mjs` | 8,653 | 8.5 KB | JavaScript (ESM) | نص |
| `panelBuild.test.mjs` | 4,063 | 4.0 KB | JavaScript (ESM) | نص |
| `panelStorageDocs.test.mjs` | 5,220 | 5.1 KB | JavaScript (ESM) | نص |
| `perfTestRunner.test.mjs` | 2,453 | 2.4 KB | JavaScript (ESM) | نص |
| `pinokioEnvironment.test.mjs` | 9,227 | 9.0 KB | JavaScript (ESM) | نص |
| `pinokioLauncherContract.test.mjs` | 10,023 | 9.8 KB | JavaScript (ESM) | نص |
| `pinokioPreflight.test.mjs` | 1,817 | 1.8 KB | JavaScript (ESM) | نص |
| `pinokioUpdatePreview.test.mjs` | 16,523 | 16.1 KB | JavaScript (ESM) | نص |
| `placeProviders.test.mjs` | 23,899 | 23.3 KB | JavaScript (ESM) | نص |
| `precomputeCctvHeights.test.mjs` | 11,546 | 11.3 KB | JavaScript (ESM) | نص |
| `previewServing.test.mjs` | 7,439 | 7.3 KB | JavaScript (ESM) | نص |
| `qaAircraftViewSheetOutput.test.mjs` | 1,521 | 1.5 KB | JavaScript (ESM) | نص |
| `qaAircraftViewsBrowserFlags.test.mjs` | 934 | 934 B | JavaScript (ESM) | نص |
| `qaChrome.test.mjs` | 2,076 | 2.0 KB | JavaScript (ESM) | نص |
| `qaL9MatrixVerdicts.test.mjs` | 12,846 | 12.5 KB | JavaScript (ESM) | نص |
| `qaVesselCardsHarness.test.mjs` | 3,655 | 3.6 KB | JavaScript (ESM) | نص |
| `railCatalogPacks.test.mjs` | 8,282 | 8.1 KB | JavaScript (ESM) | نص |
| `railService.test.mjs` | 32,498 | 31.7 KB | JavaScript (ESM) | نص |
| `railServiceFaults.test.mjs` | 7,577 | 7.4 KB | JavaScript (ESM) | نص |
| `railServicePacks.test.mjs` | 11,282 | 11.0 KB | JavaScript (ESM) | نص |
| `responseCompression.test.mjs` | 4,986 | 4.9 KB | JavaScript (ESM) | نص |
| `setupDoctor.test.mjs` | 14,442 | 14.1 KB | JavaScript (ESM) | نص |
| `skyAssets.paintOut.test.mjs` | 2,360 | 2.3 KB | JavaScript (ESM) | نص |
| `skyAssets.test.mjs` | 5,306 | 5.2 KB | JavaScript (ESM) | نص |
| `spaceProviders.test.mjs` | 17,142 | 16.7 KB | JavaScript (ESM) | نص |
| `streetLevelQa.test.mjs` | 15,051 | 14.7 KB | JavaScript (ESM) | نص |
| `toolProjectRoot.test.mjs` | 4,744 | 4.6 KB | JavaScript (ESM) | نص |
| `trackArrivalObservation.mjs` | 5,869 | 5.7 KB | JavaScript (ESM) | نص |
| `trackArrivalObservation.test.mjs` | 12,501 | 12.2 KB | JavaScript (ESM) | نص |
| `trafficFixtures.test.mjs` | 5,470 | 5.3 KB | JavaScript (ESM) | نص |
| `transitProvider.test.mjs` | 15,493 | 15.1 KB | JavaScript (ESM) | نص |
| `transitQa.test.mjs` | 22,911 | 22.4 KB | JavaScript (ESM) | نص |
| `transitService.test.mjs` | 4,000 | 3.9 KB | JavaScript (ESM) | نص |
| `unitTestRunner.test.mjs` | 4,755 | 4.6 KB | JavaScript (ESM) | نص |
| `viteBuild.test.mjs` | 17,901 | 17.5 KB | JavaScript (ESM) | نص |
| `voiceBench.test.mjs` | 23,065 | 22.5 KB | JavaScript (ESM) | نص |
| `vueLoader.test.mjs` | 3,850 | 3.8 KB | JavaScript (ESM) | نص |
| `webAppIcons.test.mjs` | 5,861 | 5.7 KB | JavaScript (ESM) | نص |
| `wikidataPlaceTiles.test.mjs` | 5,560 | 5.4 KB | JavaScript (ESM) | نص |

## `src/tools/`
**المحتوى التراكمي:** 480,215 بايت (469.0 KB) — 65 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `mcp/` | 20,407 | 19.9 KB | 4 |
| `queries/` | 328,665 | 321.0 KB | 35 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `area.js` | 12,597 | 12.3 KB | JavaScript | نص |
| `area.test.mjs` | 10,555 | 10.3 KB | JavaScript (ESM) | نص |
| `catalog-cancellation.test.mjs` | 1,417 | 1.4 KB | JavaScript (ESM) | نص |
| `catalog.js` | 7,565 | 7.4 KB | JavaScript | نص |
| `catalog.test.mjs` | 7,313 | 7.1 KB | JavaScript (ESM) | نص |
| `functions.js` | 849 | 849 B | JavaScript | نص |
| `functions.test.mjs` | 1,696 | 1.7 KB | JavaScript (ESM) | نص |
| `globePanel.js` | 6,120 | 6.0 KB | JavaScript | نص |
| `globePanel.test.mjs` | 7,058 | 6.9 KB | JavaScript (ESM) | نص |
| `index.js` | 2,930 | 2.9 KB | JavaScript | نص |
| `localRoute.test.mjs` | 10,342 | 10.1 KB | JavaScript (ESM) | نص |
| `localServer.test.mjs` | 7,188 | 7.0 KB | JavaScript (ESM) | نص |
| `mcpPanelKey.test.mjs` | 7,380 | 7.2 KB | JavaScript (ESM) | نص |
| `panel.js` | 433 | 433 B | JavaScript | نص |
| `places.js` | 7,740 | 7.6 KB | JavaScript | نص |
| `places.test.mjs` | 5,267 | 5.1 KB | JavaScript (ESM) | نص |
| `results.js` | 4,062 | 4.0 KB | JavaScript | نص |
| `results.test.mjs` | 2,547 | 2.5 KB | JavaScript (ESM) | نص |
| `schema.js` | 5,314 | 5.2 KB | JavaScript | نص |
| `services.js` | 5,280 | 5.2 KB | JavaScript | نص |
| `surfaces.js` | 3,587 | 3.5 KB | JavaScript | نص |
| `surfaces.test.mjs` | 3,542 | 3.5 KB | JavaScript (ESM) | نص |
| `tool-schema-codepoints.test.mjs` | 1,465 | 1.4 KB | JavaScript (ESM) | نص |
| `tool-timestamp-range.test.mjs` | 1,861 | 1.8 KB | JavaScript (ESM) | نص |
| `views.js` | 2,767 | 2.7 KB | JavaScript | نص |
| `views.test.mjs` | 4,268 | 4.2 KB | JavaScript (ESM) | نص |

## `src/tools/mcp/`
**المحتوى التراكمي:** 20,407 بايت (19.9 KB) — 4 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `http.js` | 2,641 | 2.6 KB | JavaScript | نص |
| `index.js` | 241 | 241 B | JavaScript | نص |
| `mcp.test.mjs` | 10,209 | 10.0 KB | JavaScript (ESM) | نص |
| `protocol.js` | 7,316 | 7.1 KB | JavaScript | نص |

## `src/tools/queries/`
**المحتوى التراكمي:** 328,665 بايت (321.0 KB) — 35 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `atmosphere.js` | 7,901 | 7.7 KB | JavaScript | نص |
| `atmosphere.test.mjs` | 6,360 | 6.2 KB | JavaScript (ESM) | نص |
| `aviation.js` | 15,880 | 15.5 KB | JavaScript | نص |
| `aviation.test.mjs` | 19,962 | 19.5 KB | JavaScript (ESM) | نص |
| `brief.js` | 6,784 | 6.6 KB | JavaScript | نص |
| `cables.js` | 4,292 | 4.2 KB | JavaScript | نص |
| `cables.test.mjs` | 6,868 | 6.7 KB | JavaScript (ESM) | نص |
| `environment.js` | 17,283 | 16.9 KB | JavaScript | نص |
| `environment.test.mjs` | 25,661 | 25.1 KB | JavaScript (ESM) | نص |
| `events.js` | 5,087 | 5.0 KB | JavaScript | نص |
| `events.test.mjs` | 2,919 | 2.9 KB | JavaScript (ESM) | نص |
| `findVesselNonVessels.test.mjs` | 2,489 | 2.4 KB | JavaScript (ESM) | نص |
| `hazards.js` | 7,129 | 7.0 KB | JavaScript | نص |
| `hazards.test.mjs` | 4,488 | 4.4 KB | JavaScript (ESM) | نص |
| `imagery.js` | 4,160 | 4.1 KB | JavaScript | نص |
| `imagery.test.mjs` | 3,291 | 3.2 KB | JavaScript (ESM) | نص |
| `infrastructure.js` | 2,359 | 2.3 KB | JavaScript | نص |
| `infrastructure.test.mjs` | 3,877 | 3.8 KB | JavaScript (ESM) | نص |
| `maritime.js` | 10,461 | 10.2 KB | JavaScript | نص |
| `maritime.test.mjs` | 16,514 | 16.1 KB | JavaScript (ESM) | نص |
| `media.js` | 10,157 | 9.9 KB | JavaScript | نص |
| `media.test.mjs` | 15,609 | 15.2 KB | JavaScript (ESM) | نص |
| `mobility.js` | 17,521 | 17.1 KB | JavaScript | نص |
| `mobility.test.mjs` | 19,207 | 18.8 KB | JavaScript (ESM) | نص |
| `panelRequest.js` | 11,956 | 11.7 KB | JavaScript | نص |
| `panelRequest.test.mjs` | 11,073 | 10.8 KB | JavaScript (ESM) | نص |
| `places.js` | 6,045 | 5.9 KB | JavaScript | نص |
| `places.test.mjs` | 10,292 | 10.1 KB | JavaScript (ESM) | نص |
| `queries.test.mjs` | 6,604 | 6.4 KB | JavaScript (ESM) | نص |
| `share.js` | 6,417 | 6.3 KB | JavaScript | نص |
| `share.test.mjs` | 10,437 | 10.2 KB | JavaScript (ESM) | نص |
| `space.js` | 10,039 | 9.8 KB | JavaScript | نص |
| `space.test.mjs` | 12,895 | 12.6 KB | JavaScript (ESM) | نص |
| `surveillance.js` | 3,490 | 3.4 KB | JavaScript | نص |
| `surveillance.test.mjs` | 3,158 | 3.1 KB | JavaScript (ESM) | نص |

## `src/ui/`
**المحتوى التراكمي:** 7,148,760 بايت (6.82 MB) — 728 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `bhoteKoshi/` | 3,193 | 3.1 KB | 1 |
| `cctv/` | 3,065 | 3.0 KB | 1 |
| `credits/` | 11,188 | 10.9 KB | 2 |
| `kit/` | 165,351 | 161.5 KB | 37 |
| `layerPanel/` | 27,313 | 26.7 KB | 9 |
| `news/` | 16,632 | 16.2 KB | 2 |
| `rail/` | 43,408 | 42.4 KB | 20 |
| `recentImagery/` | 7,609 | 7.4 KB | 2 |
| `stores/` | 178,740 | 174.6 KB | 50 |
| `styles/` | 878,177 | 857.6 KB | 76 |
| `views/` | 1,066,557 | 1.02 MB | 129 |
| `weather/` | 2,476 | 2.4 KB | 1 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `PanelRailView.vue` | 2,107 | 2.1 KB | مكوّن Vue | نص |
| `aircraftCardModel.test.mjs` | 2,990 | 2.9 KB | JavaScript (ESM) | نص |
| `aircraftDisplay.js` | 2,164 | 2.1 KB | JavaScript | نص |
| `aircraftModelHeroCallouts.test.mjs` | 2,510 | 2.5 KB | JavaScript (ESM) | نص |
| `airportLinks.test.mjs` | 26,767 | 26.1 KB | JavaScript (ESM) | نص |
| `airportOverheadElevation.test.mjs` | 1,281 | 1.3 KB | JavaScript (ESM) | نص |
| `altitudeGraph.test.mjs` | 1,785 | 1.7 KB | JavaScript (ESM) | نص |
| `applicationShell.js` | 81,937 | 80.0 KB | JavaScript | نص |
| `applicationShortcuts.js` | 1,543 | 1.5 KB | JavaScript | نص |
| `bhoteKoshiPanelView.test.mjs` | 7,631 | 7.5 KB | JavaScript (ESM) | نص |
| `cameraCredit.js` | 1,386 | 1.4 KB | JavaScript | نص |
| `cameraCredit.test.mjs` | 4,269 | 4.2 KB | JavaScript (ESM) | نص |
| `cameraList.test.mjs` | 30,770 | 30.0 KB | JavaScript (ESM) | نص |
| `cameraOrientationControls.js` | 11,261 | 11.0 KB | JavaScript | نص |
| `cameraOrientationControls.test.mjs` | 26,072 | 25.5 KB | JavaScript (ESM) | نص |
| `cardFocus.js` | 3,266 | 3.2 KB | JavaScript | نص |
| `cardFocus.test.mjs` | 1,211 | 1.2 KB | JavaScript (ESM) | نص |
| `cardHistory.test.mjs` | 9,720 | 9.5 KB | JavaScript (ESM) | نص |
| `cardMap.js` | 11,576 | 11.3 KB | JavaScript | نص |
| `cardMap.test.mjs` | 56,539 | 55.2 KB | JavaScript (ESM) | نص |
| `cardMapLabels.js` | 8,811 | 8.6 KB | JavaScript | نص |
| `cardMapStyle.js` | 6,345 | 6.2 KB | JavaScript | نص |
| `cardView.js` | 1,201 | 1.2 KB | JavaScript | نص |
| `cctv.js` | 50 | 50 B | JavaScript | نص |
| `cctvBadges.test.mjs` | 4,299 | 4.2 KB | JavaScript (ESM) | نص |
| `cctvBindings.js` | 2,354 | 2.3 KB | JavaScript | نص |
| `cctvCalibration.js` | 6,600 | 6.4 KB | JavaScript | نص |
| `cctvControls.js` | 5,852 | 5.7 KB | JavaScript | نص |
| `cctvControls.test.mjs` | 5,025 | 4.9 KB | JavaScript (ESM) | نص |
| `cctvEvents.js` | 1,040 | 1.0 KB | JavaScript | نص |
| `cctvFrameTime.test.mjs` | 9,787 | 9.6 KB | JavaScript (ESM) | نص |
| `cctvFrames.js` | 11,863 | 11.6 KB | JavaScript | نص |
| `cctvPanel.test.mjs` | 33,397 | 32.6 KB | JavaScript (ESM) | نص |
| `cctvPickerOpening.test.mjs` | 8,988 | 8.8 KB | JavaScript (ESM) | نص |
| `cctvPresentation.js` | 15,420 | 15.1 KB | JavaScript | نص |
| `cctvStreamPreview.test.mjs` | 13,194 | 12.9 KB | JavaScript (ESM) | نص |
| `cctvToolsPlacement.js` | 1,441 | 1.4 KB | JavaScript | نص |
| `cctvVideo.js` | 3,007 | 2.9 KB | JavaScript | نص |
| `cctvVideo.test.mjs` | 3,627 | 3.5 KB | JavaScript (ESM) | نص |
| `cityFilterChips.test.mjs` | 2,883 | 2.8 KB | JavaScript (ESM) | نص |
| `clearLayersControl.js` | 940 | 940 B | JavaScript | نص |
| `closeUpMap.test.mjs` | 18,963 | 18.5 KB | JavaScript (ESM) | نص |
| `cockpit.js` | 130 | 130 B | JavaScript | نص |
| `cockpitBodyClasses.test.mjs` | 3,431 | 3.4 KB | JavaScript (ESM) | نص |
| `cockpitBridge.test.mjs` | 65,106 | 63.6 KB | JavaScript (ESM) | نص |
| `cockpitBridgePrevious.test.mjs` | 7,776 | 7.6 KB | JavaScript (ESM) | نص |
| `cockpitBriefPages.js` | 4,312 | 4.2 KB | JavaScript | نص |
| `cockpitBriefing.js` | 14,084 | 13.8 KB | JavaScript | نص |
| `cockpitBriefing.test.mjs` | 30,255 | 29.5 KB | JavaScript (ESM) | نص |
| `cockpitCamera.js` | 26,311 | 25.7 KB | JavaScript | نص |
| `cockpitContext.js` | 12,502 | 12.2 KB | JavaScript | نص |
| `cockpitContext.test.mjs` | 29,668 | 29.0 KB | JavaScript (ESM) | نص |
| `cockpitContextFlightRow.test.mjs` | 1,615 | 1.6 KB | JavaScript (ESM) | نص |
| `cockpitContextState.js` | 1,194 | 1.2 KB | JavaScript | نص |
| `cockpitController.js` | 23,039 | 22.5 KB | JavaScript | نص |
| `cockpitController.test.mjs` | 17,546 | 17.1 KB | JavaScript (ESM) | نص |
| `cockpitCoordinator.js` | 23,132 | 22.6 KB | JavaScript | نص |
| `cockpitCredit.test.mjs` | 4,386 | 4.3 KB | JavaScript (ESM) | نص |
| `cockpitDisplayPortal.js` | 4,607 | 4.5 KB | JavaScript | نص |
| `cockpitDisplayPortal.test.mjs` | 7,439 | 7.3 KB | JavaScript (ESM) | نص |
| `cockpitDoubleClick.test.mjs` | 8,337 | 8.1 KB | JavaScript (ESM) | نص |
| `cockpitEntryGate.test.mjs` | 32,267 | 31.5 KB | JavaScript (ESM) | نص |
| `cockpitInput.js` | 13,611 | 13.3 KB | JavaScript | نص |
| `cockpitInstrumentState.js` | 3,765 | 3.7 KB | JavaScript | نص |
| `cockpitInstruments.js` | 23,137 | 22.6 KB | JavaScript | نص |
| `cockpitInstruments.test.mjs` | 15,346 | 15.0 KB | JavaScript (ESM) | نص |
| `cockpitLauncherFocus.js` | 683 | 683 B | JavaScript | نص |
| `cockpitLauncherFocus.test.mjs` | 988 | 988 B | JavaScript (ESM) | نص |
| `cockpitLayout.js` | 6,817 | 6.7 KB | JavaScript | نص |
| `cockpitOrbital.test.mjs` | 15,148 | 14.8 KB | JavaScript (ESM) | نص |
| `cockpitOrbitalFocus.js` | 18,133 | 17.7 KB | JavaScript | نص |
| `cockpitOrbitalFocus.test.mjs` | 60,240 | 58.8 KB | JavaScript (ESM) | نص |
| `cockpitOrbitalSatellites.js` | 8,884 | 8.7 KB | JavaScript | نص |
| `cockpitOrbitalSignals.js` | 6,308 | 6.2 KB | JavaScript | نص |
| `cockpitOrbitalSwath.js` | 14,401 | 14.1 KB | JavaScript | نص |
| `cockpitOrbitalSwath.test.mjs` | 22,502 | 22.0 KB | JavaScript (ESM) | نص |
| `cockpitOrbitalView.js` | 31,614 | 30.9 KB | JavaScript | نص |
| `cockpitOrbitalView.test.mjs` | 76,436 | 74.6 KB | JavaScript (ESM) | نص |
| `cockpitPresence.test.mjs` | 11,221 | 11.0 KB | JavaScript (ESM) | نص |
| `cockpitPresentation.js` | 6,302 | 6.2 KB | JavaScript | نص |
| `cockpitPresentation.test.mjs` | 1,533 | 1.5 KB | JavaScript (ESM) | نص |
| `cockpitRadarNav.test.mjs` | 2,475 | 2.4 KB | JavaScript (ESM) | نص |
| `cockpitRollingValue.js` | 3,730 | 3.6 KB | JavaScript | نص |
| `cockpitRollingValue.test.mjs` | 3,894 | 3.8 KB | JavaScript (ESM) | نص |
| `cockpitSignals.js` | 8,851 | 8.6 KB | JavaScript | نص |
| `cockpitSubjectView.test.mjs` | 58,087 | 56.7 KB | JavaScript (ESM) | نص |
| `cockpitTrackingController.js` | 36,100 | 35.3 KB | JavaScript | نص |
| `cockpitTunerEscape.test.mjs` | 4,121 | 4.0 KB | JavaScript (ESM) | نص |
| `cockpitUtilityControls.test.mjs` | 16,084 | 15.7 KB | JavaScript (ESM) | نص |
| `commandDock.test.mjs` | 79,540 | 77.7 KB | JavaScript (ESM) | نص |
| `composition.js` | 4,127 | 4.0 KB | JavaScript | نص |
| `context.js` | 56 | 56 B | JavaScript | نص |
| `contextActions.js` | 9,370 | 9.2 KB | JavaScript | نص |
| `contextBarTones.test.mjs` | 1,672 | 1.6 KB | JavaScript (ESM) | نص |
| `contextCard.js` | 2,851 | 2.8 KB | JavaScript | نص |
| `contextCard.test.mjs` | 3,289 | 3.2 KB | JavaScript (ESM) | نص |
| `contextCardFrame.test.mjs` | 26,955 | 26.3 KB | JavaScript (ESM) | نص |
| `contextControls.js` | 3,483 | 3.4 KB | JavaScript | نص |
| `contextControls.test.mjs` | 4,726 | 4.6 KB | JavaScript (ESM) | نص |
| `contextDockLayout.test.mjs` | 3,494 | 3.4 KB | JavaScript (ESM) | نص |
| `contextEvents.js` | 1,448 | 1.4 KB | JavaScript | نص |
| `contextLayerChanges.i18n.test.mjs` | 1,934 | 1.9 KB | JavaScript (ESM) | نص |
| `contextLayerChanges.js` | 6,626 | 6.5 KB | JavaScript | نص |
| `contextListBody.js` | 2,061 | 2.0 KB | JavaScript | نص |
| `contextLists.js` | 4,619 | 4.5 KB | JavaScript | نص |
| `contextLists.test.mjs` | 23,810 | 23.3 KB | JavaScript (ESM) | نص |
| `contextPanel.test.mjs` | 503,506 | 491.7 KB | JavaScript (ESM) | نص |
| `contextPresentation.js` | 578 | 578 B | JavaScript | نص |
| `contextRadioSheet.test.mjs` | 3,311 | 3.2 KB | JavaScript (ESM) | نص |
| `contextRadius.js` | 2,243 | 2.2 KB | JavaScript | نص |
| `contextSearch.js` | 1,350 | 1.3 KB | JavaScript | نص |
| `contextSession.js` | 7,338 | 7.2 KB | JavaScript | نص |
| `contextSubscriptions.js` | 3,841 | 3.8 KB | JavaScript | نص |
| `contextTime.js` | 3,858 | 3.8 KB | JavaScript | نص |
| `contextTime.test.mjs` | 2,246 | 2.2 KB | JavaScript (ESM) | نص |
| `contextTransactions.js` | 7,834 | 7.7 KB | JavaScript | نص |
| `creditLineHeight.js` | 1,506 | 1.5 KB | JavaScript | نص |
| `creditLineHeight.test.mjs` | 2,446 | 2.4 KB | JavaScript (ESM) | نص |
| `creditsView.js` | 5,868 | 5.7 KB | JavaScript | نص |
| `creditsView.test.mjs` | 13,906 | 13.6 KB | JavaScript (ESM) | نص |
| `cssContentCaption.test.mjs` | 1,037 | 1.0 KB | JavaScript (ESM) | نص |
| `cyberSonarControls.js` | 2,864 | 2.8 KB | JavaScript | نص |
| `cyberSonarControls.test.mjs` | 7,692 | 7.5 KB | JavaScript (ESM) | نص |
| `displayBindings.js` | 6,681 | 6.5 KB | JavaScript | نص |
| `displayControls.js` | 398 | 398 B | JavaScript | نص |
| `displayGroups.d.ts` | 1,161 | 1.1 KB | TypeScript | نص |
| `displayGroups.js` | 1,314 | 1.3 KB | JavaScript | نص |
| `displayGroups.test.mjs` | 792 | 792 B | JavaScript (ESM) | نص |
| `displayPanel.test.mjs` | 33,758 | 33.0 KB | JavaScript (ESM) | نص |
| `displayPanelActions.test.mjs` | 12,862 | 12.6 KB | JavaScript (ESM) | نص |
| `displayWatch.js` | 1,967 | 1.9 KB | JavaScript | نص |
| `distanceText.js` | 868 | 868 B | JavaScript | نص |
| `distanceText.test.mjs` | 276 | 276 B | JavaScript (ESM) | نص |
| `dockedCamera.js` | 16,438 | 16.1 KB | JavaScript | نص |
| `dockedCamera.test.mjs` | 28,344 | 27.7 KB | JavaScript (ESM) | نص |
| `effects.js` | 178 | 178 B | JavaScript | نص |
| `entityContextBridge.js` | 49,785 | 48.6 KB | JavaScript | نص |
| `entityContextBridge.test.mjs` | 99,222 | 96.9 KB | JavaScript (ESM) | نص |
| `entityHeroSize.test.mjs` | 1,730 | 1.7 KB | JavaScript (ESM) | نص |
| `entityHeroViews.js` | 3,940 | 3.8 KB | JavaScript | نص |
| `entityHeroViews.test.mjs` | 6,671 | 6.5 KB | JavaScript (ESM) | نص |
| `entityLookup.js` | 9,831 | 9.6 KB | JavaScript | نص |
| `entityLookup.test.mjs` | 11,101 | 10.8 KB | JavaScript (ESM) | نص |
| `entityMark.js` | 2,818 | 2.8 KB | JavaScript | نص |
| `entityMark.test.mjs` | 5,121 | 5.0 KB | JavaScript (ESM) | نص |
| `entityPreviewAutoplay.test.mjs` | 26,590 | 26.0 KB | JavaScript (ESM) | نص |
| `entityPreviewDock.test.mjs` | 3,445 | 3.4 KB | JavaScript (ESM) | نص |
| `feedErrorI18n.test.mjs` | 2,102 | 2.1 KB | JavaScript (ESM) | نص |
| `fieldReading.js` | 3,289 | 3.2 KB | JavaScript | نص |
| `flightRowState.js` | 1,416 | 1.4 KB | JavaScript | نص |
| `flightRowState.test.mjs` | 3,174 | 3.1 KB | JavaScript (ESM) | نص |
| `flyToDataSource.js` | 2,181 | 2.1 KB | JavaScript | نص |
| `flyToDataSource.test.mjs` | 6,003 | 5.9 KB | JavaScript (ESM) | نص |
| `frameRateMonitor.js` | 2,997 | 2.9 KB | JavaScript | نص |
| `frameRateMonitor.test.mjs` | 4,208 | 4.1 KB | JavaScript (ESM) | نص |
| `frameRateView.test.mjs` | 3,374 | 3.3 KB | JavaScript (ESM) | نص |
| `frameStill.js` | 5,876 | 5.7 KB | JavaScript | نص |
| `frameStill.test.mjs` | 6,248 | 6.1 KB | JavaScript (ESM) | نص |
| `geoFileImport.js` | 15,523 | 15.2 KB | JavaScript | نص |
| `geoFileImport.test.mjs` | 22,133 | 21.6 KB | JavaScript (ESM) | نص |
| `globeActions.test.mjs` | 6,779 | 6.6 KB | JavaScript (ESM) | نص |
| `hazardSources.js` | 1,368 | 1.3 KB | JavaScript | نص |
| `hudSonarStyle.test.mjs` | 32,577 | 31.8 KB | JavaScript (ESM) | نص |
| `i18n.js` | 2,357 | 2.3 KB | JavaScript | نص |
| `i18n.test.mjs` | 3,001 | 2.9 KB | JavaScript (ESM) | نص |
| `imageryBoxTool.js` | 7,072 | 6.9 KB | JavaScript | نص |
| `imageryBoxTool.test.mjs` | 9,436 | 9.2 KB | JavaScript (ESM) | نص |
| `imagerySplit.js` | 6,219 | 6.1 KB | JavaScript | نص |
| `imagerySplit.test.mjs` | 8,146 | 8.0 KB | JavaScript (ESM) | نص |
| `imagerySplitView.test.mjs` | 4,974 | 4.9 KB | JavaScript (ESM) | نص |
| `inViewMemo.perf.test.mjs` | 2,227 | 2.2 KB | JavaScript (ESM) | نص |
| `inViewMemo.test.mjs` | 50,989 | 49.8 KB | JavaScript (ESM) | نص |
| `inspectorOverhead.js` | 2,565 | 2.5 KB | JavaScript | نص |
| `inspectorOverhead.test.mjs` | 969 | 969 B | JavaScript (ESM) | نص |
| `inspectorSpatialIndex.js` | 13,757 | 13.4 KB | JavaScript | نص |
| `inspectorSpatialIndex.test.mjs` | 6,323 | 6.2 KB | JavaScript (ESM) | نص |
| `itemCharts.test.mjs` | 7,399 | 7.2 KB | JavaScript (ESM) | نص |
| `keyGuidance.js` | 2,343 | 2.3 KB | JavaScript | نص |
| `labelLayers.js` | 563 | 563 B | JavaScript | نص |
| `layerBindings.js` | 11,853 | 11.6 KB | JavaScript | نص |
| `layerCounts.js` | 6,015 | 5.9 KB | JavaScript | نص |
| `layerCounts.test.mjs` | 18,738 | 18.3 KB | JavaScript (ESM) | نص |
| `layerFinder.test.mjs` | 17,376 | 17.0 KB | JavaScript (ESM) | نص |
| `layerFinderFilter.js` | 4,076 | 4.0 KB | JavaScript | نص |
| `layerKeyRequirement.test.mjs` | 6,194 | 6.0 KB | JavaScript (ESM) | نص |
| `layerNames.js` | 6,204 | 6.1 KB | JavaScript | نص |
| `layerNames.test.mjs` | 2,258 | 2.2 KB | JavaScript (ESM) | نص |
| `layerPanel.js` | 37,229 | 36.4 KB | JavaScript | نص |
| `layerPanel.test.mjs` | 39,757 | 38.8 KB | JavaScript (ESM) | نص |
| `layerRowState.js` | 3,519 | 3.4 KB | JavaScript | نص |
| `layerRowText.js` | 2,035 | 2.0 KB | JavaScript | نص |
| `layerStatusLocale.test.mjs` | 2,608 | 2.5 KB | JavaScript (ESM) | نص |
| `layerSuggestions.js` | 2,888 | 2.8 KB | JavaScript | نص |
| `layerSuggestions.test.mjs` | 4,625 | 4.5 KB | JavaScript (ESM) | نص |
| `layers.js` | 128 | 128 B | JavaScript | نص |
| `leftPanelRail.js` | 14,795 | 14.4 KB | JavaScript | نص |
| `libraryBrowser.js` | 12,674 | 12.4 KB | JavaScript | نص |
| `libraryBrowser.test.mjs` | 4,353 | 4.3 KB | JavaScript (ESM) | نص |
| `liveControls.js` | 12,405 | 12.1 KB | JavaScript | نص |
| `liveControls.test.mjs` | 14,776 | 14.4 KB | JavaScript (ESM) | نص |
| `livePanel.test.mjs` | 9,882 | 9.7 KB | JavaScript (ESM) | نص |
| `liveScreen.js` | 1,665 | 1.6 KB | JavaScript | نص |
| `localAdsbGuidanceI18n.test.mjs` | 1,819 | 1.8 KB | JavaScript (ESM) | نص |
| `localConditionsCredit.test.mjs` | 4,700 | 4.6 KB | JavaScript (ESM) | نص |
| `localSdrAudioState.i18n.test.mjs` | 1,616 | 1.6 KB | JavaScript (ESM) | نص |
| `localSdrControls.js` | 8,557 | 8.4 KB | JavaScript | نص |
| `localSdrControls.test.mjs` | 9,447 | 9.2 KB | JavaScript (ESM) | نص |
| `localSdrFeedLine.i18n.test.mjs` | 1,708 | 1.7 KB | JavaScript (ESM) | نص |
| `localSdrFmStopMessage.i18n.test.mjs` | 2,587 | 2.5 KB | JavaScript (ESM) | نص |
| `localSdrMarkup.test.mjs` | 2,762 | 2.7 KB | JavaScript (ESM) | نص |
| `localSdrNumbers.i18n.test.mjs` | 1,598 | 1.6 KB | JavaScript (ESM) | نص |
| `localSdrPresentation.js` | 8,093 | 7.9 KB | JavaScript | نص |
| `localSdrPresentation.test.mjs` | 5,230 | 5.1 KB | JavaScript (ESM) | نص |
| `localePicker.js` | 10,065 | 9.8 KB | JavaScript | نص |
| `localePicker.test.mjs` | 10,907 | 10.7 KB | JavaScript (ESM) | نص |
| `localePickerView.test.mjs` | 12,146 | 11.9 KB | JavaScript (ESM) | نص |
| `localeSwitch.test.mjs` | 4,505 | 4.4 KB | JavaScript (ESM) | نص |
| `location.js` | 112 | 112 B | JavaScript | نص |
| `locationControls.js` | 4,800 | 4.7 KB | JavaScript | نص |
| `locationControls.test.mjs` | 4,392 | 4.3 KB | JavaScript (ESM) | نص |
| `locationNavigation.js` | 14,449 | 14.1 KB | JavaScript | نص |
| `locationSearch.js` | 4,115 | 4.0 KB | JavaScript | نص |
| `locationSearch.test.mjs` | 5,836 | 5.7 KB | JavaScript (ESM) | نص |
| `locationSearchRecovery.test.mjs` | 2,130 | 2.1 KB | JavaScript (ESM) | نص |
| `mapSource.js` | 175 | 175 B | JavaScript | نص |
| `mapSourceControls.js` | 2,815 | 2.7 KB | JavaScript | نص |
| `mapSourceControls.test.mjs` | 6,255 | 6.1 KB | JavaScript (ESM) | نص |
| `mapTiles.js` | 6,355 | 6.2 KB | JavaScript | نص |
| `mapTiles.test.mjs` | 4,570 | 4.5 KB | JavaScript (ESM) | نص |
| `marqueeText.test.mjs` | 7,622 | 7.4 KB | JavaScript (ESM) | نص |
| `miniPlayerTeleport.test.mjs` | 1,575 | 1.5 KB | JavaScript (ESM) | نص |
| `missionPanels.test.mjs` | 10,658 | 10.4 KB | JavaScript (ESM) | نص |
| `missionsByTime.test.mjs` | 3,608 | 3.5 KB | JavaScript (ESM) | نص |
| `mobileSheets.js` | 1,958 | 1.9 KB | JavaScript | نص |
| `mobileShell.js` | 21,991 | 21.5 KB | JavaScript | نص |
| `mobileShell.test.mjs` | 35,462 | 34.6 KB | JavaScript (ESM) | نص |
| `navigationController.js` | 7,355 | 7.2 KB | JavaScript | نص |
| `nearbyMissions.test.mjs` | 33,262 | 32.5 KB | JavaScript (ESM) | نص |
| `nearbyVesselRows.test.mjs` | 1,920 | 1.9 KB | JavaScript (ESM) | نص |
| `newsPanel.js` | 3,981 | 3.9 KB | JavaScript | نص |
| `newsPanel.test.mjs` | 27,198 | 26.6 KB | JavaScript (ESM) | نص |
| `omnibarEnter.js` | 7,320 | 7.1 KB | JavaScript | نص |
| `omnibarGuide.js` | 25,445 | 24.8 KB | JavaScript | نص |
| `omnibarGuide.test.mjs` | 10,854 | 10.6 KB | JavaScript (ESM) | نص |
| `omnibarIntent.js` | 43,064 | 42.1 KB | JavaScript | نص |
| `omnibarIntent.test.mjs` | 16,552 | 16.2 KB | JavaScript (ESM) | نص |
| `omnibarRows.js` | 61,982 | 60.5 KB | JavaScript | نص |
| `omnibarRows.test.mjs` | 43,614 | 42.6 KB | JavaScript (ESM) | نص |
| `ownerFlag.js` | 4,864 | 4.8 KB | JavaScript | نص |
| `ownerFlag.test.mjs` | 4,996 | 4.9 KB | JavaScript (ESM) | نص |
| `ownerFlagSheet.js` | 1,360 | 1.3 KB | JavaScript | نص |
| `pageRootClasses.test.mjs` | 19,186 | 18.7 KB | JavaScript (ESM) | نص |
| `panelAccordion.js` | 1,534 | 1.5 KB | JavaScript | نص |
| `panelChrome.js` | 16,254 | 15.9 KB | JavaScript | نص |
| `panelChromeButtons.test.mjs` | 22,751 | 22.2 KB | JavaScript (ESM) | نص |
| `panelDisclosure.js` | 2,140 | 2.1 KB | JavaScript | نص |
| `panelEdge.js` | 1,362 | 1.3 KB | JavaScript | نص |
| `panelLayoutController.js` | 18,072 | 17.6 KB | JavaScript | نص |
| `panelMeasurement.js` | 2,145 | 2.1 KB | JavaScript | نص |
| `panelNavigation.js` | 4,217 | 4.1 KB | JavaScript | نص |
| `panelNavigation.test.mjs` | 5,025 | 4.9 KB | JavaScript (ESM) | نص |
| `panelPositionControls.js` | 3,299 | 3.2 KB | JavaScript | نص |
| `panelPositionControls.test.mjs` | 1,291 | 1.3 KB | JavaScript (ESM) | نص |
| `panelRailCatalog.js` | 1,404 | 1.4 KB | JavaScript | نص |
| `panelRailGeometry.js` | 6,238 | 6.1 KB | JavaScript | نص |
| `panelRailView.test.mjs` | 1,888 | 1.8 KB | JavaScript (ESM) | نص |
| `panelRails.js` | 452 | 452 B | JavaScript | نص |
| `panelRails.test.mjs` | 37,810 | 36.9 KB | JavaScript (ESM) | نص |
| `pinnedStation.js` | 2,314 | 2.3 KB | JavaScript | نص |
| `pinnedStation.test.mjs` | 3,150 | 3.1 KB | JavaScript (ESM) | نص |
| `placeCard.js` | 16,819 | 16.4 KB | JavaScript | نص |
| `placeCard.test.mjs` | 54,145 | 52.9 KB | JavaScript (ESM) | نص |
| `placeNames.js` | 1,385 | 1.4 KB | JavaScript | نص |
| `placeNames.test.mjs` | 1,277 | 1.2 KB | JavaScript (ESM) | نص |
| `placePacksLoading.js` | 927 | 927 B | JavaScript | نص |
| `placePacksLoading.test.mjs` | 1,847 | 1.8 KB | JavaScript (ESM) | نص |
| `placePick.js` | 8,239 | 8.0 KB | JavaScript | نص |
| `providerSettings.test.mjs` | 13,995 | 13.7 KB | JavaScript (ESM) | نص |
| `quebecCctvOverlay.js` | 12,864 | 12.6 KB | JavaScript | نص |
| `quebecCctvOverlay.test.mjs` | 11,385 | 11.1 KB | JavaScript (ESM) | نص |
| `radio.js` | 187 | 187 B | JavaScript | نص |
| `radioBindings.js` | 22,268 | 21.7 KB | JavaScript | نص |
| `radioCockpitDistance.test.mjs` | 1,768 | 1.7 KB | JavaScript (ESM) | نص |
| `radioContext.js` | 4,764 | 4.7 KB | JavaScript | نص |
| `radioContext.test.mjs` | 2,255 | 2.2 KB | JavaScript (ESM) | نص |
| `radioControls.js` | 3,531 | 3.4 KB | JavaScript | نص |
| `radioControls.test.mjs` | 5,803 | 5.7 KB | JavaScript (ESM) | نص |
| `radioFold.test.mjs` | 10,970 | 10.7 KB | JavaScript (ESM) | نص |
| `radioFoldActions.test.mjs` | 2,574 | 2.5 KB | JavaScript (ESM) | نص |
| `radioPresentation.js` | 8,457 | 8.3 KB | JavaScript | نص |
| `radioPresentation.playbackError.test.mjs` | 1,855 | 1.8 KB | JavaScript (ESM) | نص |
| `radioPresentationTransition.test.mjs` | 1,501 | 1.5 KB | JavaScript (ESM) | نص |
| `radioSource.test.mjs` | 5,860 | 5.7 KB | JavaScript (ESM) | نص |
| `radioStations.test.mjs` | 8,565 | 8.4 KB | JavaScript (ESM) | نص |
| `radioTuner.test.mjs` | 13,155 | 12.8 KB | JavaScript (ESM) | نص |
| `radioTunerModel.js` | 3,938 | 3.8 KB | JavaScript | نص |
| `railCards.test.mjs` | 23,879 | 23.3 KB | JavaScript (ESM) | نص |
| `railEdgeScroll.js` | 14,588 | 14.2 KB | JavaScript | نص |
| `railEdgeScroll.test.mjs` | 5,632 | 5.5 KB | JavaScript (ESM) | نص |
| `railPanelChrome.test.mjs` | 7,644 | 7.5 KB | JavaScript (ESM) | نص |
| `railScrollers.test.mjs` | 1,593 | 1.6 KB | JavaScript (ESM) | نص |
| `railTestFixture.mjs` | 4,475 | 4.4 KB | JavaScript (ESM) | نص |
| `recentImagery.js` | 35,283 | 34.5 KB | JavaScript | نص |
| `recentImagery.test.mjs` | 44,625 | 43.6 KB | JavaScript (ESM) | نص |
| `recentImageryNotice.test.mjs` | 1,943 | 1.9 KB | JavaScript (ESM) | نص |
| `recordingControls.js` | 2,574 | 2.5 KB | JavaScript | نص |
| `renderFailureView.test.mjs` | 5,848 | 5.7 KB | JavaScript (ESM) | نص |
| `revealPanel.test.mjs` | 1,261 | 1.2 KB | JavaScript (ESM) | نص |
| `rideFace.js` | 1,490 | 1.5 KB | JavaScript | نص |
| `rightPanelRail.js` | 16,058 | 15.7 KB | JavaScript | نص |
| `rtlLayout.test.mjs` | 5,653 | 5.5 KB | JavaScript (ESM) | نص |
| `safeFrameView.test.mjs` | 2,279 | 2.2 KB | JavaScript (ESM) | نص |
| `satelliteGroundView.test.mjs` | 24,024 | 23.5 KB | JavaScript (ESM) | نص |
| `satelliteSwath.js` | 4,404 | 4.3 KB | JavaScript | نص |
| `sceneControls.js` | 9,979 | 9.7 KB | JavaScript | نص |
| `sceneControls.test.mjs` | 34,454 | 33.6 KB | JavaScript (ESM) | نص |
| `scenePresentation.js` | 3,067 | 3.0 KB | JavaScript | نص |
| `sceneSharing.js` | 4,432 | 4.3 KB | JavaScript | نص |
| `sceneSharingView.test.mjs` | 10,098 | 9.9 KB | JavaScript (ESM) | نص |
| `scenes.js` | 52 | 52 B | JavaScript | نص |
| `sdrCardActions.test.mjs` | 4,457 | 4.4 KB | JavaScript (ESM) | نص |
| `setMapStackReason.test.mjs` | 1,006 | 1,006 B | JavaScript (ESM) | نص |
| `shareButton.test.mjs` | 12,162 | 11.9 KB | JavaScript (ESM) | نص |
| `shareFollow.js` | 10,514 | 10.3 KB | JavaScript | نص |
| `shareFollow.test.mjs` | 6,901 | 6.7 KB | JavaScript (ESM) | نص |
| `shareLinks.test.mjs` | 33,602 | 32.8 KB | JavaScript (ESM) | نص |
| `shareRestoration.js` | 25,649 | 25.0 KB | JavaScript | نص |
| `shareRestorationNotice.test.mjs` | 2,768 | 2.7 KB | JavaScript (ESM) | نص |
| `shellElements.js` | 2,307 | 2.3 KB | JavaScript | نص |
| `shellEntityLookup.test.mjs` | 2,982 | 2.9 KB | JavaScript (ESM) | نص |
| `shellFacade.js` | 24,684 | 24.1 KB | JavaScript | نص |
| `shellFacade.test.mjs` | 1,563 | 1.5 KB | JavaScript (ESM) | نص |
| `shellFeedback.js` | 13,781 | 13.5 KB | JavaScript | نص |
| `shellFeedbackStatusLocalization.test.mjs` | 4,890 | 4.8 KB | JavaScript (ESM) | نص |
| `shellLifecycle.test.mjs` | 11,404 | 11.1 KB | JavaScript (ESM) | نص |
| `shellLifetime.test.mjs` | 7,964 | 7.8 KB | JavaScript (ESM) | نص |
| `shellToasts.i18n.test.mjs` | 2,935 | 2.9 KB | JavaScript (ESM) | نص |
| `sidePanelDisclosure.test.mjs` | 8,650 | 8.4 KB | JavaScript (ESM) | نص |
| `spaceMissionsControls.js` | 4,486 | 4.4 KB | JavaScript | نص |
| `spaceMissionsControls.test.mjs` | 7,530 | 7.4 KB | JavaScript (ESM) | نص |
| `spotConditions.js` | 11,093 | 10.8 KB | JavaScript | نص |
| `spotConditions.test.mjs` | 7,506 | 7.3 KB | JavaScript (ESM) | نص |
| `spotHazards.test.mjs` | 19,329 | 18.9 KB | JavaScript (ESM) | نص |
| `stateOwners.test.mjs` | 4,614 | 4.5 KB | JavaScript (ESM) | نص |
| `stationPanel.test.mjs` | 7,939 | 7.8 KB | JavaScript (ESM) | نص |
| `statusChipOwners.test.mjs` | 3,618 | 3.5 KB | JavaScript (ESM) | نص |
| `statusChipsView.test.mjs` | 10,761 | 10.5 KB | JavaScript (ESM) | نص |
| `statusText.js` | 12,316 | 12.0 KB | JavaScript | نص |
| `statusText.test.mjs` | 4,097 | 4.0 KB | JavaScript (ESM) | نص |
| `storiesCredit.test.mjs` | 5,852 | 5.7 KB | JavaScript (ESM) | نص |
| `storiesView.test.mjs` | 4,575 | 4.5 KB | JavaScript (ESM) | نص |
| `streetLevelCard.test.mjs` | 110,158 | 107.6 KB | JavaScript (ESM) | نص |
| `streetLevelControls.js` | 20,661 | 20.2 KB | JavaScript | نص |
| `streetLevelControls.test.mjs` | 52,577 | 51.3 KB | JavaScript (ESM) | نص |
| `streetLevelEvents.js` | 1,375 | 1.3 KB | JavaScript | نص |
| `streetLevelMetaLocale.test.mjs` | 1,568 | 1.5 KB | JavaScript (ESM) | نص |
| `streetLevelPresentation.js` | 11,898 | 11.6 KB | JavaScript | نص |
| `streetLevelPresentation.test.mjs` | 13,031 | 12.7 KB | JavaScript (ESM) | نص |
| `streetLevelRowControls.js` | 2,410 | 2.4 KB | JavaScript | نص |
| `streetLevelViewerPlacement.js` | 3,314 | 3.2 KB | JavaScript | نص |
| `streetPhotoCredit.js` | 1,515 | 1.5 KB | JavaScript | نص |
| `streetPhotoCredit.test.mjs` | 8,425 | 8.2 KB | JavaScript (ESM) | نص |
| `streetViewHero.test.mjs` | 15,820 | 15.4 KB | JavaScript (ESM) | نص |
| `styleParameters.js` | 4,975 | 4.9 KB | JavaScript | نص |
| `styleParameters.test.mjs` | 6,128 | 6.0 KB | JavaScript (ESM) | نص |
| `styles.js` | 82 | 82 B | JavaScript | نص |
| `suggestedLayersLabel.test.mjs` | 747 | 747 B | JavaScript (ESM) | نص |
| `suggestionCoverage.js` | 897 | 897 B | JavaScript | نص |
| `suggestionCoverage.json` | 4,452 | 4.3 KB | JSON | نص |
| `surface-tab-order.test.mjs` | 1,623 | 1.6 KB | JavaScript (ESM) | نص |
| `surfaceKeyboard.js` | 3,846 | 3.8 KB | JavaScript | نص |
| `surfaceKeyboard.test.mjs` | 7,197 | 7.0 KB | JavaScript (ESM) | نص |
| `tileErrorI18n.test.mjs` | 3,397 | 3.3 KB | JavaScript (ESM) | نص |
| `tileWrap.test.mjs` | 3,051 | 3.0 KB | JavaScript (ESM) | نص |
| `toast.js` | 1,318 | 1.3 KB | JavaScript | نص |
| `toastView.test.mjs` | 3,132 | 3.1 KB | JavaScript (ESM) | نص |
| `uiLifetime.js` | 1,779 | 1.7 KB | JavaScript | نص |
| `unitLabels.js` | 2,689 | 2.6 KB | JavaScript | نص |
| `unitLabels.test.mjs` | 1,658 | 1.6 KB | JavaScript (ESM) | نص |
| `untranslatedErrors.test.mjs` | 5,310 | 5.2 KB | JavaScript (ESM) | نص |
| `useCardWeather.js` | 1,722 | 1.7 KB | JavaScript | نص |
| `useCardWeather.test.mjs` | 1,247 | 1.2 KB | JavaScript (ESM) | نص |
| `useNow.js` | 581 | 581 B | JavaScript | نص |
| `viewWeather.js` | 5,602 | 5.5 KB | JavaScript | نص |
| `viewWeather.test.mjs` | 22,002 | 21.5 KB | JavaScript (ESM) | نص |
| `visualEffects.js` | 9,423 | 9.2 KB | JavaScript | نص |
| `visualEffects.test.mjs` | 13,016 | 12.7 KB | JavaScript (ESM) | نص |
| `visualInput.js` | 132 | 132 B | JavaScript | نص |
| `visualInput.test.mjs` | 4,112 | 4.0 KB | JavaScript (ESM) | نص |
| `visualPresets.js` | 5,284 | 5.2 KB | JavaScript | نص |
| `visualSettings.js` | 55,231 | 53.9 KB | JavaScript | نص |
| `visualSettingsBloom.test.mjs` | 2,107 | 2.1 KB | JavaScript (ESM) | نص |
| `vueRuntime.js` | 1,448 | 1.4 KB | JavaScript | نص |
| `weatherPanel.js` | 15,430 | 15.1 KB | JavaScript | نص |
| `weatherPanel.test.mjs` | 33,874 | 33.1 KB | JavaScript (ESM) | نص |
| `wildlifeSightingCard.js` | 8,720 | 8.5 KB | JavaScript | نص |
| `wildlifeSightingCard.test.mjs` | 25,303 | 24.7 KB | JavaScript (ESM) | نص |
| `wildlifeSightingPlacement.js` | 8,426 | 8.2 KB | JavaScript | نص |

## `src/ui/bhoteKoshi/`
**المحتوى التراكمي:** 3,193 بايت (3.1 KB) — 1 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `BhoteKoshiMediaCards.vue` | 3,193 | 3.1 KB | مكوّن Vue | نص |

## `src/ui/cctv/`
**المحتوى التراكمي:** 3,065 بايت (3.0 KB) — 1 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `CctvCalValue.vue` | 3,065 | 3.0 KB | مكوّن Vue | نص |

## `src/ui/credits/`
**المحتوى التراكمي:** 11,188 بايت (10.9 KB) — 2 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `CreditItem.vue` | 1,496 | 1.5 KB | مكوّن Vue | نص |
| `CreditsView.vue` | 9,692 | 9.5 KB | مكوّن Vue | نص |

## `src/ui/kit/`
**المحتوى التراكمي:** 165,351 بايت (161.5 KB) — 37 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `ContextListCard.test.mjs` | 16,428 | 16.0 KB | JavaScript (ESM) | نص |
| `ContextListCard.vue` | 22,953 | 22.4 KB | مكوّن Vue | نص |
| `UiBadge.test.mjs` | 1,700 | 1.7 KB | JavaScript (ESM) | نص |
| `UiBadge.vue` | 592 | 592 B | مكوّن Vue | نص |
| `UiButton.test.mjs` | 5,276 | 5.2 KB | JavaScript (ESM) | نص |
| `UiButton.vue` | 3,882 | 3.8 KB | مكوّن Vue | نص |
| `UiCheckbox.test.mjs` | 5,623 | 5.5 KB | JavaScript (ESM) | نص |
| `UiCheckbox.vue` | 2,067 | 2.0 KB | مكوّن Vue | نص |
| `UiChip.test.mjs` | 967 | 967 B | JavaScript (ESM) | نص |
| `UiChip.vue` | 561 | 561 B | مكوّن Vue | نص |
| `UiCloseButton.test.mjs` | 3,325 | 3.2 KB | JavaScript (ESM) | نص |
| `UiCloseButton.vue` | 1,514 | 1.5 KB | مكوّن Vue | نص |
| `UiDialog.test.mjs` | 6,772 | 6.6 KB | JavaScript (ESM) | نص |
| `UiDialog.vue` | 2,536 | 2.5 KB | مكوّن Vue | نص |
| `UiEmpty.vue` | 596 | 596 B | مكوّن Vue | نص |
| `UiIcon.vue` | 479 | 479 B | مكوّن Vue | نص |
| `UiPanel.vue` | 2,992 | 2.9 KB | مكوّن Vue | نص |
| `UiPanelEdge.vue` | 1,399 | 1.4 KB | مكوّن Vue | نص |
| `UiPanelToggle.vue` | 1,836 | 1.8 KB | مكوّن Vue | نص |
| `UiRail.test.mjs` | 5,590 | 5.5 KB | JavaScript (ESM) | نص |
| `UiRail.vue` | 3,645 | 3.6 KB | مكوّن Vue | نص |
| `UiSearchField.test.mjs` | 5,260 | 5.1 KB | JavaScript (ESM) | نص |
| `UiSearchField.vue` | 2,931 | 2.9 KB | مكوّن Vue | نص |
| `UiSegmented.test.mjs` | 5,530 | 5.4 KB | JavaScript (ESM) | نص |
| `UiSegmented.vue` | 5,167 | 5.0 KB | مكوّن Vue | نص |
| `UiSelect.js` | 2,620 | 2.6 KB | JavaScript | نص |
| `UiSelect.test.mjs` | 3,954 | 3.9 KB | JavaScript (ESM) | نص |
| `UiSlider.js` | 3,212 | 3.1 KB | JavaScript | نص |
| `UiSlider.test.mjs` | 4,805 | 4.7 KB | JavaScript (ESM) | نص |
| `UiSwitch.test.mjs` | 3,933 | 3.8 KB | JavaScript (ESM) | نص |
| `UiSwitch.vue` | 1,669 | 1.6 KB | مكوّن Vue | نص |
| `UiTooltip.vue` | 1,063 | 1.0 KB | مكوّن Vue | نص |
| `collapsedEmptyCard.test.mjs` | 1,780 | 1.7 KB | JavaScript (ESM) | نص |
| `dialogs.test.mjs` | 2,663 | 2.6 KB | JavaScript (ESM) | نص |
| `kitStyles.test.mjs` | 10,896 | 10.6 KB | JavaScript (ESM) | نص |
| `rail.js` | 585 | 585 B | JavaScript | نص |
| `viewControls.test.mjs` | 18,550 | 18.1 KB | JavaScript (ESM) | نص |

## `src/ui/layerPanel/`
**المحتوى التراكمي:** 27,313 بايت (26.7 KB) — 9 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `LayerRows.vue` | 5,426 | 5.3 KB | مكوّن Vue | نص |
| `RowPanel.vue` | 835 | 835 B | مكوّن Vue | نص |
| `RowRange.vue` | 1,722 | 1.7 KB | مكوّن Vue | نص |
| `RowSlider.vue` | 2,600 | 2.5 KB | مكوّن Vue | نص |
| `RowSwitch.vue` | 1,264 | 1.2 KB | مكوّن Vue | نص |
| `RowText.vue` | 721 | 721 B | مكوّن Vue | نص |
| `layerRows.test.mjs` | 11,363 | 11.1 KB | JavaScript (ESM) | نص |
| `rowPanelPlacement.js` | 1,811 | 1.8 KB | JavaScript | نص |
| `rowRange.test.mjs` | 1,571 | 1.5 KB | JavaScript (ESM) | نص |

## `src/ui/news/`
**المحتوى التراكمي:** 16,632 بايت (16.2 KB) — 2 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `NewsCard.vue` | 5,977 | 5.8 KB | مكوّن Vue | نص |
| `NewsFeed.vue` | 10,655 | 10.4 KB | مكوّن Vue | نص |

## `src/ui/rail/`
**المحتوى التراكمي:** 43,408 بايت (42.4 KB) — 20 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `PanelCollapseButton.vue` | 1,160 | 1.1 KB | مكوّن Vue | نص |
| `RailCard.vue` | 2,754 | 2.7 KB | مكوّن Vue | نص |
| `RailCardBlocks.vue` | 9,562 | 9.3 KB | مكوّن Vue | نص |
| `RailCardSetting.vue` | 3,635 | 3.5 KB | مكوّن Vue | نص |
| `RailCards.vue` | 626 | 626 B | مكوّن Vue | نص |
| `RailChips.vue` | 2,002 | 2.0 KB | مكوّن Vue | نص |
| `RailPanel.vue` | 1,324 | 1.3 KB | مكوّن Vue | نص |
| `RailRowList.vue` | 2,622 | 2.6 KB | مكوّن Vue | نص |
| `classToggle.js` | 477 | 477 B | JavaScript | نص |
| `fieldValue.js` | 833 | 833 B | JavaScript | نص |
| `fieldValue.test.mjs` | 2,865 | 2.8 KB | JavaScript (ESM) | نص |
| `focusSafeChildren.js` | 2,172 | 2.1 KB | JavaScript | نص |
| `ownedValue.js` | 418 | 418 B | JavaScript | نص |
| `panelContent.js` | 2,828 | 2.8 KB | JavaScript | نص |
| `panelState.js` | 2,660 | 2.6 KB | JavaScript | نص |
| `rangeValue.js` | 495 | 495 B | JavaScript | نص |
| `rootClass.js` | 5,471 | 5.3 KB | JavaScript | نص |
| `statusText.js` | 429 | 429 B | JavaScript | نص |
| `textData.js` | 728 | 728 B | JavaScript | نص |
| `utcClock.js` | 347 | 347 B | JavaScript | نص |

## `src/ui/recentImagery/`
**المحتوى التراكمي:** 7,609 بايت (7.4 KB) — 2 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `RecentImageryCard.vue` | 1,997 | 2.0 KB | مكوّن Vue | نص |
| `RecentImageryReadout.vue` | 5,612 | 5.5 KB | مكوّن Vue | نص |

## `src/ui/stores/`
**المحتوى التراكمي:** 178,740 بايت (174.6 KB) — 50 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `awarenessDirection.js` | 810 | 810 B | JavaScript | نص |
| `bhoteKoshiPanel.js` | 1,704 | 1.7 KB | JavaScript | نص |
| `cctv.js` | 3,456 | 3.4 KB | JavaScript | نص |
| `celestialRing.js` | 923 | 923 B | JavaScript | نص |
| `cockpit.js` | 6,177 | 6.0 KB | JavaScript | نص |
| `context.js` | 489 | 489 B | JavaScript | نص |
| `dataLibrary.js` | 759 | 759 B | JavaScript | نص |
| `dataPacks.js` | 1,212 | 1.2 KB | JavaScript | نص |
| `display.js` | 5,596 | 5.5 KB | JavaScript | نص |
| `docked.js` | 3,049 | 3.0 KB | JavaScript | نص |
| `entityCard.js` | 69,658 | 68.0 KB | JavaScript | نص |
| `entityCardInspectorScope.test.mjs` | 13,687 | 13.4 KB | JavaScript (ESM) | نص |
| `entityCardLocate.test.mjs` | 6,606 | 6.5 KB | JavaScript (ESM) | نص |
| `firstRun.js` | 722 | 722 B | JavaScript | نص |
| `globeActions.js` | 3,034 | 3.0 KB | JavaScript | نص |
| `hud.js` | 1,569 | 1.5 KB | JavaScript | نص |
| `imagerySplit.js` | 1,260 | 1.2 KB | JavaScript | نص |
| `layerCounts.js` | 416 | 416 B | JavaScript | نص |
| `layerFinder.js` | 726 | 726 B | JavaScript | نص |
| `live.js` | 707 | 707 B | JavaScript | نص |
| `locale.js` | 535 | 535 B | JavaScript | نص |
| `location.js` | 688 | 688 B | JavaScript | نص |
| `missionReplay.js` | 611 | 611 B | JavaScript | نص |
| `omnibar.js` | 1,462 | 1.4 KB | JavaScript | نص |
| `owners.js` | 1,985 | 1.9 KB | JavaScript | نص |
| `owners.test.mjs` | 1,938 | 1.9 KB | JavaScript (ESM) | نص |
| `panelChrome.js` | 3,408 | 3.3 KB | JavaScript | نص |
| `panels.js` | 1,680 | 1.6 KB | JavaScript | نص |
| `panels.test.mjs` | 993 | 993 B | JavaScript (ESM) | نص |
| `pinned.js` | 6,305 | 6.2 KB | JavaScript | نص |
| `pinned.test.mjs` | 4,887 | 4.8 KB | JavaScript (ESM) | نص |
| `pointerReticle.js` | 1,079 | 1.1 KB | JavaScript | نص |
| `presented.js` | 301 | 301 B | JavaScript | نص |
| `providerSettings.js` | 757 | 757 B | JavaScript | نص |
| `radio.js` | 1,878 | 1.8 KB | JavaScript | نص |
| `recording.js` | 595 | 595 B | JavaScript | نص |
| `sceneInteractions.js` | 893 | 893 B | JavaScript | نص |
| `sceneSharing.js` | 856 | 856 B | JavaScript | نص |
| `scenes.js` | 4,168 | 4.1 KB | JavaScript | نص |
| `screenAnnotations.js` | 987 | 987 B | JavaScript | نص |
| `spaceMissions.js` | 1,397 | 1.4 KB | JavaScript | نص |
| `station.js` | 826 | 826 B | JavaScript | نص |
| `status.js` | 2,029 | 2.0 KB | JavaScript | نص |
| `stories.js` | 2,267 | 2.2 KB | JavaScript | نص |
| `streetLevel.js` | 2,933 | 2.9 KB | JavaScript | نص |
| `streetLevelPhoto.js` | 952 | 952 B | JavaScript | نص |
| `voice.js` | 1,324 | 1.3 KB | JavaScript | نص |
| `windInspection.js` | 581 | 581 B | JavaScript | نص |
| `worldOverlayActions.js` | 842 | 842 B | JavaScript | نص |
| `worldTime.js` | 7,023 | 6.9 KB | JavaScript | نص |

## `src/ui/styles/`
**المحتوى التراكمي:** 878,177 بايت (857.6 KB) — 76 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `action-button.css` | 6,167 | 6.0 KB | CSS | نص |
| `ai-chat.css` | 37,415 | 36.5 KB | CSS | نص |
| `annotations.css` | 1,941 | 1.9 KB | CSS | نص |
| `bhote-koshi.css` | 15,342 | 15.0 KB | CSS | نص |
| `cctv.css` | 1,689 | 1.6 KB | CSS | نص |
| `checkbox.css` | 437 | 437 B | CSS | نص |
| `chip.css` | 758 | 758 B | CSS | نص |
| `cjk.css` | 2,414 | 2.4 KB | CSS | نص |
| `close-button.css` | 558 | 558 B | CSS | نص |
| `cockpit-panels.css` | 21,310 | 20.8 KB | CSS | نص |
| `cockpit.css` | 56,588 | 55.3 KB | CSS | نص |
| `cockpitBridge.css` | 12,334 | 12.0 KB | CSS | نص |
| `cockpitBridgeLayout.test.mjs` | 2,446 | 2.4 KB | JavaScript (ESM) | نص |
| `cockpitOrbital.css` | 13,512 | 13.2 KB | CSS | نص |
| `cockpitOrbitalFocus.css` | 332 | 332 B | CSS | نص |
| `cockpitRadar.css` | 5,626 | 5.5 KB | CSS | نص |
| `cockpitSubject.css` | 8,770 | 8.6 KB | CSS | نص |
| `command-dock-compact.css` | 4,212 | 4.1 KB | CSS | نص |
| `command-dock-sliding.css` | 4,866 | 4.8 KB | CSS | نص |
| `command-dock-trays.css` | 11,253 | 11.0 KB | CSS | نص |
| `command-dock.css` | 4,987 | 4.9 KB | CSS | نص |
| `context-dock.css` | 10,477 | 10.2 KB | CSS | نص |
| `controls.css` | 25,243 | 24.7 KB | CSS | نص |
| `embed.css` | 1,227 | 1.2 KB | CSS | نص |
| `empty-state.css` | 438 | 438 B | CSS | نص |
| `english-css-parity.test.mjs` | 7,164 | 7.0 KB | JavaScript (ESM) | نص |
| `entity-card.css` | 105,320 | 102.9 KB | CSS | نص |
| `first-run.css` | 44,050 | 43.0 KB | CSS | نص |
| `form-field.css` | 2,225 | 2.2 KB | CSS | نص |
| `foundation.css` | 25,716 | 25.1 KB | CSS | نص |
| `guide.css` | 9,461 | 9.2 KB | CSS | نص |
| `hud-styles.css` | 32,718 | 32.0 KB | CSS | نص |
| `iconGuard.test.mjs` | 660 | 660 B | JavaScript (ESM) | نص |
| `kit.css` | 5,533 | 5.4 KB | CSS | نص |
| `layer-finder.css` | 4,335 | 4.2 KB | CSS | نص |
| `layer-section-index.css` | 2,265 | 2.2 KB | CSS | نص |
| `layers.css` | 21,921 | 21.4 KB | CSS | نص |
| `left-tools.css` | 1,220 | 1.2 KB | CSS | نص |
| `library.css` | 7,068 | 6.9 KB | CSS | نص |
| `listCardDetail.test.mjs` | 1,465 | 1.4 KB | JavaScript (ESM) | نص |
| `live.css` | 4,745 | 4.6 KB | CSS | نص |
| `locale-picker.css` | 7,263 | 7.1 KB | CSS | نص |
| `mobile-shell.css` | 16,399 | 16.0 KB | CSS | نص |
| `news.css` | 7,023 | 6.9 KB | CSS | نص |
| `omnibar-dock.css` | 13,085 | 12.8 KB | CSS | نص |
| `overlays.css` | 8,649 | 8.4 KB | CSS | نص |
| `panel-edge.css` | 4,757 | 4.6 KB | CSS | نص |
| `panel-surfaces.css` | 5,811 | 5.7 KB | CSS | نص |
| `provider-settings.css` | 9,384 | 9.2 KB | CSS | نص |
| `quebecCctvOverlay.css` | 1,373 | 1.3 KB | CSS | نص |
| `radio.css` | 27,449 | 26.8 KB | CSS | نص |
| `rail-edge.css` | 2,666 | 2.6 KB | CSS | نص |
| `rail-split.css` | 10,111 | 9.9 KB | CSS | نص |
| `recent-imagery.css` | 12,125 | 11.8 KB | CSS | نص |
| `recording.css` | 1,061 | 1.0 KB | CSS | نص |
| `responsive.css` | 4,843 | 4.7 KB | CSS | نص |
| `rtl.css` | 9,259 | 9.0 KB | CSS | نص |
| `scenes.css` | 12,591 | 12.3 KB | CSS | نص |
| `scope-off-shadows.css` | 1,016 | 1,016 B | CSS | نص |
| `search-field.css` | 553 | 553 B | CSS | نص |
| `segmented-control.css` | 1,527 | 1.5 KB | CSS | نص |
| `slider.css` | 1,690 | 1.7 KB | CSS | نص |
| `sonar.css` | 2,402 | 2.3 KB | CSS | نص |
| `spot-conditions.css` | 8,996 | 8.8 KB | CSS | نص |
| `station.css` | 3,134 | 3.1 KB | CSS | نص |
| `status-badge.css` | 1,212 | 1.2 KB | CSS | نص |
| `status.css` | 14,215 | 13.9 KB | CSS | نص |
| `stories-entry.css` | 6,506 | 6.4 KB | CSS | نص |
| `stories.css` | 90,534 | 88.4 KB | CSS | نص |
| `street-level.css` | 10,586 | 10.3 KB | CSS | نص |
| `switch.css` | 1,401 | 1.4 KB | CSS | نص |
| `visual-panel.css` | 7,711 | 7.5 KB | CSS | نص |
| `voice-card.css` | 14,531 | 14.2 KB | CSS | نص |
| `voice-cost.css` | 13,457 | 13.1 KB | CSS | نص |
| `weather.css` | 9,626 | 9.4 KB | CSS | نص |
| `world-timeline.css` | 9,023 | 8.8 KB | CSS | نص |

## `src/ui/views/`
**المحتوى التراكمي:** 1,066,557 بايت (1.02 MB) — 129 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `panels/` | 787,253 | 768.8 KB | 105 |
| `stories/` | 73,515 | 71.8 KB | 6 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `CockpitView.vue` | 17,658 | 17.2 KB | مكوّن Vue | نص |
| `CommandDockView.vue` | 1,530 | 1.5 KB | مكوّن Vue | نص |
| `ContextView.vue` | 52,550 | 51.3 KB | مكوّن Vue | نص |
| `DisplayControlsView.vue` | 441 | 441 B | مكوّن Vue | نص |
| `IntelHudView.vue` | 5,019 | 4.9 KB | مكوّن Vue | نص |
| `LayerPanelsView.vue` | 10,234 | 10.0 KB | مكوّن Vue | نص |
| `ProviderSettingsView.vue` | 6,609 | 6.5 KB | مكوّن Vue | نص |
| `SceneChromeView.vue` | 6,811 | 6.7 KB | مكوّن Vue | نص |
| `SceneOptions.vue` | 910 | 910 B | مكوّن Vue | نص |
| `SceneShotList.vue` | 6,578 | 6.4 KB | مكوّن Vue | نص |
| `StoriesView.vue` | 12,910 | 12.6 KB | مكوّن Vue | نص |
| `WelcomeView.vue` | 21,314 | 20.8 KB | مكوّن Vue | نص |
| `cardImageryFailedStart.test.mjs` | 6,584 | 6.4 KB | JavaScript (ESM) | نص |
| `cardWeatherSignal.test.mjs` | 7,134 | 7.0 KB | JavaScript (ESM) | نص |
| `index.js` | 2,550 | 2.5 KB | JavaScript | نص |
| `intelHudView.test.mjs` | 21,009 | 20.5 KB | JavaScript (ESM) | نص |
| `mountApplicationViews.test.mjs` | 20,668 | 20.2 KB | JavaScript (ESM) | نص |
| `roadFraming.test.mjs` | 5,280 | 5.2 KB | JavaScript (ESM) | نص |

## `src/ui/views/panels/`
**المحتوى التراكمي:** 787,253 بايت (768.8 KB) — 105 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `AircraftModelHero.vue` | 5,097 | 5.0 KB | مكوّن Vue | نص |
| `AirportLink.vue` | 2,014 | 2.0 KB | مكوّن Vue | نص |
| `AltitudeGraph.vue` | 7,214 | 7.0 KB | مكوّن Vue | نص |
| `AwarenessDirection.vue` | 1,513 | 1.5 KB | مكوّن Vue | نص |
| `BhoteKoshiPanel.vue` | 6,856 | 6.7 KB | مكوّن Vue | نص |
| `CameraList.vue` | 13,139 | 12.8 KB | مكوّن Vue | نص |
| `CardBack.vue` | 1,612 | 1.6 KB | مكوّن Vue | نص |
| `CardMapCanvas.vue` | 6,946 | 6.8 KB | مكوّن Vue | نص |
| `CctvPreview.vue` | 10,762 | 10.5 KB | مكوّن Vue | نص |
| `CctvTools.vue` | 7,541 | 7.4 KB | مكوّن Vue | نص |
| `CelestialRing.vue` | 2,336 | 2.3 KB | مكوّن Vue | نص |
| `ChatPanel.vue` | 9,281 | 9.1 KB | مكوّن Vue | نص |
| `CityFilterChips.vue` | 4,613 | 4.5 KB | مكوّن Vue | نص |
| `CloseUpMap.vue` | 5,905 | 5.8 KB | مكوّن Vue | نص |
| `CockpitBriefing.vue` | 7,200 | 7.0 KB | مكوّن Vue | نص |
| `CockpitContext.vue` | 7,220 | 7.1 KB | مكوّن Vue | نص |
| `CockpitLivePage.vue` | 3,669 | 3.6 KB | مكوّن Vue | نص |
| `CockpitOrbital.vue` | 21,800 | 21.3 KB | مكوّن Vue | نص |
| `CockpitProgress.vue` | 2,757 | 2.7 KB | مكوّن Vue | نص |
| `CockpitRadar.vue` | 8,904 | 8.7 KB | مكوّن Vue | نص |
| `CockpitRollingValue.vue` | 1,569 | 1.5 KB | مكوّن Vue | نص |
| `CockpitRoute.vue` | 1,859 | 1.8 KB | مكوّن Vue | نص |
| `CockpitSignalList.vue` | 1,591 | 1.6 KB | مكوّن Vue | نص |
| `CockpitUtilityControls.vue` | 6,372 | 6.2 KB | مكوّن Vue | نص |
| `ContextBreakdownBar.vue` | 1,435 | 1.4 KB | مكوّن Vue | نص |
| `ContextRadius.vue` | 2,173 | 2.1 KB | مكوّن Vue | نص |
| `ContextSummary.vue` | 2,698 | 2.6 KB | مكوّن Vue | نص |
| `DataLibraryBrowse.vue` | 1,077 | 1.1 KB | مكوّن Vue | نص |
| `DataLibraryCard.vue` | 3,304 | 3.2 KB | مكوّن Vue | نص |
| `DataLibraryDialog.test.mjs` | 9,344 | 9.1 KB | JavaScript (ESM) | نص |
| `DataLibraryDialog.vue` | 6,429 | 6.3 KB | مكوّن Vue | نص |
| `DataPacks.vue` | 1,731 | 1.7 KB | مكوّن Vue | نص |
| `DisplayPanel.vue` | 21,830 | 21.3 KB | مكوّن Vue | نص |
| `DockedView.vue` | 18,715 | 18.3 KB | مكوّن Vue | نص |
| `DrawControls.vue` | 2,526 | 2.5 KB | مكوّن Vue | نص |
| `DrawMarkList.test.mjs` | 9,863 | 9.6 KB | JavaScript (ESM) | نص |
| `DrawMarkList.vue` | 6,289 | 6.1 KB | مكوّن Vue | نص |
| `DrawSwatches.test.mjs` | 1,911 | 1.9 KB | JavaScript (ESM) | نص |
| `DrawSwatches.vue` | 2,531 | 2.5 KB | مكوّن Vue | نص |
| `EntityCard.vue` | 45,718 | 44.6 KB | مكوّن Vue | نص |
| `EntityMark.vue` | 1,551 | 1.5 KB | مكوّن Vue | نص |
| `EntityPreview.vue` | 22,026 | 21.5 KB | مكوّن Vue | نص |
| `FeedDot.vue` | 991 | 991 B | مكوّن Vue | نص |
| `FieldPill.vue` | 906 | 906 B | مكوّن Vue | نص |
| `FlightCockpitView.vue` | 4,520 | 4.4 KB | مكوّن Vue | نص |
| `GeoImport.test.mjs` | 5,797 | 5.7 KB | JavaScript (ESM) | نص |
| `GeoImport.vue` | 3,885 | 3.8 KB | مكوّن Vue | نص |
| `GlobeActions.vue` | 2,163 | 2.1 KB | مكوّن Vue | نص |
| `GlobeCompass.vue` | 1,266 | 1.2 KB | مكوّن Vue | نص |
| `ImagerySplitView.vue` | 1,400 | 1.4 KB | مكوّن Vue | نص |
| `ItemCharts.vue` | 8,187 | 8.0 KB | مكوّن Vue | نص |
| `LayerCard.vue` | 9,123 | 8.9 KB | مكوّن Vue | نص |
| `LayerFinder.vue` | 7,187 | 7.0 KB | مكوّن Vue | نص |
| `LayerSectionIndex.vue` | 4,647 | 4.5 KB | مكوّن Vue | نص |
| `LivePanel.vue` | 4,374 | 4.3 KB | مكوّن Vue | نص |
| `LocalConditions.vue` | 1,945 | 1.9 KB | مكوّن Vue | نص |
| `LocalReceiverPlayer.vue` | 2,590 | 2.5 KB | مكوّن Vue | نص |
| `LocalePicker.vue` | 8,654 | 8.5 KB | مكوّن Vue | نص |
| `MarqueeText.vue` | 2,771 | 2.7 KB | مكوّن Vue | نص |
| `MissionDetail.vue` | 9,264 | 9.0 KB | مكوّن Vue | نص |
| `MissionReplayOverlay.vue` | 2,026 | 2.0 KB | مكوّن Vue | نص |
| `NearbyLists.vue` | 7,980 | 7.8 KB | مكوّن Vue | نص |
| `NearbyMissions.vue` | 4,423 | 4.3 KB | مكوّن Vue | نص |
| `Omnibar.vue` | 65,960 | 64.4 KB | مكوّن Vue | نص |
| `OmnibarGuide.vue` | 3,986 | 3.9 KB | مكوّن Vue | نص |
| `PanelLayoutButtons.vue` | 665 | 665 B | مكوّن Vue | نص |
| `PausedChip.vue` | 740 | 740 B | مكوّن Vue | نص |
| `PhoneTabBar.vue` | 1,161 | 1.1 KB | مكوّن Vue | نص |
| `PinUndoNotice.vue` | 1,903 | 1.9 KB | مكوّن Vue | نص |
| `PinnedGrid.vue` | 12,277 | 12.0 KB | مكوّن Vue | نص |
| `PlaceDetails.vue` | 10,319 | 10.1 KB | مكوّن Vue | نص |
| `PlaceLine.vue` | 6,127 | 6.0 KB | مكوّن Vue | نص |
| `PreviewHud.vue` | 970 | 970 B | مكوّن Vue | نص |
| `QuebecCctvOverlay.vue` | 2,642 | 2.6 KB | مكوّن Vue | نص |
| `RadioFold.vue` | 3,020 | 2.9 KB | مكوّن Vue | نص |
| `RadioMiniPlayer.vue` | 9,469 | 9.2 KB | مكوّن Vue | نص |
| `RadioStations.vue` | 17,473 | 17.1 KB | مكوّن Vue | نص |
| `RadioTuner.vue` | 4,172 | 4.1 KB | مكوّن Vue | نص |
| `RadioVolume.vue` | 8,151 | 8.0 KB | مكوّن Vue | نص |
| `ReadingHero.vue` | 1,971 | 1.9 KB | مكوّن Vue | نص |
| `RenderFailure.vue` | 3,516 | 3.4 KB | مكوّن Vue | نص |
| `RouteGlobe.vue` | 3,997 | 3.9 KB | مكوّن Vue | نص |
| `RouteProfile.vue` | 4,704 | 4.6 KB | مكوّن Vue | نص |
| `SatelliteGroundView.vue` | 7,061 | 6.9 KB | مكوّن Vue | نص |
| `SceneDialog.vue` | 5,076 | 5.0 KB | مكوّن Vue | نص |
| `SceneInteractions.vue` | 2,101 | 2.1 KB | مكوّن Vue | نص |
| `ScreenAnnotations.vue` | 2,907 | 2.8 KB | مكوّن Vue | نص |
| `SdrCard.vue` | 7,540 | 7.4 KB | مكوّن Vue | نص |
| `SplitFlapText.vue` | 5,840 | 5.7 KB | مكوّن Vue | نص |
| `SpotConditions.vue` | 24,958 | 24.4 KB | مكوّن Vue | نص |
| `StationPanel.vue` | 6,733 | 6.6 KB | مكوّن Vue | نص |
| `StreetLevelPhotoViewer.test.mjs` | 12,079 | 11.8 KB | JavaScript (ESM) | نص |
| `StreetLevelPhotoViewer.vue` | 2,834 | 2.8 KB | مكوّن Vue | نص |
| `StreetLevelViewer.vue` | 3,904 | 3.8 KB | مكوّن Vue | نص |
| `StreetViewHero.vue` | 7,797 | 7.6 KB | مكوّن Vue | نص |
| `SuggestedLayers.vue` | 1,253 | 1.2 KB | مكوّن Vue | نص |
| `ViewContext.vue` | 48,008 | 46.9 KB | مكوّن Vue | نص |
| `VisualPresets.vue` | 3,864 | 3.8 KB | مكوّن Vue | نص |
| `VoiceCard.vue` | 3,918 | 3.8 KB | مكوّن Vue | نص |
| `VoiceControl.vue` | 14,227 | 13.9 KB | مكوّن Vue | نص |
| `VoiceVisualizer.vue` | 3,416 | 3.3 KB | مكوّن Vue | نص |
| `WildlifeSightingCard.vue` | 8,141 | 8.0 KB | مكوّن Vue | نص |
| `WindInspectionMarker.vue` | 839 | 839 B | مكوّن Vue | نص |
| `WorldTimeline.test.mjs` | 30,939 | 30.2 KB | JavaScript (ESM) | نص |
| `WorldTimeline.vue` | 17,575 | 17.2 KB | مكوّن Vue | نص |

## `src/ui/views/stories/`
**المحتوى التراكمي:** 73,515 بايت (71.8 KB) — 6 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `ExploreScreen.vue` | 23,388 | 22.8 KB | مكوّن Vue | نص |
| `StoriesHeader.vue` | 4,698 | 4.6 KB | مكوّن Vue | نص |
| `StoryContext.vue` | 12,168 | 11.9 KB | مكوّن Vue | نص |
| `StoryRail.vue` | 1,503 | 1.5 KB | مكوّن Vue | نص |
| `StoryScreen.vue` | 18,030 | 17.6 KB | مكوّن Vue | نص |
| `StoryTimeline.vue` | 13,728 | 13.4 KB | مكوّن Vue | نص |

## `src/ui/weather/`
**المحتوى التراكمي:** 2,476 بايت (2.4 KB) — 1 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `WeatherReadout.vue` | 2,476 | 2.4 KB | مكوّن Vue | نص |

## `src/view/`
**المحتوى التراكمي:** 37,165 بايت (36.3 KB) — 2 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `index.js` | 20,231 | 19.8 KB | JavaScript | نص |
| `index.test.mjs` | 16,934 | 16.5 KB | JavaScript (ESM) | نص |

## `src/voice/`
**المحتوى التراكمي:** 2,606,578 بايت (2.49 MB) — 144 ملفاً.

**المجلدات الفرعية المباشرة:**

| المجلد | بايت | الحجم | الملفات |
| --- | --- | --- | --- |
| `panel/` | 155,036 | 151.4 KB | 13 |

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `actionSchemas.js` | 28,352 | 27.7 KB | JavaScript | نص |
| `actionSchemas.test.mjs` | 17,235 | 16.8 KB | JavaScript (ESM) | نص |
| `aircraftIdentityNarration.test.mjs` | 1,067 | 1.0 KB | JavaScript (ESM) | نص |
| `analystAccessors.test.mjs` | 5,811 | 5.7 KB | JavaScript (ESM) | نص |
| `analystCardLocale.test.mjs` | 4,342 | 4.2 KB | JavaScript (ESM) | نص |
| `analystEmptyNotes.test.mjs` | 3,987 | 3.9 KB | JavaScript (ESM) | نص |
| `areaActions.js` | 28,084 | 27.4 KB | JavaScript | نص |
| `areaActions.test.mjs` | 29,446 | 28.8 KB | JavaScript (ESM) | نص |
| `areaCandidateContract.js` | 760 | 760 B | JavaScript | نص |
| `cctvRouting.test.mjs` | 15,793 | 15.4 KB | JavaScript (ESM) | نص |
| `chatAttachments.js` | 7,154 | 7.0 KB | JavaScript | نص |
| `chatAttachments.test.mjs` | 5,772 | 5.6 KB | JavaScript (ESM) | نص |
| `chatControl.js` | 17,809 | 17.4 KB | JavaScript | نص |
| `chatControlView.test.mjs` | 25,435 | 24.8 KB | JavaScript (ESM) | نص |
| `chatItemAttachment.test.mjs` | 4,399 | 4.3 KB | JavaScript (ESM) | نص |
| `chatPreferences.js` | 3,794 | 3.7 KB | JavaScript | نص |
| `chatPreferences.test.mjs` | 4,236 | 4.1 KB | JavaScript (ESM) | نص |
| `cloudVoiceAuth.js` | 993 | 993 B | JavaScript | نص |
| `cloudVoiceAuth.test.mjs` | 822 | 822 B | JavaScript (ESM) | نص |
| `coarseBasemapPlace.test.mjs` | 2,247 | 2.2 KB | JavaScript (ESM) | نص |
| `commands.js` | 1,889 | 1.8 KB | JavaScript | نص |
| `control.js` | 13,010 | 12.7 KB | JavaScript | نص |
| `deixis.js` | 11,898 | 11.6 KB | JavaScript | نص |
| `deixis.test.mjs` | 9,004 | 8.8 KB | JavaScript (ESM) | نص |
| `earcon.js` | 2,086 | 2.0 KB | JavaScript | نص |
| `flightFilterActions.js` | 8,604 | 8.4 KB | JavaScript | نص |
| `flightFilterActions.test.mjs` | 13,628 | 13.3 KB | JavaScript (ESM) | نص |
| `geminiAcquisition.test.mjs` | 4,332 | 4.2 KB | JavaScript (ESM) | نص |
| `geminiAudio.js` | 12,849 | 12.5 KB | JavaScript | نص |
| `geminiAudio.test.mjs` | 37,695 | 36.8 KB | JavaScript (ESM) | نص |
| `geminiAutomaticVad.test.mjs` | 24,466 | 23.9 KB | JavaScript (ESM) | نص |
| `geminiCaptureWorklet.js` | 4,149 | 4.1 KB | JavaScript | نص |
| `geminiDeferredInput.test.mjs` | 9,497 | 9.3 KB | JavaScript (ESM) | نص |
| `geminiIntegration.test.mjs` | 9,563 | 9.3 KB | JavaScript (ESM) | نص |
| `geminiNativeCaptionEvents.test.mjs` | 2,541 | 2.5 KB | JavaScript (ESM) | نص |
| `geminiNativeOwnership.test.mjs` | 21,398 | 20.9 KB | JavaScript (ESM) | نص |
| `geminiNativeRadio.test.mjs` | 24,452 | 23.9 KB | JavaScript (ESM) | نص |
| `geminiNativeRecovery.test.mjs` | 8,190 | 8.0 KB | JavaScript (ESM) | نص |
| `geminiPacketOwnership.test.mjs` | 17,999 | 17.6 KB | JavaScript (ESM) | نص |
| `geminiSession.js` | 93,053 | 90.9 KB | JavaScript | نص |
| `geminiSession.test.mjs` | 122,436 | 119.6 KB | JavaScript (ESM) | نص |
| `geminiTextChat.js` | 160 | 160 B | JavaScript | نص |
| `geminiTextChat.test.mjs` | 17,283 | 16.9 KB | JavaScript (ESM) | نص |
| `gevActions.js` | 285,283 | 278.6 KB | JavaScript | نص |
| `gevActions.test.mjs` | 375,974 | 367.2 KB | JavaScript (ESM) | نص |
| `gevRealtime.js` | 4,722 | 4.6 KB | JavaScript | نص |
| `gevRealtime.test.mjs` | 148,366 | 144.9 KB | JavaScript (ESM) | نص |
| `globeResetConfirmation.test.mjs` | 38,720 | 37.8 KB | JavaScript (ESM) | نص |
| `hudPlaceLabels.test.mjs` | 11,607 | 11.3 KB | JavaScript (ESM) | نص |
| `imageryActions.js` | 14,668 | 14.3 KB | JavaScript | نص |
| `imageryActions.test.mjs` | 16,284 | 15.9 KB | JavaScript (ESM) | نص |
| `integrationContract.test.mjs` | 25,363 | 24.8 KB | JavaScript (ESM) | نص |
| `layerActionOwnership.js` | 1,449 | 1.4 KB | JavaScript | نص |
| `layerManifest.js` | 17,643 | 17.2 KB | JavaScript | نص |
| `layerManifest.test.mjs` | 6,882 | 6.7 KB | JavaScript (ESM) | نص |
| `layerSummary.js` | 1,011 | 1,011 B | JavaScript | نص |
| `layerTurnOn.test.mjs` | 19,961 | 19.5 KB | JavaScript (ESM) | نص |
| `narration.js` | 7,490 | 7.3 KB | JavaScript | نص |
| `narration.test.mjs` | 5,755 | 5.6 KB | JavaScript (ESM) | نص |
| `osmActions.js` | 11,026 | 10.8 KB | JavaScript | نص |
| `osmActions.test.mjs` | 18,634 | 18.2 KB | JavaScript (ESM) | نص |
| `panelLayout.js` | 6,308 | 6.2 KB | JavaScript | نص |
| `pointAndAsk.test.mjs` | 12,454 | 12.2 KB | JavaScript (ESM) | نص |
| `pointAndAskReview.test.mjs` | 7,755 | 7.6 KB | JavaScript (ESM) | نص |
| `pointerContext.js` | 13,985 | 13.7 KB | JavaScript | نص |
| `pointerContext.test.mjs` | 10,533 | 10.3 KB | JavaScript (ESM) | نص |
| `pointerCrop.test.mjs` | 9,622 | 9.4 KB | JavaScript (ESM) | نص |
| `pointerPick.js` | 2,432 | 2.4 KB | JavaScript | نص |
| `pointerReticle.js` | 4,087 | 4.0 KB | JavaScript | نص |
| `pointerReticle.test.mjs` | 4,385 | 4.3 KB | JavaScript (ESM) | نص |
| `pointerReticleView.test.mjs` | 3,025 | 3.0 KB | JavaScript (ESM) | نص |
| `providerCapabilities.js` | 777 | 777 B | JavaScript | نص |
| `providerCommands.js` | 5,452 | 5.3 KB | JavaScript | نص |
| `providerCommands.test.mjs` | 30,401 | 29.7 KB | JavaScript (ESM) | نص |
| `realtimeBackend.js` | 3,570 | 3.5 KB | JavaScript | نص |
| `realtimeBackend.test.mjs` | 5,341 | 5.2 KB | JavaScript (ESM) | نص |
| `realtimeConnection.js` | 13,797 | 13.5 KB | JavaScript | نص |
| `realtimeController.js` | 19,499 | 19.0 KB | JavaScript | نص |
| `realtimeCost.js` | 11,379 | 11.1 KB | JavaScript | نص |
| `realtimeCostIncompleteNote.i18n.test.mjs` | 1,729 | 1.7 KB | JavaScript (ESM) | نص |
| `realtimeCostPanel.test.mjs` | 4,710 | 4.6 KB | JavaScript (ESM) | نص |
| `realtimeCostTierStatus.test.mjs` | 1,687 | 1.6 KB | JavaScript (ESM) | نص |
| `realtimeDiagnostics.js` | 6,900 | 6.7 KB | JavaScript | نص |
| `realtimeEvents.js` | 1,225 | 1.2 KB | JavaScript | نص |
| `realtimeFacade.js` | 14,717 | 14.4 KB | JavaScript | نص |
| `realtimeInput.js` | 15,800 | 15.4 KB | JavaScript | نص |
| `realtimeInputPolicy.js` | 5,564 | 5.4 KB | JavaScript | نص |
| `realtimeNarration.test.mjs` | 12,207 | 11.9 KB | JavaScript (ESM) | نص |
| `realtimeOwners.test.mjs` | 11,719 | 11.4 KB | JavaScript (ESM) | نص |
| `realtimePreferences.js` | 2,336 | 2.3 KB | JavaScript | نص |
| `realtimeProtocol.js` | 11,957 | 11.7 KB | JavaScript | نص |
| `realtimeProtocol.test.mjs` | 7,462 | 7.3 KB | JavaScript (ESM) | نص |
| `realtimeRadio.js` | 14,233 | 13.9 KB | JavaScript | نص |
| `realtimeRadio.test.mjs` | 4,109 | 4.0 KB | JavaScript (ESM) | نص |
| `realtimeReplyAfterCalls.test.mjs` | 19,275 | 18.8 KB | JavaScript (ESM) | نص |
| `realtimeSession.js` | 2,408 | 2.4 KB | JavaScript | نص |
| `realtimeToolRounds.test.mjs` | 3,330 | 3.3 KB | JavaScript (ESM) | نص |
| `realtimeTurns.js` | 62,771 | 61.3 KB | JavaScript | نص |
| `realtimeTypedSend.test.mjs` | 8,063 | 7.9 KB | JavaScript (ESM) | نص |
| `realtimeViewport.js` | 24,083 | 23.5 KB | JavaScript | نص |
| `realtimeViewportPolicy.test.mjs` | 18,533 | 18.1 KB | JavaScript (ESM) | نص |
| `referents.js` | 3,844 | 3.8 KB | JavaScript | نص |
| `resultDisplay.js` | 20,935 | 20.4 KB | JavaScript | نص |
| `session.js` | 6,028 | 5.9 KB | JavaScript | نص |
| `session.test.mjs` | 21,177 | 20.7 KB | JavaScript (ESM) | نص |
| `sessionCommands.js` | 14,246 | 13.9 KB | JavaScript | نص |
| `speech.js` | 43,108 | 42.1 KB | JavaScript | نص |
| `speech.test.mjs` | 26,919 | 26.3 KB | JavaScript (ESM) | نص |
| `speechLint.js` | 1,306 | 1.3 KB | JavaScript | نص |
| `textChat.js` | 18,512 | 18.1 KB | JavaScript | نص |
| `textChat.test.mjs` | 16,229 | 15.8 KB | JavaScript (ESM) | نص |
| `textProtocol.js` | 5,682 | 5.5 KB | JavaScript | نص |
| `timeActions.js` | 13,718 | 13.4 KB | JavaScript | نص |
| `timeActions.test.mjs` | 14,748 | 14.4 KB | JavaScript (ESM) | نص |
| `turnMetrics.js` | 9,789 | 9.6 KB | JavaScript | نص |
| `turnMetrics.test.mjs` | 6,730 | 6.6 KB | JavaScript (ESM) | نص |
| `viewBounds.js` | 1,677 | 1.6 KB | JavaScript | نص |
| `viewBounds.test.mjs` | 3,028 | 3.0 KB | JavaScript (ESM) | نص |
| `viewportCapture.test.mjs` | 4,216 | 4.1 KB | JavaScript (ESM) | نص |
| `voiceCard.js` | 4,795 | 4.7 KB | JavaScript | نص |
| `voiceCard.test.mjs` | 18,376 | 17.9 KB | JavaScript (ESM) | نص |
| `voiceCardErrorLines.i18n.test.mjs` | 3,162 | 3.1 KB | JavaScript (ESM) | نص |
| `voiceCardLocale.test.mjs` | 4,493 | 4.4 KB | JavaScript (ESM) | نص |
| `voiceCardPlaceNames.i18n.test.mjs` | 1,525 | 1.5 KB | JavaScript (ESM) | نص |
| `voiceCardPlanSteps.i18n.test.mjs` | 12,021 | 11.7 KB | JavaScript (ESM) | نص |
| `voiceCardPresentation.js` | 10,827 | 10.6 KB | JavaScript | نص |
| `voiceControlView.test.mjs` | 4,830 | 4.7 KB | JavaScript (ESM) | نص |
| `voiceCost.js` | 20,081 | 19.6 KB | JavaScript | نص |
| `voiceCost.test.mjs` | 25,483 | 24.9 KB | JavaScript (ESM) | نص |
| `voiceMiniPreview.js` | 2,374 | 2.3 KB | JavaScript | نص |
| `voiceMiniPreview.test.mjs` | 3,505 | 3.4 KB | JavaScript (ESM) | نص |

## `src/voice/panel/`
**المحتوى التراكمي:** 155,036 بايت (151.4 KB) — 13 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `actionObserver.js` | 6,034 | 5.9 KB | JavaScript | نص |
| `actionObserver.test.mjs` | 14,679 | 14.3 KB | JavaScript (ESM) | نص |
| `host.js` | 10,308 | 10.1 KB | JavaScript | نص |
| `host.test.mjs` | 55,105 | 53.8 KB | JavaScript (ESM) | نص |
| `inactivity.js` | 1,874 | 1.8 KB | JavaScript | نص |
| `inactivity.test.mjs` | 3,218 | 3.1 KB | JavaScript (ESM) | نص |
| `manualPanel.js` | 6,116 | 6.0 KB | JavaScript | نص |
| `manualPanel.test.mjs` | 7,370 | 7.2 KB | JavaScript (ESM) | نص |
| `nativeActivity.js` | 9,583 | 9.4 KB | JavaScript | نص |
| `nativeActivity.test.mjs` | 24,009 | 23.4 KB | JavaScript (ESM) | نص |
| `preferences.js` | 6,043 | 5.9 KB | JavaScript | نص |
| `preferences.test.mjs` | 9,198 | 9.0 KB | JavaScript (ESM) | نص |
| `preferencesView.test.mjs` | 1,499 | 1.5 KB | JavaScript (ESM) | نص |

## `tools/`
**المحتوى التراكمي:** 89,033 بايت (86.9 KB) — 8 ملفاً.

**الملفات المباشرة:**

| الملف | بايت | الحجم | النوع | الصنف |
| --- | --- | --- | --- | --- |
| `README.md` | 7,978 | 7.8 KB | Markdown | نص |
| `cesium-render.html` | 11,413 | 11.1 KB | HTML | نص |
| `cesium-render.mjs` | 14,218 | 13.9 KB | JavaScript (ESM) | نص |
| `export-blender-camera.mjs` | 4,514 | 4.4 KB | JavaScript (ESM) | نص |
| `pano-pinhole.mjs` | 13,567 | 13.2 KB | JavaScript (ESM) | نص |
| `sat-ortho.mjs` | 12,461 | 12.2 KB | JavaScript (ESM) | نص |
| `streetview-headings.mjs` | 10,710 | 10.5 KB | JavaScript (ESM) | نص |
| `streetview-panorama.mjs` | 14,172 | 13.8 KB | JavaScript (ESM) | نص |

---
# ملحق ج. الوسائط والملفات الثنائية

## ج.1 كل الملفات الثنائية (211)
| الملف | بايت | الحجم | النوع |
| --- | --- | --- | --- |
| `docs/media/open-source-survey.png` | 130,925 | 127.9 KB | صورة PNG |
| `docs/media/site/cameras.webp` | 478,258 | 467.0 KB | صورة WebP |
| `docs/media/site/cockpit.webp` | 457,692 | 447.0 KB | صورة WebP |
| `docs/media/site/director.webp` | 551,162 | 538.2 KB | صورة WebP |
| `docs/media/site/flights.webp` | 680,362 | 664.4 KB | صورة WebP |
| `docs/media/site/hero.webp` | 1,883,228 | 1.80 MB | صورة WebP |
| `docs/media/site/imagery.webp` | 321,514 | 314.0 KB | صورة WebP |
| `docs/media/site/mcp.webp` | 414,352 | 404.6 KB | صورة WebP |
| `docs/media/site/radio.webp` | 463,744 | 452.9 KB | صورة WebP |
| `docs/media/site/satellites.webp` | 311,654 | 304.3 KB | صورة WebP |
| `docs/media/site/sdr.webp` | 305,706 | 298.5 KB | صورة WebP |
| `docs/media/site/transit.webp` | 806,658 | 787.8 KB | صورة WebP |
| `docs/media/site/voice.webp` | 378,720 | 369.8 KB | صورة WebP |
| `docs/media/site/weather.webp` | 706,346 | 689.8 KB | صورة WebP |
| `public/events/bhote-koshi-2026/post.webp` | 1,004,808 | 981.3 KB | صورة WebP |
| `public/events/bhote-koshi-2026/pre.webp` | 1,353,906 | 1.29 MB | صورة WebP |
| `public/icons/icon-180.png` | 12,055 | 11.8 KB | صورة PNG |
| `public/icons/icon-192.png` | 12,993 | 12.7 KB | صورة PNG |
| `public/icons/icon-32.png` | 1,160 | 1.1 KB | صورة PNG |
| `public/icons/icon-512-maskable.png` | 28,226 | 27.6 KB | صورة PNG |
| `public/icons/icon-512.png` | 40,995 | 40.0 KB | صورة PNG |
| `public/models/fleet/aircraft/a320.glb` | 23,888 | 23.3 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/a333.glb` | 23,680 | 23.1 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/a343.glb` | 26,280 | 25.7 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/a359.glb` | 23,712 | 23.2 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/a388.glb` | 26,416 | 25.8 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/at72.glb` | 24,428 | 23.9 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/b738.glb` | 24,064 | 23.5 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/b744.glb` | 27,676 | 27.0 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/b763.glb` | 23,720 | 23.2 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/b77w.glb` | 22,268 | 21.7 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/b789.glb` | 22,328 | 21.8 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/bcs3.glb` | 23,768 | 23.2 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/be20.glb` | 24,104 | 23.5 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/c17.glb` | 26,924 | 26.3 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/c172.glb` | 19,552 | 19.1 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/c30j.glb` | 28,676 | 28.0 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/c56x.glb` | 22,960 | 22.4 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/cl35.glb` | 25,144 | 24.6 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/crj9.glb` | 23,648 | 23.1 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/dh8d.glb` | 24,708 | 24.1 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/e175.glb` | 23,776 | 23.2 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/e55p.glb` | 24,776 | 24.2 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/generic_plane.glb` | 22,192 | 21.7 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/glf4.glb` | 25,644 | 25.0 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/glider.glb` | 17,784 | 17.4 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/k35r.glb` | 25,464 | 24.9 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/md11.glb` | 24,948 | 24.4 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/mq9.glb` | 18,340 | 17.9 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/p28a.glb` | 19,092 | 18.6 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/pc12.glb` | 23,192 | 22.6 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/sr22.glb` | 21,056 | 20.6 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/t38.glb` | 20,436 | 20.0 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/tex2.glb` | 22,124 | 21.6 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/ultralight.glb` | 18,140 | 17.7 KB | نموذج glTF ثنائي |
| `public/models/fleet/aircraft/v22.glb` | 22,868 | 22.3 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/barrel_yellow.glb` | 2,956 | 2.9 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/buoy_cardinal_east.glb` | 9,092 | 8.9 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/buoy_cardinal_north.glb` | 8,376 | 8.2 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/buoy_cardinal_south.glb` | 8,344 | 8.1 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/buoy_cardinal_west.glb` | 9,124 | 8.9 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/buoy_isolated_danger.glb` | 10,832 | 10.6 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/buoy_lateral_port.glb` | 7,568 | 7.4 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/buoy_lateral_starboard.glb` | 7,364 | 7.2 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/buoy_safe_water.glb` | 8,664 | 8.5 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/buoy_special.glb` | 7,280 | 7.1 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/can_red.glb` | 4,192 | 4.1 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/can_red_cylinder.glb` | 4,876 | 4.8 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/conical_green.glb` | 3,848 | 3.8 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/conical_green_cone.glb` | 4,352 | 4.2 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/pile_green_cone.glb` | 3,556 | 3.5 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/pile_red_cylinder.glb` | 3,768 | 3.7 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/spar_lateral_port.glb` | 4,832 | 4.7 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/spar_lateral_starboard.glb` | 4,740 | 4.6 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/spherical_green.glb` | 4,500 | 4.4 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/spherical_yellow.glb` | 4,504 | 4.4 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/spherical_yellow_x.glb` | 5,004 | 4.9 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/stake_green_cone.glb` | 2,988 | 2.9 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/stake_red_cylinder.glb` | 3,208 | 3.1 KB | نموذج glTF ثنائي |
| `public/models/fleet/buoys/stake_yellow_x.glb` | 3,004 | 2.9 KB | نموذج glTF ثنائي |
| `public/models/fleet/helicopters/a139.glb` | 15,872 | 15.5 KB | نموذج glTF ثنائي |
| `public/models/fleet/helicopters/as50.glb` | 15,252 | 14.9 KB | نموذج glTF ثنائي |
| `public/models/fleet/helicopters/b06.glb` | 14,932 | 14.6 KB | نموذج glTF ثنائي |
| `public/models/fleet/helicopters/b407.glb` | 15,720 | 15.4 KB | نموذج glTF ثنائي |
| `public/models/fleet/helicopters/ec35.glb` | 14,480 | 14.1 KB | نموذج glTF ثنائي |
| `public/models/fleet/helicopters/ec45.glb` | 14,332 | 14.0 KB | نموذج glTF ثنائي |
| `public/models/fleet/helicopters/generic_heli.glb` | 13,324 | 13.0 KB | نموذج glTF ثنائي |
| `public/models/fleet/helicopters/h47.glb` | 15,408 | 15.0 KB | نموذج glTF ثنائي |
| `public/models/fleet/helicopters/h60.glb` | 15,900 | 15.5 KB | نموذج glTF ثنائي |
| `public/models/fleet/helicopters/h64.glb` | 20,376 | 19.9 KB | نموذج glTF ثنائي |
| `public/models/fleet/helicopters/r44.glb` | 13,492 | 13.2 KB | نموذج glTF ثنائي |
| `public/models/fleet/helicopters/s76.glb` | 14,904 | 14.6 KB | نموذج glTF ثنائي |
| `public/models/fleet/other/balloon.glb` | 9,476 | 9.3 KB | نموذج glTF ثنائي |
| `public/models/fleet/other/blimp.glb` | 9,736 | 9.5 KB | نموذج glTF ثنائي |
| `public/models/fleet/other/car.glb` | 9,604 | 9.4 KB | نموذج glTF ثنائي |
| `public/models/fleet/other/fire_truck.glb` | 12,624 | 12.3 KB | نموذج glTF ثنائي |
| `public/models/fleet/other/pushback.glb` | 7,880 | 7.7 KB | نموذج glTF ثنائي |
| `public/models/fleet/other/radio_mast.glb` | 14,948 | 14.6 KB | نموذج glTF ثنائي |
| `public/models/fleet/other/tower.glb` | 9,916 | 9.7 KB | نموذج glTF ثنائي |
| `public/models/fleet/other/van.glb` | 9,728 | 9.5 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/bulk_carrier.glb` | 24,424 | 23.9 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/car_carrier.glb` | 31,584 | 30.8 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/container_ship.glb` | 171,256 | 167.2 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/cruise_ship.glb` | 33,544 | 32.8 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/dredger.glb` | 19,596 | 19.1 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/fast_ferry.glb` | 26,496 | 25.9 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/feeder.glb` | 31,648 | 30.9 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/ferry.glb` | 26,856 | 26.2 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/fishing_boat.glb` | 26,116 | 25.5 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/general_cargo.glb` | 22,064 | 21.5 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/generic_vessel.glb` | 17,680 | 17.3 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/inland_cargo.glb` | 26,332 | 25.7 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/inland_tanker.glb` | 17,136 | 16.7 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/lng_carrier.glb` | 22,696 | 22.2 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/motor_yacht.glb` | 19,000 | 18.6 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/patrol.glb` | 19,360 | 18.9 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/pilot_boat.glb` | 24,688 | 24.1 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/product_tanker.glb` | 22,920 | 22.4 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/psv.glb` | 25,904 | 25.3 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/river_cruise.glb` | 17,056 | 16.7 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/sailboat.glb` | 18,928 | 18.5 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/speedboat.glb` | 17,904 | 17.5 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/superyacht.glb` | 20,464 | 20.0 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/tanker.glb` | 26,420 | 25.8 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/tour_boat.glb` | 18,796 | 18.4 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/trawler.glb` | 29,440 | 28.8 KB | نموذج glTF ثنائي |
| `public/models/fleet/ships/tug.glb` | 35,084 | 34.3 KB | نموذج glTF ثنائي |
| `public/models/fleet/transit/articulated_bus.glb` | 11,028 | 10.8 KB | نموذج glTF ثنائي |
| `public/models/fleet/transit/cable_tram.glb` | 8,000 | 7.8 KB | نموذج glTF ثنائي |
| `public/models/fleet/transit/city_bus.glb` | 9,056 | 8.8 KB | نموذج glTF ثنائي |
| `public/models/fleet/transit/coach.glb` | 9,540 | 9.3 KB | نموذج glTF ثنائي |
| `public/models/fleet/transit/commuter_emu.glb` | 22,940 | 22.4 KB | نموذج glTF ثنائي |
| `public/models/fleet/transit/double_decker.glb` | 9,236 | 9.0 KB | نموذج glTF ثنائي |
| `public/models/fleet/transit/funicular.glb` | 7,324 | 7.2 KB | نموذج glTF ثنائي |
| `public/models/fleet/transit/gondola.glb` | 7,732 | 7.6 KB | نموذج glTF ثنائي |
| `public/models/fleet/transit/high_speed.glb` | 36,596 | 35.7 KB | نموذج glTF ثنائي |
| `public/models/fleet/transit/intercity.glb` | 43,744 | 42.7 KB | نموذج glTF ثنائي |
| `public/models/fleet/transit/light_rail.glb` | 14,108 | 13.8 KB | نموذج glTF ثنائي |
| `public/models/fleet/transit/metro.glb` | 29,868 | 29.2 KB | نموذج glTF ثنائي |
| `public/models/fleet/transit/monorail.glb` | 14,780 | 14.4 KB | نموذج glTF ثنائي |
| `public/models/fleet/transit/regional_dmu.glb` | 13,812 | 13.5 KB | نموذج glTF ثنائي |
| `public/models/fleet/transit/tram.glb` | 17,056 | 16.7 KB | نموذج glTF ثنائي |
| `public/models/fleet/transit/trolleybus.glb` | 9,584 | 9.4 KB | نموذج glTF ثنائي |
| `public/models/iss.glb` | 2,953,520 | 2.82 MB | نموذج glTF ثنائي |
| `public/models/tiangong.glb` | 391,320 | 382.1 KB | نموذج glTF ثنائي |
| `public/sprites/aircraft-views.webp` | 3,609,268 | 3.44 MB | صورة WebP |
| `public/sprites/satellite-views.webp` | 1,439,316 | 1.37 MB | صورة WebP |
| `public/sprites/transit-views.webp` | 3,261,028 | 3.11 MB | صورة WebP |
| `public/sprites/vessel-views.webp` | 1,977,524 | 1.89 MB | صورة WebP |
| `scripts/fixtures/street-level/street-640x320.jpg` | 3,697 | 3.6 KB | صورة JPEG |
| `scripts/fixtures/voice/full-globe-turn-on-radio.wav` | 884,274 | 863.5 KB | صوت WAV |
| `src/data/fixtures/ofm-austin-12-935-1686.pbf` | 1,084 | 1.1 KB | Vector Tile PBF |
| `src/data/fixtures/ofm-austin-14-3743-6745.pbf` | 3,123 | 3.0 KB | Vector Tile PBF |
| `src/data/fixtures/ofm-camp-mabry-12-935-1685.pbf` | 7,493 | 7.3 KB | Vector Tile PBF |
| `src/data/fixtures/ofm-outlines-austin-14-3743-6745.pbf` | 19,128 | 18.7 KB | Vector Tile PBF |
| `src/data/fixtures/ofm-outlines-austin-14-3743-6746.pbf` | 3,247 | 3.2 KB | Vector Tile PBF |
| `src/data/fixtures/osm-alpr-austin-11-467-843.pbf` | 4,369 | 4.3 KB | Vector Tile PBF |
| `src/data/fixtures/tomtom-flow-austin-12-935-1686.pbf` | 22,980 | 22.4 KB | Vector Tile PBF |
| `src/data/local_data/owner_flags/owner_flags.png` | 15,621 | 15.3 KB | صورة PNG |
| `src/data/local_data/sky/milkyway_nx.webp` | 4,638 | 4.5 KB | صورة WebP |
| `src/data/local_data/sky/milkyway_ny.webp` | 19,124 | 18.7 KB | صورة WebP |
| `src/data/local_data/sky/milkyway_nz.webp` | 15,880 | 15.5 KB | صورة WebP |
| `src/data/local_data/sky/milkyway_px.webp` | 3,434 | 3.4 KB | صورة WebP |
| `src/data/local_data/sky/milkyway_py.webp` | 10,138 | 9.9 KB | صورة WebP |
| `src/data/local_data/sky/milkyway_pz.webp` | 8,264 | 8.1 KB | صورة WebP |
| `src/layers/airQuality/fixtures/field/europe/000/aqi.u16` | 5,000 | 4.9 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/europe/000/co.u16` | 5,000 | 4.9 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/europe/000/no2.u16` | 5,000 | 4.9 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/europe/000/o3.u16` | 5,000 | 4.9 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/europe/000/pm10.u16` | 5,000 | 4.9 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/europe/000/pm25.u16` | 5,000 | 4.9 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/europe/000/so2.u16` | 5,000 | 4.9 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/europe/024/aqi.u16` | 5,000 | 4.9 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/europe/024/co.u16` | 5,000 | 4.9 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/europe/024/no2.u16` | 5,000 | 4.9 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/europe/024/o3.u16` | 5,000 | 4.9 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/europe/024/pm10.u16` | 5,000 | 4.9 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/europe/024/pm25.u16` | 5,000 | 4.9 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/europe/024/so2.u16` | 5,000 | 4.9 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/global/000/aqi.u16` | 1,352 | 1.3 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/global/000/co.u16` | 1,352 | 1.3 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/global/000/no2.u16` | 1,352 | 1.3 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/global/000/o3.u16` | 1,352 | 1.3 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/global/000/pm10.u16` | 1,352 | 1.3 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/global/000/pm25.u16` | 1,352 | 1.3 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/global/000/so2.u16` | 1,352 | 1.3 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/global/024/aqi.u16` | 1,352 | 1.3 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/global/024/co.u16` | 1,352 | 1.3 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/global/024/no2.u16` | 1,352 | 1.3 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/global/024/o3.u16` | 1,352 | 1.3 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/global/024/pm10.u16` | 1,352 | 1.3 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/global/024/pm25.u16` | 1,352 | 1.3 KB | شبكة Uint16 |
| `src/layers/airQuality/fixtures/field/global/024/so2.u16` | 1,352 | 1.3 KB | شبكة Uint16 |
| `src/layers/alpr/assets/alpr-marker-normal.png` | 13,199 | 12.9 KB | صورة PNG |
| `src/layers/alpr/assets/alpr-marker-selected-brackets.png` | 4,733 | 4.6 KB | صورة PNG |
| `src/layers/alpr/assets/alpr-marker-selected.png` | 10,261 | 10.0 KB | صورة PNG |
| `src/render/conformance/goldens/visual/city-city.png` | 15,073 | 14.7 KB | صورة PNG |
| `src/render/conformance/goldens/visual/city-orbit.png` | 9,715 | 9.5 KB | صورة PNG |
| `src/render/conformance/goldens/visual/city-street.png` | 8,832 | 8.6 KB | صورة PNG |
| `src/render/conformance/goldens/visual/fields-regional.png` | 5,365 | 5.2 KB | صورة PNG |
| `src/render/conformance/goldens/visual/icons-tilted.png` | 24,159 | 23.6 KB | صورة PNG |
| `src/render/conformance/goldens/visual/icons-top.png` | 25,534 | 24.9 KB | صورة PNG |
| `src/render/conformance/goldens/visual/lines-tilted.png` | 10,142 | 9.9 KB | صورة PNG |
| `src/render/conformance/goldens/visual/lines-top.png` | 10,929 | 10.7 KB | صورة PNG |
| `src/render/conformance/goldens/visual/meshes-oblique.png` | 5,785 | 5.6 KB | صورة PNG |
| `src/render/conformance/goldens/visual/models-oblique.png` | 12,776 | 12.5 KB | صورة PNG |
| `src/render/conformance/goldens/visual/points-top.png` | 17,195 | 16.8 KB | صورة PNG |
| `src/render/conformance/goldens/visual/quads-oblique.png` | 8,475 | 8.3 KB | صورة PNG |
| `src/render/conformance/goldens/visual/shapes-lit-tilted.png` | 7,015 | 6.9 KB | صورة PNG |
| `src/render/conformance/goldens/visual/shapes-tilted.png` | 8,853 | 8.6 KB | صورة PNG |
| `src/render/conformance/goldens/visual/shapes-top.png` | 5,735 | 5.6 KB | صورة PNG |

## ج.2 بيانات الصور
```text
docs/media/open-source-survey.png	frames=1	PNG|1128x680|sRGB|srgba|130925B	dims=1128x680
docs/media/site/cameras.webp	frames=42	WEBP|480x270|sRGB|srgb|478258B	dims=441x258,444x270,454x270,456x265,456x266,456x269,460x270,461x268,464x270,466x267,466x270,468x270,470x270,480x264,480x265,480x266,480x267,480x268,480x269,480x270
docs/media/site/cockpit.webp	frames=60	WEBP|480x270|sRGB|srgb|457692B	dims=480x142,480x144,480x146,480x152,480x251,480x258,480x260,480x270
docs/media/site/director.webp	frames=84	WEBP|480x270|sRGB|srgb|551162B	dims=480x144,480x148,480x160,480x168,480x172,480x186,480x188,480x190,480x192,480x216,480x220,480x222,480x224,480x254,480x258,480x260,480x262,480x264,480x266,480x268,480x270
docs/media/site/flights.webp	frames=60	WEBP|480x270|sRGB|srgb|680362B	dims=462x252,465x190,468x270,469x246,470x256,470x265,470x270,471x241,475x270,476x270,480x224,480x232,480x241,480x251,480x255,480x256,480x265,480x268,480x269,480x270
docs/media/site/hero.webp	frames=190	WEBP|760x428|sRGB|srgb|1.88323MB	dims=471x331,604x328,625x328,628x328,628x330,630x326,638x330,646x330,653x330,654x330,655x328,655x329,657x342,658x390,661x330,662x327,669x328,670x327,672x329,672x331,672x401,674x380,675x328,677x403,681x394,681x399,682x392,682x398,683x398,683x399,683x403,685x372,685x412,685x428,686x376,686x389,686x401,686x420,687x376,688x377,690x388,692x327,692x389,692x403,694x396,694x397,694x419,695x386,695x394,695x401,696x326,696x390,697x326,697x399,698x328,698x396,698x398,698x428,699x328,699x428,700x402,701x378,702x377,704x326,704x328,704x377,704x402,705x328,705x392,706x326,706x327,707x325,707x326,707x328,707x400,707x402,708x323,708x326,708x329,708x332,709x326,709x328,709x330,709x331,709x332,709x379,709x387,709x402,710x326,710x328,710x332,710x375,710x377,711x328,711x378,711x389,712x377,712x378,712x379,712x390,712x398,712x428,714x382,714x388,714x391,714x398,714x400,714x402,714x424,715x387,715x398,716x377,716x391,716x401,716x414,717x378,717x379,717x381,717x397,718x391,718x428,720x376,720x379,720x397,720x398,720x400,722x377,722x378,722x379,722x402,724x404,724x428,725x401,726x402,726x428,728x428,729x400,729x428,732x382,732x383,732x428,737x428,738x428,740x388,740x414,740x428,742x428,743x408,744x428,745x428,746x428,748x428,750x400,750x428,754x428,760x428
docs/media/site/imagery.webp	frames=35	WEBP|480x270|sRGB|srgb|321514B	dims=343x270,344x270,345x270,356x270,361x270,362x270,398x270,420x270,432x270,451x270,459x270,465x270,468x270,471x270,477x270,478x270,480x268,480x270
docs/media/site/mcp.webp	frames=40	WEBP|480x270|sRGB|srgb|414352B	dims=324x222,343x258,350x250,352x258,355x259,378x258,413x257,426x258,453x258,456x258,457x248,457x259,458x256,458x258,459x258,465x256,465x258,465x259,466x252,466x256,466x258,467x256,467x258,469x250,473x250,474x258,478x256,480x250,480x257,480x266,480x267,480x268,480x270
docs/media/site/radio.webp	frames=51	WEBP|480x270|sRGB|srgb|463744B	dims=1x1,227x175,227x75,259x256,294x205,2x1,305x216,330x220,340x253,347x208,350x262,354x218,386x226,412x256,414x238,428x258,438x262,442x262,447x262,448x262,448x264,454x264,456x238,456x260,456x264,461x258,462x258,462x262,464x233,464x264,464x270,480x270,4x1,7x3,83x7
docs/media/site/satellites.webp	frames=42	WEBP|480x270|sRGB|srgb|311654B	dims=18x87,193x205,204x217,216x217,236x232,252x136,284x270,294x270,383x270,384x270,409x270,422x269,427x270,432x270,441x270,445x258,450x253,455x270,457x270,458x269,461x234,464x254,464x270,466x270,472x270,473x270,474x270,476x268,476x269,476x270,478x266,478x270,479x264,479x266,480x264,480x270
docs/media/site/sdr.webp	frames=42	WEBP|480x270|sRGB|srgb|305706B	dims=410x270,430x270,434x270,440x270,442x270,444x270,450x270,452x270,454x270,455x270,456x270,458x270,460x270,461x270,462x270,463x270,464x270,466x270,468x270,472x270,478x270,480x270
docs/media/site/transit.webp	frames=39	WEBP|480x270|sRGB|srgb|806658B	dims=480x262,480x270
docs/media/site/voice.webp	frames=48	WEBP|480x270|sRGB|srgb|378720B	dims=355x270,423x254,426x258,430x255,439x264,440x255,440x258,449x270,450x257,458x270,480x270
docs/media/site/weather.webp	frames=54	WEBP|480x270|sRGB|srgb|706346B	dims=477x270,479x270,480x268,480x270
public/events/bhote-koshi-2026/post.webp	frames=1	WEBP|2048x4352|sRGB|srgb|1.00481MB	dims=2048x4352
public/events/bhote-koshi-2026/pre.webp	frames=1	WEBP|2048x4352|sRGB|srgb|1.35391MB	dims=2048x4352
public/icons/icon-180.png	frames=1	PNG|180x180|sRGB|srgba|12055B	dims=180x180
public/icons/icon-192.png	frames=1	PNG|192x192|sRGB|srgba|12993B	dims=192x192
public/icons/icon-32.png	frames=1	PNG|32x32|sRGB|srgba|1160B	dims=32x32
public/icons/icon-512-maskable.png	frames=1	PNG|512x512|sRGB|srgba|28226B	dims=512x512
public/icons/icon-512.png	frames=1	PNG|512x512|sRGB|srgba|40995B	dims=512x512
public/sprites/aircraft-views.webp	frames=1	WEBP|4096x3968|sRGB|srgba|3.60927MB	dims=4096x3968
public/sprites/satellite-views.webp	frames=1	WEBP|4096x1856|sRGB|srgba|1.43932MB	dims=4096x1856
public/sprites/transit-views.webp	frames=1	WEBP|4096x3968|sRGB|srgba|3.26103MB	dims=4096x3968
public/sprites/vessel-views.webp	frames=1	WEBP|4096x2496|sRGB|srgba|1.97752MB	dims=4096x2496
scripts/fixtures/street-level/street-640x320.jpg	frames=1	JPEG|640x320|sRGB|srgb|3697B	dims=640x320
src/data/local_data/owner_flags/owner_flags.png	frames=1	PNG|672x224|sRGB|srgba|15621B	dims=672x224
src/data/local_data/sky/milkyway_nx.webp	frames=1	WEBP|1024x1024|sRGB|srgb|4638B	dims=1024x1024
src/data/local_data/sky/milkyway_ny.webp	frames=1	WEBP|1024x1024|sRGB|srgb|19124B	dims=1024x1024
src/data/local_data/sky/milkyway_nz.webp	frames=1	WEBP|1024x1024|sRGB|srgb|15880B	dims=1024x1024
src/data/local_data/sky/milkyway_px.webp	frames=1	WEBP|1024x1024|sRGB|srgb|3434B	dims=1024x1024
src/data/local_data/sky/milkyway_py.webp	frames=1	WEBP|1024x1024|sRGB|srgb|10138B	dims=1024x1024
src/data/local_data/sky/milkyway_pz.webp	frames=1	WEBP|1024x1024|sRGB|srgb|8264B	dims=1024x1024
src/layers/alpr/assets/alpr-marker-normal.png	frames=1	PNG|128x128|sRGB|srgba|13199B	dims=128x128
src/layers/alpr/assets/alpr-marker-selected-brackets.png	frames=1	PNG|128x128|sRGB|srgba|4733B	dims=128x128
src/layers/alpr/assets/alpr-marker-selected.png	frames=1	PNG|128x128|sRGB|srgba|10261B	dims=128x128
src/render/conformance/goldens/visual/city-city.png	frames=1	PNG|640x360|sRGB|srgb|15073B	dims=640x360
src/render/conformance/goldens/visual/city-orbit.png	frames=1	PNG|640x360|sRGB|srgb|9715B	dims=640x360
src/render/conformance/goldens/visual/city-street.png	frames=1	PNG|640x360|sRGB|srgb|8832B	dims=640x360
src/render/conformance/goldens/visual/fields-regional.png	frames=1	PNG|640x360|sRGB|srgb|5365B	dims=640x360
src/render/conformance/goldens/visual/icons-tilted.png	frames=1	PNG|640x360|sRGB|srgb|24159B	dims=640x360
src/render/conformance/goldens/visual/icons-top.png	frames=1	PNG|640x360|sRGB|srgb|25534B	dims=640x360
src/render/conformance/goldens/visual/lines-tilted.png	frames=1	PNG|640x360|sRGB|srgb|10142B	dims=640x360
src/render/conformance/goldens/visual/lines-top.png	frames=1	PNG|640x360|sRGB|srgb|10929B	dims=640x360
src/render/conformance/goldens/visual/meshes-oblique.png	frames=1	PNG|640x360|sRGB|srgb|5785B	dims=640x360
src/render/conformance/goldens/visual/models-oblique.png	frames=1	PNG|640x360|sRGB|srgb|12776B	dims=640x360
src/render/conformance/goldens/visual/points-top.png	frames=1	PNG|640x360|sRGB|srgb|17195B	dims=640x360
src/render/conformance/goldens/visual/quads-oblique.png	frames=1	PNG|640x360|sRGB|srgb|8475B	dims=640x360
src/render/conformance/goldens/visual/shapes-lit-tilted.png	frames=1	PNG|640x360|sRGB|srgb|7015B	dims=640x360
src/render/conformance/goldens/visual/shapes-tilted.png	frames=1	PNG|640x360|sRGB|srgb|8853B	dims=640x360
src/render/conformance/goldens/visual/shapes-top.png	frames=1	PNG|640x360|sRGB|srgb|5735B	dims=640x360
```

## ج.3 بيانات GLB/WAV/PBF/U16/SVG
```text
=== GLB MODELS ===
public/models/fleet/aircraft/a320.glb	23888B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/a333.glb	23680B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/a343.glb	26280B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/a359.glb	23712B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/a388.glb	26416B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/at72.glb	24428B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/b738.glb	24064B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/b744.glb	27676B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/b763.glb	23720B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/b77w.glb	22268B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/b789.glb	22328B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/bcs3.glb	23768B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/be20.glb	24104B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/c17.glb	26924B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/c172.glb	19552B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/c30j.glb	28676B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/c56x.glb	22960B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/cl35.glb	25144B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/crj9.glb	23648B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/dh8d.glb	24708B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/e175.glb	23776B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/e55p.glb	24776B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/generic_plane.glb	22192B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/glf4.glb	25644B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/glider.glb	17784B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/k35r.glb	25464B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/md11.glb	24948B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/mq9.glb	18340B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/p28a.glb	19092B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/pc12.glb	23192B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/sr22.glb	21056B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/t38.glb	20436B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/tex2.glb	22124B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/ultralight.glb	18140B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/aircraft/v22.glb	22868B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/barrel_yellow.glb	2956B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/buoy_cardinal_east.glb	9092B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/buoy_cardinal_north.glb	8376B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/buoy_cardinal_south.glb	8344B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/buoy_cardinal_west.glb	9124B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/buoy_isolated_danger.glb	10832B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/buoy_lateral_port.glb	7568B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/buoy_lateral_starboard.glb	7364B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/buoy_safe_water.glb	8664B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/buoy_special.glb	7280B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/can_red.glb	4192B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/can_red_cylinder.glb	4876B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/conical_green.glb	3848B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/conical_green_cone.glb	4352B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/pile_green_cone.glb	3556B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/pile_red_cylinder.glb	3768B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/spar_lateral_port.glb	4832B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/spar_lateral_starboard.glb	4740B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/spherical_green.glb	4500B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/spherical_yellow.glb	4504B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/spherical_yellow_x.glb	5004B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/stake_green_cone.glb	2988B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/stake_red_cylinder.glb	3208B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/buoys/stake_yellow_x.glb	3004B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/helicopters/a139.glb	15872B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/helicopters/as50.glb	15252B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/helicopters/b06.glb	14932B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/helicopters/b407.glb	15720B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/helicopters/ec35.glb	14480B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/helicopters/ec45.glb	14332B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/helicopters/generic_heli.glb	13324B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/helicopters/h47.glb	15408B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/helicopters/h60.glb	15900B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/helicopters/h64.glb	20376B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/helicopters/r44.glb	13492B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/helicopters/s76.glb	14904B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/other/balloon.glb	9476B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/other/blimp.glb	9736B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/other/car.glb	9604B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/other/fire_truck.glb	12624B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/other/pushback.glb	7880B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/other/radio_mast.glb	14948B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/other/tower.glb	9916B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/other/van.glb	9728B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/bulk_carrier.glb	24424B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/car_carrier.glb	31584B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/container_ship.glb	171256B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/cruise_ship.glb	33544B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/dredger.glb	19596B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/fast_ferry.glb	26496B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/feeder.glb	31648B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/ferry.glb	26856B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/fishing_boat.glb	26116B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/general_cargo.glb	22064B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/generic_vessel.glb	17680B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/inland_cargo.glb	26332B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/inland_tanker.glb	17136B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/lng_carrier.glb	22696B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/motor_yacht.glb	19000B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/patrol.glb	19360B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/pilot_boat.glb	24688B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/product_tanker.glb	22920B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/psv.glb	25904B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/river_cruise.glb	17056B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/sailboat.glb	18928B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/speedboat.glb	17904B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/superyacht.glb	20464B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/tanker.glb	26420B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/tour_boat.glb	18796B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/trawler.glb	29440B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/ships/tug.glb	35084B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/transit/articulated_bus.glb	11028B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/transit/cable_tram.glb	8000B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/transit/city_bus.glb	9056B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/transit/coach.glb	9540B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/transit/commuter_emu.glb	22940B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/transit/double_decker.glb	9236B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/transit/funicular.glb	7324B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/transit/gondola.glb	7732B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/transit/high_speed.glb	36596B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/transit/intercity.glb	43744B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/transit/light_rail.glb	14108B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/transit/metro.glb	29868B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/transit/monorail.glb	14780B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/transit/regional_dmu.glb	13812B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/transit/tram.glb	17056B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/fleet/transit/trolleybus.glb	9584B	glTFv2	meshes=1	prims=1	nodes=1	mats=1	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/iss.glb	2953520B	glTFv2	meshes=101	prims=113	nodes=134	mats=41	anims=0	skins=0	gen=glTF-Transform v4.5.1
public/models/tiangong.glb	391320B	glTFv2	meshes=49	prims=142	nodes=87	mats=12	anims=0	skins=0	gen=Khronos glTF Blender I/O v5.3.43
TOTAL GLB: 124

=== WAV ===
scripts/fixtures/voice/full-globe-turn-on-radio.wav	884274B	channels=1	sampwidth=16bit	rate=48000Hz	frames=441610	dur=9.20s	comp=NONE

=== PBF (vector tiles) ===
src/data/fixtures/ofm-austin-12-935-1686.pbf	1084B	first32=1ab9080a0e7472616e73706f72746174696f6e1222088a9587f614120e000001
src/data/fixtures/ofm-austin-14-3743-6745.pbf	3123B	first32=1ab0180a0e7472616e73706f72746174696f6e124308b38ac937120200001803
src/data/fixtures/ofm-camp-mabry-12-935-1685.pbf	7493B	first32=1aef010a076c616e64757365125b08b0a6818501120200011803224d098a28fa
src/data/fixtures/ofm-outlines-austin-14-3743-6745.pbf	19128B	first32=1abf7a0a086275696c64696e67122908a2c88dbc031204000101001803221909
src/data/fixtures/ofm-outlines-austin-14-3743-6746.pbf	3247B	first32=1aac190a137472616e73706f72746174696f6e5f6e616d65125c089cdd948101
src/data/fixtures/osm-alpr-austin-11-467-843.pbf	4369B	first32=1a8e2278020a0763616d657261732880201a056f736d49641a076f736d547970
src/data/fixtures/tomtom-flow-austin-12-935-1686.pbf	22980B	first32=1ac0b3010a0c5472616666696320666c6f77122b120800000101020203031802

=== U16 AIR QUALITY GRIDS ===
count=28	sizes=Counter({5000: 14, 1352: 14})
src/layers/airQuality/fixtures/field/europe/000/aqi.u16	5000B
src/layers/airQuality/fixtures/field/europe/000/co.u16	5000B
src/layers/airQuality/fixtures/field/europe/000/no2.u16	5000B
src/layers/airQuality/fixtures/field/europe/000/o3.u16	5000B
src/layers/airQuality/fixtures/field/europe/000/pm10.u16	5000B
src/layers/airQuality/fixtures/field/europe/000/pm25.u16	5000B
src/layers/airQuality/fixtures/field/europe/000/so2.u16	5000B
src/layers/airQuality/fixtures/field/europe/024/aqi.u16	5000B
src/layers/airQuality/fixtures/field/europe/024/co.u16	5000B
src/layers/airQuality/fixtures/field/europe/024/no2.u16	5000B
src/layers/airQuality/fixtures/field/europe/024/o3.u16	5000B
src/layers/airQuality/fixtures/field/europe/024/pm10.u16	5000B
src/layers/airQuality/fixtures/field/europe/024/pm25.u16	5000B
src/layers/airQuality/fixtures/field/europe/024/so2.u16	5000B
src/layers/airQuality/fixtures/field/global/000/aqi.u16	1352B
src/layers/airQuality/fixtures/field/global/000/co.u16	1352B
src/layers/airQuality/fixtures/field/global/000/no2.u16	1352B
src/layers/airQuality/fixtures/field/global/000/o3.u16	1352B
src/layers/airQuality/fixtures/field/global/000/pm10.u16	1352B
src/layers/airQuality/fixtures/field/global/000/pm25.u16	1352B
src/layers/airQuality/fixtures/field/global/000/so2.u16	1352B
src/layers/airQuality/fixtures/field/global/024/aqi.u16	1352B
src/layers/airQuality/fixtures/field/global/024/co.u16	1352B
src/layers/airQuality/fixtures/field/global/024/no2.u16	1352B
src/layers/airQuality/fixtures/field/global/024/o3.u16	1352B
src/layers/airQuality/fixtures/field/global/024/pm10.u16	1352B
src/layers/airQuality/fixtures/field/global/024/pm25.u16	1352B
src/layers/airQuality/fixtures/field/global/024/so2.u16	1352B

=== SVG (text) ===
public/location.svg	325B	<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"
public/logo.svg	8434B	<svg xmlns="http://www.w3.org/2000/svg" viewBox="180 120 775 520" role="img" aria-labelledby="logo-title">
public/mic.svg	498B	<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-labelledby="title">
public/pin.svg	489B	<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"
public/visual-presets.svg	351B	<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"
```

---
# ملحق د. الفروع كاملة

```text
HEAD
bilawal/cockpit-ux-and-multilayer-ar
bilawal/firms-heat-restraint
bilawal/hal-1237-altitude-thinning
bilawal/smart-layers-and-cold-start
bilawal/unified-labels-smart-layers-clustering
bilawal/unified-v2-on-main
claude/celestrak-omm-1191
claude/mobile-4d-world-app-k98w5m
claude/project-thread-5njyiy
claude/vcam-virtual-camera
codex/community-weather-base
codex/local-adsb-altitude-freshness
codex/scope-controls-hud-readability
codex/spatial-conversations
docs/gev-trademark-attribution
feat/cctv-us-registry
feat/global-radar
feat/transit-keyless-feeds
feat/voice-on-device
fix/ais-unavailable-position-866
fix/load-chip-key-required
fix/mcp-keyless-geocode
fix/minimal-hud-bottom-banner
fix/mobile-pinch-zoom
fix/satellites-drop-missing-sar-group
fix/tomtom-orbis-fallback
german/flight-thinning
german/hal-530-street-level-ux-cuts
german/navara
german/right-rail-vertical-tabs
intro-sequence-first-light
main
mazeyar/airport-vehicle-sprite
mazeyar/buttons-named-sizes
mazeyar/chips-one-look
mazeyar/datacenter-clusters
mazeyar/dialogs-share-one-frame
mazeyar/forms-one-look
mazeyar/icons-not-emoji
mazeyar/one-on-off
mazeyar/one-panel-header
mazeyar/overlay-cards-vue
mazeyar/overlay-cards-vue-assets
mazeyar/perf-audit-2026-11
mazeyar/perf-cables-batched-primitives
mazeyar/perf-detection-overlay-paint
mazeyar/perf-nvg-flir-blur
mazeyar/perf-shipwrecks-no-clamp
mazeyar/phone-taps
mazeyar/pr-1903-media
mazeyar/pr-1907-media
mazeyar/shared-terrain-surface
mazeyar/three-looks
mazeyar/vessel-angle-sprites
mazeyar/visual-one-name
proto/timeline-entity-history
refactor/context-controls
rpo-replay-iceye-x36
sameh/mesh-floor-refused-wait
sameh/renderer-seam
stack/voice-core-outlines
```

---
# ملحق هـ. ملفات مفصلية بنصها الكامل

## `src/main.js`
*الحجم: 1,141 بايت — JavaScript*

```javascript
import { createStandaloneApplication } from './standalone/application.js';
import { startPageLocale } from './i18n/page.js';
import { describeError } from './app/errors.js';
import { t } from './i18n/index.js';
import { PHOTON_SETTING as photonSetting } from './search/photonSetting.js';

// The page's language loads before any view renders: its catalog, then the
// application that renders in it.
const application = startPageLocale(document).then(() =>
  createStandaloneApplication({
    googleApiKey: import.meta.env.GOOGLE_MAPS_API_KEY,
    cesiumToken: import.meta.env.CESIUM_ION_TOKEN,
    geospatial:
      photonSetting === undefined
        ? {}
        : { endpoints: { photon: photonSetting } },
    allowQaRegistration: import.meta.env.DEV,
  }),
);

application
  .then((app) => app.start())
  .catch((error) => {
    console.error("God's Eye View initialization failed:", error);
    const loaderStatus = document.querySelector(
      '#loading-screen .loader-status',
    );
    loaderStatus.textContent = t('Error: {message}', {
      message: describeError(error),
    });
    loaderStatus.style.color = '#ff4444';
  });
```

## `vite.config.js`
*الحجم: 62 بايت — JavaScript*

```javascript
export { default } from './server/standalone/vite.config.js';
```

## `.gitignore`
*الحجم: 891 بايت — ملف*

```ملف
node_modules
dist
# Credential files: Vite's loadEnv (server/standalone/vite.config.js) and
# scripts/setup-doctor.mjs read .env, .env.local, .env.<mode> and .env.<mode>.local.
# .env.example is the tracked template.
.env
.env.*
!.env.example
*.log
screenshots/
qa-shots/
output/
.gev-logs/
.gev-cache/
# Local build output, e.g. rail path packs (scripts/build-rail-paths.mjs).
.cache/
# Browser QA gate evidence (screenshots, console and network dumps).
qa-artifacts/
# Playwright MCP session logs: browser consoles can carry tokens in URLs.
.playwright-mcp/
# Local Claude Code settings and preview configs.
.claude/
.DS_Store
pinokio/ENVIRONMENT
pinokio/.installed

# Transient: a release interrupted mid-assembly (npm run changelog recovers it)
changelog.d/.assembling/

# Fork-only package boundary additions (npm run check:boundaries -- --local).
scripts/package-boundaries.local.json
```

## `public/manifest.webmanifest`
*الحجم: 594 بايت — Web Manifest*

```web
{
  "id": ".",
  "name": "God's Eye View",
  "short_name": "God's Eye",
  "description": "Live spatial intelligence in the browser.",
  "start_url": ".",
  "scope": ".",
  "display": "standalone",
  "orientation": "any",
  "background_color": "#0a0a0f",
  "theme_color": "#0a0a0f",
  "icons": [
    { "src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png" },
    {
      "src": "icons/icon-512-maskable.png",
      "sizes": "512x512",
      "type": "image/png",
      "purpose": "maskable"
    }
  ]
}
```

## `public/models/fleet/catalog.json`
*الحجم: 33,283 بايت — JSON*

```json
{
 "a139": {
  "category": "helicopters",
  "file": "helicopters/a139.glb",
  "min": [
   -8.045,
   -6.626,
   -1.575
  ],
  "max": [
   7.638,
   6.626,
   2.979
  ],
  "length": 15.683,
  "beam": 13.253,
  "clearance": 1.575,
  "tris": 1464,
  "icon": "heli",
  "parts": 6
 },
 "a320": {
  "category": "aircraft",
  "file": "aircraft/a320.glb",
  "min": [
   -18.785,
   -17.806,
   -3.063
  ],
  "max": [
   18.785,
   17.806,
   7.56
  ],
  "length": 37.57,
  "beam": 35.611,
  "clearance": 3.063,
  "tris": 2538,
  "icon": "jet",
  "parts": 16
 },
 "a333": {
  "category": "aircraft",
  "file": "aircraft/a333.glb",
  "min": [
   -31.845,
   -29.842,
   -4.251
  ],
  "max": [
   31.845,
   29.842,
   10.854
  ],
  "length": 63.69,
  "beam": 59.684,
  "clearance": 4.251,
  "tris": 2538,
  "icon": "widebody",
  "parts": 16
 },
 "a343": {
  "category": "aircraft",
  "file": "aircraft/a343.glb",
  "min": [
   -31.845,
   -29.842,
   -3.343
  ],
  "max": [
   31.845,
   29.842,
   10.854
  ],
  "length": 63.69,
  "beam": 59.684,
  "clearance": 3.343,
  "tris": 2838,
  "icon": "quad",
  "parts": 20
 },
 "a359": {
  "category": "aircraft",
  "file": "aircraft/a359.glb",
  "min": [
   -33.4,
   -32.106,
   -4.83
  ],
  "max": [
   33.4,
   32.106,
   11.233
  ],
  "length": 66.8,
  "beam": 64.212,
  "clearance": 4.83,
  "tris": 2538,
  "icon": "widebody",
  "parts": 16
 },
 "a388": {
  "category": "aircraft",
  "file": "aircraft/a388.glb",
  "min": [
   -36.36,
   -39.291,
   -4.827
  ],
  "max": [
   37.527,
   39.291,
   14.899
  ],
  "length": 73.887,
  "beam": 78.582,
  "clearance": 4.827,
  "tris": 2858,
  "icon": "quad",
  "parts": 20
 },
 "articulated_bus": {
  "category": "transit",
  "file": "transit/articulated_bus.glb",
  "min": [
   -9.05,
   -1.32,
   -0.0
  ],
  "max": [
   9.05,
   1.355,
   3.33
  ],
  "length": 18.1,
  "beam": 2.675,
  "clearance": 0.0,
  "tris": 604,
  "icon": "bus",
  "parts": 5
 },
 "as50": {
  "category": "helicopters",
  "file": "helicopters/as50.glb",
  "min": [
   -5.465,
   -4.709,
   -1.365
  ],
  "max": [
   6.023,
   4.709,
   2.267
  ],
  "length": 11.488,
  "beam": 9.418,
  "clearance": 1.365,
  "tris": 1488,
  "icon": "heli",
  "parts": 4
 },
 "at72": {
  "category": "aircraft",
  "file": "aircraft/at72.glb",
  "min": [
   -13.585,
   -13.255,
   -1.402
  ],
  "max": [
   13.585,
   13.255,
   5.503
  ],
  "length": 27.17,
  "beam": 26.509,
  "clearance": 1.402,
  "tris": 2500,
  "icon": "turboprop",
  "parts": 16
 },
 "b06": {
  "category": "helicopters",
  "file": "helicopters/b06.glb",
  "min": [
   -6.695,
   -1.029,
   -1.265
  ],
  "max": [
   5.294,
   1.029,
   1.91
  ],
  "length": 11.989,
  "beam": 2.057,
  "clearance": 1.265,
  "tris": 1476,
  "icon": "heli",
  "parts": 4
 },
 "b407": {
  "category": "helicopters",
  "file": "helicopters/b407.glb",
  "min": [
   -7.137,
   -5.335,
   -1.315
  ],
  "max": [
   5.83,
   5.335,
   2.128
  ],
  "length": 12.967,
  "beam": 10.67,
  "clearance": 1.315,
  "tris": 1500,
  "icon": "heli",
  "parts": 4
 },
 "b738": {
  "category": "aircraft",
  "file": "aircraft/b738.glb",
  "min": [
   -19.735,
   -17.802,
   -2.528
  ],
  "max": [
   19.735,
   17.802,
   8.122
  ],
  "length": 39.47,
  "beam": 35.603,
  "clearance": 2.528,
  "tris": 2550,
  "icon": "jet",
  "parts": 16
 },
 "b744": {
  "category": "aircraft",
  "file": "aircraft/b744.glb",
  "min": [
   -35.33,
   -31.777,
   -3.786
  ],
  "max": [
   35.809,
   31.777,
   12.595
  ],
  "length": 71.139,
  "beam": 63.554,
  "clearance": 3.786,
  "tris": 3110,
  "icon": "quad",
  "parts": 20
 },
 "b763": {
  "category": "aircraft",
  "file": "aircraft/b763.glb",
  "min": [
   -27.45,
   -23.692,
   -3.852
  ],
  "max": [
   27.45,
   23.692,
   10.008
  ],
  "length": 54.9,
  "beam": 47.385,
  "clearance": 3.852,
  "tris": 2538,
  "icon": "widebody",
  "parts": 16
 },
 "b77w": {
  "category": "aircraft",
  "file": "aircraft/b77w.glb",
  "min": [
   -36.95,
   -31.752,
   -5.444
  ],
  "max": [
   36.95,
   31.752,
   11.469
  ],
  "length": 73.9,
  "beam": 63.504,
  "clearance": 5.444,
  "tris": 2386,
  "icon": "widebody",
  "parts": 16
 },
 "b789": {
  "category": "aircraft",
  "file": "aircraft/b789.glb",
  "min": [
   -31.4,
   -29.449,
   -4.769
  ],
  "max": [
   31.4,
   29.449,
   10.973
  ],
  "length": 62.8,
  "beam": 58.898,
  "clearance": 4.769,
  "tris": 2386,
  "icon": "widebody",
  "parts": 16
 },
 "balloon": {
  "category": "other",
  "file": "other/balloon.glb",
  "min": [
   -8.5,
   -8.5,
   -5.95
  ],
  "max": [
   8.5,
   8.5,
   19.55
  ],
  "length": 16.999,
  "beam": 16.999,
  "clearance": 5.95,
  "tris": 504,
  "icon": "balloon",
  "parts": 2
 },
 "barrel_yellow": {
  "category": "buoys",
  "file": "buoys/barrel_yellow.glb",
  "min": [
   -0.85,
   -0.5,
   -0.3
  ],
  "max": [
   0.85,
   0.5,
   0.85
  ],
  "length": 1.7,
  "beam": 1.0,
  "clearance": 0.3,
  "tris": 80,
  "icon": "buoy",
  "parts": 1
 },
 "bcs3": {
  "category": "aircraft",
  "file": "aircraft/bcs3.glb",
  "min": [
   -19.35,
   -17.439,
   -3.196
  ],
  "max": [
   19.35,
   17.439,
   7.086
  ],
  "length": 38.7,
  "beam": 34.879,
  "clearance": 3.196,
  "tris": 2538,
  "icon": "jet",
  "parts": 16
 },
 "be20": {
  "category": "aircraft",
  "file": "aircraft/be20.glb",
  "min": [
   -6.67,
   -8.139,
   -0.871
  ],
  "max": [
   7.162,
   8.139,
   3.351
  ],
  "length": 13.832,
  "beam": 16.278,
  "clearance": 0.871,
  "tris": 2586,
  "icon": "turboprop",
  "parts": 16
 },
 "blimp": {
  "category": "other",
  "file": "other/blimp.glb",
  "min": [
   -37.5,
   -8.427,
   -10.6
  ],
  "max": [
   37.5,
   8.427,
   8.427
  ],
  "length": 75.0,
  "beam": 16.855,
  "clearance": 10.6,
  "tris": 1044,
  "icon": "balloon",
  "parts": 2
 },
 "bulk_carrier": {
  "category": "ships",
  "file": "ships/bulk_carrier.glb",
  "min": [
   -98.8,
   -16.0,
   -10.88
  ],
  "max": [
   95.0,
   16.0,
   30.76
  ],
  "length": 193.8,
  "beam": 32.0,
  "clearance": 10.88,
  "tris": 3121,
  "icon": "ship",
  "parts": 7
 },
 "buoy_cardinal_east": {
  "category": "buoys",
  "file": "buoys/buoy_cardinal_east.glb",
  "min": [
   -1.56,
   -1.56,
   -3.2
  ],
  "max": [
   1.56,
   1.56,
   5.7
  ],
  "length": 3.12,
  "beam": 3.12,
  "clearance": 3.2,
  "tris": 654,
  "icon": "buoy",
  "parts": 1
 },
 "buoy_cardinal_north": {
  "category": "buoys",
  "file": "buoys/buoy_cardinal_north.glb",
  "min": [
   -1.56,
   -1.56,
   -3.2
  ],
  "max": [
   1.56,
   1.56,
   5.7
  ],
  "length": 3.12,
  "beam": 3.12,
  "clearance": 3.2,
  "tris": 606,
  "icon": "buoy",
  "parts": 1
 },
 "buoy_cardinal_south": {
  "category": "buoys",
  "file": "buoys/buoy_cardinal_south.glb",
  "min": [
   -1.56,
   -1.56,
   -3.2
  ],
  "max": [
   1.56,
   1.56,
   5.7
  ],
  "length": 3.12,
  "beam": 3.12,
  "clearance": 3.2,
  "tris": 606,
  "icon": "buoy",
  "parts": 1
 },
 "buoy_cardinal_west": {
  "category": "buoys",
  "file": "buoys/buoy_cardinal_west.glb",
  "min": [
   -1.56,
   -1.56,
   -3.2
  ],
  "max": [
   1.56,
   1.56,
   5.7
  ],
  "length": 3.12,
  "beam": 3.12,
  "clearance": 3.2,
  "tris": 654,
  "icon": "buoy",
  "parts": 1
 },
 "buoy_isolated_danger": {
  "category": "buoys",
  "file": "buoys/buoy_isolated_danger.glb",
  "min": [
   -1.56,
   -1.56,
   -3.2
  ],
  "max": [
   1.56,
   1.56,
   5.65
  ],
  "length": 3.12,
  "beam": 3.12,
  "clearance": 3.2,
  "tris": 986,
  "icon": "buoy",
  "parts": 1
 },
 "buoy_lateral_port": {
  "category": "buoys",
  "file": "buoys/buoy_lateral_port.glb",
  "min": [
   -1.56,
   -1.56,
   -3.2
  ],
  "max": [
   1.56,
   1.56,
   4.95
  ],
  "length": 3.12,
  "beam": 3.12,
  "clearance": 3.2,
  "tris": 558,
  "icon": "buoy",
  "parts": 1
 },
 "buoy_lateral_starboard": {
  "category": "buoys",
  "file": "buoys/buoy_lateral_starboard.glb",
  "min": [
   -1.56,
   -1.56,
   -3.2
  ],
  "max": [
   1.56,
   1.56,
   4.95
  ],
  "length": 3.12,
  "beam": 3.12,
  "clearance": 3.2,
  "tris": 528,
  "icon": "buoy",
  "parts": 1
 },
 "buoy_safe_water": {
  "category": "buoys",
  "file": "buoys/buoy_safe_water.glb",
  "min": [
   -1.56,
   -1.56,
   -3.2
  ],
  "max": [
   1.56,
   1.56,
   4.95
  ],
  "length": 3.12,
  "beam": 3.12,
  "clearance": 3.2,
  "tris": 694,
  "icon": "buoy",
  "parts": 1
 },
 "buoy_special": {
  "category": "buoys",
  "file": "buoys/buoy_special.glb",
  "min": [
   -1.56,
   -1.56,
   -3.2
  ],
  "max": [
   1.56,
   1.56,
   5.202
  ],
  "length": 3.12,
  "beam": 3.12,
  "clearance": 3.2,
  "tris": 514,
  "icon": "buoy",
  "parts": 1
 },
 "c17": {
  "category": "aircraft",
  "file": "aircraft/c17.glb",
  "min": [
   -26.52,
   -25.688,
   -3.467
  ],
  "max": [
   28.899,
   25.688,
   11.893
  ],
  "length": 55.419,
  "beam": 51.377,
  "clearance": 3.467,
  "tris": 2968,
  "icon": "widebody",
  "parts": 20
 },
 "c172": {
  "category": "aircraft",
  "file": "aircraft/c172.glb",
  "min": [
   -4.416,
   -5.39,
   -1.49
  ],
  "max": [
   4.548,
   5.39,
   1.97
  ],
  "length": 8.964,
  "beam": 10.78,
  "clearance": 1.49,
  "tris": 2162,
  "icon": "light",
  "parts": 9
 },
 "c30j": {
  "category": "aircraft",
  "file": "aircraft/c30j.glb",
  "min": [
   -14.895,
   -19.801,
   -2.328
  ],
  "max": [
   15.001,
   19.801,
   9.051
  ],
  "length": 29.896,
  "beam": 39.602,
  "clearance": 2.328,
  "tris": 3000,
  "icon": "turboprop",
  "parts": 20
 },
 "c56x": {
  "category": "aircraft",
  "file": "aircraft/c56x.glb",
  "min": [
   -7.895,
   -8.413,
   -0.911
  ],
  "max": [
   8.028,
   8.413,
   3.458
  ],
  "length": 15.923,
  "beam": 16.827,
  "clearance": 0.911,
  "tris": 2398,
  "icon": "rear_jet",
  "parts": 16
 },
 "cable_tram": {
  "category": "transit",
  "file": "transit/cable_tram.glb",
  "min": [
   -4.3,
   -1.445,
   -0.0
  ],
  "max": [
   4.3,
   1.445,
   3.13
  ],
  "length": 8.6,
  "beam": 2.89,
  "clearance": 0.0,
  "tris": 384,
  "icon": "tram",
  "parts": 5
 },
 "can_red": {
  "category": "buoys",
  "file": "buoys/can_red.glb",
  "min": [
   -0.8,
   -0.8,
   -0.6
  ],
  "max": [
   0.8,
   0.8,
   1.18
  ],
  "length": 1.6,
  "beam": 1.6,
  "clearance": 0.6,
  "tris": 228,
  "icon": "buoy",
  "parts": 1
 },
 "can_red_cylinder": {
  "category": "buoys",
  "file": "buoys/can_red_cylinder.glb",
  "min": [
   -0.8,
   -0.8,
   -0.6
  ],
  "max": [
   0.8,
   0.8,
   1.9
  ],
  "length": 1.6,
  "beam": 1.6,
  "clearance": 0.6,
  "tris": 308,
  "icon": "buoy",
  "parts": 1
 },
 "car": {
  "category": "other",
  "file": "other/car.glb",
  "min": [
   -2.31,
   -1.075,
   0.018
  ],
  "max": [
   2.31,
   1.075,
   1.84
  ],
  "length": 4.62,
  "beam": 2.15,
  "clearance": 0.0,
  "tris": 736,
  "icon": "vehicle",
  "parts": 3
 },
 "car_carrier": {
  "category": "ships",
  "file": "ships/car_carrier.glb",
  "min": [
   -101.0,
   -16.0,
   -8.96
  ],
  "max": [
   100.0,
   18.315,
   38.525
  ],
  "length": 201.0,
  "beam": 34.315,
  "clearance": 8.96,
  "tris": 3949,
  "icon": "ship",
  "parts": 3
 },
 "city_bus": {
  "category": "transit",
  "file": "transit/city_bus.glb",
  "min": [
   -6.05,
   -1.32,
   -0.0
  ],
  "max": [
   6.05,
   1.355,
   3.33
  ],
  "length": 12.1,
  "beam": 2.675,
  "clearance": 0.0,
  "tris": 432,
  "icon": "bus",
  "parts": 4
 },
 "cl35": {
  "category": "aircraft",
  "file": "aircraft/cl35.glb",
  "min": [
   -10.46,
   -10.446,
   -1.189
  ],
  "max": [
   12.27,
   10.446,
   4.351
  ],
  "length": 22.73,
  "beam": 20.892,
  "clearance": 1.189,
  "tris": 2634,
  "icon": "rear_jet",
  "parts": 16
 },
 "coach": {
  "category": "transit",
  "file": "transit/coach.glb",
  "min": [
   -6.51,
   -1.32,
   -0.0
  ],
  "max": [
   6.5,
   1.355,
   3.739
  ],
  "length": 13.01,
  "beam": 2.675,
  "clearance": 0.0,
  "tris": 474,
  "icon": "bus",
  "parts": 5
 },
 "commuter_emu": {
  "category": "transit",
  "file": "transit/commuter_emu.glb",
  "min": [
   -49.05,
   -1.53,
   -0.0
  ],
  "max": [
   49.05,
   1.53,
   5.733
  ],
  "length": 98.1,
  "beam": 3.06,
  "clearance": 0.0,
  "tris": 1570,
  "icon": "rail",
  "parts": 20
 },
 "conical_green": {
  "category": "buoys",
  "file": "buoys/conical_green.glb",
  "min": [
   -0.85,
   -0.85,
   -0.6
  ],
  "max": [
   0.85,
   0.85,
   1.7
  ],
  "length": 1.7,
  "beam": 1.7,
  "clearance": 0.6,
  "tris": 172,
  "icon": "buoy",
  "parts": 1
 },
 "conical_green_cone": {
  "category": "buoys",
  "file": "buoys/conical_green_cone.glb",
  "min": [
   -0.85,
   -0.85,
   -0.6
  ],
  "max": [
   0.85,
   0.85,
   2.42
  ],
  "length": 1.7,
  "beam": 1.7,
  "clearance": 0.6,
  "tris": 222,
  "icon": "buoy",
  "parts": 1
 },
 "container_ship": {
  "category": "ships",
  "file": "ships/container_ship.glb",
  "min": [
   -159.9,
   -24.0,
   -13.92
  ],
  "max": [
   150.0,
   24.0,
   47.94
  ],
  "length": 309.9,
  "beam": 48.0,
  "clearance": 13.92,
  "tris": 14337,
  "icon": "ship",
  "parts": 3
 },
 "crj9": {
  "category": "aircraft",
  "file": "aircraft/crj9.glb",
  "min": [
   -18.1,
   -12.347,
   -1.339
  ],
  "max": [
   18.396,
   12.347,
   5.684
  ],
  "length": 36.496,
  "beam": 24.694,
  "clearance": 1.339,
  "tris": 2534,
  "icon": "rear_jet",
  "parts": 16
 },
 "cruise_ship": {
  "category": "ships",
  "file": "ships/cruise_ship.glb",
  "min": [
   -168.0,
   -22.5,
   -8.4
  ],
  "max": [
   150.0,
   22.5,
   67.55
  ],
  "length": 318.0,
  "beam": 45.0,
  "clearance": 8.4,
  "tris": 3759,
  "icon": "passenger",
  "parts": 3
 },
 "dh8d": {
  "category": "aircraft",
  "file": "aircraft/dh8d.glb",
  "min": [
   -16.4,
   -13.916,
   -1.339
  ],
  "max": [
   16.4,
   13.916,
   5.709
  ],
  "length": 32.8,
  "beam": 27.832,
  "clearance": 1.339,
  "tris": 2564,
  "icon": "turboprop",
  "parts": 16
 },
 "double_decker": {
  "category": "transit",
  "file": "transit/double_decker.glb",
  "min": [
   -5.55,
   -1.32,
   -0.0
  ],
  "max": [
   5.55,
   1.355,
   4.387
  ],
  "length": 11.1,
  "beam": 2.675,
  "clearance": 0.0,
  "tris": 442,
  "icon": "bus",
  "parts": 4
 },
 "dredger": {
  "category": "ships",
  "file": "ships/dredger.glb",
  "min": [
   -53.0,
   -10.06,
   -7.0
  ],
  "max": [
   50.0,
   11.0,
   17.955
  ],
  "length": 103.0,
  "beam": 21.06,
  "clearance": 7.0,
  "tris": 2597,
  "icon": "ship",
  "parts": 3
 },
 "e175": {
  "category": "aircraft",
  "file": "aircraft/e175.glb",
  "min": [
   -15.84,
   -12.917,
   -2.427
  ],
  "max": [
   15.84,
   12.917,
   5.818
  ],
  "length": 31.68,
  "beam": 25.835,
  "clearance": 2.427,
  "tris": 2538,
  "icon": "jet",
  "parts": 16
 },
 "e55p": {
  "category": "aircraft",
  "file": "aircraft/e55p.glb",
  "min": [
   -7.95,
   -8.042,
   -0.896
  ],
  "max": [
   8.222,
   8.042,
   3.469
  ],
  "length": 16.172,
  "beam": 16.084,
  "clearance": 0.896,
  "tris": 2614,
  "icon": "rear_jet",
  "parts": 16
 },
 "ec35": {
  "category": "helicopters",
  "file": "helicopters/ec35.glb",
  "min": [
   -6.834,
   -5.1,
   -1.365
  ],
  "max": [
   5.304,
   5.1,
   2.0
  ],
  "length": 12.138,
  "beam": 10.2,
  "clearance": 1.365,
  "tris": 1420,
  "icon": "heli",
  "parts": 4
 },
 "ec45": {
  "category": "helicopters",
  "file": "helicopters/ec45.glb",
  "min": [
   -7.472,
   -5.5,
   -1.54
  ],
  "max": [
   6.032,
   5.5,
   2.65
  ],
  "length": 13.504,
  "beam": 11.0,
  "clearance": 1.54,
  "tris": 1420,
  "icon": "heli",
  "parts": 4
 },
 "fast_ferry": {
  "category": "ships",
  "file": "ships/fast_ferry.glb",
  "min": [
   -22.4,
   -5.56,
   -1.32
  ],
  "max": [
   20.0,
   5.56,
   8.3
  ],
  "length": 42.4,
  "beam": 11.12,
  "clearance": 1.32,
  "tris": 4754,
  "icon": "passenger",
  "parts": 2
 },
 "feeder": {
  "category": "ships",
  "file": "ships/feeder.glb",
  "min": [
   -79.95,
   -11.5,
   -6.67
  ],
  "max": [
   75.0,
   11.5,
   28.09
  ],
  "length": 154.95,
  "beam": 23.0,
  "clearance": 6.67,
  "tris": 3519,
  "icon": "ship",
  "parts": 3
 },
 "ferry": {
  "category": "ships",
  "file": "ships/ferry.glb",
  "min": [
   -70.2,
   -12.9,
   -5.28
  ],
  "max": [
   65.05,
   12.9,
   31.575
  ],
  "length": 135.25,
  "beam": 25.8,
  "clearance": 5.28,
  "tris": 3157,
  "icon": "passenger",
  "parts": 4
 },
 "fire_truck": {
  "category": "other",
  "file": "other/fire_truck.glb",
  "min": [
   -6.408,
   -1.507,
   0.029
  ],
  "max": [
   5.51,
   1.507,
   3.64
  ],
  "length": 11.918,
  "beam": 3.014,
  "clearance": 0.0,
  "tris": 1016,
  "icon": "vehicle",
  "parts": 5
 },
 "fishing_boat": {
  "category": "ships",
  "file": "ships/fishing_boat.glb",
  "min": [
   -7.2,
   -2.0,
   -1.2
  ],
  "max": [
   6.0,
   2.0,
   5.753
  ],
  "length": 13.2,
  "beam": 4.0,
  "clearance": 1.2,
  "tris": 2839,
  "icon": "boat",
  "parts": 2
 },
 "funicular": {
  "category": "transit",
  "file": "transit/funicular.glb",
  "min": [
   -7.05,
   -1.345,
   -0.0
  ],
  "max": [
   7.05,
   1.345,
   5.43
  ],
  "length": 14.1,
  "beam": 2.69,
  "clearance": 0.0,
  "tris": 308,
  "icon": "rail",
  "parts": 3
 },
 "general_cargo": {
  "category": "ships",
  "file": "ships/general_cargo.glb",
  "min": [
   -47.7,
   -7.0,
   -5.32
  ],
  "max": [
   45.0,
   7.0,
   18.846
  ],
  "length": 92.7,
  "beam": 14.0,
  "clearance": 5.32,
  "tris": 2797,
  "icon": "ship",
  "parts": 5
 },
 "generic_heli": {
  "category": "helicopters",
  "file": "helicopters/generic_heli.glb",
  "min": [
   -7.37,
   -5.5,
   -1.365
  ],
  "max": [
   5.927,
   5.5,
   2.28
  ],
  "length": 13.297,
  "beam": 11.0,
  "clearance": 1.365,
  "tris": 1272,
  "icon": "heli",
  "parts": 4
 },
 "generic_plane": {
  "category": "aircraft",
  "file": "aircraft/generic_plane.glb",
  "min": [
   -18.0,
   -16.66,
   -2.906
  ],
  "max": [
   18.0,
   16.66,
   7.373
  ],
  "length": 36.0,
  "beam": 33.32,
  "clearance": 2.906,
  "tris": 2366,
  "icon": "jet",
  "parts": 16
 },
 "generic_vessel": {
  "category": "ships",
  "file": "ships/generic_vessel.glb",
  "min": [
   -21.6,
   -4.5,
   -2.7
  ],
  "max": [
   20.0,
   4.5,
   11.6
  ],
  "length": 41.6,
  "beam": 9.0,
  "clearance": 2.7,
  "tris": 2389,
  "icon": "ship",
  "parts": 2
 },
 "glf4": {
  "category": "aircraft",
  "file": "aircraft/glf4.glb",
  "min": [
   -13.46,
   -11.79,
   -1.189
  ],
  "max": [
   15.73,
   11.79,
   5.022
  ],
  "length": 29.19,
  "beam": 23.58,
  "clearance": 1.189,
  "tris": 2674,
  "icon": "rear_jet",
  "parts": 16
 },
 "glider": {
  "category": "aircraft",
  "file": "aircraft/glider.glb",
  "min": [
   -3.4,
   -7.396,
   -0.398
  ],
  "max": [
   3.561,
   7.396,
   1.384
  ],
  "length": 6.961,
  "beam": 14.793,
  "clearance": 0.398,
  "tris": 2314,
  "icon": "light",
  "parts": 5
 },
 "gondola": {
  "category": "transit",
  "file": "transit/gondola.glb",
  "min": [
   -1.05,
   -0.938,
   0.014
  ],
  "max": [
   1.05,
   0.938,
   4.6
  ],
  "length": 2.1,
  "beam": 1.876,
  "clearance": 0.0,
  "tris": 282,
  "icon": "unknown",
  "parts": 1
 },
 "h47": {
  "category": "helicopters",
  "file": "helicopters/h47.glb",
  "min": [
   -10.3,
   -9.151,
   -2.588
  ],
  "max": [
   13.921,
   8.103,
   4.78
  ],
  "length": 24.221,
  "beam": 17.254,
  "clearance": 2.588,
  "tris": 1430,
  "icon": "heli_tandem",
  "parts": 7
 },
 "h60": {
  "category": "helicopters",
  "file": "helicopters/h60.glb",
  "min": [
   -10.774,
   -8.18,
   -1.765
  ],
  "max": [
   9.13,
   8.18,
   3.265
  ],
  "length": 19.904,
  "beam": 16.36,
  "clearance": 1.765,
  "tris": 1560,
  "icon": "heli",
  "parts": 6
 },
 "h64": {
  "category": "helicopters",
  "file": "helicopters/h64.glb",
  "min": [
   -9.875,
   -7.315,
   -1.475
  ],
  "max": [
   8.545,
   7.315,
   2.742
  ],
  "length": 18.42,
  "beam": 14.63,
  "clearance": 1.475,
  "tris": 2040,
  "icon": "heli",
  "parts": 7
 },
 "high_speed": {
  "category": "transit",
  "file": "transit/high_speed.glb",
  "min": [
   -103.1,
   -1.555,
   -0.0
  ],
  "max": [
   103.1,
   1.555,
   5.285
  ],
  "length": 206.2,
  "beam": 3.11,
  "clearance": 0.0,
  "tris": 2844,
  "icon": "rail",
  "parts": 36
 },
 "inland_cargo": {
  "category": "ships",
  "file": "ships/inland_cargo.glb",
  "min": [
   -56.32,
   -5.725,
   -3.0
  ],
  "max": [
   55.0,
   5.725,
   9.995
  ],
  "length": 111.32,
  "beam": 11.45,
  "clearance": 3.0,
  "tris": 3277,
  "icon": "ship",
  "parts": 3
 },
 "inland_tanker": {
  "category": "ships",
  "file": "ships/inland_tanker.glb",
  "min": [
   -56.32,
   -5.725,
   -3.2
  ],
  "max": [
   55.0,
   5.725,
   7.5
  ],
  "length": 111.32,
  "beam": 11.45,
  "clearance": 3.2,
  "tris": 2709,
  "icon": "tanker",
  "parts": 2
 },
 "intercity": {
  "category": "transit",
  "file": "transit/intercity.glb",
  "min": [
   -91.4,
   -1.545,
   -0.0
  ],
  "max": [
   91.45,
   1.545,
   5.933
  ],
  "length": 182.85,
  "beam": 3.09,
  "clearance": 0.0,
  "tris": 3168,
  "icon": "rail",
  "parts": 32
 },
 "k35r": {
  "category": "aircraft",
  "file": "aircraft/k35r.glb",
  "min": [
   -20.765,
   -19.541,
   -2.478
  ],
  "max": [
   28.186,
   19.541,
   8.482
  ],
  "length": 48.951,
  "beam": 39.082,
  "clearance": 2.478,
  "tris": 2826,
  "icon": "jet",
  "parts": 20
 },
 "light_rail": {
  "category": "transit",
  "file": "transit/light_rail.glb",
  "min": [
   -14.1,
   -1.405,
   -0.0
  ],
  "max": [
   14.1,
   1.405,
   5.641
  ],
  "length": 28.2,
  "beam": 2.81,
  "clearance": 0.0,
  "tris": 760,
  "icon": "tram",
  "parts": 10
 },
 "lng_carrier": {
  "category": "ships",
  "file": "ships/lng_carrier.glb",
  "min": [
   -152.25,
   -23.0,
   -11.5
  ],
  "max": [
   145.0,
   23.0,
   45.38
  ],
  "length": 297.25,
  "beam": 46.0,
  "clearance": 11.5,
  "tris": 2951,
  "icon": "tanker",
  "parts": 3
 },
 "md11": {
  "category": "aircraft",
  "file": "aircraft/md11.glb",
  "min": [
   -30.8,
   -25.74,
   -4.162
  ],
  "max": [
   33.345,
   25.74,
   10.88
  ],
  "length": 64.145,
  "beam": 51.48,
  "clearance": 4.162,
  "tris": 2676,
  "icon": "widebody",
  "parts": 18
 },
 "metro": {
  "category": "transit",
  "file": "transit/metro.glb",
  "min": [
   -57.55,
   -1.53,
   -0.0
  ],
  "max": [
   57.55,
   1.53,
   3.691
  ],
  "length": 115.1,
  "beam": 3.06,
  "clearance": 0.0,
  "tris": 2226,
  "icon": "subway",
  "parts": 27
 },
 "monorail": {
  "category": "transit",
  "file": "transit/monorail.glb",
  "min": [
   -27.75,
   -1.53,
   0.0
  ],
  "max": [
   27.75,
   1.53,
   3.587
  ],
  "length": 55.5,
  "beam": 3.06,
  "clearance": 0.0,
  "tris": 814,
  "icon": "subway",
  "parts": 3
 },
 "motor_yacht": {
  "category": "ships",
  "file": "ships/motor_yacht.glb",
  "min": [
   -9.92,
   -2.3,
   -1.15
  ],
  "max": [
   9.2,
   2.3,
   5.46
  ],
  "length": 19.12,
  "beam": 4.6,
  "clearance": 1.15,
  "tris": 2477,
  "icon": "boat",
  "parts": 2
 },
 "mq9": {
  "category": "aircraft",
  "file": "aircraft/mq9.glb",
  "min": [
   -5.5,
   -9.8,
   -1.616
  ],
  "max": [
   5.85,
   9.8,
   1.582
  ],
  "length": 11.35,
  "beam": 19.6,
  "clearance": 1.616,
  "tris": 2136,
  "icon": "light",
  "parts": 13
 },
 "p28a": {
  "category": "aircraft",
  "file": "aircraft/p28a.glb",
  "min": [
   -3.901,
   -5.228,
   -1.341
  ],
  "max": [
   3.877,
   5.228,
   1.801
  ],
  "length": 7.778,
  "beam": 10.457,
  "clearance": 1.341,
  "tris": 2136,
  "icon": "light",
  "parts": 9
 },
 "patrol": {
  "category": "ships",
  "file": "ships/patrol.glb",
  "min": [
   -36.0,
   -4.5,
   -2.7
  ],
  "max": [
   30.0,
   4.5,
   19.6
  ],
  "length": 66.0,
  "beam": 9.0,
  "clearance": 2.7,
  "tris": 2587,
  "icon": "ship",
  "parts": 4
 },
 "pc12": {
  "category": "aircraft",
  "file": "aircraft/pc12.glb",
  "min": [
   -7.62,
   -8.053,
   -1.435
  ],
  "max": [
   7.3,
   8.053,
   3.396
  ],
  "length": 14.92,
  "beam": 16.106,
  "clearance": 1.435,
  "tris": 2492,
  "icon": "turboprop",
  "parts": 13
 },
 "pile_green_cone": {
  "category": "buoys",
  "file": "buoys/pile_green_cone.glb",
  "min": [
   -0.35,
   -0.35,
   -1.5
  ],
  "max": [
   0.35,
   0.35,
   4.72
  ],
  "length": 0.7,
  "beam": 0.7,
  "clearance": 1.5,
  "tris": 138,
  "icon": "buoy",
  "parts": 1
 },
 "pile_red_cylinder": {
  "category": "buoys",
  "file": "buoys/pile_red_cylinder.glb",
  "min": [
   -0.35,
   -0.35,
   -1.5
  ],
  "max": [
   0.35,
   0.35,
   4.72
  ],
  "length": 0.7,
  "beam": 0.7,
  "clearance": 1.5,
  "tris": 168,
  "icon": "buoy",
  "parts": 1
 },
 "pilot_boat": {
  "category": "ships",
  "file": "ships/pilot_boat.glb",
  "min": [
   -10.54,
   -2.88,
   -1.3
  ],
  "max": [
   8.5,
   2.88,
   8.716
  ],
  "length": 19.04,
  "beam": 5.76,
  "clearance": 1.3,
  "tris": 2985,
  "icon": "boat",
  "parts": 3
 },
 "product_tanker": {
  "category": "ships",
  "file": "ships/product_tanker.glb",
  "min": [
   -58.76,
   -9.5,
   -6.46
  ],
  "max": [
   56.5,
   9.5,
   25.672
  ],
  "length": 115.26,
  "beam": 19.0,
  "clearance": 6.46,
  "tris": 2995,
  "icon": "tanker",
  "parts": 4
 },
 "psv": {
  "category": "ships",
  "file": "ships/psv.glb",
  "min": [
   -45.05,
   -9.5,
   -6.27
  ],
  "max": [
   42.5,
   9.5,
   24.119
  ],
  "length": 87.55,
  "beam": 19.0,
  "clearance": 6.27,
  "tris": 3059,
  "icon": "ship",
  "parts": 3
 },
 "pushback": {
  "category": "other",
  "file": "other/pushback.glb",
  "min": [
   -3.45,
   -1.398,
   0.025
  ],
  "max": [
   3.05,
   1.398,
   2.14
  ],
  "length": 6.5,
  "beam": 2.795,
  "clearance": 0.0,
  "tris": 490,
  "icon": "vehicle",
  "parts": 3
 },
 "r44": {
  "category": "helicopters",
  "file": "helicopters/r44.glb",
  "min": [
   -7.116,
   -0.744,
   -1.14
  ],
  "max": [
   5.079,
   0.744,
   2.03
  ],
  "length": 12.195,
  "beam": 1.488,
  "clearance": 1.14,
  "tris": 1172,
  "icon": "heli",
  "parts": 4
 },
 "radio_mast": {
  "category": "other",
  "file": "other/radio_mast.glb",
  "min": [
   -0.7,
   -0.815,
   0.0
  ],
  "max": [
   1.2,
   0.815,
   11.8
  ],
  "length": 1.9,
  "beam": 1.63,
  "clearance": 0.0,
  "tris": 940,
  "icon": "vehicle",
  "parts": 1
 },
 "regional_dmu": {
  "category": "transit",
  "file": "transit/regional_dmu.glb",
  "min": [
   -24.75,
   -1.53,
   -0.0
  ],
  "max": [
   24.75,
   1.53,
   4.36
  ],
  "length": 49.5,
  "beam": 3.06,
  "clearance": 0.0,
  "tris": 770,
  "icon": "rail",
  "parts": 9
 },
 "river_cruise": {
  "category": "ships",
  "file": "ships/river_cruise.glb",
  "min": [
   -69.12,
   -5.7,
   -1.8
  ],
  "max": [
   67.5,
   5.7,
   9.9
  ],
  "length": 136.62,
  "beam": 11.4,
  "clearance": 1.8,
  "tris": 2675,
  "icon": "passenger",
  "parts": 2
 },
 "s76": {
  "category": "helicopters",
  "file": "helicopters/s76.glb",
  "min": [
   -8.949,
   -6.705,
   -1.525
  ],
  "max": [
   7.428,
   6.705,
   2.776
  ],
  "length": 16.377,
  "beam": 13.41,
  "clearance": 1.525,
  "tris": 1356,
  "icon": "heli",
  "parts": 6
 },
 "sailboat": {
  "category": "ships",
  "file": "ships/sailboat.glb",
  "min": [
   -7.8,
   -2.05,
   -2.695
  ],
  "max": [
   6.5,
   2.05,
   18.698
  ],
  "length": 14.3,
  "beam": 4.1,
  "clearance": 2.695,
  "tris": 2421,
  "icon": "sail",
  "parts": 1
 },
 "spar_lateral_port": {
  "category": "buoys",
  "file": "buoys/spar_lateral_port.glb",
  "min": [
   -0.47,
   -0.47,
   -1.5
  ],
  "max": [
   0.47,
   0.47,
   3.36
  ],
  "length": 0.94,
  "beam": 0.94,
  "clearance": 1.5,
  "tris": 290,
  "icon": "buoy",
  "parts": 1
 },
 "spar_lateral_starboard": {
  "category": "buoys",
  "file": "buoys/spar_lateral_starboard.glb",
  "min": [
   -0.47,
   -0.47,
   -1.5
  ],
  "max": [
   0.47,
   0.47,
   3.36
  ],
  "length": 0.94,
  "beam": 0.94,
  "clearance": 1.5,
  "tris": 262,
  "icon": "buoy",
  "parts": 1
 },
 "speedboat": {
  "category": "ships",
  "file": "ships/speedboat.glb",
  "min": [
   -4.96,
   -1.3,
   -0.55
  ],
  "max": [
   4.45,
   1.3,
   2.03
  ],
  "length": 9.41,
  "beam": 2.6,
  "clearance": 0.55,
  "tris": 2369,
  "icon": "boat",
  "parts": 1
 },
 "spherical_green": {
  "category": "buoys",
  "file": "buoys/spherical_green.glb",
  "min": [
   -0.75,
   -0.739,
   -0.4
  ],
  "max": [
   0.75,
   0.739,
   1.25
  ],
  "length": 1.5,
  "beam": 1.477,
  "clearance": 0.4,
  "tris": 344,
  "icon": "buoy",
  "parts": 1
 },
 "spherical_yellow": {
  "category": "buoys",
  "file": "buoys/spherical_yellow.glb",
  "min": [
   -0.75,
   -0.739,
   -0.4
  ],
  "max": [
   0.75,
   0.739,
   1.25
  ],
  "length": 1.5,
  "beam": 1.477,
  "clearance": 0.4,
  "tris": 344,
  "icon": "buoy",
  "parts": 1
 },
 "spherical_yellow_x": {
  "category": "buoys",
  "file": "buoys/spherical_yellow_x.glb",
  "min": [
   -0.75,
   -0.739,
   -0.4
  ],
  "max": [
   0.75,
   0.739,
   2.019
  ],
  "length": 1.5,
  "beam": 1.477,
  "clearance": 0.4,
  "tris": 380,
  "icon": "buoy",
  "parts": 1
 },
 "sr22": {
  "category": "aircraft",
  "file": "aircraft/sr22.glb",
  "min": [
   -4.3,
   -5.723,
   -1.325
  ],
  "max": [
   4.124,
   5.723,
   1.765
  ],
  "length": 8.424,
  "beam": 11.446,
  "clearance": 1.325,
  "tris": 2428,
  "icon": "light",
  "parts": 9
 },
 "stake_green_cone": {
  "category": "buoys",
  "file": "buoys/stake_green_cone.glb",
  "min": [
   -0.198,
   -0.198,
   -1.5
  ],
  "max": [
   0.198,
   0.198,
   3.63
  ],
  "length": 0.396,
  "beam": 0.396,
  "clearance": 1.5,
  "tris": 78,
  "icon": "buoy",
  "parts": 1
 },
 "stake_red_cylinder": {
  "category": "buoys",
  "file": "buoys/stake_red_cylinder.glb",
  "min": [
   -0.154,
   -0.154,
   -1.5
  ],
  "max": [
   0.154,
   0.154,
   3.63
  ],
  "length": 0.308,
  "beam": 0.308,
  "clearance": 1.5,
  "tris": 108,
  "icon": "buoy",
  "parts": 1
 },
 "stake_yellow_x": {
  "category": "buoys",
  "file": "buoys/stake_yellow_x.glb",
  "min": [
   -0.08,
   -0.232,
   -1.5
  ],
  "max": [
   0.08,
   0.232,
   3.769
  ],
  "length": 0.16,
  "beam": 0.463,
  "clearance": 1.5,
  "tris": 64,
  "icon": "buoy",
  "parts": 1
 },
 "superyacht": {
  "category": "ships",
  "file": "ships/superyacht.glb",
  "min": [
   -36.0,
   -5.25,
   -3.15
  ],
  "max": [
   30.0,
   5.25,
   17.565
  ],
  "length": 66.0,
  "beam": 10.5,
  "clearance": 3.15,
  "tris": 2689,
  "icon": "passenger",
  "parts": 2
 },
 "t38": {
  "category": "aircraft",
  "file": "aircraft/t38.glb",
  "min": [
   -7.07,
   -3.773,
   -0.746
  ],
  "max": [
   7.074,
   3.773,
   2.592
  ],
  "length": 14.144,
  "beam": 7.546,
  "clearance": 0.746,
  "tris": 2446,
  "icon": "fighter",
  "parts": 14
 },
 "tanker": {
  "category": "ships",
  "file": "ships/tanker.glb",
  "min": [
   -130.0,
   -22.0,
   -14.96
  ],
  "max": [
   125.0,
   22.0,
   35.608
  ],
  "length": 255.0,
  "beam": 44.0,
  "clearance": 14.96,
  "tris": 3393,
  "icon": "tanker",
  "parts": 4
 },
 "tex2": {
  "category": "aircraft",
  "file": "aircraft/tex2.glb",
  "min": [
   -5.452,
   -4.993,
   -1.293
  ],
  "max": [
   5.134,
   4.993,
   2.168
  ],
  "length": 10.586,
  "beam": 9.986,
  "clearance": 1.293,
  "tris": 2580,
  "icon": "turboprop",
  "parts": 13
 },
 "tour_boat": {
  "category": "ships",
  "file": "ships/tour_boat.glb",
  "min": [
   -14.5,
   -3.0,
   -1.68
  ],
  "max": [
   12.5,
   3.0,
   5.57
  ],
  "length": 27.0,
  "beam": 6.0,
  "clearance": 1.68,
  "tris": 2449,
  "icon": "boat",
  "parts": 2
 },
 "tower": {
  "category": "other",
  "file": "other/tower.glb",
  "min": [
   -0.696,
   -1.135,
   -0.016
  ],
  "max": [
   1.296,
   1.135,
   60.6
  ],
  "length": 1.992,
  "beam": 2.27,
  "clearance": 0.016,
  "tris": 568,
  "icon": "vehicle",
  "parts": 1
 },
 "tram": {
  "category": "transit",
  "file": "transit/tram.glb",
  "min": [
   -15.0,
   -1.28,
   -0.0
  ],
  "max": [
   15.0,
   1.28,
   5.241
  ],
  "length": 30.0,
  "beam": 2.56,
  "clearance": 0.0,
  "tris": 1004,
  "icon": "tram",
  "parts": 10
 },
 "trawler": {
  "category": "ships",
  "file": "ships/trawler.glb",
  "min": [
   -12.1,
   -6.338,
   -2.8
  ],
  "max": [
   11.0,
   6.338,
   12.529
  ],
  "length": 23.1,
  "beam": 12.676,
  "clearance": 2.8,
  "tris": 3121,
  "icon": "ship",
  "parts": 5
 },
 "trolleybus": {
  "category": "transit",
  "file": "transit/trolleybus.glb",
  "min": [
   -6.05,
   -1.32,
   -0.0
  ],
  "max": [
   6.05,
   1.355,
   5.656
  ],
  "length": 12.1,
  "beam": 2.675,
  "clearance": 0.0,
  "tris": 458,
  "icon": "bus",
  "parts": 5
 },
 "tug": {
  "category": "ships",
  "file": "ships/tug.glb",
  "min": [
   -15.8,
   -5.35,
   -3.7
  ],
  "max": [
   14.4,
   5.35,
   14.1
  ],
  "length": 30.2,
  "beam": 10.7,
  "clearance": 3.7,
  "tris": 3661,
  "icon": "ship",
  "parts": 2
 },
 "ultralight": {
  "category": "aircraft",
  "file": "aircraft/ultralight.glb",
  "min": [
   -3.51,
   -5.243,
   -1.217
  ],
  "max": [
   3.6,
   5.243,
   1.644
  ],
  "length": 7.11,
  "beam": 10.486,
  "clearance": 1.217,
  "tris": 2068,
  "icon": "light",
  "parts": 9
 },
 "v22": {
  "category": "aircraft",
  "file": "aircraft/v22.glb",
  "min": [
   -8.74,
   -11.647,
   -1.468
  ],
  "max": [
   8.74,
   11.647,
   4.569
  ],
  "length": 17.48,
  "beam": 23.294,
  "clearance": 1.468,
  "tris": 2450,
  "icon": "turboprop",
  "parts": 16
 },
 "van": {
  "category": "other",
  "file": "other/van.glb",
  "min": [
   -2.76,
   -1.22,
   0.018
  ],
  "max": [
   2.76,
   1.22,
   2.56
  ],
  "length": 5.52,
  "beam": 2.44,
  "clearance": 0.0,
  "tris": 736,
  "icon": "vehicle",
  "parts": 3
 }
}
```

## `src/data/aircraftViews.json`
*الحجم: 1,742 بايت — JSON*

```json
{
 "image": "aircraft-views.webp",
 "cellPx": 64,
 "columns": 64,
 "rows": 62,
 "ringStepDeg": 7.5,
 "rings": [
  1,
  4,
  7,
  10,
  13,
  16,
  18,
  20,
  22,
  23,
  24,
  25,
  25,
  25,
  24,
  23,
  22
 ],
 "fill": 0.92,
 "subjects": {
  "airliner": {
   "first": 0,
   "model": "aircraft/a320.glb",
   "radiusM": 18.883,
   "lengthM": 37.57
  },
  "widebody": {
   "first": 302,
   "model": "aircraft/b789.glb",
   "radiusM": 32.12,
   "lengthM": 62.8
  },
  "quadjet": {
   "first": 604,
   "model": "aircraft/b744.glb",
   "radiusM": 37.959,
   "lengthM": 71.139
  },
  "turboprop": {
   "first": 906,
   "model": "aircraft/at72.glb",
   "radiusM": 14.139,
   "lengthM": 27.17
  },
  "light": {
   "first": 1208,
   "model": "aircraft/c172.glb",
   "radiusM": 5.825,
   "lengthM": 8.964
  },
  "glider": {
   "first": 1510,
   "model": "aircraft/glider.glb",
   "radiusM": 7.506,
   "lengthM": 6.961
  },
  "fastjet": {
   "first": 1812,
   "model": "aircraft/t38.glb",
   "radiusM": 7.408,
   "lengthM": 14.144
  },
  "bizjet": {
   "first": 2114,
   "model": "aircraft/c56x.glb",
   "radiusM": 8.741,
   "lengthM": 15.923
  },
  "uav": {
   "first": 2416,
   "model": "aircraft/mq9.glb",
   "radiusM": 9.811,
   "lengthM": 11.35
  },
  "helicopter0": {
   "first": 2718,
   "model": "helicopters/generic_heli.glb",
   "radiusM": 7.556,
   "lengthM": 13.297
  },
  "helicopter1": {
   "first": 3020,
   "model": "helicopters/generic_heli.glb",
   "radiusM": 7.556,
   "lengthM": 13.297
  },
  "helicopter2": {
   "first": 3322,
   "model": "helicopters/generic_heli.glb",
   "radiusM": 7.556,
   "lengthM": 13.297
  },
  "vehicle": {
   "first": 3624,
   "model": "other/car.glb",
   "radiusM": 2.701,
   "lengthM": 4.62
  }
 }
}
```

## `src/layers/airQuality/fixtures/field/manifest.json`
*الحجم: 976 بايت — JSON*

```json
{
  "source": "CAMS forecast (Copernicus Atmosphere Monitoring Service)",
  "sourceShort": "CAMS",
  "credit": "Contains modified Copernicus Atmosphere Monitoring Service information 2026. Neither the European Commission nor ECMWF is responsible for any use that may be made of the information it contains.",
  "run": "2026-11-20T00:00:00Z",
  "scale": {
    "pm25": 20,
    "pm10": 10,
    "o3": 50,
    "no2": 50,
    "so2": 20,
    "co": 500,
    "aqi": 10
  },
  "global": {
    "width": 26,
    "height": 26,
    "lon0": 6,
    "lat0": 50,
    "step": 0.4000000000000057,
    "wrap": false,
    "steps": [
      0,
      24
    ]
  },
  "europe": {
    "width": 50,
    "height": 50,
    "lon0": 8.049484,
    "lat0": 47.950363,
    "step": 0.09999847412109375,
    "wrap": false,
    "steps": [
      0,
      24
    ],
    "rectangle": {
      "west": 7.999485,
      "east": 12.999408,
      "north": 48.000362,
      "south": 43.000439
    },
    "blendDeg": 1
  }
}
```

## `public/events/bhote-koshi-2026/event.json`
*الحجم: 42,175 بايت — JSON*

```json
{
  "schemaVersion": 1,
  "id": "bhote-koshi-2026",
  "title": "Bhote Koshi Outburst Flood",
  "observedDate": "2026-08-26",
  "geolocationMap": {
    "credit": "GeoGeorgeShadrach public geolocation map",
    "sourceUrl": "https://x.com/geogeorgeology/status/2093632283442053371"
  },
  "imagery": {
    "rectangle": {
      "west": 85.295,
      "south": 28.135,
      "east": 85.379,
      "north": 28.292
    },
    "before": {
      "path": "pre.webp",
      "observedAt": "2021-10-16",
      "label": "2021 HISTORICAL REFERENCE · 16 OCT 2021",
      "source": "Vantor WorldView-2 Open Data"
    },
    "after": {
      "path": "post.webp",
      "observedAt": "2026-08-27",
      "label": "2026 POST-EVENT · 27 AUG 2026",
      "source": "Vantor WorldView-3 Open Data"
    }
  },
  "reconstruction": {
    "elapsedSeconds": 4170,
    "label": "SCHEMATIC DOWNSTREAM PROGRESSION, NOT MODELED ARRIVAL TIME",
    "caveat": "2021 historical reference versus 2026 post-event imagery; changes are cumulative and include the July 2025 Rasuwagadhi flood. Schematic downstream progression, not modeled arrival time; not an official hazard model.",
    "corridor": [
      {
        "chainageM": 23705,
        "lon": 85.37877,
        "lat": 28.27962,
        "elevationM": 1818.4
      },
      {
        "chainageM": 23863,
        "lon": 85.37756,
        "lat": 28.27879,
        "elevationM": 1811.7
      },
      {
        "chainageM": 24020,
        "lon": 85.37665,
        "lat": 28.2777,
        "elevationM": 1796.5
      },
      {
        "chainageM": 24140,
        "lon": 85.37667,
        "lat": 28.27661,
        "elevationM": 1783.5
      },
      {
        "chainageM": 24260,
        "lon": 85.37669,
        "lat": 28.27553,
        "elevationM": 1777.4
      },
      {
        "chainageM": 24392,
        "lon": 85.37701,
        "lat": 28.27445,
        "elevationM": 1777.6
      },
      {
        "chainageM": 24537,
        "lon": 85.37641,
        "lat": 28.27336,
        "elevationM": 1779.8
      },
      {
        "chainageM": 24682,
        "lon": 85.37643,
        "lat": 28.27228,
        "elevationM": 1781.3
      },
      {
        "chainageM": 24814,
        "lon": 85.37614,
        "lat": 28.27119,
        "elevationM": 1780.2
      },
      {
        "chainageM": 24934,
        "lon": 85.37616,
        "lat": 28.27011,
        "elevationM": 1780.1
      },
      {
        "chainageM": 25054,
        "lon": 85.37617,
        "lat": 28.26903,
        "elevationM": 1779.5
      },
      {
        "chainageM": 25212,
        "lon": 85.37589,
        "lat": 28.26794,
        "elevationM": 1775.7
      },
      {
        "chainageM": 25357,
        "lon": 85.37529,
        "lat": 28.26685,
        "elevationM": 1759.9
      },
      {
        "chainageM": 25526,
        "lon": 85.37408,
        "lat": 28.26575,
        "elevationM": 1739.7
      },
      {
        "chainageM": 25684,
        "lon": 85.37318,
        "lat": 28.26466,
        "elevationM": 1745.1
      },
      {
        "chainageM": 25853,
        "lon": 85.37198,
        "lat": 28.26356,
        "elevationM": 1734
      },
      {
        "chainageM": 25973,
        "lon": 85.37199,
        "lat": 28.26248,
        "elevationM": 1725.5
      },
      {
        "chainageM": 26143,
        "lon": 85.37079,
        "lat": 28.26138,
        "elevationM": 1729.2
      },
      {
        "chainageM": 26313,
        "lon": 85.36958,
        "lat": 28.26029,
        "elevationM": 1726.2
      },
      {
        "chainageM": 26470,
        "lon": 85.36836,
        "lat": 28.26,
        "elevationM": 1700.8
      },
      {
        "chainageM": 26640,
        "lon": 85.36715,
        "lat": 28.2589,
        "elevationM": 1714
      },
      {
        "chainageM": 26809,
        "lon": 85.36656,
        "lat": 28.25781,
        "elevationM": 1714
      },
      {
        "chainageM": 26954,
        "lon": 85.36596,
        "lat": 28.25672,
        "elevationM": 1706.8
      },
      {
        "chainageM": 27111,
        "lon": 85.36506,
        "lat": 28.25563,
        "elevationM": 1692.9
      },
      {
        "chainageM": 27244,
        "lon": 85.36477,
        "lat": 28.25454,
        "elevationM": 1691.4
      },
      {
        "chainageM": 27376,
        "lon": 85.36449,
        "lat": 28.25346,
        "elevationM": 1691.9
      },
      {
        "chainageM": 27521,
        "lon": 85.36511,
        "lat": 28.25238,
        "elevationM": 1689.4
      },
      {
        "chainageM": 27666,
        "lon": 85.36452,
        "lat": 28.25129,
        "elevationM": 1674.4
      },
      {
        "chainageM": 27798,
        "lon": 85.36423,
        "lat": 28.2502,
        "elevationM": 1669.5
      },
      {
        "chainageM": 27931,
        "lon": 85.36455,
        "lat": 28.24912,
        "elevationM": 1676.8
      },
      {
        "chainageM": 28088,
        "lon": 85.36365,
        "lat": 28.24803,
        "elevationM": 1673.2
      },
      {
        "chainageM": 28245,
        "lon": 85.36275,
        "lat": 28.24694,
        "elevationM": 1672.1
      },
      {
        "chainageM": 28415,
        "lon": 85.36154,
        "lat": 28.24584,
        "elevationM": 1672.1
      },
      {
        "chainageM": 28585,
        "lon": 85.36034,
        "lat": 28.24474,
        "elevationM": 1673.6
      },
      {
        "chainageM": 28755,
        "lon": 85.35912,
        "lat": 28.24419,
        "elevationM": 1680.3
      },
      {
        "chainageM": 28912,
        "lon": 85.35822,
        "lat": 28.24309,
        "elevationM": 1662.8
      },
      {
        "chainageM": 29057,
        "lon": 85.35763,
        "lat": 28.242,
        "elevationM": 1645.5
      },
      {
        "chainageM": 29189,
        "lon": 85.35734,
        "lat": 28.24092,
        "elevationM": 1636.4
      },
      {
        "chainageM": 29334,
        "lon": 85.35797,
        "lat": 28.23984,
        "elevationM": 1645.3
      },
      {
        "chainageM": 29466,
        "lon": 85.35768,
        "lat": 28.23875,
        "elevationM": 1645.1
      },
      {
        "chainageM": 29611,
        "lon": 85.35769,
        "lat": 28.23767,
        "elevationM": 1640.9
      },
      {
        "chainageM": 29731,
        "lon": 85.35771,
        "lat": 28.23659,
        "elevationM": 1643.8
      },
      {
        "chainageM": 29876,
        "lon": 85.35834,
        "lat": 28.23551,
        "elevationM": 1642.5
      },
      {
        "chainageM": 30021,
        "lon": 85.35897,
        "lat": 28.23444,
        "elevationM": 1645.7
      },
      {
        "chainageM": 30166,
        "lon": 85.3596,
        "lat": 28.23336,
        "elevationM": 1644.8
      },
      {
        "chainageM": 30311,
        "lon": 85.36022,
        "lat": 28.23229,
        "elevationM": 1640.9
      },
      {
        "chainageM": 30455,
        "lon": 85.36024,
        "lat": 28.2312,
        "elevationM": 1640.7
      },
      {
        "chainageM": 30588,
        "lon": 85.36056,
        "lat": 28.23012,
        "elevationM": 1617.5
      },
      {
        "chainageM": 30720,
        "lon": 85.36088,
        "lat": 28.22905,
        "elevationM": 1619.7
      },
      {
        "chainageM": 30853,
        "lon": 85.36059,
        "lat": 28.22796,
        "elevationM": 1606.7
      },
      {
        "chainageM": 30985,
        "lon": 85.36092,
        "lat": 28.22688,
        "elevationM": 1605
      },
      {
        "chainageM": 31105,
        "lon": 85.36093,
        "lat": 28.2258,
        "elevationM": 1591.3
      },
      {
        "chainageM": 31238,
        "lon": 85.36126,
        "lat": 28.22472,
        "elevationM": 1587.9
      },
      {
        "chainageM": 31370,
        "lon": 85.36097,
        "lat": 28.22363,
        "elevationM": 1588.5
      },
      {
        "chainageM": 31515,
        "lon": 85.36037,
        "lat": 28.22254,
        "elevationM": 1585.7
      },
      {
        "chainageM": 31685,
        "lon": 85.35917,
        "lat": 28.22144,
        "elevationM": 1573.5
      },
      {
        "chainageM": 31854,
        "lon": 85.35796,
        "lat": 28.22035,
        "elevationM": 1590.1
      },
      {
        "chainageM": 32012,
        "lon": 85.35706,
        "lat": 28.21925,
        "elevationM": 1580.1
      },
      {
        "chainageM": 32156,
        "lon": 85.35647,
        "lat": 28.21816,
        "elevationM": 1574.3
      },
      {
        "chainageM": 32314,
        "lon": 85.35557,
        "lat": 28.21707,
        "elevationM": 1561.1
      },
      {
        "chainageM": 32459,
        "lon": 85.35497,
        "lat": 28.21598,
        "elevationM": 1558.2
      },
      {
        "chainageM": 32591,
        "lon": 85.35468,
        "lat": 28.21489,
        "elevationM": 1554.7
      },
      {
        "chainageM": 32723,
        "lon": 85.355,
        "lat": 28.21381,
        "elevationM": 1552.4
      },
      {
        "chainageM": 32856,
        "lon": 85.35471,
        "lat": 28.21273,
        "elevationM": 1548.3
      },
      {
        "chainageM": 32988,
        "lon": 85.35443,
        "lat": 28.21164,
        "elevationM": 1546.4
      },
      {
        "chainageM": 33121,
        "lon": 85.35414,
        "lat": 28.21055,
        "elevationM": 1542.7
      },
      {
        "chainageM": 33241,
        "lon": 85.35415,
        "lat": 28.20947,
        "elevationM": 1541.1
      },
      {
        "chainageM": 33373,
        "lon": 85.35448,
        "lat": 28.20839,
        "elevationM": 1539.9
      },
      {
        "chainageM": 33506,
        "lon": 85.3548,
        "lat": 28.20731,
        "elevationM": 1536.1
      },
      {
        "chainageM": 33626,
        "lon": 85.35481,
        "lat": 28.20623,
        "elevationM": 1534.7
      },
      {
        "chainageM": 33770,
        "lon": 85.35422,
        "lat": 28.20514,
        "elevationM": 1530.3
      },
      {
        "chainageM": 33915,
        "lon": 85.35363,
        "lat": 28.20405,
        "elevationM": 1526.4
      },
      {
        "chainageM": 34060,
        "lon": 85.35303,
        "lat": 28.20296,
        "elevationM": 1526.2
      },
      {
        "chainageM": 34193,
        "lon": 85.35274,
        "lat": 28.20187,
        "elevationM": 1522.2
      },
      {
        "chainageM": 34313,
        "lon": 85.35276,
        "lat": 28.20079,
        "elevationM": 1523.5
      },
      {
        "chainageM": 34445,
        "lon": 85.35247,
        "lat": 28.1997,
        "elevationM": 1514.7
      },
      {
        "chainageM": 34577,
        "lon": 85.35218,
        "lat": 28.19862,
        "elevationM": 1508
      },
      {
        "chainageM": 34735,
        "lon": 85.35128,
        "lat": 28.19752,
        "elevationM": 1504.4
      },
      {
        "chainageM": 34892,
        "lon": 85.35038,
        "lat": 28.19643,
        "elevationM": 1496.7
      },
      {
        "chainageM": 35024,
        "lon": 85.35009,
        "lat": 28.19534,
        "elevationM": 1495.1
      },
      {
        "chainageM": 35157,
        "lon": 85.3498,
        "lat": 28.19426,
        "elevationM": 1493.6
      },
      {
        "chainageM": 35302,
        "lon": 85.34921,
        "lat": 28.19317,
        "elevationM": 1488.9
      },
      {
        "chainageM": 35434,
        "lon": 85.34892,
        "lat": 28.19208,
        "elevationM": 1484
      },
      {
        "chainageM": 35579,
        "lon": 85.34832,
        "lat": 28.19099,
        "elevationM": 1482.6
      },
      {
        "chainageM": 35724,
        "lon": 85.34773,
        "lat": 28.1899,
        "elevationM": 1481
      },
      {
        "chainageM": 35893,
        "lon": 85.34652,
        "lat": 28.1888,
        "elevationM": 1477.6
      },
      {
        "chainageM": 36038,
        "lon": 85.34593,
        "lat": 28.18771,
        "elevationM": 1475.5
      },
      {
        "chainageM": 36158,
        "lon": 85.34595,
        "lat": 28.18663,
        "elevationM": 1473.2
      },
      {
        "chainageM": 36316,
        "lon": 85.34505,
        "lat": 28.18553,
        "elevationM": 1467.4
      },
      {
        "chainageM": 36473,
        "lon": 85.34415,
        "lat": 28.18444,
        "elevationM": 1465.5
      },
      {
        "chainageM": 36618,
        "lon": 85.34355,
        "lat": 28.18335,
        "elevationM": 1466.3
      },
      {
        "chainageM": 36763,
        "lon": 85.34296,
        "lat": 28.18226,
        "elevationM": 1467.9
      },
      {
        "chainageM": 36907,
        "lon": 85.34236,
        "lat": 28.18117,
        "elevationM": 1464.2
      },
      {
        "chainageM": 37027,
        "lon": 85.34238,
        "lat": 28.18009,
        "elevationM": 1463.6
      },
      {
        "chainageM": 37160,
        "lon": 85.3427,
        "lat": 28.17901,
        "elevationM": 1474.1
      },
      {
        "chainageM": 37280,
        "lon": 85.34272,
        "lat": 28.17793,
        "elevationM": 1465.8
      },
      {
        "chainageM": 37400,
        "lon": 85.34274,
        "lat": 28.17684,
        "elevationM": 1456.3
      },
      {
        "chainageM": 37532,
        "lon": 85.34245,
        "lat": 28.17576,
        "elevationM": 1445.9
      },
      {
        "chainageM": 37665,
        "lon": 85.34216,
        "lat": 28.17467,
        "elevationM": 1431.7
      },
      {
        "chainageM": 37797,
        "lon": 85.34248,
        "lat": 28.17359,
        "elevationM": 1443.6
      },
      {
        "chainageM": 37942,
        "lon": 85.34189,
        "lat": 28.1725,
        "elevationM": 1446.6
      },
      {
        "chainageM": 38062,
        "lon": 85.3419,
        "lat": 28.17142,
        "elevationM": 1437.8
      },
      {
        "chainageM": 38182,
        "lon": 85.34192,
        "lat": 28.17033,
        "elevationM": 1444.8
      },
      {
        "chainageM": 38327,
        "lon": 85.34255,
        "lat": 28.16926,
        "elevationM": 1450.6
      },
      {
        "chainageM": 38447,
        "lon": 85.34256,
        "lat": 28.16818,
        "elevationM": 1444
      },
      {
        "chainageM": 38604,
        "lon": 85.34289,
        "lat": 28.1671,
        "elevationM": 1442.5
      },
      {
        "chainageM": 38737,
        "lon": 85.3426,
        "lat": 28.16601,
        "elevationM": 1436.6
      },
      {
        "chainageM": 38881,
        "lon": 85.342,
        "lat": 28.16492,
        "elevationM": 1428.4
      },
      {
        "chainageM": 39026,
        "lon": 85.34079,
        "lat": 28.16436,
        "elevationM": 1418.8
      },
      {
        "chainageM": 39171,
        "lon": 85.33958,
        "lat": 28.16381,
        "elevationM": 1417.9
      },
      {
        "chainageM": 39328,
        "lon": 85.33837,
        "lat": 28.16298,
        "elevationM": 1417
      },
      {
        "chainageM": 39486,
        "lon": 85.33747,
        "lat": 28.16189,
        "elevationM": 1418.6
      },
      {
        "chainageM": 39606,
        "lon": 85.33748,
        "lat": 28.1608,
        "elevationM": 1405.8
      },
      {
        "chainageM": 39751,
        "lon": 85.33658,
        "lat": 28.15998,
        "elevationM": 1408.6
      },
      {
        "chainageM": 39908,
        "lon": 85.33537,
        "lat": 28.15915,
        "elevationM": 1402.1
      },
      {
        "chainageM": 40053,
        "lon": 85.33416,
        "lat": 28.1586,
        "elevationM": 1398.3
      },
      {
        "chainageM": 40198,
        "lon": 85.33295,
        "lat": 28.15804,
        "elevationM": 1396.2
      },
      {
        "chainageM": 40342,
        "lon": 85.33204,
        "lat": 28.15722,
        "elevationM": 1389.7
      },
      {
        "chainageM": 40500,
        "lon": 85.33083,
        "lat": 28.15639,
        "elevationM": 1387.9
      },
      {
        "chainageM": 40657,
        "lon": 85.32962,
        "lat": 28.15556,
        "elevationM": 1384.2
      },
      {
        "chainageM": 40814,
        "lon": 85.32872,
        "lat": 28.15447,
        "elevationM": 1385.5
      },
      {
        "chainageM": 40972,
        "lon": 85.32751,
        "lat": 28.15364,
        "elevationM": 1379.1
      },
      {
        "chainageM": 41129,
        "lon": 85.32662,
        "lat": 28.15255,
        "elevationM": 1376.3
      },
      {
        "chainageM": 41286,
        "lon": 85.32541,
        "lat": 28.15172,
        "elevationM": 1368.8
      },
      {
        "chainageM": 41431,
        "lon": 85.32419,
        "lat": 28.15117,
        "elevationM": 1365.4
      },
      {
        "chainageM": 41576,
        "lon": 85.32298,
        "lat": 28.15061,
        "elevationM": 1365.1
      },
      {
        "chainageM": 41721,
        "lon": 85.32177,
        "lat": 28.15005,
        "elevationM": 1364.6
      },
      {
        "chainageM": 41878,
        "lon": 85.32056,
        "lat": 28.14923,
        "elevationM": 1357.3
      },
      {
        "chainageM": 42035,
        "lon": 85.31935,
        "lat": 28.1484,
        "elevationM": 1359.7
      },
      {
        "chainageM": 42168,
        "lon": 85.31813,
        "lat": 28.14811,
        "elevationM": 1354.2
      },
      {
        "chainageM": 42337,
        "lon": 85.31693,
        "lat": 28.14702,
        "elevationM": 1357
      },
      {
        "chainageM": 42482,
        "lon": 85.31571,
        "lat": 28.14646,
        "elevationM": 1357
      },
      {
        "chainageM": 42639,
        "lon": 85.3145,
        "lat": 28.14563,
        "elevationM": 1342.2
      },
      {
        "chainageM": 42809,
        "lon": 85.3133,
        "lat": 28.14453,
        "elevationM": 1344.9
      },
      {
        "chainageM": 42966,
        "lon": 85.3124,
        "lat": 28.14344,
        "elevationM": 1358.7
      },
      {
        "chainageM": 43099,
        "lon": 85.31211,
        "lat": 28.14235,
        "elevationM": 1358.4
      },
      {
        "chainageM": 43244,
        "lon": 85.31089,
        "lat": 28.14234,
        "elevationM": 1336.9
      },
      {
        "chainageM": 43376,
        "lon": 85.30966,
        "lat": 28.14259,
        "elevationM": 1343
      },
      {
        "chainageM": 43546,
        "lon": 85.30846,
        "lat": 28.1415,
        "elevationM": 1331.3
      },
      {
        "chainageM": 43716,
        "lon": 85.30726,
        "lat": 28.1404,
        "elevationM": 1331.4
      },
      {
        "chainageM": 43885,
        "lon": 85.30605,
        "lat": 28.1393,
        "elevationM": 1324.1
      },
      {
        "chainageM": 44055,
        "lon": 85.30485,
        "lat": 28.1382,
        "elevationM": 1341.6
      },
      {
        "chainageM": 44187,
        "lon": 85.30456,
        "lat": 28.13712,
        "elevationM": 1339
      },
      {
        "chainageM": 44332,
        "lon": 85.30396,
        "lat": 28.13603,
        "elevationM": 1326.1
      },
      {
        "chainageM": 44447,
        "lon": 85.30337,
        "lat": 28.13521,
        "elevationM": 1323
      }
    ],
    "storyFloodWindow": {
      "start": 0.195,
      "end": 0.39
    }
  },
  "witnessAnchors": [
    {
      "id": "rasuwagadhi-geoconfirmed",
      "title": "RASUWAGADHI · SOURCE GEOCONFIRMED",
      "details": [
        "28.279942 N · 85.377725 E",
        "WITNESS VIDEO · OPEN ORIGINAL"
      ],
      "lat": 28.279942,
      "lon": 85.377725,
      "sourceUrl": "https://x.com/Indowatchosint/status/2092640554568007958",
      "provenance": "Published as GeoConfirmed in the linked IndoWatchOSINT post; original video credited there.",
      "elevationM": 1836.4
    }
  ],
  "fieldReports": [
    {
      "label": "Rasuwagadhi witness video",
      "status": "SOURCE GEOCONFIRMED · WORLD-PINNED",
      "url": "https://x.com/Indowatchosint/status/2092640554568007958"
    },
    {
      "label": "Bhote Koshi valley footage · Nirmal Prasai",
      "status": "SOURCE CREDITED · LOCATION UNRESOLVED",
      "url": "https://x.com/GlobalUpdates24/status/2092602195812470980"
    },
    {
      "label": "Flood footage · Surajit",
      "status": "SOURCE CREDITED · LOCATION UNRESOLVED",
      "url": "https://x.com/BNODesk/status/2092568283098575057"
    },
    {
      "label": "Compilation and casualty claims",
      "status": "REFERENCE ONLY · CLAIMS UNVERIFIED",
      "url": "https://x.com/Emeka2026/status/2093196357242662947"
    }
  ],
  "viewpoints": {
    "corridor": {
      "lat": 28.207,
      "lon": 85.3548,
      "targetElevationM": 1536,
      "rangeM": 8600,
      "headingDeg": 344,
      "pitchDeg": -39
    },
    "witness": {
      "lat": 28.2775,
      "lon": 85.374,
      "targetElevationM": 1795,
      "rangeM": 1700,
      "headingDeg": 0,
      "pitchDeg": -60,
      "imagery": "before"
    }
  },
  "evidenceSpine": [
    {
      "id": "immediate-collapse-viewpoint",
      "sequence": 1,
      "title": "Immediate collapse viewpoint",
      "shortTitle": "Collapse viewpoint",
      "summary": "Geolocated viewpoint toward the upper-valley collapse zone.",
      "phase": "initiation",
      "lat": 28.3632333,
      "lon": 85.4423639,
      "fallbackElevationM": 2850,
      "imageryCoverage": "outside",
      "trigger": {
        "mode": "phase",
        "storyProgress": 0
      },
      "timing": {
        "capturedAt": null,
        "note": "capture time unverified"
      },
      "confidence": {
        "location": "viewpoint geolocated",
        "time": "unverified"
      },
      "media": {
        "sourceUrl": "https://www.youtube.com/watch?v=DbqRexFxv3k",
        "posterUrl": "https://i.ytimg.com/vi/DbqRexFxv3k/hqdefault.jpg",
        "platform": "YouTube",
        "publisher": "YouTube source",
        "width": 240,
        "height": 422,
        "orientation": "portrait",
        "fit": "contain",
        "clipInSec": 0,
        "clipOutSec": 8.6,
        "rightsStatus": "Linked original source; media is not redistributed."
      },
      "provenance": {
        "via": "GeoGeorgeShadrach public geolocation map",
        "viaUrl": "https://x.com/geogeorgeology/status/2093632283442053371",
        "rights": "third-party link only; media not redistributed"
      }
    },
    {
      "id": "debris-dammed-lake",
      "sequence": 2,
      "title": "Debris-dammed lake",
      "shortTitle": "Dammed lake",
      "summary": "Geolocated observation of impoundment above the border corridor.",
      "phase": "damming",
      "lat": 28.3346111,
      "lon": 85.4861389,
      "fallbackElevationM": 2750,
      "imageryCoverage": "outside",
      "trigger": {
        "mode": "phase",
        "storyProgress": 0.065
      },
      "timing": {
        "capturedAt": null,
        "note": "capture time unverified"
      },
      "confidence": {
        "location": "geolocated",
        "time": "unverified"
      },
      "media": {
        "sourceUrl": "https://www.youtube.com/watch?v=HTwd724Hs2g",
        "posterUrl": "https://i.ytimg.com/vi/HTwd724Hs2g/hqdefault.jpg",
        "platform": "YouTube",
        "publisher": "YouTube source",
        "width": 480,
        "height": 360,
        "orientation": "landscape",
        "fit": "cover",
        "rightsStatus": "Linked original source; media is not redistributed."
      },
      "provenance": {
        "via": "GeoGeorgeShadrach public geolocation map",
        "viaUrl": "https://x.com/geogeorgeology/status/2093632283442053371",
        "rights": "third-party link only; media not redistributed"
      }
    },
    {
      "id": "second-landslide",
      "sequence": 3,
      "title": "Second landslide",
      "shortTitle": "Second landslide",
      "summary": "A short source-linked excerpt of the second upper-valley landslide.",
      "phase": "secondary failure",
      "lat": 28.3379706,
      "lon": 85.4688823,
      "fallbackElevationM": 2750,
      "imageryCoverage": "outside",
      "trigger": {
        "mode": "phase",
        "storyProgress": 0.13
      },
      "timing": {
        "capturedAt": null,
        "note": "capture time unverified"
      },
      "confidence": {
        "location": "geolocated",
        "time": "unverified"
      },
      "media": {
        "sourceUrl": "https://www.youtube.com/watch?v=hfCz1z0u4pk",
        "platform": "YouTube",
        "publisher": "YouTube source",
        "width": 240,
        "height": 426,
        "orientation": "portrait",
        "fit": "contain",
        "clipInSec": 0,
        "clipOutSec": 9.3,
        "rightsStatus": "Linked original source; media is not redistributed."
      },
      "provenance": {
        "via": "GeoGeorgeShadrach public geolocation map",
        "viaUrl": "https://x.com/geogeorgeology/status/2093632283442053371",
        "rights": "third-party link only; media not redistributed"
      }
    },
    {
      "id": "gyirong-border-gate",
      "sequence": 4,
      "title": "Gyirong border gate",
      "shortTitle": "Border gate",
      "summary": "Public footage geolocated at the Nepal-China border crossing.",
      "phase": "border arrival",
      "lat": 28.2808338,
      "lon": 85.3780248,
      "fallbackElevationM": 1818,
      "imageryCoverage": "within",
      "trigger": {
        "mode": "phase",
        "storyProgress": 0.195
      },
      "timing": {
        "capturedAt": null,
        "note": "capture time unverified"
      },
      "confidence": {
        "location": "geolocated",
        "time": "unverified"
      },
      "media": {
        "sourceUrl": "https://www.youtube.com/watch?v=qlE51Eu0thk",
        "posterUrl": "https://i.ytimg.com/vi/qlE51Eu0thk/hqdefault.jpg",
        "platform": "YouTube",
        "publisher": "YouTube source",
        "width": 480,
        "height": 360,
        "orientation": "landscape",
        "fit": "cover",
        "clipInSec": 26,
        "rightsStatus": "Linked original source; media is not redistributed."
      },
      "provenance": {
        "via": "GeoGeorgeShadrach public geolocation map; independently consistent with the linked GeoConfirmed witness",
        "viaUrl": "https://x.com/geogeorgeology/status/2093632283442053371",
        "rights": "third-party link only; media not redistributed"
      }
    },
    {
      "id": "timure-cluster",
      "sequence": 5,
      "title": "Timure evidence cluster",
      "shortTitle": "Timure",
      "summary": "Five geolocated public viewpoints document the flood passage.",
      "phase": "propagation",
      "lat": 28.2519361,
      "lon": 85.3665833,
      "fallbackElevationM": 1689,
      "imageryCoverage": "within",
      "trigger": {
        "mode": "phase",
        "storyProgress": 0.26
      },
      "timing": {
        "capturedAt": null,
        "note": "capture time unverified"
      },
      "confidence": {
        "location": "cluster",
        "time": "unverified"
      },
      "media": {
        "sourceUrl": "https://www.youtube.com/watch?v=gb8cGELvskA",
        "posterUrl": "https://i.ytimg.com/vi/gb8cGELvskA/hqdefault.jpg",
        "platform": "YouTube",
        "publisher": "YouTube source",
        "width": 240,
        "height": 426,
        "orientation": "portrait",
        "fit": "cover",
        "clipInSec": 0,
        "clipOutSec": 10.1,
        "rightsStatus": "Linked original source; media is not redistributed."
      },
      "provenance": {
        "via": "GeoGeorgeShadrach public geolocation map",
        "viaUrl": "https://x.com/geogeorgeology/status/2093632283442053371",
        "rights": "third-party link only; media not redistributed"
      },
      "corroboration": {
        "kind": "multi-source geolocation cluster",
        "sourceCount": 5,
        "displayedSourceCount": 1,
        "note": "Five distinct Timure placements are recorded in the public source map; this card opens one representative source."
      }
    },
    {
      "id": "syabru-besi",
      "sequence": 6,
      "title": "Syabru Besi",
      "shortTitle": "Syabru Besi",
      "summary": "A Facebook-sourced downstream viewpoint along the reconstructed corridor.",
      "phase": "downstream passage",
      "lat": 28.1602583333333,
      "lon": 85.3325666666667,
      "fallbackElevationM": 1417,
      "imageryCoverage": "within",
      "trigger": {
        "mode": "phase",
        "storyProgress": 0.325
      },
      "timing": {
        "capturedAt": null,
        "note": "capture time unverified"
      },
      "confidence": {
        "location": "viewpoint geolocated",
        "time": "unverified"
      },
      "media": {
        "sourceUrl": "https://www.facebook.com/reel/1571491657757829",
        "platform": "Facebook",
        "publisher": "Facebook source",
        "width": 240,
        "height": 426,
        "orientation": "portrait",
        "fit": "contain",
        "clipInSec": 0,
        "clipOutSec": 10,
        "rightsStatus": "Linked original source; media is not redistributed."
      },
      "provenance": {
        "via": "GeoGeorgeShadrach public geolocation map, record 19",
        "viaUrl": "https://x.com/geogeorgeology/status/2093632283442053371",
        "rights": "third-party link only; media not redistributed"
      }
    },
    {
      "id": "dhunche",
      "sequence": 7,
      "title": "Dhunche",
      "shortTitle": "Dhunche",
      "summary": "Flood surge visible from a Dhunche hillside viewpoint.",
      "phase": "downstream passage",
      "lat": 28.1131861111111,
      "lon": 85.2953305555556,
      "fallbackElevationM": 1300,
      "imageryCoverage": "outside",
      "trigger": {
        "mode": "phase",
        "storyProgress": 0.39
      },
      "timing": {
        "capturedAt": null,
        "note": "capture time unverified"
      },
      "confidence": {
        "location": "geolocated",
        "time": "unverified"
      },
      "media": {
        "sourceUrl": "https://www.youtube.com/watch?v=r5OYhYnBX6E",
        "platform": "YouTube",
        "publisher": "YouTube source",
        "width": 240,
        "height": 426,
        "orientation": "portrait",
        "fit": "contain",
        "clipInSec": 0,
        "clipOutSec": 14.43,
        "rightsStatus": "Linked original source; media is not redistributed."
      },
      "provenance": {
        "via": "GeoGeorgeShadrach public geolocation map",
        "viaUrl": "https://x.com/geogeorgeology/status/2093632283442053371",
        "rights": "third-party link only; media not redistributed"
      }
    },
    {
      "id": "mailung-upper-trishuli",
      "sequence": 8,
      "title": "Mailung / Upper Trishuli bridge",
      "shortTitle": "Upper Trishuli",
      "summary": "A bridge-side view of the surge between Dhunche and Mailung Bazzar.",
      "phase": "downstream passage",
      "lat": 28.090925,
      "lon": 85.2322916666667,
      "fallbackElevationM": 950,
      "imageryCoverage": "outside",
      "trigger": {
        "mode": "phase",
        "storyProgress": 0.455
      },
      "timing": {
        "capturedAt": null,
        "note": "capture time unverified"
      },
      "confidence": {
        "location": "geolocated",
        "time": "unverified"
      },
      "media": {
        "sourceUrl": "https://www.facebook.com/watch/?v=1291517609615680",
        "platform": "Facebook",
        "publisher": "Facebook source",
        "width": 240,
        "height": 426,
        "orientation": "portrait",
        "fit": "contain",
        "clipInSec": 0,
        "clipOutSec": 12,
        "rightsStatus": "Linked original source; media is not redistributed."
      },
      "provenance": {
        "via": "GeoGeorgeShadrach public geolocation map",
        "viaUrl": "https://x.com/geogeorgeology/status/2093632283442053371",
        "rights": "third-party link only; media not redistributed"
      }
    },
    {
      "id": "mailung-bazzar",
      "sequence": 9,
      "title": "Mailung Bazzar, Dandaguan",
      "shortTitle": "Mailung",
      "summary": "A wave races along the Mailung Bazzar road corridor.",
      "phase": "downstream passage",
      "lat": 28.0761666666667,
      "lon": 85.2125277777778,
      "fallbackElevationM": 800,
      "imageryCoverage": "outside",
      "trigger": {
        "mode": "phase",
        "storyProgress": 0.52
      },
      "timing": {
        "capturedAt": null,
        "note": "capture time unverified"
      },
      "confidence": {
        "location": "geolocated",
        "time": "unverified"
      },
      "media": {
        "sourceUrl": "https://www.youtube.com/watch?v=TREmjWjppII",
        "embedEndAtSec": 7,
        "platform": "YouTube",
        "publisher": "YouTube source",
        "width": 240,
        "height": 426,
        "orientation": "portrait",
        "fit": "contain",
        "clipInSec": 0,
        "clipOutSec": 10,
        "rightsStatus": "Linked original source; media is not redistributed."
      },
      "provenance": {
        "via": "GeoGeorgeShadrach public geolocation map",
        "viaUrl": "https://x.com/geogeorgeology/status/2093632283442053371",
        "rights": "third-party link only; media not redistributed"
      }
    },
    {
      "id": "dandagaun",
      "sequence": 10,
      "title": "Dandagaun, Rasuwa",
      "shortTitle": "Dandagaun",
      "summary": "A compact excerpt of the Dandagaun slope-collapse sequence.",
      "phase": "downstream passage",
      "lat": 28.0751944444444,
      "lon": 85.2076944444444,
      "fallbackElevationM": 780,
      "imageryCoverage": "outside",
      "trigger": {
        "mode": "phase",
        "storyProgress": 0.585
      },
      "timing": {
        "capturedAt": null,
        "note": "capture time unverified"
      },
      "confidence": {
        "location": "geolocated",
        "time": "unverified"
      },
      "media": {
        "sourceUrl": "https://www.youtube.com/watch?v=neheV9j5SI0",
        "platform": "YouTube",
        "publisher": "YouTube source",
        "width": 240,
        "height": 426,
        "orientation": "portrait",
        "fit": "contain",
        "clipInSec": 0,
        "clipOutSec": 13.37,
        "rightsStatus": "Linked original source; media is not redistributed."
      },
      "provenance": {
        "via": "GeoGeorgeShadrach public geolocation map",
        "viaUrl": "https://x.com/geogeorgeology/status/2093632283442053371",
        "rights": "third-party link only; media not redistributed"
      }
    },
    {
      "id": "dandagaun-viewpoint",
      "sequence": 11,
      "title": "Dandagaun viewpoint restaurant",
      "shortTitle": "Dandagaun viewpoint",
      "summary": "A wide valley view of the flash-flood surge from a restaurant.",
      "phase": "downstream passage",
      "lat": 28.0354,
      "lon": 85.1894361111111,
      "fallbackElevationM": 700,
      "imageryCoverage": "outside",
      "trigger": {
        "mode": "phase",
        "storyProgress": 0.65
      },
      "timing": {
        "capturedAt": null,
        "note": "capture time unverified"
      },
      "confidence": {
        "location": "geolocated",
        "time": "unverified"
      },
      "media": {
        "sourceUrl": "https://www.youtube.com/watch?v=9mE8Zfj_o2I",
        "platform": "YouTube",
        "publisher": "YouTube source",
        "width": 240,
        "height": 426,
        "orientation": "portrait",
        "fit": "contain",
        "clipInSec": 0,
        "clipOutSec": 12,
        "rightsStatus": "Linked original source; media is not redistributed."
      },
      "provenance": {
        "via": "GeoGeorgeShadrach public geolocation map",
        "viaUrl": "https://x.com/geogeorgeology/status/2093632283442053371",
        "rights": "third-party link only; media not redistributed"
      }
    },
    {
      "id": "betrawati-bazaar",
      "sequence": 12,
      "title": "Betrawati Bazaar",
      "shortTitle": "Betrawati",
      "summary": "A landscape view of the Betrawati flood surge.",
      "phase": "downstream consequence",
      "lat": 27.9758992572246,
      "lon": 85.1835331689033,
      "fallbackElevationM": 600,
      "imageryCoverage": "outside",
      "trigger": {
        "mode": "phase",
        "storyProgress": 0.715
      },
      "timing": {
        "capturedAt": null,
        "note": "capture time unverified"
      },
      "confidence": {
        "location": "geolocated",
        "time": "unverified"
      },
      "media": {
        "sourceUrl": "https://www.youtube.com/watch?v=qjApXYPD2Ow",
        "platform": "YouTube",
        "publisher": "YouTube source",
        "width": 426,
        "height": 240,
        "orientation": "landscape",
        "fit": "cover",
        "clipInSec": 0,
        "clipOutSec": 10.44,
        "rightsStatus": "Linked original source; media is not redistributed."
      },
      "provenance": {
        "via": "GeoGeorgeShadrach public geolocation map",
        "viaUrl": "https://x.com/geogeorgeology/status/2093632283442053371",
        "rights": "third-party link only; media not redistributed"
      }
    },
    {
      "id": "bhainse",
      "sequence": 13,
      "title": "Bhainse",
      "shortTitle": "Bhainse",
      "summary": "A source-linked clip placed at Bhainse in the public geolocation map.",
      "phase": "downstream consequence",
      "lat": 27.9623111111111,
      "lon": 85.1739777777778,
      "fallbackElevationM": 500,
      "imageryCoverage": "outside",
      "trigger": {
        "mode": "phase",
        "storyProgress": 0.747
      },
      "timing": {
        "capturedAt": null,
        "note": "capture time unverified"
      },
      "confidence": {
        "location": "geolocated source-map placement",
        "time": "unverified"
      },
      "media": {
        "sourceUrl": "https://www.youtube.com/watch?v=nBbDsvYiUg8",
        "platform": "YouTube",
        "publisher": "YouTube source",
        "width": 240,
        "height": 426,
        "orientation": "portrait",
        "fit": "contain",
        "clipInSec": 0,
        "embedStartAtSec": 14,
        "clipOutSec": 11.11,
        "rightsStatus": "Linked original source; media is not redistributed."
      },
      "provenance": {
        "via": "GeoGeorgeShadrach public geolocation map, record 44 source 1",
        "viaUrl": "https://x.com/geogeorgeology/status/2093632283442053371",
        "rights": "third-party link only; media not redistributed"
      }
    },
    {
      "id": "bidur-trishuli-bridge",
      "sequence": 14,
      "title": "Bidur - Trishuli bridge",
      "shortTitle": "Bidur bridge",
      "summary": "Geolocated downstream consequence well beyond the image comparison.",
      "phase": "consequence",
      "lat": 27.920858,
      "lon": 85.148029,
      "fallbackElevationM": 510,
      "imageryCoverage": "outside",
      "trigger": {
        "mode": "phase",
        "storyProgress": 0.78
      },
      "timing": {
        "capturedAt": null,
        "note": "capture time unverified"
      },
      "confidence": {
        "location": "geolocated",
        "time": "unverified"
      },
      "media": {
        "sourceUrl": "https://www.youtube.com/watch?v=FE5HRRFhDQg",
        "posterUrl": "https://i.ytimg.com/vi/FE5HRRFhDQg/hqdefault.jpg",
        "platform": "YouTube",
        "publisher": "YouTube source",
        "width": 480,
        "height": 360,
        "orientation": "landscape",
        "fit": "cover",
        "rightsStatus": "Linked original source; media is not redistributed."
      },
      "provenance": {
        "via": "GeoGeorgeShadrach public geolocation map",
        "viaUrl": "https://x.com/geogeorgeology/status/2093632283442053371",
        "rights": "third-party link only; media not redistributed"
      }
    },
    {
      "id": "devighat-taadi-khola-bridge",
      "sequence": 15,
      "title": "Devighat / Taadi Khola Bridge",
      "shortTitle": "Devighat bridge",
      "summary": "A downstream river view at the Devighat bridge area.",
      "phase": "downstream consequence",
      "lat": 27.8585278,
      "lon": 85.1090318,
      "fallbackElevationM": 350,
      "imageryCoverage": "outside",
      "trigger": {
        "mode": "phase",
        "storyProgress": 0.845
      },
      "timing": {
        "capturedAt": null,
        "note": "capture time unverified"
      },
      "confidence": {
        "location": "geolocated",
        "time": "unverified"
      },
      "media": {
        "sourceUrl": "https://www.youtube.com/watch?v=nG9um3ksbR4",
        "platform": "YouTube",
        "publisher": "YouTube source",
        "width": 240,
        "height": 426,
        "orientation": "portrait",
        "fit": "contain",
        "clipInSec": 0,
        "clipOutSec": 11.11,
        "rightsStatus": "Linked original source; media is not redistributed."
      },
      "provenance": {
        "via": "GeoGeorgeShadrach public geolocation map",
        "viaUrl": "https://x.com/geogeorgeology/status/2093632283442053371",
        "rights": "third-party link only; media not redistributed"
      }
    },
    {
      "id": "charaudi",
      "sequence": 16,
      "title": "Charaudi",
      "shortTitle": "Charaudi",
      "summary": "Floodwater surges through the Charaudi built area.",
      "phase": "downstream consequence",
      "lat": 27.8032944444444,
      "lon": 84.749375,
      "fallbackElevationM": 300,
      "imageryCoverage": "outside",
      "trigger": {
        "mode": "phase",
        "storyProgress": 0.91
      },
      "timing": {
        "capturedAt": null,
        "note": "capture time unverified"
      },
      "confidence": {
        "location": "geolocated",
        "time": "unverified"
      },
      "media": {
        "sourceUrl": "https://www.youtube.com/watch?v=55SrkQilcO8",
        "platform": "YouTube",
        "publisher": "YouTube source",
        "width": 240,
        "height": 426,
        "orientation": "portrait",
        "fit": "contain",
        "clipInSec": 0,
        "clipOutSec": 10,
        "rightsStatus": "Linked original source; media is not redistributed."
      },
      "provenance": {
        "via": "GeoGeorgeShadrach public geolocation map",
        "viaUrl": "https://x.com/geogeorgeology/status/2093632283442053371",
        "rights": "third-party link only; media not redistributed"
      }
    }
  ]
}
```

---
# ملحق و. مسرد المصطلحات

| المصطلح | المعنى في هذا المستودع |
| --- | --- |
| ADS-B | بث موضع/سرعة الطائرات؛ OpenSky وADSB.lol ومستقبلات محلية |
| AIS | نظام تعريف/تتبع السفن؛ AISstream websocket |
| CCTV | كاميرات مراقبة عامة بمصادر متعددة وHLS/JPEG |
| CelesTrak OMM | عناصر مدارية حديثة بصيغة OMM |
| Conformance | اختبارات تطابق عقد renderer وgolden images |
| Entity record | سجل كيان موحد في src/data |
| GBFS | مواصفة feeds لمشاركة الدراجات/السكوترات |
| GLB | glTF binary: نموذج ثلاثي الأبعاد |
| Golden image | صورة مرجعية لاختبار regression بصري |
| H3 | فهرس مكاني سداسي من Uber |
| HLS | بث فيديو مقسم .m3u8/.ts |
| MCP | Model Context Protocol لربط الأدوات بالوكلاء |
| OMM | Orbit Mean-Elements Message |
| PBF | Protocol Buffer: vector tiles |
| Pinia | مخزن حالة Vue |
| Renderer contract | واجهة rendererOf التي تفصل الطبقات عن Cesium |
| Sprite sheet | صورة شبكية لزوايا/فئات المركبات |
| U16 | شبكة uint16 little-endian لحقل جودة الهواء |
| WOF | Who’s On First: أماكن وأحياء |
| الـstub | خلفية renderer وهمية للاختبار بلا WebGL |

---
**نهاية التقرير الموسّع.**

الملفات الملحقة بحزمة الفحص: `FULL-TREE-WITH-SIZES.txt`، `DIRECTORY-SIZES.tsv`، `coverage.tsv`، `inventory.tsv`، `branches.txt`، `corpus/` (النص الكامل لكل الملفات النصية)، `part-02-media.md`، `part-03-relationships.md`، `image-summary.txt`، `binary-metadata.txt`، `asset-references.txt`، `relationships.txt`.
