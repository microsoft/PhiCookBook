# البدء السريع باستخدام Phi مع Microsoft Foundry وOpenAI SDK

أرسل طلبات محادثة أساسية ومتعددة الأدوار ومتدفقة باستخدام Microsoft Foundry Models، أو استخدم Microsoft Foundry Local على جهازك.

كانت هذه الأمثلة تستخدم GitHub Models سابقًا، وقد أُوقفت الخدمة في يوليو 2026.

## إعداد الموفر

أكمل [إعداد Foundry المشترك](../../code/README-foundry.md) أولًا. يغطي الدليل متطلبات اشتراك Azure والمشروع وعمليات النشر وRBAC لـ **Cognitive Services OpenAI User** و`az login` والتثبيت المحلي والأجهزة. اضبط `MODEL_PROVIDER` و`FOUNDRY_ENDPOINT` ومتغيرات عمليات النشر في بيئة العملية قبل بدء الأمثلة.

استخدم نقطة نهاية المورد `/openai/v1/` للاستدلال السحابي. يشكل إصدار API هذا جزءًا من عنوان URL؛ لا تضف معلمة استعلام `api-version` مؤرخة. للاستدلال المحلي، انسخ نقطة النهاية العامة `/v1/` ومعرّف النموذج الكامل بعد التحميل من واجهة سطر الأوامر.

## Python

من المجلد الجذر للمستودع، ثبّت التبعيات المثبتة بإصدارات محددة واجعل الأداة المساعدة المشتركة قابلة للاستيراد:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

في bash، استخدم `export PYTHONPATH="$PWD/code"`. احفظ كل مقطع باسم `sample.py` وشغّل `python sample.py` من هذه النافذة الطرفية.

### إرسال طلب أساسي

```python
from foundry_client import create_model_client

client, model = create_model_client()
response = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the capital of France?"},
    ],
    temperature=1.0,
    max_tokens=1000,
    top_p=1.0,
)
print(response.choices[0].message.content)
client.close()
```

### متابعة محادثة

```python
from foundry_client import create_model_client

client, model = create_model_client()
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is the capital of France?"},
    {"role": "assistant", "content": "The capital of France is Paris."},
    {"role": "user", "content": "What about Spain?"},
]
response = client.chat.completions.create(model=model, messages=messages)
print(response.choices[0].message.content)
client.close()
```

### بث استجابة

```python
from foundry_client import create_model_client

client, model = create_model_client()
response = client.chat.completions.create(
    model=model,
    stream=True,
    messages=[{"role": "user", "content": "Give me 5 good reasons why I should exercise every day."}],
)
for update in response:
    if update.choices:
        print(update.choices[0].delta.content or "", end="")
client.close()
```

## JavaScript وTypeScript

استخدم [مصنع عميل TypeScript](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) الذي جرى اختباره لاختيار الموفر والمصادقة بالطريقة نفسها. في [مجلد الملحق](../../../../code/09.UpdateSamples/Aug/vscode/phiext/)، شغّل:

```powershell
npm ci
npm run compile-tests
```

احفظ مثال JavaScript هذا باسم `sample.cjs` في ذلك المجلد، وشغّل `node sample.cjs` من النافذة الطرفية التي هيّأت فيها متغيرات البيئة:

```javascript
const { createModelClient } = require("./out/modelClient.js");

async function main() {
    const { client, model } = createModelClient();
    const messages = [
        { role: "system", content: "You are a helpful assistant." },
        { role: "user", content: "What is the capital of France?" },
    ];
    const response = await client.chat.completions.create({ model, messages });
    const answer = response.choices[0]?.message.content;
    if (!answer) {
        throw new Error("The model returned no answer.");
    }
    console.log(answer);

    messages.push({ role: "assistant", content: answer });
    messages.push({ role: "user", content: "What about Spain?" });
    const stream = await client.chat.completions.create({ model, messages, stream: true });
    for await (const chunk of stream) {
        process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
    }
}

main().catch(error => {
    console.error(error);
    process.exitCode = 1;
});
```

يستخدم المصنع حزمتي `openai` و`@azure/identity` المثبتتين بإصدارات محددة. ولا يحمّل `.env` تلقائيًا خارج مصحح أخطاء VS Code. راجع [ملف README الخاص بالملحق](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) لتشغيل مشارك Copilot Chat الكامل.

## REST

للاستدلال السحابي، استخدم رمز Entra مميزًا قصير العمر افتراضيًا. في bash، بعد تثبيت Azure CLI وتسجيل الدخول:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

للمحادثة متعددة الأدوار، أرسل رسائل المستخدم والمساعد في المحادثة كما هو موضح في مثال Python. للبث، أضف `"stream": true` إلى نص JSON واستخدم `curl --no-buffer`.

لاستخدام مفتاح API كخيار احتياطي صريح، استبدل ترويسة الحامل بـ `-H "api-key: $FOUNDRY_API_KEY"`. لا تطبع الرموز المميزة أو تفعّل تتبع الصدفة. للاستدلال المحلي، استخدم `FOUNDRY_LOCAL_ENDPOINT` و`FOUNDRY_LOCAL_MODEL`، واحذف ترويسة المصادقة بالكامل.

## الاستخدام المسؤول والمراجع

قد تكون مخرجات النموذج غير صحيحة. راجع المحتوى المُنشأ وهيّئ عوامل تصفية المحتوى لعملية النشر السحابية بما يناسب متطلباتك.

- [أنماط الترحيل الحالية إلى OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [نقطة النهاية وإدارة الإصدارات ونطاق الرمز المميز وRBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [أمر الرمز المميز في Azure CLI](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [أوامر Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->