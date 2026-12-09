# Phi quickstart with Microsoft Foundry and the OpenAI SDK

Make basic, multi-turn and streaming chat requests with Microsoft Foundry Models, or use Microsoft Foundry Local on your device.

These samples previously used GitHub Models, which was retired in July 2026.

## Set up the provider

Complete the [shared Foundry setup](../../code/README-foundry.md) first. It covers Azure subscription and project prerequisites, deployments, **Cognitive Services OpenAI User** RBAC, `az login`, local installation and hardware. Set `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` and the deployment variables in the process environment before starting the examples.

Use the `/openai/v1/` resource endpoint for cloud inference. This API version is part of the URL; don't add a dated `api-version` query parameter. For local inference, copy the public `/v1/` endpoint and full loaded model ID from the CLI.

## Python

From the repository root, install the pinned dependencies and make the shared helper importable:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

In bash, use `export PYTHONPATH="$PWD/code"`. Save each snippet as `sample.py` and run `python sample.py` from this terminal.

### Make a basic request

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

### Continue a conversation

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

### Stream a response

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

Use the tested [TypeScript client factory](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) for the same provider selection and authentication. In the [extension folder](../../../../code/09.UpdateSamples/Aug/vscode/phiext/), run:

```powershell
npm ci
npm run compile-tests
```

Save this JavaScript example as `sample.cjs` in that folder and run `node sample.cjs` from the terminal where you configured the environment variables:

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

The factory uses the pinned `openai` and `@azure/identity` packages. It doesn't load `.env` automatically outside the VS Code debugger. See the [extension README](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) to run the full Copilot Chat participant.

## REST

For cloud inference, use a short-lived Entra token by default. In bash with Azure CLI installed and signed in:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

For multi-turn chat, send the conversation's user and assistant messages as shown in the Python example. To stream, add `"stream": true` to the JSON body and use `curl --no-buffer`.

For the explicit API-key fallback, replace the bearer header with `-H "api-key: $FOUNDRY_API_KEY"`. Don't print tokens or enable shell tracing. For local inference, use `FOUNDRY_LOCAL_ENDPOINT` and `FOUNDRY_LOCAL_MODEL`, and omit the authentication header entirely.

## Responsible use and references

Model output can be incorrect. Review generated content and configure the cloud deployment's content filters for your requirements.

- [Current OpenAI SDK migration patterns](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Endpoint, versioning, token scope and RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Azure CLI token command](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Foundry Local commands](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->