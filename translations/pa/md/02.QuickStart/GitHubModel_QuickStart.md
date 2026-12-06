# ਮਾਈਕ੍ਰੋਸੌਫਟ ਫਾਊਂਡਰੀ ਅਤੇ OpenAI SDK ਨਾਲ ਫਾਈ ਕਿਕਸਟਾਰਟ

ਮਾਈਕ੍ਰੋਸੌਫਟ ਫਾਊਂਡਰੀ ਮਾਡਲਾਂ ਨਾਲ ਬੇਸਿਕ, ਬਹੁ-ਚੱਕਰ ਅਤੇ ਸਟਰੀਮਿੰਗ ਚੈਟ ਬੇਨਤੀ ਕਰੋਂ, ਜਾਂ ਆਪਣੇ ਜੰਤਰ 'ਤੇ ਮਾਈਕ੍ਰੋਸੌਫਟ ਫਾਊਂਡਰੀ ਲੋਕਲ ਵਰਤੋ।

ਇਹ ਨਮੂਨੇ ਪਹਿਲਾਂ GitHub ਮਾਡਲਾਂ ਵਾਪਰਦੇ ਸਨ, ਜੋ ਜੁਲਾਈ 2026 ਵਿੱਚ ਬੰਦ ਕਰ ਦਿੱਤੇ ਗਏ।

## ਪ੍ਰੋਵਾਈਡਰ ਸੈੱਟ ਕਰੋ

ਸਭ ਤੋਂ ਪਹਿਲਾਂ [ਸਾਂਝੀ ਫਾਊਂਡਰੀ ਸੈੱਟਅਪ](../../code/README-foundry.md) ਪੂਰਾ ਕਰੋ। ਇਸ ਵਿੱਚ ਏਜ਼ਯੂਰ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਅਤੇ ਪ੍ਰੋਜੈਕਟ ਦੀਆਂ ਲੋੜਾਂ, ਡਿਪਲੋਇਮੈਂਟ, **Cognitive Services OpenAI User** RBAC, `az login`, ਸਥਾਨਕ ਇੰਸਟਾਲੇਸ਼ਨ ਅਤੇ ਹਾਰਡਵੇਅਰ ਕਵਰ ਹੁੰਦੇ ਹਨ। ਉਦਾਹਰਣਾਂ ਸ਼ੁਰੂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਪ੍ਰਕਿਰਿਆ ਵਾਤਾਵਰਣ ਵਿੱਚ `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` ਅਤੇ ਡਿਪਲੋਇਮੈਂਟ ਚਰਾਂਕਾਂ ਸੈੱਟ ਕਰੋ।

ਕਲਾਉਡ ਇਨਫਰੈਂਸ ਲਈ `/openai/v1/` ਰਿਸੋਰਸ ਐਂਡਪੁਆਇੰਟ ਵਰਤੋ। ਇਸ API ਵਰਜ਼ਨ URL ਦਾ ਹਿੱਸਾ ਹੈ; ਤਾਰੀਖ ਵਾਲਾ `api-version` ਕ੍ਵੈਰੀ ਪੈਰਾਮੀਟਰ ਨਾ ਜੋੜੋ। ਸਥਾਨਕ ਇਨਫਰੈਂਸ ਲਈ CLI ਤੋਂ ਸਰਵਜਨਕ `/v1/` ਐਂਡਪੁਆਇੰਟ ਅਤੇ ਮਾਡਲ ਦਾ ਪੂਰਾ ਲੋਡ ਕੀਤਾ ID ਕਾਪੀ ਕਰੋ।

## ਪਾਇਥਾਨ

ਰਿਪੋਜ਼ਟਰੀ ਰੂਟ ਤੋਂ, ਨਿਸ਼ਚਿਤ ਡਿਪੈਂਡੈਂਸੀਜ਼ ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ ਸਾਂਝੇ ਹੈਲਪਰ ਨੂੰ ਇੰਪੋਰਟਬਲ ਬਣਾਓ:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

ਬੈਸ਼ ਵਿੱਚ, `export PYTHONPATH="$PWD/code"` ਵਰਤੋਂ। ਹਰ ਸਨਿੱਪੇਟ ਨੂੰ `sample.py` ਵਜੋਂ ਸੰਭਾਲੋ ਅਤੇ ਇਸ ਟਰਮੀਨਲ ਤੋਂ `python sample.py` ਚਲਾਓ।

### ਇੱਕ ਬੇਸਿਕ ਬੇਨਤੀ ਕਰੋ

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

### ਗੱਲਬਾਤ ਜਾਰੀ ਰੱਖੋ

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

### ਜਵਾਬ ਸਟਰੀਮ ਕਰੋ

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

## ਜਾਵਾਸਕ੍ਰਿਪਟ ਅਤੇ ਟਾਈਪਸਕ੍ਰਿਪਟ

ਉਹੀ ਪ੍ਰੋਵਾਈਡਰ ਚੋਣ ਅਤੇ ਪ੍ਰਮਾਣੀਕਰਨ ਲਈ ਜਾਂਚਿਆ ਹੋਇਆ [ਟਾਈਪਸਕ੍ਰਿਪਟ ਕਲਾਇੰਟ ਫੈਕਟਰੀ](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) ਵਰਤੋਂ। [ਇਕਸਟੈਂਸ਼ਨ ਫੋਲਡਰ](../../../../code/09.UpdateSamples/Aug/vscode/phiext/) ਵਿੱਚ ਚਲਾਓ:

