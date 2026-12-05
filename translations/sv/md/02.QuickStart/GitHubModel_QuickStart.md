## GitHub-modeller (avsaknade) - Phi Snabbstart med OpenAI SDK

> [!IMPORTANT]
> **GitHub-modeller avsaknades den 30 juli 2026** ([GitHub ändringslogg](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)). Playground, modellkatalogen och inferens-API:et är inte längre tillgängliga, så de gamla `https://models.inference.ai.azure.com` och `https://models.github.ai/inference` endpoints fungerar inte längre. Azure AI Inferens beta SDK (`azure-ai-inference`) som tidiga versioner av denna sida använde avsaknades också [den 26 augusti 2026](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> Exemplen nedan använder nu [OpenAI SDK](https://github.com/openai/openai-python) mot en OpenAI-kompatibel endpoint. Du kan använda antingen:
> - **Microsoft Foundry** (moln, kräver en Azure-prenumeration): distribuera en Phi-modell och använd `https://<resource>.openai.azure.com/openai/v1/`. Se [Kom igång med Microsoft Foundry](./AzureAIFoundry_QuickStart.md) och [Migrera från Azure AI Inferens SDK till OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
> - **Foundry Local** (körs på din egen enhet, ingen Azure-prenumeration behövs): se [Phi i Foundry Local](../01.Introduction/02/07.FoundryLocal.md).

## Installation

Exemplen läser tre miljövariabler:

| Variabel | Microsoft Foundry | Foundry Local |
| --- | --- | --- |
| `OPENAI_BASE_URL` | `https://<resource>.openai.azure.com/openai/v1/` | `http://localhost:<port>/v1` (hämta porten från `foundry server status`) |
| `OPENAI_API_KEY` | API-nyckeln för din Foundry-resurs | Vilket icke-tomt värde som helst, till exempel `none` |
| `MODEL` | Ditt distributionsnamn, till exempel en distribution av `Phi-4-mini-instruct` | Modell-ID som visas av `foundry model list --loaded --verbose`, efter att du startar en modell som `foundry run phi-4-mini` |

Om du använder bash:
```
export OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
export OPENAI_API_KEY="<your-api-key>"
export MODEL="<your-phi-deployment-name>"
```
Om du är i powershell:

```
$Env:OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
$Env:OPENAI_API_KEY="<your-api-key>"
$Env:MODEL="<your-phi-deployment-name>"
```

Om du använder Windows kommandoprompt:

```
set OPENAI_BASE_URL=https://<resource>.openai.azure.com/openai/v1/
set OPENAI_API_KEY=<your-api-key>
set MODEL=<your-phi-deployment-name>
```

För att använda Microsoft Entra ID istället för en API-nyckel med Microsoft Foundry, se [migreringsguiden](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).

## Python-exempel

### Installera beroenden
Installera OpenAI SDK med pip:

```
pip install openai
```
### Kör ett grundläggande kodexempel

Detta exempel visar ett grundläggande anrop till chat completion-API:et. Anropet är synkront.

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

### Kör en konversation med flera turer

Detta exempel visar en konversation med flera turer med chat completion-API:et. När du använder modellen för en chattapplikation måste du hantera historiken från den konversationen och skicka de senaste meddelandena till modellen.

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

### Strömma utdata

För en bättre användarupplevelse vill du strömma modellens svar så att den första token visas tidigt och du undviker att vänta på långa svar.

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
## JavaScript 

### Installera beroenden

Installera Node.js, öppna sedan en terminal i din mapp och kör:

```
npm install openai
```

För varje kodsnutt nedan, kopiera innehållet till en fil sample.mjs och kör med node sample.mjs.

### Kör ett grundläggande kodexempel

Detta exempel visar ett grundläggande anrop till chat completion-API:et.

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

### Kör en konversation med flera turer

Detta exempel visar en konversation med flera turer med chat completion-API:et. När du använder modellen för en chattapplikation behöver du hantera historiken från den konversationen och skicka de senaste meddelandena till modellen.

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

### Strömma utdata
För en bättre användarupplevelse vill du strömma modellens svar så att den första token visas tidigt och du undviker att vänta på långa svar.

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

### Kör ett grundläggande kodexempel

Klistra in följande i ett bash-skal. Microsoft Foundry läser nyckeln från `api-key`-huvudet; Foundry Local ignorerar det.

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
### Kör en konversation med flera turer

Anropa chat completion-API:et och skicka konversationshistoriken:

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
### Strömma utdata

Detta är ett exempel på att anropa endpointen och strömma svaret.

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

### Utlämnanden

Kom ihåg att när du interagerar med en modell experimenterar du med AI, så fel i innehåll kan förekomma.

Om du använder Microsoft Foundry, konfigurera innehållsfilter i din distribution så att de uppfyller dina krav.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->