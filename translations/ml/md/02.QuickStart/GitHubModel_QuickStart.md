## GitHub മോഡലുകൾ (റിട്ടയർ ചെയ്‌തത്) - OpenAI SDK ഉപയോഗിച്ച് Phi ക്വിക് സ്റ്റാർട്ട്

> [!IMPORTANT]
> **GitHub മോഡലുകൾ 2026 ജൂലൈ 30-ന് വിരമിച്ചു** ([GitHub ചേഞ്ച്‌ലോഗ്](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)). പ്ലേഗ്രൗണ്ട്, മോഡൽ കാറ്റലോഗ്, ഇൻഫെറൻസ് API ഇനി ലഭ്യമല്ല, അതിനാൽ പഴയ `https://models.inference.ai.azure.com`, `https://models.github.ai/inference` എന്ഡ്പോയിന്റുകൾ പ്രവർത്തിക്കില്ല. ഈ പേജിന്റെ മുൻ പതിപ്പുകൾ ഉപയോഗിച്ച Azure AI Inference ബീറ്റാ SDK (`azure-ai-inference`) കൂടാതെ [2026 ആഗസ്റ്റ് 26-ന് വിരമിച്ചു](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> താഴെ കാണിച്ചുള്ള സാംപിളുകൾ ഇപ്പോൾ OpenAI-സഹജമായ എന്ഡ്പോയിന് സമീപിച്ച് [OpenAI SDK](https://github.com/openai/openai-python) ഉപയോഗിക്കുന്നു. നിങ്ങൾക്ക് ഇളം:
> - **Microsoft Foundry** (ക്ലൗഡ്, ഒരു Azure സബ്‌സ്‌ക്രിപ്‌ഷൻ ആവശ്യമാണ്): ഒരു Phi മോഡൽ ഡിപ്ലോയ് ചെയ്ത് `https://<resource>.openai.azure.com/openai/v1/` ഉപയോഗിക്കുക. [Microsoft Foundry ഉപയോഗിച്ച് ആരംഭിക്കൽ](./AzureAIFoundry_QuickStart.md)യും [Azure AI Inference SDK-യിൽ നിന്ന് OpenAI SDK-ക്കു മൈഗ്രേറ്റ് ചെയ്യൽ](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) കൂടി കാണുക.
> - **Foundry Local** (നിങ്ങളുടെ സ്വന്തം ഡിവൈസിൽ പ്രവർത്തിക്കുന്നു, Azure സബ്‌സ്‌ക്രിപ്‌ഷൻ വേണ്ട): [Foundry Local എന്ന Phi](../01.Introduction/02/07.FoundryLocal.md) കാണുക.

## ക്രമീകരണം

സാംപിളുകൾ മൂന്ന് എൻവയോൺമെന്റ് വേരബിളുകൾ വായിക്കുന്നു:

| വേരിയബിൾ | Microsoft Foundry | Foundry Local |
| --- | --- | --- |
| `OPENAI_BASE_URL` | `https://<resource>.openai.azure.com/openai/v1/` | `http://localhost:<port>/v1` (പോർട്ട് `foundry server status`-ഇൽ നിന്നു ലഭിക്കും) |
| `OPENAI_API_KEY` | നിങ്ങളുടെ Foundry റിസോർസിന്റെ API കീ | ഏതെങ്കിലും ശൂന്യമായല്ലാത്ത മൂല്യം, ഉദാഹരണത്തിന് `none` |
| `MODEL` | നിങ്ങൾ ഡിപ്ലോയ് ചെയ്ത പേര്, ഉദാഹരണത്തിന് `Phi-4-mini-instruct` ഡിപ്ലോയ്മെന്റ് | മോഡൽ ഐഡി, `foundry model list --loaded --verbose` ഉപയോഗിച്ച് കാണുന്നതും, `foundry run phi-4-mini` പോലുള്ള മോഡൽ ആരംഭിച്ചതിനുശേഷം |

നിങ്ങൾ ബാഷ് ഉപയോഗിക്കുന്നുവെങ്കിൽ:
```
export OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
export OPENAI_API_KEY="<your-api-key>"
export MODEL="<your-phi-deployment-name>"
```
powershell ഉപയോഗിയ്ക്കുന്നുവെങ്കിൽ:

```
$Env:OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
$Env:OPENAI_API_KEY="<your-api-key>"
$Env:MODEL="<your-phi-deployment-name>"
```

നിങ്ങൾ Windows കമാൻഡ് പ്രോംപ്റ്റ് ഉപയോഗിക്കുന്നുവെങ്കിൽ:

```
set OPENAI_BASE_URL=https://<resource>.openai.azure.com/openai/v1/
set OPENAI_API_KEY=<your-api-key>
set MODEL=<your-phi-deployment-name>
```

Microsoft Foundry-യിൽ API കീ-യുടെ പകരം Microsoft Entra ID ഉപയോഗിക്കാൻ [മൈഗ്രേഷൻ ഗൈഡ്](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) കാണുക.

## Python സാമ്പിൾ

### സപ്പോർട്ടുകൾ ഇൻസ്റ്റാൾ ചെയ്യുക
pip ഉപയോഗിച്ച് OpenAI SDK ഇൻസ്റ്റാൾ ചെയ്യുക:

```
pip install openai
```
### ഒരു അടിസ്ഥാന കോഡ് സാമ്പിൾ പ്രവർത്തിപ്പിക്കുക

ഈ സാമ്പിൾ ചാറ്റ് കോംപ്ലീഷൻ API-യിലേക്ക് അടിസ്ഥാനകാർഡ് കോളിന്റെയും സമന്വയം കാണിക്കുന്നു. കോൾ സമന്വിതമാണ്.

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

### ഒരു മൾട്ടി-ടേൺ സംഭാഷണം നടത്തുക

ഈ സാമ്പിൾ ചാറ്റ് കോംപ്ലീഷൻ API-യോടെയുള്ള മൾട്ടി-ടേൺ സംഭാഷണം കാണിക്കുന്നു. ചാറ്റ് ആപ്പ്ലിക്കേഷൻക്കായി മോഡൽ ഉപയോഗിക്കുമ്പോൾ, ആ സംഭാഷണത്തിന്റെ ചരിത്രം മാനേജുചെയ്യാനും ഏറ്റവും പുതിയ സന്ദേശങ്ങൾ മോഡലിലേക്ക് അയയ്ക്കാനും നിങ്ങൾക്ക് കഴിയും.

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

### ഔട്ട്‌പുട്ട് സ്റ്റ്രീം ചെയ്യുക

മികച്ച ഉപയോക്തൃ അനുഭവത്തിനായി, മോഡലിന്റെ പ്രതികരണത്തെ స్ట്രീം ചെയ്യാൻ നിങ്ങള് ആഗ്രഹിക്കും, അതിലൂടെ ആദ്യ ടോക്കൻ നേരത്തേ കാണുകയും നീണ്ട പ്രതികരണങ്ങൾക്കായി കാത്തിരിക്കേണ്ടതില്ല.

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
## ജാവാസ്ക്രിപ്റ്റ് 

### സപ്പോർട്ടുകൾ ഇൻസ്റ്റാൾ ചെയ്യുക

Node.js ഇൻസ്റ്റാൾ ചെയ്ത്, നിങ്ങളുടെ ഫോൾഡറിൽ ഒരു ടെർമിനൽ തുറന്ന് താഴെ ഉള്ളത് പ്രവർത്തിപ്പിക്കുക:

```
npm install openai
```

താഴെ കാണുന്ന കോഡ് സ്നിപ്പറ്റുകൾ ഓരോന്നും sample.mjs എന്ന ഫയലിൽ കോപ്പി ചെയ്ത് node sample.mjs ആയി ഓടിക്കുക.

### ഒരു അടിസ്ഥാന കോഡ് സാമ്പിൾ പ്രവർത്തിപ്പിക്കുക

ഈ സാമ്പിൾ ചാറ്റ് കോംപ്ലീഷൻ API-യിലേക്ക് അടിസ്ഥാനകാർഡ് കോളിന്റെയും സമന്വയം കാണിക്കുന്നു.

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

### ഒരു മൾട്ടി-ടേൺ സംഭാഷണം നടത്തുക

ഈ സാമ്പിൾ ചാറ്റ് കോംപ്ലീഷൻ API-യോടെയുള്ള മൾട്ടി-ടേൺ സംഭാഷണം കാണിക്കുന്നു. ചാറ്റ് ആപ്പ്ലിക്കേഷൻക്കായി മോഡൽ ഉപയോഗിക്കുമ്പോൾ, ആ സംഭാഷണത്തിന്റെ इतिहासം മാനേജുചെയ്യാനും ഏറ്റവും പുതിയ സന്ദേശങ്ങൾ മോഡലിലേക്ക് അയയ്ക്കാനുമാണ് നിങ്ങൾക്ക് കഴിയുക.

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

### ഔട്ട്‌പുട്ട് സ്റ്റ്രീം ചെയ്യുക
മികച്ച ഉപയോക്തൃ അനുഭവത്തിനായി, മോഡലിന്റെ പ്രതികരണത്തെ സ്റ്റ്രീം ചെയ്യാൻ നിങ്ങൾ ആഗ്രഹിക്കും, അത് ആദ്യ ടോക്കൺ നേരത്തേ കാണിച്ചുകൊണ്ടും നീണ്ട പ്രതികരണങ്ങൾക്കായി കാത്തിരിക്കേണ്ടതില്ലാതിരിക്കും.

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

### ഒരു അടിസ്ഥാന കോഡ് സാമ്പിൾ പ്രവർത്തിപ്പിക്കുക

താഴെ കാണുന്ന കോഡ് ബാഷ് ശെല്ലിലേക്ക് പകർത്തുക. Microsoft Foundry `api-key` ഹെഡറിൽ നിന്നാകും കീ വായിക്കണം; Foundry Local അത് കണ്ടത്തരുത്.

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
### ഒരു മൾട്ടി-ടേൺ സംഭാഷണം നടത്തുക

ചാറ്റ് കോംപ്ലീഷൻ API കോളും ചാറ്റ് ചരിത്രവും പാസാക്കുക:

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
### ഔട്ട്പുട്ട് സ്റ്റ്രീം ചെയ്യുക

ഇത് എന്ഡ്പോയിന്റിൽ കോളു ചെയ്ത് പ്രതികരണം സ്റ്റ്രീം ചെയ്യുന്നതിന്റെ ഒരു ഉദാഹരണമാണ്.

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

### അറിയിപ്പുകൾ

മോഡലുമായി ഇടപഴകുമ്പോൾ, നിങ്ങൾ AI-ഇൽ പരീക്ഷണം നടത്തുന്നുണ്ടെന്ന് ഓർക്കുക, അതിനാൽ ഉള്ളടക്കത്തിലെ പിശകുകൾ ഉണ്ടാകാം.

Microsoft Foundry ഉപയോഗിച്ചാൽ, നിങ്ങളുടെ ആവശ്യങ്ങൾക്ക് അനുയോജ്യമായി നിങ്ങളുടെ ഡിപ്ലോയ്‌മെന്റിന്റെ ഉള്ളടക്ക ഫിൽട്ടറുകൾ ക്രമീകരിക്കുക.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->