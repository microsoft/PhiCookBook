# Phi quickstart med Microsoft Foundry og OpenAI SDK

Lav grundlæggende, flere omgange og streaming chat-forespørgsler med Microsoft Foundry-modeller eller brug Microsoft Foundry Local på din enhed.

Disse eksempler brugte tidligere GitHub-modeller, som blev udfaset i juli 2026.

## Opsæt leverandøren

Fuldfør først [fælles Foundry-opsætning](../../code/README-foundry.md). Den dækker Azure-abonnement og projektforudsætninger, implementeringer, **Cognitive Services OpenAI User** RBAC, `az login`, lokal installation og hardware. Sæt `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` og implementeringsvariabler i procesmiljøet inden du starter eksemplerne.

Brug `/openai/v1/` ressource-endpoint for cloud-inferens. Denne API-version er en del af URL'en; tilføj ikke en dateret `api-version` query-parameter. For lokal inferens, kopiér det offentlige `/v1/` endpoint og det fulde loaded model ID fra CLI'en.

## Python

Fra repository-roden, installer de fastlåste afhængigheder og gør den fælles hjælper importerbar:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

I bash, brug `export PYTHONPATH="$PWD/code"`. Gem hver snippet som `sample.py` og kør `python sample.py` fra denne terminal.

### Lav en grundlæggende forespørgsel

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

### Fortsæt en samtale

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

### Stream et svar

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

## JavaScript og TypeScript

Brug den testede [TypeScript client factory](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) for samme leverandørvalg og autentificering. I [extensionsmappen](../../../../code/09.UpdateSamples/Aug/vscode/phiext), kør:

```powershell
npm ci
npm run compile-tests
```

Gem dette JavaScript-eksempel som `sample.cjs` i den mappe og kør `node sample.cjs` fra terminalen, hvor du har konfigureret miljøvariablerne:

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

Fabrikken bruger de fastlåste `openai` og `@azure/identity` pakker. Den loader ikke `.env` automatisk uden for VS Code-debuggeren. Se [extensions README](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) for at køre hele Copilot Chat-deltageren.

## REST

For cloud inferens, brug som standard en kortlivet Entra-token. I bash med Azure CLI installeret og logget ind:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

For multi-turn chat, send brugerens og assistentens beskeder som vist i Python-eksemplet. For streaming, tilføj `"stream": true` til JSON-body og brug `curl --no-buffer`.

For eksplicit API-nøgle fallback, erstat bearer-headeren med `-H "api-key: $FOUNDRY_API_KEY"`. Print ikke tokens eller aktiver shell-tracing. For lokal inferens, brug `FOUNDRY_LOCAL_ENDPOINT` og `FOUNDRY_LOCAL_MODEL`, og undlad autentificeringsheaderen helt.

## Ansvarligt brug og referencer

Modeloutput kan være forkert. Gennemgå genereret indhold og konfigurer cloud-implementeringens indholdsfiltre efter dine krav.

- [Nuværende OpenAI SDK-migrationsmønstre](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Endpoint, versionering, token-omfang og RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Azure CLI token-kommando](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Foundry Local kommandoer](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->