# Phi-quickstart met Microsoft Foundry en de OpenAI SDK

Dien basale chatverzoeken, verzoeken voor gesprekken met meerdere beurten en streamingverzoeken in met Microsoft Foundry Models, of gebruik Microsoft Foundry Local op je apparaat.

Deze voorbeelden gebruikten eerder GitHub Models, dat in juli 2026 is beëindigd.

## De provider instellen

Voltooi eerst de [gedeelde Foundry-installatie](../../code/README-foundry.md). Deze behandelt de vereisten voor een Azure-abonnement en -project, implementaties, **Cognitive Services OpenAI User**-RBAC, `az login`, lokale installatie en hardware. Stel `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` en de implementatievariabelen in de procesomgeving in voordat je de voorbeelden start.

Gebruik het resource-eindpunt `/openai/v1/` voor inferentie in de cloud. Deze API-versie maakt deel uit van de URL; voeg geen gedateerde queryparameter `api-version` toe. Kopieer voor lokale inferentie het openbare eindpunt `/v1/` en de volledige ID van het geladen model uit de CLI.

## Python

Installeer vanuit de hoofdmap van de repository de vastgepinde afhankelijkheden en zorg dat de gedeelde hulpfunctie kan worden geïmporteerd:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

Gebruik in bash `export PYTHONPATH="$PWD/code"`. Sla elk codefragment op als `sample.py` en voer `python sample.py` uit vanuit deze terminal.

### Een basisverzoek indienen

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

### Een gesprek voortzetten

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

### Een antwoord streamen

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

## JavaScript en TypeScript

Gebruik de geteste [TypeScript-clientfactory](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) voor dezelfde providerselectie en verificatie. Voer in de [extensiemap](../../../../code/09.UpdateSamples/Aug/vscode/phiext/) het volgende uit:

```powershell
npm ci
npm run compile-tests
```

Sla dit JavaScript-voorbeeld in die map op als `sample.cjs` en voer `node sample.cjs` uit vanuit de terminal waarin je de omgevingsvariabelen hebt geconfigureerd:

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

De factory gebruikt de vastgepinde pakketten `openai` en `@azure/identity`. Buiten de VS Code-debugger laadt deze `.env` niet automatisch. Zie de [README van de extensie](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) om de volledige Copilot Chat-deelnemer uit te voeren.

## REST

Gebruik voor inferentie in de cloud standaard een kort geldig Entra-token. Voer in bash met de Azure CLI geïnstalleerd en aangemeld het volgende uit:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Stuur voor een chat met meerdere beurten de gebruikers- en assistentberichten van het gesprek mee, zoals in het Python-voorbeeld. Voeg voor streaming `"stream": true` toe aan de JSON-body en gebruik `curl --no-buffer`.

Vervang voor de expliciete terugval op een API-sleutel de bearer-header door `-H "api-key: $FOUNDRY_API_KEY"`. Druk geen tokens af en schakel shelltracering niet in. Gebruik voor lokale inferentie `FOUNDRY_LOCAL_ENDPOINT` en `FOUNDRY_LOCAL_MODEL` en laat de verificatieheader volledig weg.

## Verantwoord gebruik en referenties

Modeluitvoer kan onjuist zijn. Controleer gegenereerde inhoud en configureer de inhoudsfilters van de cloudimplementatie volgens je vereisten.

- [Huidige migratiepatronen voor de OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Eindpunt, versiebeheer, tokenbereik en RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Azure CLI-opdracht voor tokens](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Foundry Local-opdrachten](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->