# Snabbstart för Phi med Microsoft Foundry och OpenAI SDK

Gör grundläggande chattbegäranden, chattbegäranden med flera turer och strömmande chattbegäranden med Microsoft Foundry Models, eller använd Microsoft Foundry Local på din enhet.

Dessa exempel använde tidigare GitHub Models, som avvecklades i juli 2026.

## Konfigurera leverantören

Slutför först den [gemensamma installationsguiden för Foundry](../../code/README-foundry.md). Den beskriver förutsättningar för Azure-prenumeration och projekt, distributioner, **Cognitive Services OpenAI User** RBAC, `az login`, lokal installation och maskinvara. Ange `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` och distributionsvariablerna i processmiljön innan du startar exemplen.

Använd resursslutpunkten `/openai/v1/` för molninferens. Den här API-versionen ingår i URL:en; lägg inte till en daterad frågeparameter `api-version`. För lokal inferens kopierar du den publika slutpunkten `/v1/` och det fullständiga laddade modell-ID:t från CLI-verktyget.

## Python

Installera de versionslåsta beroendena från lagringsplatsens rot och gör den gemensamma hjälpfunktionen tillgänglig för import:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

Använd `export PYTHONPATH="$PWD/code"` i bash. Spara varje kodexempel som `sample.py` och kör `python sample.py` från den här terminalen.

### Gör en grundläggande begäran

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

### Fortsätt en konversation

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

### Strömma ett svar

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

## JavaScript och TypeScript

Använd den testade [TypeScript-klientfabriken](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) för samma leverantörsval och autentisering. Kör följande i [tilläggsmappen](../../../../code/09.UpdateSamples/Aug/vscode/phiext/):

```powershell
npm ci
npm run compile-tests
```

Spara det här JavaScript-exemplet som `sample.cjs` i den mappen och kör `node sample.cjs` från terminalen där du konfigurerade miljövariablerna:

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

Fabriken använder de versionslåsta paketen `openai` och `@azure/identity`. Den läser inte in `.env` automatiskt utanför VS Code-felsökaren. Se [tilläggets README-fil](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) för att köra den fullständiga Copilot Chat-deltagaren.

## REST

För molninferens använder du som standard en kortlivad Entra-token. I bash med Azure CLI installerat och inloggning slutförd:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

För chatt med flera turer skickar du konversationens användar- och assistentmeddelanden enligt Python-exemplet. För strömning lägger du till `"stream": true` i JSON-innehållet och använder `curl --no-buffer`.

För den uttryckligen angivna reservlösningen med API-nyckel ersätter du bearer-headern med `-H "api-key: $FOUNDRY_API_KEY"`. Skriv inte ut token och aktivera inte skalspårning. För lokal inferens använder du `FOUNDRY_LOCAL_ENDPOINT` och `FOUNDRY_LOCAL_MODEL` och utelämnar autentiseringsheadern helt.

## Ansvarsfull användning och referenser

Modellens utdata kan vara felaktiga. Granska genererat innehåll och konfigurera molndistributionens innehållsfilter efter dina krav.

- [Aktuella migreringsmönster för OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Slutpunkt, versionshantering, tokenomfång och RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Tokenkommando för Azure CLI](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Kommandon för Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->