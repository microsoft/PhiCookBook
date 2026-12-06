# Microsoft Foundry మరియు OpenAI SDKతో Phi త్వరిత ప్రారంభం

Microsoft Foundry Modelsతో ప్రాథమిక, బహుళ టర్న్ మరియు స్ట్రీమింగ్ చాట్ అభ్యర్థనలను చేయండి లేదా మీ పరికరంలో Microsoft Foundry Localను ఉపయోగించండి.

ఈ నమూనాలు గతంలో GitHub Modelsను ఉపయోగించేవి; అది జూలై 2026లో నిలిపివేయబడింది.

## ప్రొవైడర్‌ను సెటప్ చేయండి

ముందుగా [సాధారణ Foundry సెటప్](../../code/README-foundry.md)ను పూర్తి చేయండి. అందులో Azure సబ్‌స్క్రిప్షన్ మరియు ప్రాజెక్ట్ ముందస్తు అవసరాలు, డిప్లాయ్‌మెంట్లు, **Cognitive Services OpenAI User** RBAC, `az login`, స్థానిక ఇన్‌స్టాలేషన్ మరియు హార్డ్‌వేర్ వివరాలు ఉన్నాయి. ఉదాహరణలను ప్రారంభించడానికి ముందు ప్రాసెస్ ఎన్విరాన్‌మెంట్‌లో `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` మరియు డిప్లాయ్‌మెంట్ వేరియబుల్స్‌ను సెట్ చేయండి.

క్లౌడ్ ఇన్‌ఫరెన్స్ కోసం `/openai/v1/` రిసోర్స్ ఎండ్‌పాయింట్‌ను ఉపయోగించండి. ఈ API వెర్షన్ URLలో భాగంగా ఉంటుంది; తేదీ ఉన్న `api-version` క్వెరీ పరామితిని జోడించవద్దు. స్థానిక ఇన్‌ఫరెన్స్ కోసం CLI నుంచి పబ్లిక్ `/v1/` ఎండ్‌పాయింట్‌ను మరియు పూర్తి లోడ్ చేసిన మోడల్ IDని కాపీ చేయండి.

## Python

రిపోజిటరీ రూట్ నుంచి పిన్ చేసిన డిపెండెన్సీలను ఇన్‌స్టాల్ చేసి, సాధారణ హెల్పర్‌ను ఇంపోర్ట్ చేయగలిగేలా చేయండి:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

bashలో `export PYTHONPATH="$PWD/code"`ను ఉపయోగించండి. ప్రతి స్నిపెట్‌ను `sample.py`గా సేవ్ చేసి, ఈ టెర్మినల్ నుంచి `python sample.py`ను అమలు చేయండి.

### ప్రాథమిక అభ్యర్థన చేయండి

```python
from foundry_client import create_model_client

client, model = create_model_client()
response = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the capital of France?"},
    ],
    temperature=1.0,
    max_tokens=1000,
    top_p=1.0,
)
print(response.choices[0].message.content)
client.close()
```

### సంభాషణను కొనసాగించండి

```python
from foundry_client import create_model_client

client, model = create_model_client()
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is the capital of France?"},
    {"role": "assistant", "content": "The capital of France is Paris."},
    {"role": "user", "content": "What about Spain?"},
]
response = client.chat.completions.create(model=model, messages=messages)
print(response.choices[0].message.content)
client.close()
```

### ప్రతిస్పందనను స్ట్రీమ్ చేయండి

```python
from foundry_client import create_model_client

client, model = create_model_client()
response = client.chat.completions.create(
    model=model,
    stream=True,
    messages=[{"role": "user", "content": "Give me 5 good reasons why I should exercise every day."}],
)
for update in response:
    if update.choices:
        print(update.choices[0].delta.content or "", end="")
client.close()
```

## JavaScript మరియు TypeScript

అదే ప్రొవైడర్ ఎంపిక మరియు ప్రామాణీకరణ కోసం పరీక్షించిన [TypeScript క్లయింట్ ఫ్యాక్టరీ](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts)ని ఉపయోగించండి. [ఎక్స్‌టెన్షన్ ఫోల్డర్](../../../../code/09.UpdateSamples/Aug/vscode/phiext/)లో ఈ కమాండ్‌ను అమలు చేయండి:

