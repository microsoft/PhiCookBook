# Phi sparčioji pradžia su Microsoft Foundry ir OpenAI SDK

Pateikite pagrindines, kelių etapų ir srautines pokalbių užklausas naudodami Microsoft Foundry Models arba naudokite Microsoft Foundry Local savo įrenginyje.

Anksčiau šiuose pavyzdžiuose buvo naudojama GitHub Models, kurios veikla baigta 2026 m. liepą.

## Teikėjo nustatymas

Pirmiausia atlikite [bendrą Foundry sąranką](../../../../code/README-foundry.md). Joje aprašomos Azure prenumeratos ir projekto prielaidos, diegimai, **Cognitive Services OpenAI User** RBAC, `az login`, vietinis diegimas ir aparatinė įranga. Prieš paleisdami pavyzdžius, proceso aplinkoje nustatykite `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` ir diegimo kintamuosius.

Debesijos išvadoms generuoti naudokite `/openai/v1/` ištekliaus galinį tašką. Ši API versija yra URL dalis, todėl nepridėkite datuoto `api-version` užklausos parametro. Vietinėms išvadoms generuoti iš CLI nukopijuokite viešąjį `/v1/` galinį tašką ir visą įkelto modelio ID.

## Python

Saugyklos šakniniame aplanke įdiekite fiksuotų versijų priklausomybes ir pasirūpinkite, kad būtų galima importuoti bendrą pagalbinį modulį:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

Bash aplinkoje naudokite `export PYTHONPATH="$PWD/code"`. Kiekvieną kodo fragmentą išsaugokite kaip `sample.py` ir šiame terminale paleiskite `python sample.py`.

### Pagrindinės užklausos pateikimas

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

### Pokalbio tęsimas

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

### Srautinis atsakymo perdavimas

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

## JavaScript ir TypeScript

Tam pačiam teikėjo pasirinkimui ir autentifikavimui naudokite išbandytą [TypeScript kliento kūrimo funkciją](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts). [Plėtinio aplanke](../../../../code/09.UpdateSamples/Aug/vscode/phiext/) paleiskite:

```powershell
npm ci
npm run compile-tests
```

Išsaugokite šį JavaScript pavyzdį tame aplanke kaip `sample.cjs` ir paleiskite `node sample.cjs` terminale, kuriame nustatėte aplinkos kintamuosius:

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

Kūrimo funkcija naudoja fiksuotų versijų paketus `openai` ir `@azure/identity`. Už VS Code derintuvo ribų ji automatiškai neįkelia `.env`. Kaip paleisti visą Copilot Chat dalyvį, žr. [plėtinio README](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md).

## REST

Debesijos išvadoms generuoti pagal numatytuosius nustatymus naudokite trumpai galiojantį Entra atpažinimo ženklą. Bash aplinkoje, įdiegę Azure CLI ir prisijungę, paleiskite:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Kelių etapų pokalbiui siųskite naudotojo ir asistento pranešimus, kaip parodyta Python pavyzdyje. Srautiniam perdavimui pridėkite `"stream": true` prie JSON turinio ir naudokite `curl --no-buffer`.

Jei aiškiai pasirenkate atsarginį API rakto būdą, pakeiskite Bearer antraštę į `-H "api-key: $FOUNDRY_API_KEY"`. Nespausdinkite atpažinimo ženklų ir neįjunkite apvalkalo komandų sekimo. Vietinėms išvadoms naudokite `FOUNDRY_LOCAL_ENDPOINT` ir `FOUNDRY_LOCAL_MODEL`, o autentifikavimo antraštės visai nesiųskite.

## Atsakingas naudojimas ir nuorodos

Modelio atsakymas gali būti neteisingas. Peržiūrėkite sugeneruotą turinį ir sukonfigūruokite debesijoje įdiegto modelio turinio filtrus pagal savo reikalavimus.

- [Dabartiniai perėjimo prie OpenAI SDK būdai](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Galinis taškas, versijos, atpažinimo ženklo aprėptis ir RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Azure CLI atpažinimo ženklo komanda](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Foundry Local komandos](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->