## Mga Modelo ng GitHub (tinanggal na) - Phi Quickstart gamit ang OpenAI SDK

> [!IMPORTANT]
> **Tinanggal na ang Mga Modelo ng GitHub noong Hulyo 30, 2026** ([talaan ng pagbabago ng GitHub](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)). Hindi na available ang playground, katalogo ng modelo at inference API, kaya hindi na gumagana ang lumang `https://models.inference.ai.azure.com` at `https://models.github.ai/inference` endpoints. Ang Azure AI Inference beta SDK (`azure-ai-inference`) na ginamit sa mga naunang bersyon ng pahinang ito ay [tinanggal din noong Agosto 26, 2026](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> Ang mga sumusunod na halimbawa ay gumagamit na ngayon ng [OpenAI SDK](https://github.com/openai/openai-python) laban sa isang endpoint na compatible sa OpenAI. Maaari kang gumamit ng alinman sa:
> - **Microsoft Foundry** (cloud, nangangailangan ng Azure subscription): i-deploy ang isang Phi model at gamitin ang `https://<resource>.openai.azure.com/openai/v1/`. Tingnan ang [Pagsisimula sa Microsoft Foundry](./AzureAIFoundry_QuickStart.md) at [Paglipat mula sa Azure AI Inference SDK patungo sa OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
> - **Foundry Local** (pinapatakbo sa iyong sariling device, hindi kailangan ng Azure subscription): tingnan ang [Phi sa Foundry Local](../01.Introduction/02/07.FoundryLocal.md).

## Setup

Binabasa ng mga halimbawa ang tatlong environment variable:

| Variable | Microsoft Foundry | Foundry Local |
| --- | --- | --- |
| `OPENAI_BASE_URL` | `https://<resource>.openai.azure.com/openai/v1/` | `http://localhost:<port>/v1` (kunin ang port mula sa `foundry server status`) |
| `OPENAI_API_KEY` | Ang API key ng iyong Foundry resource | Anumang hindi walang lamang halaga, hal. `none` |
| `MODEL` | Ang pangalan ng iyong deployment, halimbawa isang deployment ng `Phi-4-mini-instruct` | Ang model ID na ipinapakita ng `foundry model list --loaded --verbose`, pagkatapos mong simulan ang model tulad ng `foundry run phi-4-mini` |

Kung gumagamit ka ng bash:
```
export OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
export OPENAI_API_KEY="<your-api-key>"
export MODEL="<your-phi-deployment-name>"
```
Kung ikaw ay nasa powershell:

```
$Env:OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
$Env:OPENAI_API_KEY="<your-api-key>"
$Env:MODEL="<your-phi-deployment-name>"
```

Kung gumagamit ng Windows command prompt:

```
set OPENAI_BASE_URL=https://<resource>.openai.azure.com/openai/v1/
set OPENAI_API_KEY=<your-api-key>
set MODEL=<your-phi-deployment-name>
```

Para gumamit ng Microsoft Entra ID sa halip na API key sa Microsoft Foundry, tingnan ang [migration guide](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).

## Halimbawa sa Python

### I-install ang mga dependencies
I-install ang OpenAI SDK gamit ang pip:

```
pip install openai
```
### Patakbuhin ang isang basic code sample

Ipinapakita ng halimbawang ito ang isang basic na tawag sa chat completion API. Ang tawag ay synchronous.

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

### Patakbuhin ang isang multi-turn na pag-uusap

Ipinapakita ng halimbawang ito ang isang multi-turn na pag-uusap gamit ang chat completion API. Kapag ginagamit ang modelo para sa isang chat na aplikasyon, kailangan mong pamahalaan ang kasaysayan ng pag-uusap at ipadala ang pinakabagong mga mensahe sa modelo.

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

### I-stream ang output

Para sa mas magandang karanasan ng gumagamit, nais mong i-stream ang tugon ng modelo upang lumabas nang maaga ang unang token at hindi mo na kailangang maghintay ng matagal para sa mga sagot.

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

### I-install ang mga dependencies

I-install ang Node.js, tapos buksan ang terminal sa iyong folder at patakbuhin:

```
npm install openai
```

Para sa bawat code snippet sa ibaba, kopyahin ang nilalaman sa isang file na sample.mjs at patakbuhin gamit ang node sample.mjs.

### Patakbuhin ang isang basic code sample

Ipinapakita ng halimbawang ito ang isang basic na tawag sa chat completion API.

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

### Patakbuhin ang isang multi-turn na pag-uusap

Ipinapakita ng halimbawang ito ang isang multi-turn na pag-uusap gamit ang chat completion API. Kapag ginagamit ang modelo para sa isang chat na aplikasyon, kailangan mong pamahalaan ang kasaysayan ng pag-uusap at ipadala ang pinakabagong mga mensahe sa modelo.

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

### I-stream ang output
Para sa mas magandang karanasan ng gumagamit, nais mong i-stream ang tugon ng modelo upang lumabas nang maaga ang unang token at hindi mo na kailangang maghintay ng matagal para sa mga sagot.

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

### Patakbuhin ang isang basic code sample

Idikit ang sumusunod sa isang bash shell. Binabasa ng Microsoft Foundry ang key mula sa header na `api-key`; hindi ito binibigyang pansin ng Foundry Local.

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
### Patakbuhin ang isang multi-turn na pag-uusap

Tawagan ang chat completion API at ipasa ang kasaysayan ng chat:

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
### I-stream ang output

Ito ay isang halimbawa ng pagtawag sa endpoint at pag-stream ng tugon.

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

### Mga Pahayag

Tandaan na kapag nakikipag-ugnayan sa isang modelo ay nagsasanay ka pa rin sa AI, kaya posibleng magkaroon ng mga kamalian sa nilalaman.

Kung gagamit ka ng Microsoft Foundry, i-configure ang mga content filter ng iyong deployment ayon sa iyong mga pangangailangan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->