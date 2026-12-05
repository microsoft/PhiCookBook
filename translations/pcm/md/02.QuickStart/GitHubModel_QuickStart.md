## GitHub Models (we don retire am) - Phi Quickstart wit di OpenAI SDK

> [!IMPORTANT]
> **GitHub Models dem don retire for July 30, 2026** ([GitHub changelog](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)). Di playground, model catalog and inference API no dey again, so di old `https://models.inference.ai.azure.com` and `https://models.github.ai/inference` endpoints nor dey work. Di Azure AI Inference beta SDK (`azure-ai-inference`) wey dis page small small bin dey use before, e sef [retired on August 26, 2026](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> Di samples wey dey below now dey use di [OpenAI SDK](https://github.com/openai/openai-python) to run for OpenAI-compatible endpoint. You fit use either:
> - **Microsoft Foundry** (cloud, you need Azure subscription): deploy Phi model and use `https://<resource>.openai.azure.com/openai/v1/`. Check [Getting started with Microsoft Foundry](./AzureAIFoundry_QuickStart.md) and [Migrate from Azure AI Inference SDK to OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
> - **Foundry Local** (e dey run for your own device, no need Azure subscription): check [Phi in Foundry Local](../01.Introduction/02/07.FoundryLocal.md).

## Setup

Di samples go read three environment variables:

| Variable | Microsoft Foundry | Foundry Local |
| --- | --- | --- |
| `OPENAI_BASE_URL` | `https://<resource>.openai.azure.com/openai/v1/` | `http://localhost:<port>/v1` (you go get di port from `foundry server status`) |
| `OPENAI_API_KEY` | Di API key wey your Foundry resource get | Any value wey no empty, example `none` |
| `MODEL` | Your deployment name, example deployment of `Phi-4-mini-instruct` | Di model ID wey `foundry model list --loaded --verbose` go show after you start model like `foundry run phi-4-mini` |

If you dey use bash:
```
export OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
export OPENAI_API_KEY="<your-api-key>"
export MODEL="<your-phi-deployment-name>"
```
If you dey use powershell:

```
$Env:OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
$Env:OPENAI_API_KEY="<your-api-key>"
$Env:MODEL="<your-phi-deployment-name>"
```

If you dey use Windows command prompt:

```
set OPENAI_BASE_URL=https://<resource>.openai.azure.com/openai/v1/
set OPENAI_API_KEY=<your-api-key>
set MODEL=<your-phi-deployment-name>
```

To use Microsoft Entra ID instead make you use API key with Microsoft Foundry, check di [migration guide](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).

## Python Sample

### Install dependencies
Install OpenAI SDK using pip:

```
pip install openai
```
### Run simple code sample

Dis sample na basic call to di chat completion API. Di call dey synchronous.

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

### Run multi-turn conversation

Dis sample dey show how to do multi-turn conversation with chat completion API. If you dey use di model for chat app, you go need manage di history of di conversation and send di latest messages to di model.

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

### Stream di output

To get beta user experience, you go want to stream di response from di model so dat di first token fit show early and you no go wait long for answer dem.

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

### Install dependencies

Install Node.js, then open terminal for your folder and run:

```
npm install openai
```

For each code snippet wey dey below, copy the content put am for file sample.mjs and run am wit node sample.mjs.

### Run simple code sample

Dis sample dey show basic call to di chat completion API.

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

### Run multi-turn conversation

Dis sample dey show multi-turn conversation with chat completion API. If you dey use di model for chat app, you go need manage di history of di conversation and send di latest messages to di model.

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

### Stream di output
To get beta user experience, you go want to stream di response from di model so dat di first token fit show early and you no go wait long for answer.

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

### Run basic code sample

Paste dis one for bash shell. Microsoft Foundry go read di key from `api-key` header; Foundry Local no go check am.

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
### Run multi-turn conversation

Call di chat completion API and pass di chat history:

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
### Stream di output

Dis na example of how you fit call di endpoint and stream di response.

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

### Disclosures

Make you remember say as you dey interact wit model, you dey experiment wit AI, so di content fit get mistake.

If you use Microsoft Foundry, make sure say you configure your deployment content filters to fit your needs.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->