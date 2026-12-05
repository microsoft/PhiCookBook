## GitHub ಮಾದರಿಗಳು (ನಿರ್ಗಮಿಸಲಾಗಿದೆ) - OpenAI SDK ಜೊತೆಗೆ Phi ತ್ವರಿತ ಪ್ರಾರಂಭ

> [!IMPORTANT]
> **GitHub ಮಾದರಿಗಳನ್ನು ಜುಲೈ 30, 2026 ರಂದು ನಿವೃತ್ತಿ ಹೊಂದಿಸಲಾಗಿದೆ** ([GitHub ಚರಿತ್ರೆ](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)). ಪ್ಲೇಗ್ರೌಂಡ್, ಮಾದರಿ ಕ್ಯಾತಲಾಗ್ ಮತ್ತು ಇನ್ಫರೆನ್ಸ್ API ಲಭ್ಯವಿಲ್ಲ, ಹೀಗಾಗಿ ಹಳೆಯ `https://models.inference.ai.azure.com` ಮತ್ತು `https://models.github.ai/inference` ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಳು ಕೆಲಸ ಮಾಡುತ್ತಿಲ್ಲ. ಈ ಪುಟದ ಮೊದಲ ಆವೃತ್ತಿಗಳು ಬಳಸಿದ Azure AI ಇನ್ಫರೆನ್ಸ್ ಬೇಟಾ SDK (`azure-ai-inference`) ಕೂಡ [ಆಗಸ್ಟ್ 26, 2026 ರಂದು ನಿವೃತ್ತಿ ಹೊಂದಿದೆ](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> ಕೆಳಗಿನ ಉದಾಹರಣೆಗಳು ಈಗ [OpenAI SDK](https://github.com/openai/openai-python) ಅನ್ನು OpenAI-ಅನುಕೂಲ ಎಂಡ್‌ಪಾಯಿಂಟ್ ವಿರುದ್ಧ ಬಳಸುತ್ತವೆ. ನೀವು ಕೆಳಗಿನlardan yotlleyeeri:
> - **Microsoft Foundry** (ಮೇಘ, Azure ಚಂದಾದಾರಿಕೆ ಅಗತ್ಯವಿದೆ): Phi ಮಾದರಿಯನ್ನು ನಿಯೋಜಿಸಿ ಮತ್ತು `https://<resource>.openai.azure.com/openai/v1/` ಅನ್ನು ಬಳಸಿ. [Microsoft Foundry ಜೊತೆ ಪ್ರಾರಂಭಿಸುವುದು](./AzureAIFoundry_QuickStart.md) ಮತ್ತು [Azure AI ಇನ್ಫರೆನ್ಸ್ SDK ನಿಂದ OpenAI SDK ಗೆ ಸ್ಥಳಾಂತರಿಸುವುದು](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) ಅನ್ನು ನೋಡಿ.
> - **Foundry Local** (ನಿಮ್ಮ ಸ್ವಂತ ಸಾಧನದಲ್ಲಿ ರನ್ ಆಗುತ್ತದೆ, Azure ಚಂದಾದಾರಿಕೆ ಅಗತ್ಯವಿಲ್ಲ): [Foundry Local ನಲ್ಲಿ Phi](../01.Introduction/02/07.FoundryLocal.md) ಅನ್ನು ನೋಡಿ.

## ಸೆಟಪ್

ಉದಾಹರಣೆಗಳು ಮೂರು ಪರಿಸರ ಬದಲಾಯಿಸುವಿಕೆಯನ್ನೂ ಓದುತ್ತವೆ:

| ಬದಲಾಯಿಸುವಿಕೆ | Microsoft Foundry | Foundry Local |
| --- | --- | --- |
| `OPENAI_BASE_URL` | `https://<resource>.openai.azure.com/openai/v1/` | `http://localhost:<port>/v1` (ಪೋರ್ಟ್ ಅನ್ನು `foundry server status`ಿಂದ ಪಡೆಯಿರಿ) |
| `OPENAI_API_KEY` | ನಿಮ್ಮ Foundry ಸಂಪನ್ಮೂಲದ API ಕೀ | ಯಾವುದೇ ಖಾಲಿ ಇಲ್ಲದ ಮೌಲ್ಯ, ಉದಾಹರಣೆಗೆ `none` |
| `MODEL` | ನಿಮ್ಮ ನಿಯೋಜನೆಯ ಹೆಸರು, ಉದಾಹರಣೆಗೆ `Phi-4-mini-instruct` ನಿಯೋಜನೆಯು | ಮಾದರಿ ID `foundry model list --loaded --verbose`ಗೋಡೆ ನೋಡಬಹುದಾದದು, ನೀವು `foundry run phi-4-mini` ಮಾದರಿಯನ್ನು ಪ್ರಾರಂಭಿಸಿದ ನಂತರ |

ನೀವು ಬ್ಯಾಶ್ ಬಳИспользуйте:
```
export OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
export OPENAI_API_KEY="<your-api-key>"
export MODEL="<your-phi-deployment-name>"
```
ನೀವು ಪವರ್‌ಶೆಲ್ ಬಳИспользуйте:

```
$Env:OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
$Env:OPENAI_API_KEY="<your-api-key>"
$Env:MODEL="<your-phi-deployment-name>"
```

ನೀವು ವಿಂಡೋಸ್ ಆಜ್ಞೆ ಪ್ರಾಂಪ್ಟ್ ಬಳИспользуйте:

```
set OPENAI_BASE_URL=https://<resource>.openai.azure.com/openai/v1/
set OPENAI_API_KEY=<your-api-key>
set MODEL=<your-phi-deployment-name>
```

Microsoft Foundry ಜೊತೆಗೆ API ಕೀ ಬದಲು Microsoft Entra ID ಬಳಸಲು, [ಸ್ಥಳಾಂತರ ಮಾರ್ಗದರ್ಶನ](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) ಅನ್ನು ನೋಡಿ.

## ಪೈಥಾನ್ ಉದಾಹರಣೆ

### ನಿರ್ಭರತೆಗಳನ್ನು_INSTalled
OpenAI SDK ಅನ್ನು ಪಿಪ್‌ ಬಳಸಿ ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಿ:

```
pip install openai
```
### ಮೂಲ ಕೋಡ್ ಉದಾಹರಣೆ ಚಲಾಯಿಸಿ

ಈ ಉದಾಹರಣೆ ಚಾಟ್ ಪೂರ್ಣತೆ API ಗೆ ಒಂದು ಮೂಲ ಕರೆಯನ್ನು ಪ್ರದರ್ಶಿಸುತ್ತದೆ. ಕರೆ ಸಿಂಕ್ರೋನಸ್ ಆಗಿದೆ.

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

### ಬಹು-ಮುತ್ತು ಸಂಭಾಷಣೆ ನಡೆಸಿ

ಈ ಉದಾಹರಣೆ ಚಾಟ್ ಪೂರ್ಣತೆ API ವನ್ನು ಬಳಸಿ ಬಹು-ಮುತ್ತು ಸಂಭಾಷಣೆಯನ್ನು ಪ್ರದರ್ಶಿಸುತ್ತದೆ. ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್‌ಗಾಗಿ ಮಾದರಿಯನ್ನು ಬಳಸುವಾಗ, ನೀವು ಆ ಸಂಭಾಷಣೆಯ ಇತಿಹಾಸವನ್ನು ನಿರ್ವಹಿಸಬೇಕು ಮತ್ತು ಹೊಸ ಸಂದೇಶಗಳನ್ನು ಮಾದರಿಗೆ ಕಳುಹಿಸಬೇಕು.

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

### ಔಟ್ಪುಟ್ ಅನಿಲಿಸುವುದು (ಸ್ಟ್ರೀಮ್)

ಉತ್ತಮ ಬಳಕೆದಾರ ಅನುಭವಕ್ಕಾಗಿ, ಮೊದಲ ಟೋಕನ್ ತಡವಾಗದೆ ಕಾಣಿಸಲು ಮತ್ತು ದೀರ್ಘ ಪ್ರತ್ಯುತ್ತರಗಳಿಗಾಗಿ ಕಾಯದಿರುವುದಕ್ಕೆ ನೀವು ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಸ್ಟ್ರೀಮಿಂಗ್ ಮಾಡಬೇಕು.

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
## ಜಾವಾಸ್ಕ್ರಿಪ್ಟ್ 

### ನಿರ್ಭರತೆಗಳನ್ನು ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಿ

Node.js ಅನ್ನು ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಿ, ನಂತರ ನಿಮ್ಮ ಫೋಲ್ಡರ್‌ನಲ್ಲಿ ಟರ್ಮಿನಲ್ ತೆರೆಯಿರಿ ಮತ್ತು ಚಲಾಯಿಸಿ:

```
npm install openai
```

ಕೆಳಗಿನ ಪ್ರತಿಯೊಂದು ಕೋಡ್ ತುಣುಕುಗಳನ್ನು sample.mjs ಫೈಲ್‌ಗೆ ನಕಲಿಸಿ ನಂತರ node sample.mjs ಜೊತೆ ಚಲಾಯಿಸಿ.

### ಮೂಲ ಕೋಡ್ ಉದಾಹರಣೆ ಚಲಾಯಿಸಿ

ಈ ಉದಾಹರಣೆ ಚಾಟ್ ಪೂರ್ಣತೆ API ಗೆ ಒಂದು ಮೂಲ ಕರೆಯನ್ನು ಪ್ರದರ್ಶಿಸುತ್ತದೆ.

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

### ಬಹು-ಮುತ್ತು ಸಂಭಾಷಣೆ ನಡೆಸಿ

ಈ ಉದಾಹರಣೆ ಚಾಟ್ ಪೂರ್ಣತೆ API ಮೂಲಕ ಬಹು-ಮುತ್ತು ಸಂಭಾಷಣೆಯನ್ನು ಪ್ರದರ್ಶಿಸುತ್ತದೆ. ಚಾಟ್ ಅಪ್ಲಿಕೇಶನ್‌ಗಾಗಿ ಮಾದರಿಯನ್ನು ಬಳಸುವಾಗ, ನೀವು ಆ ಸಂಭಾಷಣೆಯ ಇತಿಹಾಸ ನಿರ್ವಹಣೆಯನ್ನು ಮಾಡಬೇಕು ಮತ್ತು ಹೊಸ ಸಂದೇಶಗಳನ್ನು ಮಾದರಿಗೆ ಕಳುಹಿಸಬೇಕು.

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

### ಔಟ್ಪುಟ್ ಸ್ಟ್ರೀಮ್ ಮಾಡಿ
ಉತ್ತಮ ಬಳಕೆದಾರ ಅನುಭವಕ್ಕಾಗಿ, ಮೊದಲ ಟೋಕನ್ ತಡವಾಗದೆ ಕಾಣಿಸಲು ಮತ್ತು ದೀರ್ಘ ಪ್ರತ್ಯುತ್ತರಗಳಿಗಾಗಿ ಕಾಯದಿರುವುದಕ್ಕೆ ನೀವು ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಸ್ಟ್ರೀಮಿಂಗ್ ಮಾಡಬೇಕು.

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

### ಮೂಲ ಕೋಡ್ ಉದಾಹರಣೆ ಚಲಾಯಿಸಿ

ಕೆಳಕಂಡದನ್ನು ಬ್ಯಾಶ್ ಶೆಲ್‌ನಲ್ಲಿ ಪೇಸ್ಟ್ ಮಾಡಿ. Microsoft Foundry ಕೀ ಅನ್ನು `api-key` ಹೆಡರ್‌ನಿಂದ ಓದುತ್ತದೆ; Foundry Local ಅದನ್ನು ಗಮನಿಸುವುದಿಲ್ಲ.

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
### ಬಹು-ಮುತ್ತು ಸಂಭಾಷಣೆ ನಡೆಸಿ

ಚಾಟ್ ಪೂರ್ಣತೆ API ಗೆ ಕರೆ ಮಾಡಿ ಮತ್ತು ಚಾಟ್ ಇತಿಹಾಸವನ್ನು ಹಸ್ತಾಂತರಿಸಿ:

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
### ಔಟ್ಪುಟ್ ಸ್ಟ್ರೀಮ್ ಮಾಡಿ

ಇದು ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ಕರೆಮಾಡುವ ಹಾಗೂ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಸ್ಟ್ರೀಮಿಂಗ್ ಮಾಡುವ ಉದಾಹರಣೆ.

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

### ಪ್ರಕಟಣೆಗಳು

ನೀವು ಮಾದರಿಯೊಂದಿಗೆ ಸಂವಹನ ಮಾಡುವಾಗ ನೀವು AIನೊಂದಿಗೆ ಪ್ರಯೋಗಮಾಡುತ್ತೀರಿ, ಆದ್ದರಿಂದ ವಿಷಯದಲ್ಲಿ ತಪ್ಪುಗಳಾಗಬಹುದು ಎಂದು ನೆನಪಿಡಿ.

ನೀವು Microsoft Foundry ಬಳಿಸುತ್ತಿದ್ದರೆ, ನಿಮ್ಮ ನಿಯೋಜನೆಯ ವಿಷಯ ಶೋಧಕಗಳನ್ನು ನಿಮ್ಮ ಅಗತ್ಯಗಳಿಗೆ ಹೊಂದಿಸಿ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->