# مساعد Phi للبرمجة في Visual Studio Code

أنشئ مشاركًا في Copilot Chat ينشئ تعليمات برمجية من نص أو صورة مخطط بياني. يُعد Microsoft Foundry Models الموفر الافتراضي، بينما يُعد Microsoft Foundry Local موفرًا اختياريًا يعمل على الجهاز.

كان هذا المثال يستخدم GitHub Models سابقًا، وقد أُوقفت الخدمة في يوليو 2026.

## المتطلبات الأساسية

ثبّت Node.js 22 LTS وnpm وVisual Studio Code 1.102 أو إصدارًا أحدث، مع توفر حق الوصول إلى GitHub Copilot Chat. تتطلب حزم SDK المثبتة بإصدارات محددة Node.js 22، بما في ذلك في مضيف الملحق. يستخدم الأمر `/help` نموذج Copilot، بينما يستخدم الأمران `/gen` و`/image` موفر Foundry الذي تختاره.

للاستدلال السحابي، تحتاج إلى اشتراك Azure ومورد ومشروع في Foundry وعمليات نشر متوافقة لنماذج النص والرؤية وAzure CLI وحق الوصول **Cognitive Services OpenAI User** إلى المورد. اتبع [دليل إعداد Foundry المشترك](../../../../README-foundry.md) للاطلاع على تعليمات النشر وRBAC والمصادقة باستخدام Entra ID وتعيينات النماذج والتثبيت المحلي والأجهزة وCodespaces.

## التهيئة والتشغيل

1. في نافذة طرفية، افتح هذا المجلد من نسختك المحلية من المستودع:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. عدّل `.env` باستخدام نقطة نهاية المورد وأسماء عمليات النشر. احتفظ بـ `MODEL_PROVIDER=foundry` و`FOUNDRY_AUTH=entra`. سجّل الدخول باستخدام `az login` في هذه البيئة. يقرأ مصحح الأخطاء `.env`؛ ولا تُخزّن المفاتيح في إعدادات VS Code. لا تتطلب نقطة نهاية v1 إعداد إصدار API مؤرخًا.
3. افتح هذا المجلد في VS Code. شغّل `npm run compile`، ثم اضغط على **F5** لبدء Extension Development Host.
4. في النافذة الجديدة، افتح Copilot Chat وجرّب `@phicoding /help` و`@phicoding /gen Write a Python sorting function` و`@phicoding /image https://YOUR-HOST/chart.png`. استخدم عنوان URL يمكن الوصول إليه لصورة PNG أو JPG تحتوي على بيانات تجريبية غير حساسة.

للمصادقة بالمفتاح، وعند الحاجة فقط، اضبط `FOUNDRY_AUTH=api-key` و`FOUNDRY_API_KEY` صراحةً في `.env` المستثنى من التتبع. لا تُدرج الملف مطلقًا في أي التزام.

## استخدام Foundry Local

ثبّت واجهة سطر الأوامر وافحص الكتالوج كما هو موضح في [دليل الإعداد المحلي](../../../../README-foundry.md#set-up-local-inference). شغّل `foundry server start` و`foundry model load phi-4-mini` و`foundry server status` و`foundry model list --loaded --verbose`. حدّث `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

استبدل `PORT` ومعرّف النموذج بالقيم الواردة في مخرجات واجهة سطر الأوامر، ثم أعد تشغيل Extension Development Host. يدعم Phi-4-mini النص فقط. بالنسبة إلى `/image`، حمّل نموذجًا تؤكد مخرجات `foundry model info` الخاصة به دعم الرؤية، مثل `qwen3.5-9b` حيثما كان متاحًا، واضبط `FOUNDRY_LOCAL_VISION_MODEL` على معرّفه الكامل بعد التحميل. في غياب ذلك، يُبلغ الأمر عن إعداد مفقود بدلًا من إرسال الصور إلى نموذج نصي أو إلى السحابة.

## التحقق من المثال

```powershell
npm run test:unit
npm run lint
npm run package
```

تختبر اختبارات الوحدة المصنع ومعالجات الأوامر الثلاثة جميعها باستخدام نقطة نهاية HTTP محلية وهمية وواجهة API وهمية لـ VS Code. وهي لا تثبت إجراء استدلال فعلي على نموذج أو وجود جلسة Copilot فعلية. شغّل الأوامر الثلاثة المذكورة أعلاه يدويًا على عمليات النشر والنماذج المحلية لديك للتحقق من المخرجات المُنشأة. يُرجع `/gen` و`/image` تعليمات برمجية؛ ولا ينفذان الدوال المُنشأة.

[مطلوب لقطة شاشة: تكوين Foundry باستخدام مصادقة Entra ومخرجات /gen.]

[مطلوب لقطة شاشة: تكوين نموذج الرؤية Foundry Local ومخرجات /image.]

## التنفيذ والمراجع

يحتفظ [extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) بالأوامر والمطالبات. يجمع [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) اختيار الموفر وبيانات الاعتماد وأسماء النماذج في موضع واحد. أُزيلت إعدادات الرموز المميزة القديمة.

راجع [دليل الترحيل إلى OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) و[مرجع المصادقة للإصدار v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) و[مرجع واجهة سطر أوامر Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) و[واجهة VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**: أُعدّت هذه الترجمة بمساعدة الذكاء الاصطناعي. يُرجع إلى النص الإنجليزي الأصلي عند الاختلاف.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->