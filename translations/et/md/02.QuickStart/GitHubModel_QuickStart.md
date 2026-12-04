## GitHub mudelid (loobutud) - Phi Quickstart OpenAI SDK-ga

> [!IMPORTANT]
> **GitHub mudelid loobuti 30. juulil 2026** ([GitHub muudatuste logi](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)). Playground, mudelikataloog ja järeldamise API ei ole enam saadaval, seega vanad `https://models.inference.ai.azure.com` ja `https://models.github.ai/inference` lõpp-punktid ei tööta enam. Azure AI järeldamise beta SDK (`azure-ai-inference`), mida selle lehekülje varasemad versioonid kasutasid, loobuti samuti [26. augustil 2026](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> Alljärgnevad näited kasutavad nüüd [OpenAI SDK-d](https://github.com/openai/openai-python) OpenAI ühilduva lõpp-punkti vastu. Saate kasutada kas:
> - **Microsoft Foundry** (pilv, nõuab Azure tellimust): paigaldage Phi mudel ja kasutage `https://<resource>.openai.azure.com/openai/v1/`. Vaadake [Sissejuhatust Microsoft Foundryga](./AzureAIFoundry_QuickStart.md) ja [Migratsioon Azure AI järeldamise SDK-st OpenAI SDK-sse](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
> - **Foundry Local** (töötab teie enda seadmes, ei vaja Azure tellimust): vt [Phi Foundry Localis](../01.Introduction/02/07.FoundryLocal.md).

## Seadistamine

Näited loevad kolm keskkonnamuutujat:

| Muutuja | Microsoft Foundry | Foundry Local |
| --- | --- | --- |
| `OPENAI_BASE_URL` | `https://<resource>.openai.azure.com/openai/v1/` | `http://localhost:<port>/v1` (saage port `foundry server status` kaudu) |
| `OPENAI_API_KEY` | Teie Foundry ressursi API võti | Mingi mitte-tühi väärtus, näiteks `none` |
| `MODEL` | Teie juurutuse nimi, näiteks `Phi-4-mini-instruct` juurutus | Mudeli ID, mis kuvatakse `foundry model list --loaded --verbose`, pärast mudeli nagu `foundry run phi-4-mini` käivitamist |

Kui kasutate Bashi:
```
export OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
export OPENAI_API_KEY="<your-api-key>"
export MODEL="<your-phi-deployment-name>"
```
Kui kasutate Powershelli:

```
$Env:OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
$Env:OPENAI_API_KEY="<your-api-key>"
$Env:MODEL="<your-phi-deployment-name>"
```

Kui kasutate Windowsi käsurea akent:

```
set OPENAI_BASE_URL=https://<resource>.openai.azure.com/openai/v1/
set OPENAI_API_KEY=<your-api-key>
set MODEL=<your-phi-deployment-name>
```

Microsoft Entra ID kasutamiseks API võtme asemel Microsoft Foundryga vaadake [migratsioonijuhendit](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).

## Pythoni näide

### Paigaldage sõltuvused
Paigaldage OpenAI SDK pipi abil:

```
pip install openai
```
### Käivitage lihtne koodinäide

See näide demonstreerib lihtsat kõnet vestluse täitmiste API-le. Kõne on sünkroonne.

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

### Käivitage mitu kõnepeatusejärku hõlmav vestlus

See näide demonstreerib mitmetähtsat vestlust vestluse täitmiste API-ga. Mudelit kasutades vestlusrakenduses tuleb teil hallata vestluse ajalugu ja edastada mudelile viimased sõnumid.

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

### Voogedastage väljund

Parema kasutajakogemuse jaoks soovite mudeli vastuse voogedastust, nii et esimene token ilmub varakult ja te ei pea pikki vastuseid ootama.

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

### Paigaldage sõltuvused

Paigaldage Node.js, avage oma kaustas terminal ja käivitage:

```
npm install openai
```

Alljärgnevate koodilõikude jaoks kopeerige sisu faili sample.mjs ja käivitage node sample.mjs.

### Käivitage lihtne koodinäide

See näide demonstreerib lihtsat kõnet vestluse täitmiste API-le.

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

### Käivitage mitu kõnepeatusejärku hõlmav vestlus

See näide demonstreerib mitmetähtsat vestlust vestluse täitmiste API-ga. Mudelit kasutades vestlusrakenduses tuleb teil hallata vestluse ajalugu ja edastada mudelile viimased sõnumid.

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

### Voogedastage väljund
Parema kasutajakogemuse jaoks soovite mudeli vastuse voogedastust, nii et esimene token ilmub varakult ja te ei pea pikki vastuseid ootama.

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

### Käivitage lihtne koodinäide

Kleepige järgmine käsuviiba Bashi sisse. Microsoft Foundry loeb võtme `api-key` päisest; Foundry Local ignoreerib seda.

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
### Käivitage mitu kõnepeatusejärku hõlmav vestlus

Kutsuge vestluse täitmiste API ja edastage vestluse ajalugu:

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
### Voogedastage väljund

See on näide lõpp-punkti kutsumisest ja vastuse voogedastusest.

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

### Avalikustused

Pidage meeles, et mudeliga suheldes katsetate te tehisintellekti, seega võivad esineda sisulised vead.

Kui kasutate Microsoft Foundryt, konfigureerige oma juurutuse sisufiltrid vastavalt oma nõudmistele.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->