```powershell
npm ci
npm run compile-tests
```

ਇਸ ਜਾਵਾਸਕ੍ਰਿਪਟ ਉਦਾਹਰਣ ਨੂੰ `sample.cjs` ਵਜੋਂ ਉਸ ਫੋਲਡਰ ਵਿੱਚ ਸਹੀ ਕਰੋ ਅਤੇ ਜਿਸ ਟਰਮੀਨਲ ਵਿੱਚ ਤੁਸੀਂ ਵਾਤਾਵਰਣ ਚਰਾਂਕਾਂ ਨੂੰ ਸੈੱਟ ਕੀਤਾ ਹੈ ਉਥੇ `node sample.cjs` ਚਲਾਓ:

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

ਫੈਕਟਰੀ ਨਿਸ਼ਚਿਤ `openai` ਅਤੇ `@azure/identity` ਪੈਕੇਜਾਂ ਦਾ ਇਸਤੇਮਾਲ ਕਰਦੀ ਹੈ। ਇਹ `.env` ਨੂੰ VS ਕੋਡ ਡੀਬੱਗਰ ਤੋਂ ਬਾਹਰ ਆਪਣੇ ਆਪ ਲੋਡ ਨਹੀਂ ਕਰਦੀ। ਪੂਰਾ Copilot Chat ਭਾਗੀਦਾਰ ਚਲਾਉਣ ਲਈ [ਇਕਸਟੈਂਸ਼ਨ README](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) ਵੇਖੋ।

## REST

ਕਲਾਉਡ ਇਨਫਰੈਂਸ ਲਈ, ਡੀਫੌਲਟ ਰੂਪ ਵਿੱਚ ਇੱਕ ਛੋਟੇ ਸਮੇਂ ਵਾਲਾ Entra ਟੋਕਨ ਵਰਤੋਂ। ਏਜ਼ਯੂਰ CLI ਇੰਸਟਾਲ ਅਤੇ ਸਾਈਨ ਇਨ ਹੋਣ ਤੇ ਬੈਸ਼ ਵਿੱਚ:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

ਬਹੁ-ਚੱਕਰ ਚੈਟ ਲਈ, ਗੱਲਬਾਤ ਦੇ ਯੂਜ਼ਰ ਅਤੇ ਸਹਾਇਕ ਸੰਦੇਸ਼ ਪਾਇਥਾਨ ਉਦਾਹਰਣ ਵਾਂਗ ਭੇਜੋ। ਸਟਰੀਮ ਕਰਨ ਲਈ, JSON ਸਰੀਰ ਵਿੱਚ `"stream": true` ਸ਼ਾਮਲ ਕਰੋ ਅਤੇ `curl --no-buffer` ਵਰਤੋਂ।

ਖਾਸ API-ਕੀ ਫੈਲਬੈਕ ਲਈ, ਬੇਅਰ ਹੈਡਰ ਨੂੰ `-H "api-key: $FOUNDRY_API_KEY"` ਨਾਲ ਬਦਲੋ। ਟੋਕਨਾਂ ਪ੍ਰਿੰਟ ਨਾ ਕਰੋ ਜਾਂ ਸ਼ੈੱਲ ਟਰੇਸਿੰਗ ਨਾ ਚਾਲੂ ਕਰੋ। ਸਥਾਨਕ ਇਨਫਰੈਂਸ ਲਈ `FOUNDRY_LOCAL_ENDPOINT` ਅਤੇ `FOUNDRY_LOCAL_MODEL` ਵਰਤੋਂ, ਅਤੇ ਪ੍ਰਮਾਣੀਕਰਨ ਹੈਡਰ ਪੂਰੀ ਤਰ੍ਹਾਂ ਛੱਡ ਦਿਓ।

## ਜ਼ਿੰਮੇਵਾਰ ਵਰਤੋਂ ਅਤੇ ਸੰਦਰਭ

ਮਾਡਲ ਦਾ ਆਉਟਪੁੱਟ ਗਲਤ ਹੋ ਸਕਦਾ ਹੈ। ਬਣਾਈ ਗਈ ਸਮੱਗਰੀ ਦੀ ਸਮੀਖਿਆ ਕਰੋ ਅਤੇ ਆਪਣੀਆਂ ਜ਼ਰੂਰਤਾਂ ਲਈ ਕਲਾਉਡ ਡਿਪਲੋਇਮੈਂਟ ਦੇ ਸਮੱਗਰੀ ਫਿਲਟਰ ਕੰਫ਼ਿਗਰ ਕਰੋ।

- [ਮੌਜੂਦਾ OpenAI SDK ਮਾਈਗਰੇਸ਼ਨ ਪੈਟਰਨ](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)।
- [ਐਂਡਪੁਆਇੰਟ, ਵਰਜ਼ਨਿੰਗ, ਟੋਕਨ ਸਕੋਪ ਅਤੇ RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)।
- [ਏਜ਼ਯੂਰ CLI ਟੋਕਨ ਕਮਾਂਡ](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token)।
- [ਫਾਊਂਡਰੀ ਲੋਕਲ ਕਮਾਂਡਾਂ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)।


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->