# Phi quickstart wit Microsoft Foundry and OpenAI SDK

Make basic, multi-turn and streaming chat requests wit Microsoft Foundry Models, or use Microsoft Foundry Local for your device.

These samples bin dey use GitHub Models before, wey dem retire for July 2026.

## Set up di provider

First complete di [shared Foundry setup](../../code/README-foundry.md). E cover Azure subscription and project prerequisites, deployments, **Cognitive Services OpenAI User** RBAC, `az login`, local installation and hardware. Set `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` and di deployment variables for di process environment before you start di examples.

Use di `/openai/v1/` resource endpoint for cloud inference. Dis API version na part of di URL; no add dated `api-version` query parameter. For local inference, copy di public `/v1/` endpoint and full loaded model ID from di CLI.

## Python

From di repository root, install di pinned dependencies and make di shared helper importable:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

For bash, use `export PYTHONPATH="$PWD/code"`. Save each snippet as `sample.py` and run `python sample.py` from dis terminal.

### Make basic request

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

### Continue conversation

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

### Stream response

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

## JavaScript and TypeScript

Use di tested [TypeScript client factory](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) for di same provider selection and authentication. For di [extension folder](../../../../code/09.UpdateSamples/Aug/vscode/phiext/), run:

```powershell
npm ci
npm run compile-tests
```

Save dis JavaScript example as `sample.cjs` for dat folder and run `node sample.cjs` from di terminal where you configure di environment variables:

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

Di factory dey use di pinned `openai` and `@azure/identity` packages. E no dey automatically load `.env` outside di VS Code debugger. Check di [extension README](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) to run di full Copilot Chat participant.

## REST

For cloud inference, use short-lived Entra token by default. For bash wit Azure CLI wey you don install and sign in:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

For multi-turn chat, send di conversation user and assistant messages as di Python example show. To stream, add `"stream": true` to di JSON body and use `curl --no-buffer`.

For di explicit API-key fallback, replace di bearer header wit `-H "api-key: $FOUNDRY_API_KEY"`. No print tokens or enable shell tracing. For local inference, use `FOUNDRY_LOCAL_ENDPOINT` and `FOUNDRY_LOCAL_MODEL`, and leave out di authentication header completely.

## Responsible use and references

Model output fit wrong. Review generated content and configure di cloud deployment content filters to match your requirements.

- [Current OpenAI SDK migration patterns](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Endpoint, versioning, token scope and RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Azure CLI token command](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Foundry Local commands](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->