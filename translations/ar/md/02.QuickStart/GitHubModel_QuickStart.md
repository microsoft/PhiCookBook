## نماذج GitHub (متوقفة) - بدء سريع لـ Phi باستخدام OpenAI SDK

> [!IMPORTANT]
> **تم إنهاء نماذج GitHub في 30 يوليو 2026** ([سجل التغييرات في GitHub](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)). لم يعد الملعب وكتالوج النماذج وواجهة برمجة التطبيقات للاستدلال متاحة، لذا لم تعد نقاط النهاية `https://models.inference.ai.azure.com` و `https://models.github.ai/inference` القديمة تعمل. كما أن SDK بيتا للاستدلال بالذكاء الاصطناعي من Azure (`azure-ai-inference`) التي استخدمتها الإصدارات السابقة من هذه الصفحة [تم إنهاؤها أيضًا في 26 أغسطس 2026](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> تستخدم الأمثلة أدناه الآن [SDK الخاص بـ OpenAI](https://github.com/openai/openai-python) مع نقطة نهاية متوافقة مع OpenAI. يمكنك استخدام أي واحد من:
> - **Microsoft Foundry** (السحابة، يتطلب اشتراك Azure): نشر نموذج Phi واستخدام `https://<resource>.openai.azure.com/openai/v1/`. راجع [البدء مع Microsoft Foundry](./AzureAIFoundry_QuickStart.md) و [الترحيل من Azure AI Inference SDK إلى OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
> - **Foundry Local** (يعمل على جهازك الخاص، لا يحتاج لاشتراك Azure): راجع [Phi في Foundry Local](../01.Introduction/02/07.FoundryLocal.md).

## الإعداد

تقرأ الأمثلة ثلاثة متغيرات بيئية:

| المتغير | Microsoft Foundry | Foundry Local |
| --- | --- | --- |
| `OPENAI_BASE_URL` | `https://<resource>.openai.azure.com/openai/v1/` | `http://localhost:<port>/v1` (احصل على المنفذ من `foundry server status`) |
| `OPENAI_API_KEY` | مفتاح API الخاص بموارد Foundry | أي قيمة غير فارغة، على سبيل المثال `none` |
| `MODEL` | اسم النشر الخاص بك، على سبيل المثال نشر `Phi-4-mini-instruct` | معرف النموذج الظاهر بواسطة `foundry model list --loaded --verbose`، بعد تشغيل نموذج مثل `foundry run phi-4-mini` |

إذا كنت تستخدم bash:
```
export OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
export OPENAI_API_KEY="<your-api-key>"
export MODEL="<your-phi-deployment-name>"
```
إذا كنت في powershell:

```
$Env:OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
$Env:OPENAI_API_KEY="<your-api-key>"
$Env:MODEL="<your-phi-deployment-name>"
```

إذا كنت تستخدم موجه أوامر Windows:

```
set OPENAI_BASE_URL=https://<resource>.openai.azure.com/openai/v1/
set OPENAI_API_KEY=<your-api-key>
set MODEL=<your-phi-deployment-name>
```

لاستخدام Microsoft Entra ID بدلاً من مفتاح API مع Microsoft Foundry، راجع [دليل الترحيل](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).

## مثال Python

### تثبيت التبعيات
قم بتثبيت OpenAI SDK باستخدام pip:

```
pip install openai
```
### تشغيل مثال كود أساسي

يوضح هذا المثال استدعاءً أساسيًا لواجهة برمجة تطبيقات إكمال الدردشة. الاستدعاء متزامن.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the capital of France?"},
    ],
    model=os.environ["MODEL"],
    temperature=1.,
    max_tokens=1000,
    top_p=1.
)

print(response.choices[0].message.content)
```

### تشغيل محادثة متعددة الأدوار

يوضح هذا المثال محادثة متعددة الأدوار مع واجهة برمجة تطبيقات إكمال الدردشة. عند استخدام النموذج لتطبيق دردشة، ستحتاج إلى إدارة سجل تلك المحادثة وإرسال أحدث الرسائل إلى النموذج.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is the capital of France?"},
    {"role": "assistant", "content": "The capital of France is Paris."},
    {"role": "user", "content": "What about Spain?"},
]

response = client.chat.completions.create(messages=messages, model=os.environ["MODEL"])

print(response.choices[0].message.content)
```

### تدفق الإخراج

لتحسين تجربة المستخدم، سترغب في تدفق استجابة النموذج بحيث يظهر أول رمز مبكرًا وتتجنب انتظار ردود طويلة.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

response = client.chat.completions.create(
    stream=True,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Give me 5 good reasons why I should exercise every day."},
    ],
    model=os.environ["MODEL"],
)

