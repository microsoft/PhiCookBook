## GitHub-modellen (uitgefaseerd) - Phi Quickstart met de OpenAI SDK

> [!IMPORTANT]
> **GitHub-modellen werden uitgefaseerd op 30 juli 2026** ([GitHub wijzigingslog](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)). De playground, modelcatalogus en inference-API zijn niet langer beschikbaar, dus de oude `https://models.inference.ai.azure.com` en `https://models.github.ai/inference` eindpunten werken niet meer. De Azure AI Inference bèta SDK (`azure-ai-inference`) die eerdere versies van deze pagina gebruikten, werd ook [uitgefaseerd op 26 augustus 2026](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> De onderstaande voorbeelden gebruiken nu de [OpenAI SDK](https://github.com/openai/openai-python) tegen een OpenAI-compatibel eindpunt. Je kunt een van de volgende gebruiken:
> - **Microsoft Foundry** (cloud, vereist een Azure-abonnement): implementeer een Phi-model en gebruik `https://<resource>.openai.azure.com/openai/v1/`. Zie [Aan de slag met Microsoft Foundry](./AzureAIFoundry_QuickStart.md) en [Migreren van Azure AI Inference SDK naar OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
> - **Foundry Local** (loopt op je eigen apparaat, geen Azure-abonnement vereist): zie [Phi in Foundry Local](../01.Introduction/02/07.FoundryLocal.md).

## Installatie

De voorbeelden lezen drie omgevingsvariabelen:

| Variabele | Microsoft Foundry | Foundry Local |
| --- | --- | --- |
| `OPENAI_BASE_URL` | `https://<resource>.openai.azure.com/openai/v1/` | `http://localhost:<port>/v1` (haal de poort op uit `foundry server status`) |
| `OPENAI_API_KEY` | De API-sleutel van je Foundry-resource | Elke niet-lege waarde, bijvoorbeeld `none` |
| `MODEL` | Je implementatienaam, bijvoorbeeld een implementatie van `Phi-4-mini-instruct` | De model-ID die getoond wordt door `foundry model list --loaded --verbose`, nadat je een model start zoals `foundry run phi-4-mini` |

Als je bash gebruikt:
```
export OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
export OPENAI_API_KEY="<your-api-key>"
export MODEL="<your-phi-deployment-name>"
```
Als je powershell gebruikt:

```
$Env:OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
$Env:OPENAI_API_KEY="<your-api-key>"
$Env:MODEL="<your-phi-deployment-name>"
```

Als je Windows command prompt gebruikt:

```
set OPENAI_BASE_URL=https://<resource>.openai.azure.com/openai/v1/
set OPENAI_API_KEY=<your-api-key>
set MODEL=<your-phi-deployment-name>
```

Om Microsoft Entra ID te gebruiken in plaats van een API-sleutel met Microsoft Foundry, zie de [migratiehandleiding](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).

## Python voorbeeld

### Installeer afhankelijkheden
Installeer de OpenAI SDK met pip:

```
pip install openai
```
### Voer een basiscodevoorbeeld uit

Dit voorbeeld toont een basale oproep naar de chat completion API. De oproep is synchroon.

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

### Voer een meer-turn conversatie uit

Dit voorbeeld toont een meer-turn conversatie met de chat completion API. Wanneer je het model gebruikt voor een chatapplicatie, moet je de geschiedenis van die conversatie beheren en de nieuwste berichten naar het model sturen.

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

### Stream de output

Voor een betere gebruikerservaring wil je de respons van het model streamen zodat het eerste token vroeg verschijnt en je niet hoeft te wachten op lange antwoorden.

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

### Installeer afhankelijkheden

Installeer Node.js, open vervolgens een terminal in je map en voer uit:

```
npm install openai
```

Voor elk van de onderstaande codefragmenten, kopieer de inhoud naar een bestand sample.mjs en voer uit met node sample.mjs.

### Voer een basiscodevoorbeeld uit

Dit voorbeeld toont een basale oproep naar de chat completion API.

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

### Voer een meer-turn conversatie uit

Dit voorbeeld toont een meer-turn conversatie met de chat completion API. Wanneer je het model gebruikt voor een chatapplicatie, moet je de geschiedenis van die conversatie beheren en de nieuwste berichten naar het model sturen.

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

### Stream de output
Voor een betere gebruikerservaring wil je de respons van het model streamen zodat het eerste token vroeg verschijnt en je niet hoeft te wachten op lange antwoorden.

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

### Voer een basiscodevoorbeeld uit

Plak het volgende in een bash-shell. Microsoft Foundry leest de sleutel uit de `api-key` header; Foundry Local negeert die.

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
### Voer een meer-turn conversatie uit

Roep de chat completion API aan en geef de chatgeschiedenis door:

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
### Stream de output

Dit is een voorbeeld van het aanroepen van het eindpunt en het streamen van de respons.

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

### Vrijgaveverklaring

Bedenk dat je bij interactie met een model experimenteert met AI, dus inhoudelijke fouten mogelijk zijn.

Als je Microsoft Foundry gebruikt, configureer dan de contentfilters van je implementatie om aan je eisen te voldoen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->