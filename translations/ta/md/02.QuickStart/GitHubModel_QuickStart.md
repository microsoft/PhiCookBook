## GitHub மாதிரிகள் (நிறுத்தப்பட்டவை) - OpenAI SDK உடன் Phi துரித அறிமுகம்

> [!IMPORTANT]
> **GitHub மாதிரிகள் 2026 ஜூலை 30 அன்று நிறுத்தப்பட்டன** ([GitHub மாற்றம் பதிவேடு](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)). விளையாட்டு மேடை, மாதிரி காப்பகம் மற்றும் கருத்துரை API இனி கிடைக்காது, எனவே பழைய `https://models.inference.ai.azure.com` மற்றும் `https://models.github.ai/inference` தொடரமைப்புகள் வேலை செய்யாது. இந்தப் பக்கத்தின் முன் பதிப்புகள் பயன்படுத்திய Azure AI Inference பீட்டா SDK (`azure-ai-inference`) எப்போதும் [2026 ஆகஸ்ட் 26 அன்று நிறுத்தப்பட்டது](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> கீழ்காணும் எடுத்துக்காட்டு கோடுகள் இப்போது OpenAI உடன் ஒத்துப்போகும் ஒரே தொடரமைப்பை எதிர்த்து [OpenAI SDK](https://github.com/openai/openai-python) பயன்படுத்துகின்றன. நீங்கள் இதைப் பயன்படுத்தலாம்:
> - **Microsoft Foundry** (மேகம், Azure சந்தா தேவை): Phi மாதிரியை வெளியிடுங்கள் மற்றும் `https://<resource>.openai.azure.com/openai/v1/` ஐப் பயன்படுத்துங்கள். பார்க்கவும் [Microsoft Foundry உடன் துவக்கம்](./AzureAIFoundry_QuickStart.md) மற்றும் [Azure AI Inference SDK இலிருந்து OpenAI SDK க்கு மாற்றம்](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
> - **Foundry Local** (உங்கள் சொந்த சாதனத்தில் இயக்கவும், Azure சந்தா தேவையில்லை): பார்க்கவும் [Foundry Local இல் Phi](../01.Introduction/02/07.FoundryLocal.md).

## அமைப்பு

எடுத்துக்காட்டுகளுக்கு மூன்று சுற்றுச்சூழல் மாறிகள் படிக்கப்படுகின்றன:

| மாறி | Microsoft Foundry | Foundry Local |
| --- | --- | --- |
| `OPENAI_BASE_URL` | `https://<resource>.openai.azure.com/openai/v1/` | `http://localhost:<port>/v1` (`foundry server status` இலிருந்து போர்ட் பெறவும்) |
| `OPENAI_API_KEY` | உங்கள் Foundry வளத்தின் API விசை | எந்தவொரு வெறுமையான மதிப்பும், உதாரணமாக `none` |
| `MODEL` | உங்கள் வெளியீட்டு பெயர், உதாரணமாக `Phi-4-mini-instruct` வெளியீடு | `foundry model list --loaded --verbose` மூலம் காட்டப்படும் மாதிரி ஐடி, உதாரணமாக `foundry run phi-4-mini` மாதிரியைத் தொடங்கிய பின் |

bash பயன்படுத்தினால்:
```
export OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
export OPENAI_API_KEY="<your-api-key>"
export MODEL="<your-phi-deployment-name>"
```
powershell பயன்படுத்தினால்:

```
$Env:OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
$Env:OPENAI_API_KEY="<your-api-key>"
$Env:MODEL="<your-phi-deployment-name>"
```

Windows கட்டளை முனையில் பயன்படுத்தினால்:

```
set OPENAI_BASE_URL=https://<resource>.openai.azure.com/openai/v1/
set OPENAI_API_KEY=<your-api-key>
set MODEL=<your-phi-deployment-name>
```

Microsoft Foundry உடன் API விசையின் பதிலாக Microsoft Entra ID ஐப் பயன்படுத்த விரும்பினால், [மாற்றம் வழிகாட்டி](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) ஐ பார்க்கவும்.

## பைதான் எடுத்துக்காட்டு

### சார்புகள் நிறுவல்
pip பயன்படுத்தி OpenAI SDK ஐ நிறுவவும்:

```
pip install openai
```
### அடிப்படையான குறியீட்டு எடுத்துக்காட்டை இயக்கவும்

இந்த எடுத்துக்காட்டு உரையாடல் நிறைவு API ஐ அடிப்படையாக அழைப்பதை எடுத்துக்காட்டு செய்கிறது. அழைப்பு ஒத்திசைவானது.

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

### பல-தோற்ற உரையாடலை இயக்கவும்

இந்த எடுத்துக்காட்டு உரையாடல் நிறைவு API உடன் பல-தோற்ற உரையாடலை எடுத்துக்காட்டு செய்கிறது. உரையாடல் பயன்பாட்டிற்கு மாதிரியை பயன்படுத்தும்போது, உரையாடலை நிர்வகித்து, அதனுடைய சமீபத்திய செய்திகளைக் மாதிரிக்கு அனுப்ப வேண்டும்.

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

### வெளியீட்டை ஓட்டவும்

சிறந்த பயனர் அனுபவத்துக்காக, மாதிரியின் பதிலை ஒட்டுமொத்தமாக ஓட்ட விரும்புவீர்கள், முதலில் குறியீடு விரைவில் காட்சி பெறும் மற்றும் நீண்ட பதில்களை எதிர்பாராமல் இருக்கவும்.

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
## ஜாவாஸ்கிரிப்ட் 

### சார்புகள் நிறுவல்

Node.js ஐ நிறுவி, பின்னர் உங்கள் கோப்பகத்தில் ஒரு டெர்மினலை திறந்து கீழ்காணும் கட்டளையை இயக்கவும்:

```
npm install openai
```

கீழ்க்காணும் குறியீட்டு துண்டுகள் ஒவ்வொன்றுமாக, உள்ளடக்கத்தை sample.mjs என்ற கோப்பில் பிரதியெடுத்து node sample.mjs இல் இயக்கவும்.

### அடிப்படையான குறியீட்டு எடுத்துக்காட்டை இயக்கவும்

இந்த எடுத்துக்காட்டு உரையாடல் நிறைவு API ஐ அடிப்படையாக அழைப்பதை எடுத்துக்காட்டு செய்கிறது.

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

### பல-தோற்ற உரையாடலை இயக்கவும்

இந்த எடுத்துக்காட்டு உரையாடல் நிறைவு API உடன் பல-தோற்ற உரையாடலை எடுத்துக்காட்டு செய்கிறது. உரையாடல் பயன்பாட்டிற்கு மாதிரியை பயன்படுத்தும்போது, உரையாடல் கதைபாடலை நிர்வகித்து, சமீபத்திய செய்திகளை மாதிரிக்கு அனுப்ப வேண்டும்.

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

### வெளியீட்டை ஓட்டவும்
சிறந்த பயனர் அனுபவத்திற்காக, மாதிரியின் பதிலை ஓட்ட விரும்புவீர்கள், அப்படியானால் முதல் குறியீடு விரைவில் காட்சி பெற்று நீண்ட பதில்களை காத்திருப்பதை தவிர்க்க முடியும்.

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

### அடிப்படையான குறியீட்டு எடுத்துக்காட்டை இயக்கவும்

கீழ்காணும் கட்டளையை bash ஷெல்லில் ஒட்டவும். Microsoft Foundry வினாக்களில் `api-key` தலைப்பிலிருந்து விசையை வாசிக்கிறது; Foundry Local அதை புறக்கணிக்கிறது.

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
### பல-தோற்ற உரையாடலை இயக்கவும்

உரையாடல் நிறைவு API ஐ அழைத்து உரையாடல் கதைபாடலை அனுப்பவும்:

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
### வெளியீட்டை ஓட்டவும்

இதுவொரு எடுத்துக்காட்டு: தொடுப்பை அழைத்து பதிலை ஓட்டுவது.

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

### வெளிப்பாடுகள்

ஒரு மாதிரியுடன் பரிமாற்றம் செய்யும்போது நீங்கள் AIயை ஆராய்ந்து கொண்டிருப்பதால் உள்ளடக்கம் தவறுகள் ஏற்படக்கூடும் என்பதைக் கருத்தில் கொள்ளவும்.

Microsoft Foundry ஐ பயன்படுத்தினால், உங்கள் வெளியீட்டு உள்ளடக்க வடிகட்டிகள் உங்கள் தேவைகளிற்கு ஏற்ப அமைக்கப்பட வேண்டும்.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->