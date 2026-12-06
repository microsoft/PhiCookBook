# Microsoft Foundry மற்றும் OpenAI SDK உடன் Phi விரைவுத் தொடக்கம்

Microsoft Foundry Models மூலம் அடிப்படை, பல முறை உரையாடல் மற்றும் streaming அரட்டைக் கோரிக்கைகளை அனுப்பவும் அல்லது உங்கள் சாதனத்தில் Microsoft Foundry Local ஐப் பயன்படுத்தவும்.

இந்த மாதிரிகள் முன்பு GitHub Models ஐப் பயன்படுத்தின; அது ஜூலை 2026 இல் நிறுத்தப்பட்டது.

## வழங்குநரை அமைத்தல்

முதலில் [பொதுவான Foundry அமைவை](../../code/README-foundry.md) முடிக்கவும். அது Azure சந்தா மற்றும் திட்ட முன்தேவைகள், deployments, **Cognitive Services OpenAI User** RBAC, `az login`, உள்ளூர் நிறுவல் மற்றும் வன்பொருள் ஆகியவற்றை விளக்குகிறது. எடுத்துக்காட்டுகளைத் தொடங்கும் முன் செயல்முறைச் சூழலில் `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` மற்றும் deployment மாறிகளை அமைக்கவும்.

கிளவுட் inference க்கு `/openai/v1/` வள endpoint ஐப் பயன்படுத்தவும். இந்த API பதிப்பு URL இன் ஒரு பகுதியாக உள்ளது; தேதியிட்ட `api-version` query அளவுருவைச் சேர்க்க வேண்டாம். உள்ளூர் inference க்கு CLI இலிருந்து பொது `/v1/` endpoint மற்றும் ஏற்றப்பட்ட மாதிரியின் முழு ID ஐ நகலெடுக்கவும்.

## Python

களஞ்சியத்தின் மூலக் கோப்புறையிலிருந்து, நிலையான பதிப்புகளில் குறிப்பிடப்பட்ட சார்புகளை நிறுவி, பொதுவான உதவிச் செயல்பாட்டை import செய்யக்கூடியதாக அமைக்கவும்:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

bash இல் `export PYTHONPATH="$PWD/code"` ஐப் பயன்படுத்தவும். ஒவ்வொரு குறியீட்டுத் துண்டையும் `sample.py` ஆகச் சேமித்து, இந்த முனையத்திலிருந்து `python sample.py` ஐ இயக்கவும்.

### அடிப்படைக் கோரிக்கையை அனுப்புதல்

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

### உரையாடலைத் தொடருதல்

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

### பதிலை streaming முறையில் பெறுதல்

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

## JavaScript மற்றும் TypeScript

அதே வழங்குநர் தேர்வு மற்றும் அங்கீகாரத்திற்குச் சோதிக்கப்பட்ட [TypeScript client factory](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) ஐப் பயன்படுத்தவும். [நீட்டிப்புக் கோப்புறையில்](../../../../code/09.UpdateSamples/Aug/vscode/phiext/) பின்வருவதை இயக்கவும்:

```powershell
npm ci
npm run compile-tests
```

இந்த JavaScript எடுத்துக்காட்டை அந்தக் கோப்புறையில் `sample.cjs` ஆகச் சேமித்து, சூழல் மாறிகளை உள்ளமைத்த முனையத்திலிருந்து `node sample.cjs` ஐ இயக்கவும்:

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

Factory, நிலையான பதிப்புகளில் குறிப்பிடப்பட்ட `openai` மற்றும் `@azure/identity` தொகுப்புகளைப் பயன்படுத்துகிறது. VS Code பிழைத்திருத்திக்கு வெளியே அது `.env` ஐத் தானாக ஏற்றுவதில்லை. முழுமையான Copilot Chat பங்கேற்பாளரை இயக்க [நீட்டிப்பு README](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) ஐப் பார்க்கவும்.

## REST

கிளவுட் inference க்கு இயல்பாகக் குறுகிய காலம் செல்லுபடியாகும் Entra token ஐப் பயன்படுத்தவும். Azure CLI நிறுவப்பட்டு உள்நுழைந்துள்ள bash இல்:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

பல முறை அரட்டைக்கு, Python எடுத்துக்காட்டில் காட்டியபடி உரையாடலின் பயனர் மற்றும் உதவியாளர் செய்திகளை அனுப்பவும். Streaming க்கு JSON body இல் `"stream": true` ஐச் சேர்த்து `curl --no-buffer` ஐப் பயன்படுத்தவும்.

வெளிப்படையான API விசை மாற்று முறைக்கு, bearer header ஐ `-H "api-key: $FOUNDRY_API_KEY"` கொண்டு மாற்றவும். Token களை அச்சிடவோ shell tracing ஐ இயக்கவோ வேண்டாம். உள்ளூர் inference க்கு `FOUNDRY_LOCAL_ENDPOINT` மற்றும் `FOUNDRY_LOCAL_MODEL` ஐப் பயன்படுத்தி, அங்கீகார header ஐ முழுமையாகத் தவிர்க்கவும்.

## பொறுப்பான பயன்பாடு மற்றும் மேற்கோள்கள்

மாதிரியின் வெளியீடு தவறாக இருக்கலாம். உருவாக்கப்பட்ட உள்ளடக்கத்தை மதிப்பாய்வு செய்து, உங்கள் தேவைகளுக்கு ஏற்ப கிளவுட் deployment இன் உள்ளடக்க வடிப்பான்களை உள்ளமைக்கவும்.

- [தற்போதைய OpenAI SDK இடம்பெயர்வு முறைகள்](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Endpoint, பதிப்பு நிர்வாகம், token வரம்பு மற்றும் RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Azure CLI token கட்டளை](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Foundry Local கட்டளைகள்](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->