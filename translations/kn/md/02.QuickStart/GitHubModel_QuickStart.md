# Microsoft Foundry ಮತ್ತು OpenAI SDK ಜೊತೆಗೆ Phi ತ್ವರಿತ ಪ್ರಾರಂಭ

Microsoft Foundry Models ಬಳಸಿ ಮೂಲ, ಬಹು ಸುತ್ತಿನ ಮತ್ತು ಸ್ಟ್ರೀಮಿಂಗ್ ಚಾಟ್ ವಿನಂತಿಗಳನ್ನು ಮಾಡಿ ಅಥವಾ ನಿಮ್ಮ ಸಾಧನದಲ್ಲಿ Microsoft Foundry Local ಬಳಸಿ.

ಈ ಮಾದರಿಗಳು ಹಿಂದೆ GitHub Models ಅನ್ನು ಬಳಸುತ್ತಿದ್ದವು; ಆ ಸೇವೆಯನ್ನು ಜುಲೈ 2026ರಲ್ಲಿ ನಿವೃತ್ತಿಗೊಳಿಸಲಾಯಿತು.

## ಪೂರೈಕೆದಾರರನ್ನು ಸೆಟಪ್ ಮಾಡಿ

ಮೊದಲು [ಹಂಚಿಕೆಯ Foundry ಸೆಟಪ್](../../code/README-foundry.md) ಪೂರ್ಣಗೊಳಿಸಿ. ಅದು Azure ಚಂದಾದಾರಿಕೆ ಮತ್ತು ಯೋಜನೆಯ ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು, ನಿಯೋಜನೆಗಳು, **Cognitive Services OpenAI User** RBAC, `az login`, ಸ್ಥಳೀಯ ಸ್ಥಾಪನೆ ಮತ್ತು ಹಾರ್ಡ್‌ವೇರ್ ಅನ್ನು ಒಳಗೊಂಡಿದೆ. ಉದಾಹರಣೆಗಳನ್ನು ಪ್ರಾರಂಭಿಸುವ ಮೊದಲು ಪ್ರಕ್ರಿಯೆಯ ಪರಿಸರದಲ್ಲಿ `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` ಮತ್ತು ನಿಯೋಜನೆ ವೇರಿಯಬಲ್‌ಗಳನ್ನು ಹೊಂದಿಸಿ.

ಕ್ಲೌಡ್ ಇನ್ಫರೆನ್ಸ್‌ಗಾಗಿ `/openai/v1/` ಸಂಪನ್ಮೂಲ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಬಳಸಿ. ಈ API ಆವೃತ್ತಿಯು URL ನ ಭಾಗವಾಗಿದೆ; ದಿನಾಂಕವಿರುವ `api-version` ಕ್ವೆರಿ ಪ್ಯಾರಾಮೀಟರ್ ಸೇರಿಸಬೇಡಿ. ಸ್ಥಳೀಯ ಇನ್ಫರೆನ್ಸ್‌ಗಾಗಿ CLI ನಿಂದ ಸಾರ್ವಜನಿಕ `/v1/` ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು ಪೂರ್ಣ ಲೋಡ್ ಮಾಡಲಾದ ಮಾದರಿ ID ನಕಲಿಸಿ.

## Python

ರೆಪೊಸಿಟರಿಯ ಮೂಲ ಡೈರೆಕ್ಟರಿಯಿಂದ ನಿಗದಿತ ಆವೃತ್ತಿಗಳ ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ ಮತ್ತು ಹಂಚಿಕೆಯ ಸಹಾಯಕವನ್ನು ಆಮದು ಮಾಡಿಕೊಳ್ಳಲು ಲಭ್ಯವಾಗುವಂತೆ ಮಾಡಿ:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

bash ನಲ್ಲಿ `export PYTHONPATH="$PWD/code"` ಬಳಸಿ. ಪ್ರತಿಯೊಂದು ಕೋಡ್ ತುಣುಕನ್ನು `sample.py` ಆಗಿ ಉಳಿಸಿ ಮತ್ತು ಈ ಟರ್ಮಿನಲ್‌ನಿಂದ `python sample.py` ರನ್ ಮಾಡಿ.

### ಮೂಲ ವಿನಂತಿಯನ್ನು ಮಾಡಿ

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

### ಸಂಭಾಷಣೆಯನ್ನು ಮುಂದುವರಿಸಿ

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

### ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಸ್ಟ್ರೀಮ್ ಮಾಡಿ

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

## JavaScript ಮತ್ತು TypeScript

ಅದೇ ಪೂರೈಕೆದಾರರ ಆಯ್ಕೆ ಮತ್ತು ದೃಢೀಕರಣಕ್ಕಾಗಿ ಪರೀಕ್ಷಿತ [TypeScript ಕ್ಲೈಂಟ್ ಫ್ಯಾಕ್ಟರಿ](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) ಬಳಸಿ. [ವಿಸ್ತರಣೆ ಫೋಲ್ಡರ್](../../../../code/09.UpdateSamples/Aug/vscode/phiext/) ನಲ್ಲಿ ಇದನ್ನು ರನ್ ಮಾಡಿ:

