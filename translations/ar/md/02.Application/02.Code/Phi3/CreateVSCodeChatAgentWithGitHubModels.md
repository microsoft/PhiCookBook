# إنشاء وكيل Copilot Chat في Visual Studio Code باستخدام Phi وMicrosoft Foundry

وسّع Copilot Chat باستخدام `@phicoding`، وهو مشارك ينشئ تعليمات برمجية من مطالبة بلغة طبيعية أو صورة مخطط بياني. استخدم Microsoft Foundry Models للاستدلال السحابي، أو Microsoft Foundry Local للاستدلال على الجهاز.

كان هذا المثال يستخدم GitHub Models سابقًا، وقد أُوقفت الخدمة في يوليو 2026.

## استكشاف الأوامر

| الأمر | السلوك |
|---|---|
| `@phicoding /help` | يقدّم المساعد عبر واجهة نموذج اللغة لـ VS Code Copilot. يتطلب الوصول إلى Copilot. |
| `@phicoding /gen <prompt>` | ينشئ تعليمات برمجية باستخدام نموذج النص المُكوّن. |
| `@phicoding /image <url>` | ينشئ تعليمات برمجية لإعادة إنشاء مخطط بياني باستخدام نموذج يدعم الرؤية وعنوان URL لصورة PNG أو JPG. |

يظل تسجيل المشارك والمطالبات ومعلمات الإنشاء في [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). تُرجع هذه الأوامر نصًا مُنشأً، وليس استدعاءات أدوات قابلة للتنفيذ. راجع التعليمات البرمجية المُنشأة قبل تشغيلها.

## إعداد النماذج

اتبع [دليل إعداد Foundry وتعيينات النماذج](../../../../code/README-foundry.md). تشمل المتطلبات السحابية اشتراك Azure وموردًا ومشروعًا في Foundry وعمليات نشر متوافقة لنماذج النص والصور وحق الوصول **Cognitive Services OpenAI User** إلى المورد لنقطة نهاية OpenAI v1. سجّل الدخول باستخدام `az login`. يُستخدم Entra ID افتراضيًا؛ ويُعد مفتاح API خيارًا احتياطيًا صريحًا.

يقابل نموذج `Phi-3.5-mini-instruct` السابق عملية نشر نصية مثل `Phi-4-mini-instruct`. ويقابل `Phi-3.5-vision-instruct` السابق عملية نشر تدعم الصور مثل `Phi-4-multimodal-instruct`. تحقق من التوفر الإقليمي ودعم نقطة نهاية v1 لعملية النشر التي تختارها؛ فالقيمة المُكوّنة هي اسم عملية النشر، وليست معرّف نموذج مسبوقًا باسم الموفر.

للاستخدام المحلي، ثبّت Foundry Local وافحص الكتالوج الخاص به. ابدأ باستخدام `foundry model load phi-4-mini` للنص. بالنسبة إلى الصور، اختر نموذجًا يعلن صراحةً عن دعمه للرؤية، مثل `qwen3.5-9b` حيثما كان متاحًا. يوضح دليل الإعداد المشترك متطلبات الأجهزة والتنزيل؛ لا تستخدم نموذجًا نصيًا فقط بدلًا من `/image`.

## تشغيل الملحق

1. استنسخ هذا المستودع وافتح [مجلد الملحق](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) في Visual Studio Code.
2. ثبّت Node.js 22 LTS وnpm. في مجلد الملحق، شغّل `npm ci`.
3. انسخ `.env.sample` إلى `.env`. اضبط `FOUNDRY_ENDPOINT` و`FOUNDRY_MODEL_DEPLOYMENT` و`FOUNDRY_VISION_DEPLOYMENT`، أو حدد `MODEL_PROVIDER=foundry-local` وهيّئ نقطة النهاية المحلية ومعرّفات النماذج الكاملة بعد تحميلها.
4. شغّل `npm run compile`، ثم اضغط على **F5**. في مضيف تطوير الملحقات، افتح Copilot Chat وجرّب الأوامر الثلاثة أعلاه.

يحتوي [ملف README الخاص بالمثال](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) على خطوات التكوين والتحقق الكاملة. يقرأ مصحح الأخطاء `.env` المستثنى من التتبع؛ ولم يعد من المناسب وضع الأسرار في إعدادات VS Code.

## فهم العميل

يُعد [modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) مصنع الموفر الوحيد. يستخدم OpenAI SDK و`DefaultAzureCredential` مع موفر رموز مميزة يجددها للاستدلال السحابي. يستخدم الاستدلال المحلي نقطة نهاية للاسترجاع المحلي متوافقة مع OpenAI دون بيانات اعتماد سحابية. يرفض المصنع الإعدادات المفقودة ولا ينتقل تلقائيًا بين الموفرين دون إشعار.

تنتهي نقطة النهاية السحابية للإصدار v1 بـ `/openai/v1/`؛ ولا يلزم استخدام معلمة `api-version` مؤرخة. راجع [دليل الترحيل الرسمي](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) و[مرجع المصادقة للإصدار v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

جرّب العروض التوضيحية ذات الصلة بلغة Python:

- [إنشاء تعليمات برمجية من مطالبة](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [إنشاء تعليمات برمجية من صورة مخطط بياني](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## لقطات الشاشة والمراجع

لم تعد لقطات شاشة الموفر القديم تصف الإعداد الحالي، ولذلك لم تُعرض هنا.

[مطلوب لقطة شاشة: نقطة نهاية نشر Foundry وتكوين الملحق باستخدام مصادقة Entra.]

[مطلوب لقطة شاشة: @phicoding /help و/gen في مضيف تطوير الملحقات.]

[مطلوب لقطة شاشة: @phicoding /image باستخدام نموذج Foundry Local يدعم الرؤية.]

- [مرجع واجهة سطر أوامر Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [إنشاء ملحق لـ VS Code](https://code.visualstudio.com/api/get-started/your-first-extension).
- [واجهة VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->