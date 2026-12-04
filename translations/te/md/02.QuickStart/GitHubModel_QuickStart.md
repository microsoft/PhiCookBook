## GitHub మోడల్స్ (రిటైర్డ్) - OpenAI SDKతో Phi క్విక్‌స్టార్ట్

> [!IMPORTANT]
> **GitHub మోడల్స్ జూలై 30, 2026న రిటైర్డ్ చేయబడ్డాయి** ([GitHub చేంజ్‌లాగ్](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)). ప్లేగ్రౌండ్, మోడల్ కాటాలాగ్ మరియు ఇన్ఫరెన్స్ API ఇక అందుబాటులో లేవు, కాబట్టి పాత `https://models.inference.ai.azure.com` మరియు `https://models.github.ai/inference` ఎండ్‌పాయింట్లు పనిచేయను. ఈ పేజీకి ముందు సంస్కరణలు ఉపయోగించిన Azure AI Inference బీటా SDK (`azure-ai-inference`) కూడా [ఆగస్టు 26, 2026న రిటైర్డ్ అయ్యింది](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> క్రింద ఇచ్చిన ఉదాహరణలు ఇప్పుడు ఓపెన్‌ఎఐ అనుకూల ఎండ్‌పాయింట్‌పై [OpenAI SDK](https://github.com/openai/openai-python) ఉపయోగిస్తాయి. మీరు ఈ క్రింద ఇచ్చినవి ఉపయోగించవచ్చు:
> - **మైక్రోసాఫ్ట్ ఫౌండ్రీ** (క్లౌడ్, Azure సబ్‌స్క్రిప్షన్ అవసరం): Phi మోడల్‌ను డిప్లాయ్ చేసి `https://<resource>.openai.azure.com/openai/v1/` ఉపయోగించండి. [Microsoft Foundryతో ప్రారంభించడం](./AzureAIFoundry_QuickStart.md) మరియు [Azure AI Inference SDK నుంచి OpenAI SDKకి మారడం](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) చూడండి.
> - **ఫౌండ్రీ లోకల్** (మీ సొంత పరికరంలో నడుస్తుంది, Azure సబ్‌స్క్రిప్షన్ అవసరం లేదు): [Phi in Foundry Local](../01.Introduction/02/07.FoundryLocal.md) చూడండి.

## సెటప్

ఈ ఉదాహరణలు మూడు ఎన్విరాన్‌మెంట్ వేరియబుల్స్ చదువుతాయి:

| వేరియబుల్ | మైక్రోసాఫ్ట్ ఫౌండ్రీ | ఫౌండ్రీ లోకల్ |
| --- | --- | --- |
| `OPENAI_BASE_URL` | `https://<resource>.openai.azure.com/openai/v1/` | `http://localhost:<port>/v1` (పోర్ట్‌ను `foundry server status` నుండి పొందండి) |
| `OPENAI_API_KEY` | మీ Foundry వనరుకు API కీ | ఏదైనా ఖాళీ కాని విలువ, ఉదాహరణకు `none` |
| `MODEL` | మీ డిప్లాయ్‌మెంట్ పేరు, ఉదాహరణకి `Phi-4-mini-instruct` యొక్క డిప్లాయ్‌మెంట్ | `foundry model list --loaded --verbose` చేత చూపబడే మోడల్ ID, మీరు `foundry run phi-4-mini` వంటి మోడల్‌ను ఆరంభించిన తర్వాత |

మీరు బాష్ ఉపయోగిస్తుంటే:
```
export OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
export OPENAI_API_KEY="<your-api-key>"
export MODEL="<your-phi-deployment-name>"
```
మీరు పవర్‌షెల్ ఉపయోగిస్తుంటే:

```
$Env:OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
$Env:OPENAI_API_KEY="<your-api-key>"
$Env:MODEL="<your-phi-deployment-name>"
```

మీరు విండోస్ కమాండ్ ప్రాంప్ట్ ఉపయోగిస్తుంటే:

```
set OPENAI_BASE_URL=https://<resource>.openai.azure.com/openai/v1/
set OPENAI_API_KEY=<your-api-key>
set MODEL=<your-phi-deployment-name>
```

Microsoft Foundryతో API కీను బదులు Microsoft Entra ID ఉపయోగించాలంటే, [మైగ్రేషన్ గైడ్](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) చూడండి.

## పython ఉదాహరణ

### డిపెండెన్సీలను ఇన్‌స్టాల్ చెయ్యండి
OpenAI SDKని pip ద్వారా ఇన్‌స్టాల్ చేయండి:

```
pip install openai
```
### ఒక ప్రాథమిక కోడ్ ఉదాహరణను నడపండి

ఈ ఉదాహరణ చాట్ కంప్లిషన్ APIకి ప్రాథమిక కాల్‌ను ప్రదర్శిస్తుంది. కాల్ సింక్రోనస్.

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

### బహుళ-టర్న్ సంభాషణ నడపండి

ఈ ఉదాహరణ చాట్ కంప్లిషన్ APIతో బహుళ-టర్న్ సంభాషణను చూపిస్తుంది. చాట్ అనువర్తనానికి మోడల్ ఉపయోగిస్తున్నప్పుడు, మీరు ఆ సంభాషణ చరిత్రను నిర్వహించి, తాజా సందేశాలను మోడల్‌కు పంపించాలని ఉంటుంది.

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

### అవుట్పుట్‌ను స్ట్రీమ్ చేయండి

మెరుగైన వినియోగదారునికి అనుభవం కోసం, మోడల్ ప్రతిస్పందనను స్ట్రీమ్ చేయాలని, మొదటి టోకెన్ ముందుగానే కనిపించాలని మరియు ఎక్కువ సమయం వెయిట్ చేయకుండా ఉండాలని మీరు కోరుకుంటారు.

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
## జావాస్క్రిప్ట్ 

### డిపెండెన్సీలను ఇన్‌స్టాల్ చేయండి

Node.js ను ఇన్‌స్టాల్ చేసి, ఆ తర్వాత మీ ఫోల్డర్‌లో టెర్మినల్ ఓపెన్ చేసి రన్ చేయండి:

```
npm install openai
```

క్రిందని ప్రతి కోడ్ స్నిపెట్‌ను sample.mjs అనే ఫైల్‌లో కాపీ చేసి node sample.mjs తో నడపండి.

### ఒక ప్రాథమిక కోడ్ ఉదాహరణ నడపండి

ఈ ఉదాహరణ చాట్ కంప్లిషన్ APIకి ప్రాథమిక కాల్‌ను ప్రదర్శిస్తుంది.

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

### బహుళ-టర్న్ సంభాషణ నడపండి

ఈ ఉదాహరణ చాట్ కంప్లిషన్ APIతో బహుళ-టర్న్ సంభాషణను చూపిస్తుంది. చాట్ అప్లికేషన్ కోసం మోడల్ ఉపయోగిస్తున్నప్పుడు, మీరు ఆ సంభాషణ చరిత్రను నిర్వహించి, తాజా సందేశాలను మోడల్‌కు పంపాలి.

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

### అవుట్పుట్‌ను స్ట్రీమ్ చేయండి
మెరుగైన వినియోగదార అనుభవం కోసం, మీరు మోడల్ ప్రతిస్పందనను స్ట్రీమ్ చేయాలి, తద్వారా మొదటి టోకెన్ తొందరగా కనిపించి మీరు దీర్ఘ స్పందనల కోసం వేచి ఉండరు.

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

### ఒక ప్రాథమిక కోడ్ ఉదాహరణ నడపండి

క్రిందని బాష్ షెల్‌లో పేస్ట్ చేయండి. Microsoft Foundry సబ్‌లొకేషన్ నుండి కీని చదివి `api-key` హెడర్‌లో పంపుతుంది; Foundry Local దాన్ని నిర్లక్ష్యం చేస్తుంది.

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
### బహుళ-టర్న్ సంభాషణ నడపండి

చాట్ కంప్లిషన్ APIని కాల్ చేసి చాట్ చరిత్రను పంపండి:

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
### అవుట్పుట్‌ను స్ట్రీమ్ చేయండి

ఇది ఎండ్‌పాయింట్‌ను కాల్ చేసి ప్రతిస్పందనను స్ట్రీమ్ చేసే ఉదాహరణ.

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

### ప్రకటనలు

మోడల్‌తో పరస్పర చర్య చేస్తున్నప్పుడు మీరు AIతో ప్రయోగం చేస్తున్నారని గుర్తుంచుకోండి, అందువల్ల కంటెంట్ లో తప్పులు సంభవించవచ్చు.

మీరు Microsoft Foundry ఉపయోగిస్తే, మీ డిప్లాయ్‌మెంట్ యొక్క కంటెంట్ ఫిల్టర్స్ మీ అవసరాలకు అనుగుణంగా కాన్ఫిగర్ చేయండి.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->