```powershell
npm ci
npm run compile-tests
```

ಈ JavaScript ಉದಾಹರಣೆಯನ್ನು ಆ ಫೋಲ್ಡರ್‌ನಲ್ಲಿ `sample.cjs` ಆಗಿ ಉಳಿಸಿ ಮತ್ತು ನೀವು ಪರಿಸರ ವೇರಿಯಬಲ್‌ಗಳನ್ನು ಸಂರಚಿಸಿದ ಟರ್ಮಿನಲ್‌ನಿಂದ `node sample.cjs` ರನ್ ಮಾಡಿ:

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

ಫ್ಯಾಕ್ಟರಿ ನಿಗದಿತ ಆವೃತ್ತಿಗಳ `openai` ಮತ್ತು `@azure/identity` ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಬಳಸುತ್ತದೆ. VS Code ಡೀಬಗರ್‌ನ ಹೊರಗೆ ಅದು `.env` ಅನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಲೋಡ್ ಮಾಡುವುದಿಲ್ಲ. ಸಂಪೂರ್ಣ Copilot Chat ಭಾಗವಹಿಸುವಿಕೆಯನ್ನು ರನ್ ಮಾಡಲು [ವಿಸ್ತರಣೆ README](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) ನೋಡಿ.

## REST

ಕ್ಲೌಡ್ ಇನ್ಫರೆನ್ಸ್‌ಗಾಗಿ ಡೀಫಾಲ್ಟ್ ಆಗಿ ಅಲ್ಪಾವಧಿಯ Entra ಟೋಕನ್ ಬಳಸಿ. Azure CLI ಸ್ಥಾಪಿಸಿ ಸೈನ್ ಇನ್ ಮಾಡಿದ ನಂತರ bash ನಲ್ಲಿ:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

ಬಹು ಸುತ್ತಿನ ಚಾಟ್‌ಗಾಗಿ Python ಉದಾಹರಣೆಯಲ್ಲಿ ತೋರಿಸಿದಂತೆ ಸಂಭಾಷಣೆಯ ಬಳಕೆದಾರ ಮತ್ತು ಸಹಾಯಕ ಸಂದೇಶಗಳನ್ನು ಕಳುಹಿಸಿ. ಸ್ಟ್ರೀಮ್ ಮಾಡಲು JSON ಬಾಡಿಗೆ `"stream": true` ಸೇರಿಸಿ ಮತ್ತು `curl --no-buffer` ಬಳಸಿ.

API ಕೀಯನ್ನು ಸ್ಪಷ್ಟ ಪರ್ಯಾಯವಾಗಿ ಬಳಸಲು bearer ಹೆಡರ್ ಅನ್ನು `-H "api-key: $FOUNDRY_API_KEY"` ನಿಂದ ಬದಲಿಸಿ. ಟೋಕನ್‌ಗಳನ್ನು ಮುದ್ರಿಸಬೇಡಿ ಅಥವಾ ಶೆಲ್ ಟ್ರೇಸಿಂಗ್ ಸಕ್ರಿಯಗೊಳಿಸಬೇಡಿ. ಸ್ಥಳೀಯ ಇನ್ಫರೆನ್ಸ್‌ಗಾಗಿ `FOUNDRY_LOCAL_ENDPOINT` ಮತ್ತು `FOUNDRY_LOCAL_MODEL` ಬಳಸಿ ಮತ್ತು ದೃಢೀಕರಣ ಹೆಡರ್ ಅನ್ನು ಸಂಪೂರ್ಣವಾಗಿ ಬಿಟ್ಟುಬಿಡಿ.

## ಜವಾಬ್ದಾರಿಯುತ ಬಳಕೆ ಮತ್ತು ಉಲ್ಲೇಖಗಳು

ಮಾದರಿಯ ಔಟ್‌ಪುಟ್ ತಪ್ಪಾಗಿರಬಹುದು. ರಚಿಸಲಾದ ವಿಷಯವನ್ನು ಪರಿಶೀಲಿಸಿ ಮತ್ತು ನಿಮ್ಮ ಅಗತ್ಯಗಳಿಗೆ ಅನುಗುಣವಾಗಿ ಕ್ಲೌಡ್ ನಿಯೋಜನೆಯ ವಿಷಯ ಫಿಲ್ಟರ್‌ಗಳನ್ನು ಸಂರಚಿಸಿ.

- [ಪ್ರಸ್ತುತ OpenAI SDK ವಲಸೆ ವಿಧಾನಗಳು](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [ಎಂಡ್‌ಪಾಯಿಂಟ್, ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ, ಟೋಕನ್ ವ್ಯಾಪ್ತಿ ಮತ್ತು RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Azure CLI ಟೋಕನ್ ಆಜ್ಞೆ](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Foundry Local ಆಜ್ಞೆಗಳು](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->