for update in response:
    if update.choices:
        print(update.choices[0].delta.content or "", end="")

client.close()
```
## جافا سكريبت

### تثبيت التبعيات

قم بتثبيت Node.js، ثم افتح محطة في مجلدك وشغل:

```
npm install openai
```

لكل من مقتطفات الكود أدناه، انسخ المحتوى إلى ملف sample.mjs وشغّله باستخدام node sample.mjs.

### تشغيل مثال كود أساسي

يوضح هذا المثال استدعاءً أساسيًا لواجهة برمجة تطبيقات إكمال الدردشة.

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env["OPENAI_BASE_URL"],
  apiKey: process.env["OPENAI_API_KEY"],
});

const response = await client.chat.completions.create({
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "What is the capital of France?" }
  ],
  model: process.env["MODEL"],
  temperature: 1.,
  max_tokens: 1000,
  top_p: 1.
});

console.log(response.choices[0].message.content);
```

### تشغيل محادثة متعددة الأدوار

يوضح هذا المثال محادثة متعددة الأدوار مع واجهة برمجة تطبيقات إكمال الدردشة. عند استخدام النموذج لتطبيق دردشة، ستحتاج إلى إدارة سجل تلك المحادثة وإرسال أحدث الرسائل إلى النموذج.

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env["OPENAI_BASE_URL"],
  apiKey: process.env["OPENAI_API_KEY"],
});

const response = await client.chat.completions.create({
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "What is the capital of France?" },
    { role: "assistant", content: "The capital of France is Paris." },
    { role: "user", content: "What about Spain?" },
  ],
  model: process.env["MODEL"],
});

for (const choice of response.choices) {
  console.log(choice.message.content);
}
```

### تدفق الإخراج
لتحسين تجربة المستخدم، سترغب في تدفق استجابة النموذج بحيث يظهر أول رمز مبكرًا وتتجنب انتظار ردود طويلة.

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env["OPENAI_BASE_URL"],
  apiKey: process.env["OPENAI_API_KEY"],
});

const stream = await client.chat.completions.create({
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Give me 5 good reasons why I should exercise every day." },
  ],
  model: process.env["MODEL"],
  stream: true
});

for await (const chunk of stream) {
  process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
}
```

## REST

### تشغيل مثال كود أساسي

ألصق التالي في shell bash. يقرأ Microsoft Foundry المفتاح من رأس `api-key`؛ ولا تأبه Foundry Local به.

```
curl -X POST "${OPENAI_BASE_URL%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "api-key: $OPENAI_API_KEY" \
    -d '{
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "What is the capital of France?"
            }
        ],
        "model": "'"$MODEL"'"
    }'
```
### تشغيل محادثة متعددة الأدوار

استدعِ واجهة برمجة تطبيقات إكمال الدردشة ومرر سجل المحادثة:

```
curl -X POST "${OPENAI_BASE_URL%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "api-key: $OPENAI_API_KEY" \
    -d '{
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "What is the capital of France?"
            },
            {
                "role": "assistant",
                "content": "The capital of France is Paris."
            },
            {
                "role": "user",
                "content": "What about Spain?"
            }
        ],
        "model": "'"$MODEL"'"
    }'
```
### تدفق الإخراج

هذا مثال على استدعاء نقطة النهاية وتدفق الاستجابة.

```
curl -X POST "${OPENAI_BASE_URL%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "api-key: $OPENAI_API_KEY" \
    -d '{
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "Give me 5 good reasons why I should exercise every day."
            }
        ],
        "stream": true,
        "model": "'"$MODEL"'"
    }'
```

### التنبيهات

تذكر عند التفاعل مع نموذج أنك تجرب ذكاءً اصطناعيًا، لذا قد تقع أخطاء في المحتوى.

إذا كنت تستخدم Microsoft Foundry، قم بتكوين فلاتر المحتوى لنشرك لتلبية متطلباتك.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->