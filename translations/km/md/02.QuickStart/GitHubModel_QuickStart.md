## ម៉ូដែល GitHub (បានដកចេញ) - Phi Quickstart ជាមួយ OpenAI SDK

> [!IMPORTANT]
> **ម៉ូដែល GitHub ត្រូវបានដកចេញនៅថ្ងៃទី ៣០ ខែកក្កដា ២០២៦** ([GitHub changelog](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/))។ ទីលានលេង កាតាឡុកម៉ូដែល និង API សំណូមពរមិនអាចប្រើបានទៀត, ដូច្នេះចំណុចបញ្ចប់ `https://models.inference.ai.azure.com` និង `https://models.github.ai/inference` ជា​ចាស់​មិនដំណើរការ​ទៀត។ SDK Azure AI Inference beta (`azure-ai-inference`) ដែលជាម៉ូឌែលចាស់នៃ​ទំព័រនេះក៏បាន [ដកចេញនៅថ្ងៃទី ២៦ ខែសីហា ២០២៦](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages) ផងដែរ។
>
> ឧទាហរណ៍ខាងក្រោមឥឡូវនេះប្រើ [OpenAI SDK](https://github.com/openai/openai-python) ជាមួយចំណុចបញ្ចប់ត្រូវនឹង OpenAI។ អ្នកអាចប្រើ:
> - **Microsoft Foundry** (ពពក, តម្រូវឲ្យមានការជាវ Azure): ដាក់ពង្រីកម៉ូដែល Phi ហើយប្រើ `https://<resource>.openai.azure.com/openai/v1/`។ មើល [ការចាប់ផ្តើមជាមួយ Microsoft Foundry](./AzureAIFoundry_QuickStart.md) និង [ផ្ទេរពី Azure AI Inference SDK ទៅ OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)។
> - **Foundry Local** (រត់លើឧបករណ៍ផ្ទាល់ខ្លួនអ្នក, មិនតម្រូវជាវ Azure): មើល [Phi នៅក្នុង Foundry Local](../01.Introduction/02/07.FoundryLocal.md)។

## ការតម្លើង

ឧទាហរណ៍ទាំងនេះអានបីអថេរបរិស្ថាន៖

| អថេរ | Microsoft Foundry | Foundry Local |
| --- | --- | --- |
| `OPENAI_BASE_URL` | `https://<resource>.openai.azure.com/openai/v1/` | `http://localhost:<port>/v1` (ទទួលបានច្រកពី `foundry server status`) |
| `OPENAI_API_KEY` | កូនសោ API របស់ធនធាន Foundry របស់អ្នក | តម្លៃណាមួយដែលមិនទទេ, ដូចជា `none` |
| `MODEL` | ឈ្មោះដាក់ពង្រីករបស់អ្នក, ដូចជា ពង្រីកមួយរបស់ `Phi-4-mini-instruct` | អត្តសញ្ញាណម៉ូដែលដែលបង្ហាញដោយ `foundry model list --loaded --verbose`, បន្ទាប់ពីអ្នកចាប់ផ្តើមម៉ូដែលមួយដូចជា `foundry run phi-4-mini` |

ប្រសិនបើអ្នកប្រើ bash:
```
export OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
export OPENAI_API_KEY="<your-api-key>"
export MODEL="<your-phi-deployment-name>"
```
ប្រសិនបើអ្នកនៅលើ powershell:

```
$Env:OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
$Env:OPENAI_API_KEY="<your-api-key>"
$Env:MODEL="<your-phi-deployment-name>"
```

ប្រសិនបើអ្នកប្រើ Windows command prompt:

```
set OPENAI_BASE_URL=https://<resource>.openai.azure.com/openai/v1/
set OPENAI_API_KEY=<your-api-key>
set MODEL=<your-phi-deployment-name>
```

ដើម្បីប្រើ Microsoft Entra ID ជំនួសកូនសោ API ជាមួយ Microsoft Foundry, មើល [មាគ៌ាដំណើរការ](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)។

## ឧទាហរណ៍ Python

### តំឡើងការទាមទារ
តំឡើង OpenAI SDK ដោយប្រើ pip:

```
pip install openai
```
### ប្រតិបត្តិឧទាហរណ៍កូដមូលដ្ឋាន

ឧទាហរណ៍នេះបង្ហាញពីការហៅមូលដ្ឋានទៅ API សម្រាប់បញ្ចប់ជជែក។ ការហៅគឺជា synchronous។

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

### ប្រតិបត្តិការជជែក ពហុជុំ

ឧទាហរណ៍នេះបង្ហាញពីការជជែកពហុជុំជាមួយ API បញ្ចប់ជជែក។ នៅពេលប្រើម៉ូដែលសម្រាប់កម្មវិធីជជែក អ្នកត្រូវគ្រប់គ្រងប្រវត្តិជជែកនិងផ្ញើសារ​ចុងក្រោយទៅម៉ូដែល។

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

### បញ្ចាំងលទ្ធផលជាស្ទ្រីម

ដើម្បីមានបទពិសោធន៍ប្រើប្រាស់ល្អ អ្នកនឹងចង់បញ្ចាំងចម្លើយម៉ូដែលជាស្ទ្រីមដូច្នេះសញ្ញាដំបូងបង្ហាញឆាប់ និងអ្នកចៀសវាងរង់ចាំចម្លើយយូរ។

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

### តំឡើងការទាមទារ

តំឡើង Node.js បន្ទាប់មកបើក terminal នៅក្នុងថតរបស់អ្នក ហើយរត់:

```
npm install openai
```

សម្រាប់ស្ពីបូកកូដនៅខាងក្រោមនេះ ចម្លងមាតិកាទៅក្នុងឯកសារ sample.mjs ហើយរត់ជាមួយ node sample.mjs។

### ប្រតិបត្តិឧទាហរណ៍កូដមូលដ្ឋាន

ឧទាហរណ៍នេះបង្ហាញពីការហៅមូលដ្ឋានទៅ API បញ្ចប់ជជែក។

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

### ប្រតិបត្តិការជជែក ពហុជុំ

ឧទាហរណ៍នេះបង្ហាញពីការជជែកពហុជុំជាមួយ API បញ្ចប់ជជែក។ នៅពេលប្រើម៉ូដែលសម្រាប់កម្មវិធីជជែក អ្នកត្រូវគ្រប់គ្រងប្រវត្តិជជែកនិងផ្ញើសារ​ចុងក្រោយទៅម៉ូដែល។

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

### បញ្ចាំងលទ្ធផលជាស្ទ្រីម
ដើម្បីមានបទពិសោធន៍ប្រើប្រាស់ល្អ អ្នកនឹងចង់បញ្ចាំងចម្លើយម៉ូដែលជាស្ទ្រីមដូច្នេះសញ្ញាដំបូងបង្ហាញឆាប់ និងអ្នកចៀសវាងរង់ចាំចម្លើយយូរ។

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

### ប្រតិបត្តិឧទាហរណ៍កូដមូលដ្ឋាន

បិទភ្ជាប់ខាងក្រោមទៅក្នុងមួយ bash shell។ Microsoft Foundry អានកូនសោពីក្បាល `api-key`; Foundry Local មិនអើពើវា។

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
### ប្រតិបត្តិការជជែក ពហុជុំ

ហៅ API បញ្ចប់ជជែក និងផ្ញើប្រវត្តិជជែក៖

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
### បញ្ចាំងលទ្ធផលជាស្ទ្រីម

នេះជាឧទាហរណ៍នៃការហៅចំណុចបញ្ចប់ និងបញ្ចាំងចម្លើយជាស្ទ្រីម។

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

### ការបង្ហាញ

ចងចាំពេលអន្តរកម្មជាមួយម៉ូដែល អ្នកកំពុងសាកល្បង AI ដូច្នេះកំហុសមាតិការអាចកើតឡើងបាន។

ប្រសិនបើអ្នកប្រើ Microsoft Foundry សូមកំណត់តម្លៃត្រងខ្លឹមសាររបស់ការ្តពង្រីកឲ្យបានត្រឹមត្រូវតាមតម្រូវការរបស់អ្នក។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->