```powershell
npm ci
npm run compile-tests
```

ఈ JavaScript ఉదాహరణను ఆ ఫోల్డర్‌లో `sample.cjs`గా సేవ్ చేసి, మీరు ఎన్విరాన్‌మెంట్ వేరియబుల్స్‌ను కాన్ఫిగర్ చేసిన టెర్మినల్ నుంచి `node sample.cjs`ను అమలు చేయండి:

```javascript
const { createModelClient } = require("./out/modelClient.js");

async function main() {
    const { client, model } = createModelClient();
    const messages = [
        { role: "system", content: "You are a helpful assistant." },
        { role: "user", content: "What is the capital of France?" },
    ];
    const response = await client.chat.completions.create({ model, messages });
    const answer = response.choices[0]?.message.content;
    if (!answer) {
        throw new Error("The model returned no answer.");
    }
    console.log(answer);

    messages.push({ role: "assistant", content: answer });
    messages.push({ role: "user", content: "What about Spain?" });
    const stream = await client.chat.completions.create({ model, messages, stream: true });
    for await (const chunk of stream) {
        process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
    }
}

main().catch(error => {
    console.error(error);
    process.exitCode = 1;
});
```

ఫ్యాక్టరీ పిన్ చేసిన `openai` మరియు `@azure/identity` ప్యాకేజీలను ఉపయోగిస్తుంది. VS Code డీబగ్గర్ వెలుపల అది `.env`ను స్వయంచాలకంగా లోడ్ చేయదు. పూర్తి Copilot Chat పార్టిసిపెంట్‌ను అమలు చేయడానికి [ఎక్స్‌టెన్షన్ README](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) చూడండి.

## REST

క్లౌడ్ ఇన్‌ఫరెన్స్ కోసం డిఫాల్ట్‌గా స్వల్పకాలిక Entra టోకెన్‌ను ఉపయోగించండి. Azure CLI ఇన్‌స్టాల్ చేసి, సైన్ ఇన్ చేసిన bashలో:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

బహుళ టర్న్ చాట్ కోసం Python ఉదాహరణలో చూపినట్లుగా సంభాషణలోని యూజర్ మరియు అసిస్టెంట్ సందేశాలను పంపండి. స్ట్రీమ్ చేయడానికి JSON బాడీకి `"stream": true`ను జోడించి, `curl --no-buffer`ను ఉపయోగించండి.

స్పష్టంగా ఎంచుకునే API కీ ప్రత్యామ్నాయం కోసం bearer హెడర్ స్థానంలో `-H "api-key: $FOUNDRY_API_KEY"`ను ఉపయోగించండి. టోకెన్‌లను ప్రింట్ చేయవద్దు లేదా షెల్ ట్రేసింగ్‌ను ప్రారంభించవద్దు. స్థానిక ఇన్‌ఫరెన్స్ కోసం `FOUNDRY_LOCAL_ENDPOINT` మరియు `FOUNDRY_LOCAL_MODEL`లను ఉపయోగించి, ప్రామాణీకరణ హెడర్‌ను పూర్తిగా వదిలేయండి.

## బాధ్యతాయుత వినియోగం మరియు సూచనలు

మోడల్ అవుట్‌పుట్ తప్పుగా ఉండవచ్చు. రూపొందించిన కంటెంట్‌ను సమీక్షించి, మీ అవసరాలకు అనుగుణంగా క్లౌడ్ డిప్లాయ్‌మెంట్ కంటెంట్ ఫిల్టర్‌లను కాన్ఫిగర్ చేయండి.

- [ప్రస్తుత OpenAI SDK మైగ్రేషన్ విధానాలు](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [ఎండ్‌పాయింట్, వెర్షనింగ్, టోకెన్ స్కోప్ మరియు RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Azure CLI టోకెన్ కమాండ్](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Foundry Local కమాండ్లు](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->