# Phi rask start med Microsoft Foundry og OpenAI SDK

Lag grunnleggende, flere turer og strømmende chatteforespørsler med Microsoft Foundry-modeller, eller bruk Microsoft Foundry Local på din enhet.

Disse eksemplene brukte tidligere GitHub-modeller, som ble avviklet i juli 2026.

## Sett opp leverandøren

Fullfør først [delt Foundry-oppsett](../../code/README-foundry.md). Det dekker forutsetninger for Azure-abonnement og prosjekt, distribusjoner, **Cognitive Services OpenAI User** RBAC, `az login`, lokal installasjon og maskinvare. Sett `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` og distribusjonsvariablene i prosessmiljøet før du starter eksemplene.

Bruk `/openai/v1/` ressursendepunktet for skyinferenz. Denne API-versjonen er en del av URL-en; ikke legg til en datert `api-version` spørringsparameter. For lokal inferens, kopier det offentlige `/v1/` endepunktet og full lastet modell-ID fra CLI.

## Python

Fra repository-roten, installer de fastlåste avhengighetene og gjør den delte hjelpefunksjonen importbar:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

I bash, bruk `export PYTHONPATH="$PWD/code"`. Lagre hver kodebit som `sample.py` og kjør `python sample.py` fra dette terminalvinduet.

### Lag en grunnleggende forespørsel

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

### Fortsett en samtale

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

### Strøm et svar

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

Bruk den testede [TypeScript-klientfabrikken](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) for samme leverandørvalg og autentisering. I [utvidelsesmappen](../../../../code/09.UpdateSamples/Aug/vscode/phiext), kjør:

```powershell
npm ci
npm run compile-tests
```

Lagre dette JavaScript-eksempelet som `sample.cjs` i den mappen og kjør `node sample.cjs` fra terminalen der du har konfigurert miljøvariablene:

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

Fabrikken bruker de fastlåste `openai` og `@azure/identity` pakkene. Den laster ikke automatisk `.env` utenfor VS Code-debuggeren. Se [utvidelsens README](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) for å kjøre den fullstendige Copilot Chat-deltakeren.

## REST

For skyinferenz, bruk en kortvarig Entra-token som standard. I bash med Azure CLI installert og innlogget:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

For multi-turn chat, send samtalens bruker- og assistentmeldinger som vist i Python-eksemplet. For å strømme, legg til `"stream": true` til JSON-kroppen og bruk `curl --no-buffer`.

For eksplisitt API-nøkkelfall-back, bytt ut bærerheaderen med `-H "api-key: $FOUNDRY_API_KEY"`. Ikke skriv ut tokens eller aktiver shell-sporing. For lokal inferens, bruk `FOUNDRY_LOCAL_ENDPOINT` og `FOUNDRY_LOCAL_MODEL`, og utelat autentiseringsheaderen helt.

## Ansvarlig bruk og referanser

Modellutdata kan være feil. Gå gjennom generert innhold og konfigurer innholdsfiltrene for skyutplasseringen etter dine behov.

- [Gjeldende OpenAI SDK migrasjonsmønstre](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Endepunkt, versjonering, token-omfang og RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Azure CLI token-kommando](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Foundry Local-kommandoer](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->