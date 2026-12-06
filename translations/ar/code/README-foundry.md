# تشغيل أمثلة Phi المُرحّلة باستخدام Microsoft Foundry

تستخدم هذه الأمثلة OpenAI SDK مع Microsoft Foundry Models افتراضيًا، أو Microsoft Foundry Local على جهازك. كانت مجموعة الأمثلة هذه تستخدم GitHub Models سابقًا، وقد أُوقفت الخدمة في يوليو 2026.

## إعداد الاستدلال السحابي

1. استخدم اشتراك Azure وأنشئ موردًا ومشروعًا في [Microsoft Foundry](https://ai.azure.com). اتبع [نشر نماذج Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) لنشر نموذج محادثة. انشر أيضًا نموذجًا يدعم الصور لأمثلة الرؤية.
2. اطلب من مسؤول المورد منح هويتك **Cognitive Services OpenAI User** على المورد لنقطة نهاية OpenAI v1، كما هو موضح في [المتطلبات الأساسية للإصدار v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). لا يكفي الوصول إلى المشروع وحده لإجراء الاستدلال على مستوى المورد.
3. ثبّت [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) وسجّل الدخول باستخدام `az login`. حدد الاشتراك الذي يحتوي على المورد باستخدام `az account set --subscription <subscription-id>`.
4. انسخ نقطة نهاية المورد المتوافقة مع OpenAI من تفاصيل عملية النشر الخاصة به. استخدم `https://<resource>.openai.azure.com/openai/v1/` أو `https://<resource>.services.ai.azure.com/openai/v1/`، وليس عنوان URL للمشروع أو نقطة نهاية استدلال قديمة.
5. في النافذة الطرفية التي ستبدأ منها خادم دفتر الملاحظات أو VS Code، اضبط المتغيرات التالية. استبدل العناصر النائبة بأسماء المورد وعمليات النشر لديك.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

في bash، استخدم `export NAME="value"` للمتغيرات نفسها. تستخدم الأدوات المساعدة `DefaultAzureCredential` وموفر رموز مميزة يجددها باستخدام `https://ai.azure.com/.default`. تتضمن [واجهة API للإصدار v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) إصدارها في عنوان URL، لذا لا يلزم استخدام معلمة استعلام `api-version` مؤرخة.

إذا كانت بيئتك تتطلب مفتاحًا، فاضبط `FOUNDRY_AUTH=api-key` صراحةً ووفّر `FOUNDRY_API_KEY` عبر بيئة العملية أو مخزن أسرار. لا يحل وجود مفتاح تلقائيًا محل Entra ID. لا تضع المفاتيح في إعدادات VS Code أو دفاتر الملاحظات أو خلايا المخرجات أو نظام التحكم بالمصادر. يحتوي [قالب البيئة](../../../code/.env.sample) على عناصر نائبة فقط؛ وتقرأ Python متغيرات العملية، ولا تقرأ ملفات `.env` تلقائيًا.

## اختيار النموذج المكافئ

أسماء عمليات النشر هي أسماء تختارها، وليست معرّفات الكتالوج. يختلف التوفر وأنواع عمليات النشر حسب المنطقة؛ تحقق من أن عملية النشر التي اخترتها تتيح واجهة v1 Chat Completions API قبل تشغيل أي مثال.

| النموذج السابق | عملية النشر السحابية المطلوب تكوينها | الخيار المحلي |
|---|---|---|
| `Phi-3.5-mini-instruct` | عملية نشر لـ `Phi-4-mini-instruct`، أو نموذج محادثة نصي مكافئ ومدعوم | الاسم المستعار لـ `phi-4-mini` |
| `Phi-3.5-vision-instruct` | عملية نشر لـ `Phi-4-multimodal-instruct`، أو نموذج مكافئ ومدعوم يقبل الصور كمدخلات | نموذج رؤية مُكوّن صراحةً، مثل `qwen3.5-9b` إذا كان مُدرجًا على أنه يدعم الرؤية |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | عملية نشر لنموذج الاستدلال المقابل | نموذج استدلال من الكتالوج؛ يُعد `phi-4-mini` نموذجًا أساسيًا لاتباع التعليمات فقط، وليس بديلًا مكافئًا للاستدلال |

يوثق [كتالوج نماذج Microsoft](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) إمكانات إدخال Phi. لا يمكن للنماذج النصية فقط أن تحل محل نماذج الرؤية. لا يحتوي مثال Copilot على أدوات لاستدعاء الدوال: يرسل `/gen` و`/image` طلبات محادثة، بينما يواصل `/help` استخدام واجهة نموذج اللغة لـ VS Code Copilot.

> [!IMPORTANT]
> تحقق من [جدول إيقاف النماذج](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) قبل تجهيز ورشة عمل. وفقًا للتحقق في 4 ديسمبر 2026، من المقرر إيقاف عروض Phi-4 السحابية المدرجة في 17 يناير 2027. تصف هذه التعيينات الإمكانات الحالية، ولا تضمن التوفر إلى أجل غير مسمى. لا يُعد بديل Managed Compute المقترح نقطة نهاية بديلة جاهزة من نوع resource-v1 لهذا المصنع. اختر عملية نشر سحابية متاحة ومتوافقة أو استخدم Foundry Local، وأعد التحقق من إمكانات النموذج قبل ورشة العمل.

<a id="set-up-local-inference"></a>

## إعداد الاستدلال المحلي

اتبع [مرجع واجهة سطر أوامر Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). في Windows، ثبّت باستخدام `winget install Microsoft.FoundryLocal`، ثم أعد فتح النافذة الطرفية. في macOS على أجهزة Apple Silicon، استخدم `brew tap microsoft/foundrylocal` متبوعًا بـ `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

بدلًا من ذلك، ينزّل `foundry run phi-4-mini` محادثة تفاعلية ويبدأها. تستخدم واجهة سطر الأوامر الحالية `foundry model load` للاستدلال عبر الخادم؛ ولا يوجد أمر `foundry model run`. انسخ عنوان URL العام لواجهة API ومعرّف النموذج الكامل بعد التحميل، بما في ذلك أي لاحقة إصدار، بدلًا من تمرير الاسم المستعار إلى OpenAI SDK.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

يجب أن تكون نقطة النهاية عنوان HTTP للاسترجاع المحلي. تستخدم الطلبات المحلية مفتاح SDK وهميًا ولا ترسل بيانات اعتماد سحابية أو تنتقل تلقائيًا إلى السحابة دون إشعار. لا يلزم اشتراك Azure للاستدلال على نموذج محلي.

بالنسبة إلى `/image` أو دفتر ملاحظات للرؤية، افحص `foundry model info qwen3.5-9b` أولًا. إذا أفاد الكتالوج بدعم الرؤية وكانت أجهزتك قادرة على تحميل النموذج، فشغّل `foundry model load qwen3.5-9b` واضبط `FOUNDRY_LOCAL_VISION_MODEL` على معرّفه الكامل بعد التحميل. في غياب هذا المتغير، تفشل طلبات الصور مع ظهور خطأ في التكوين. لا يُعد نموذج Phi النصي فقط بديلًا لفهم الصور.

### الأجهزة

استخدم جهازًا مدعومًا يعمل بنظام Windows بمعمارية x64 أو Arm64، أو بنظام macOS على Apple Silicon. لا يتطلب إصدار CPU المتوافق وحدة GPU أو NPU مخصصة؛ راجع [المتطلبات الأساسية لـ Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

لهذه الورشة، خطط لتوفير **ذاكرة RAM للنظام بسعة 16 GB** ومساحة قرص خالية تكفي للنموذج المحدد وبيئة التشغيل. هذه توصية للمثال، وليست حدًا أدنى معتمدًا من الشركة المصنّعة. يسرد الكتالوج الذي جرى فحصه تنزيلًا لإصدار CPU من Phi-4-mini بحجم يقارب 4.8 GB، وتنزيلًا لإصدار CUDA من Qwen3.5-9B بحجم يقارب 7 GB. لإجراء اختبار أولي أصغر للنص فقط، يبلغ حجم إصدار `qwen2.5-0.5b-instruct-generic-cpu:4` نحو 822 MB ويتجنب الاعتماد على برامج تشغيل GPU؛ لكنه ليس مكافئًا لـ Phi أو لجودة نماذج الاستدلال. لا يمثل حجم التنزيل الحد الأقصى لاستهلاك RAM أو VRAM؛ إذ يضيف طول السياق ومدخلات الصور وموفر التنفيذ استهلاكًا إضافيًا. لا تحدد الصفحات الرسمية حدًا أدنى موحدًا لكل نموذج؛ افحص `foundry model info <alias>` وتحقق من تحميل النموذج على الأجهزة المستهدفة.

تم تحميل إصدار CUDA من Qwen3.5-9B على جهاز التحقق، لكن الاستدلال فشل بسبب خطأ cuDNN Flash Attention. وأرجع البديل الأصغر `qwen3.5-0.8b-generic-cpu:3`، الذي يبلغ حجمه نحو 1 GB، نصًا لكنه أفاد بعدم تقديم صورة، سواء عند استخدام بيانات صورة مضمنة أو طلب عنوان URL للصورة من الملحق. لم يجتز أي من مساري الرؤية الاختبار على بيئة تشغيل Foundry Local المثبتة. استخدم عملية نشر سحابية تم التحقق من قدرتها على معالجة الصور لشرح الرؤية إلى أن تتحقق من فهم الصور محليًا على بيئة التشغيل المستهدفة. لا يثبت نجاح تحميل النموذج أو تلقي استجابة HTTP 200 أن النموذج يفهم الصور.

## تشغيل دفاتر ملاحظات Python

من المجلد الجذر للمستودع، أنشئ بيئة افتراضية باستخدام Python 3.12 أو إصدار أحدث، ثم ثبّت تبعيات الاستدلال المثبتة بإصدارات محددة:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

في macOS أو Linux، فعّل البيئة باستخدام `source .venv/bin/activate`. اضبط متغيرات الموفر قبل بدء خادم دفتر الملاحظات. افتح دفتر الملاحظات من هذه النسخة المحلية واختر نواة هذه البيئة. يعثر كل دفتر ملاحظات مُرحّل على [foundry_client.py](../../../code/foundry_client.py) انطلاقًا من دليل العمل الحالي، الذي يجب أن يكون داخل النسخة المحلية من المستودع. شغّل الخلايا بالترتيب. تُثبّت خلية إعداد دفتر الملاحظات حزمًا إضافية مثبتة بإصدارات محددة عند الحاجة.

راجع التعليمات البرمجية المُنشأة قبل تنفيذها، وخصوصًا خلية `exec` في العرض التوضيحي للرؤية. لا تعمل هذه الخلية في بيئة معزولة.

لتشغيل اختبارات الانحدار للمصنع وRAG دون اتصال من المجلد الجذر للمستودع:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

تستخدم هذه الاختبارات بدائل وهمية للاستدلال السحابي والبحث. وهي لا تحل محل تجربة عملية لنشر فعلي أو فهرس فعلي.

## Codespaces والتكامل المستمر

توفر حاوية التطوير الخاصة بالمستودع Python، ولكنها لا توفر جميع أدوات تطوير الملحقات. بالنسبة إلى مثال TypeScript، ثبّت Node.js 22 LTS وAzure CLI في بيئة التطوير أولًا. سجّل الدخول باستخدام `az login` داخل Codespaces، واضبط متغيرات نقطة النهاية وعملية النشر غير السرية نفسها. يترتب على الاستدلال السحابي رسوم Azure؛ ولا يوفر Codespaces استدلالًا مجانيًا للنماذج.

يعمل Foundry Local على الجهاز الذي يستضيف الملحق أو نواة دفتر الملاحظات، وليس على جهاز الكمبيوتر الذي يعمل عليه متصفحك. لا توجّه `localhost` في Codespace إلى نموذج يعمل على الكمبيوتر المحمول لديك. استخدم نظام تشغيل محليًا مدعومًا لخيار التشغيل على الجهاز.

لا يتطلب أي سير عمل للأمثلة سرًا للنموذج. لاختبارات السحابة غير المراقبة، استخدم هوية حمل عمل اتحادية مع إعدادات RBAC والبيئة المناسبة؛ ولا تضف رمز وصول شخصيًا. افصل الاختبارات دون اتصال عن الاختبارات الفعلية المدفوعة التي يُختار تشغيلها صراحةً.

## مراجع API الرسمية

| العنصر | المرجع الذي جرى التحقق منه |
|---|---|
| الترحيل إلى OpenAI SDK وحزم Python وJavaScript | [دليل الترحيل](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| نقطة النهاية وإدارة الإصدارات ونطاق الرمز المميز وRBAC | [واجهة OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| أسماء عمليات نشر Phi والاستخدام عبر resource-v1 | [نشر النماذج باستخدام Azure CLI أو Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| دورة حياة العروض السحابية الحالية | [جدول إيقاف النماذج](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential` و`getBearerTokenProvider` وعميل JavaScript | [اللغات المدعومة](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| تثبيت `foundry` وتحميل النماذج والمعرّفات وواجهة API المحلية | [مرجع واجهة سطر الأوامر](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| مصنع عميل Python والاختبارات المحددة | [التنفيذ](../../../code/foundry_client.py)، [الاختبارات](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**: أُعدّت هذه الترجمة بمساعدة الذكاء الاصطناعي. يُرجع إلى النص الإنجليزي الأصلي عند الاختلاف.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->