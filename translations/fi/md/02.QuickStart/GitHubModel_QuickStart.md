# Phi pikaopas Microsoft Foundryn ja OpenAI SDK:n kanssa

Tee perus-, monikierros- ja suoratoistokeskustelupyyntöjä Microsoft Foundry -malleilla tai käytä Microsoft Foundry Localia laitteellasi.

Nämä esimerkit käyttivät aiemmin GitHub-malleja, jotka poistettiin käytöstä heinäkuussa 2026.

## Palveluntarjoajan asennus

Suorita ensin [jaettu Foundryn asennus](../../code/README-foundry.md). Se kattaa Azure-tilauksen ja projektin esivaatimukset, käyttöönotot, **Cognitive Services OpenAI User** -RBAC:n, `az login`, paikallisen asennuksen ja laitteiston. Aseta `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` ja käyttöönoton muuttujat prosessiympäristöön ennen esimerkkien aloittamista.

Käytä `/openai/v1/` -resurssin päätettä pilvipohjaiseen päätelmään. Tämän API-version osa on URL:ssa; älä lisää päivättyä `api-version` -kyselyparametria. Paikalliseen päätelmään kopioi julkinen `/v1/` -pääte ja täyden ladatun mallin tunnus CLI:stä.

## Python

Asenna repositorion juuresta pakotetut riippuvuudet ja tee jaettu apuohjelma importoitavaksi:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

Bashissa käytä `export PYTHONPATH="$PWD/code"`. Tallenna kukin koodinpätkä tiedostoksi `sample.py` ja suorita `python sample.py` tästä päätelaitteesta.

### Tee peruspyyntö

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

### Jatka keskustelua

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

### Suoratoista vastaus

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

Käytä testattua [TypeScript-asiakastehdasta](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) saman palveluntarjoajan valintaan ja todennukseen. [Laajennuskansiossa](../../../../code/09.UpdateSamples/Aug/vscode/phiext) suorita:

```powershell
npm ci
npm run compile-tests
```

Tallenna tämä JavaScript-esimerkki tiedostoksi `sample.cjs` kyseiseen kansioon ja suorita `node sample.cjs` siitä terminaalista, jossa määrittelit ympäristömuuttujat:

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

Tehdas käyttää pakotettuja `openai` ja `@azure/identity` -paketteja. Se ei lataa `.env` automaattisesti VS Code -debuggerin ulkopuolella. Katso [laajennuksen README](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) suorittaaksesi koko Copilot Chat -osallistujan.

## REST

Pilvipohjaiseen päätelmään käytä oletuksena lyhytaikaista Entra-tokenia. Bashissa, kun Azure CLI on asennettu ja olet kirjautunut sisään:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Monikierroskeskusteluun lähetä keskustelun käyttäjän ja avustajan viestit kuten Python-esimerkissä on näytetty. Suoratoistoon lisää JSON-runkoon `"stream": true` ja käytä `curl --no-buffer`.

Selkeän API-avaimen varatilalle korvaa hallintatunniste-otsikko `-H "api-key: $FOUNDRY_API_KEY"`:lla. Älä tulosta tokeneita tai ota käyttöön kuoren jäljitystä. Paikalliseen päätelmään käytä `FOUNDRY_LOCAL_ENDPOINT` ja `FOUNDRY_LOCAL_MODEL`, ja jätä todennusotsikko kokonaan pois.

## Vastuullinen käyttö ja viitteet

Mallin tuotos voi olla virheellinen. Tarkista luotu sisältö ja määritä pilvikäyttöönoton sisältösuodattimet vaatimustesi mukaisesti.

- [Nykyiset OpenAI SDK:n siirtymismallit](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Päätepiste, versiointi, tokenin laajuus ja RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Azure CLI:n tokentilauskäsky](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Foundry Local -komennot](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->