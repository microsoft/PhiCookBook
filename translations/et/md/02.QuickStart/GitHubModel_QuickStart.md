# Phi kiirjuhend Microsoft Foundry ja OpenAI SDK-ga

Tee Microsoft Foundry Modelsi abil põhi-, mitmevoorulisi ja voogedastusega vestluspäringuid või kasuta oma seadmes Microsoft Foundry Localit.

Need näited kasutasid varem GitHub Modelsit, mille kasutus lõpetati 2026. aasta juulis.

## Pakkuja seadistamine

Läbi esmalt [ühine Foundry seadistusjuhend](../../code/README-foundry.md). See hõlmab Azure'i tellimuse ja projekti eeltingimusi, juurutusi, **Cognitive Services OpenAI User** RBAC-i, `az login`, kohalikku installimist ja riistvara. Enne näidete käivitamist määra protsessi keskkonnas `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` ja juurutuse muutujad.

Kasuta pilves järelduste tegemiseks ressursi lõpp-punkti `/openai/v1/`. Selle API versioon on URL-i osa; ära lisa kuupäevaga päringuparameetrit `api-version`. Kohalikuks järelduste tegemiseks kopeeri CLI-st avalik `/v1/` lõpp-punkt ja laaditud mudeli täielik ID.

## Python

Installi hoidla juurkaustas kindlatele versioonidele fikseeritud sõltuvused ja tee ühine abimoodul imporditavaks:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

Bashis kasuta `export PYTHONPATH="$PWD/code"`. Salvesta iga koodilõik failina `sample.py` ja käivita selles terminalis `python sample.py`.

### Põhipäringu tegemine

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

### Vestluse jätkamine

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

### Vastuse voogedastus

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

## JavaScript ja TypeScript

Sama pakkuja valiku ja autentimise jaoks kasuta testitud [TypeScripti klienditehast](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts). Käivita [laienduse kaustas](../../../../code/09.UpdateSamples/Aug/vscode/phiext/):

```powershell
npm ci
npm run compile-tests
```

Salvesta see JavaScripti näide selles kaustas failina `sample.cjs` ja käivita `node sample.cjs` terminalis, kus seadistasid keskkonnamuutujad:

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

Tehas kasutab kindlatele versioonidele fikseeritud pakette `openai` ja `@azure/identity`. Väljaspool VS Code'i silurit ei laadi see `.env` automaatselt. Copilot Chati täieliku osalise käivitamiseks vaata [laienduse README-faili](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md).

## REST

Kasuta pilves järelduste tegemiseks vaikimisi lühiajalist Entra luba. Bashis, kui Azure CLI on installitud ja oled sisse loginud:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Mitmevoorulise vestluse jaoks saada vestluse kasutaja ja assistendi sõnumid Pythoni näites näidatud viisil. Voogedastuseks lisa JSON-i sisusse `"stream": true` ja kasuta `curl --no-buffer`.

Selgesõnalise API võtmega varuvariandi jaoks asenda bearer-päis väärtusega `-H "api-key: $FOUNDRY_API_KEY"`. Ära väljasta lubasid ega lülita sisse kesta jälitamist. Kohalikuks järelduste tegemiseks kasuta `FOUNDRY_LOCAL_ENDPOINT` ja `FOUNDRY_LOCAL_MODEL` ning jäta autentimispäis täielikult välja.

## Vastutustundlik kasutamine ja viited

Mudeli väljund võib olla vale. Vaata genereeritud sisu üle ja seadista pilvejuurutuse sisufiltrid vastavalt oma nõuetele.

- [Praegused OpenAI SDK üleminekumustrid](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Lõpp-punkt, versioonimine, loa ulatus ja RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Azure CLI loa hankimise käsk](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Foundry Locali käsud](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->