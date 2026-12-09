# Hitri začetek za Phi z Microsoft Foundry in OpenAI SDK

Z modeli Microsoft Foundry Models pošiljajte osnovne, večkratne in pretočne zahteve za klepet ali pa uporabite Microsoft Foundry Local v svoji napravi.

Ti vzorci so prej uporabljali GitHub Models, ki je bil ukinjen julija 2026.

## Nastavitev ponudnika

Najprej dokončajte [skupno nastavitev Foundry](../../code/README-foundry.md). Vključuje predpogoje za naročnino in projekt Azure, uvedbe, RBAC **Cognitive Services OpenAI User**, `az login`, lokalno namestitev in strojno opremo. Pred začetkom primerov v okolju procesa nastavite `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` in spremenljivke za uvedbo.

Za sklepanje v oblaku uporabite končno točko vira `/openai/v1/`. Ta različica API-ja je del URL-ja; ne dodajajte datiranega parametra poizvedbe `api-version`. Za lokalno sklepanje iz CLI-ja kopirajte javno končno točko `/v1/` in celoten ID naloženega modela.

## Python

Iz korenske mape repozitorija namestite pripete odvisnosti in omogočite uvoz skupnega pomočnika:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

V bashu uporabite `export PYTHONPATH="$PWD/code"`. Vsak izsek shranite kot `sample.py` in v tem terminalu zaženite `python sample.py`.

### Pošljite osnovno zahtevo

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

### Nadaljujte pogovor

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

### Prejemajte pretočni odgovor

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

## JavaScript in TypeScript

Za enako izbiro ponudnika in preverjanje pristnosti uporabite preizkušeno [tovarno odjemalcev TypeScript](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts). V [mapi razširitve](../../../../code/09.UpdateSamples/Aug/vscode/phiext) zaženite:

```powershell
npm ci
npm run compile-tests
```

Ta primer JavaScript shranite kot `sample.cjs` v to mapo in zaženite `node sample.cjs` v terminalu, v katerem ste nastavili spremenljivke okolja:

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

Tovarna uporablja pripeta paketa `openai` in `@azure/identity`. Zunaj razhroščevalnika VS Code ne naloži samodejno `.env`. Oglejte si [datoteko README razširitve](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md), če želite zagnati celotnega udeleženca Copilot Chat.

## REST

Za sklepanje v oblaku privzeto uporabite kratkotrajni žeton Entra. V bashu z nameščenim in prijavljenim Azure CLI:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Za večkratni klepet pošljite uporabniška in pomočnikova sporočila pogovora, kot je prikazano v primeru Python. Za pretakanje dodajte `"stream": true` v telo JSON in uporabite `curl --no-buffer`.

Za izrecno nadomestno možnost s ključem API zamenjajte glavo bearer z `-H "api-key: $FOUNDRY_API_KEY"`. Ne izpisujte žetonov in ne omogočite beleženja ukazov lupine. Za lokalno sklepanje uporabite `FOUNDRY_LOCAL_ENDPOINT` in `FOUNDRY_LOCAL_MODEL` ter povsem izpustite glavo za preverjanje pristnosti.

## Odgovorna uporaba in reference

Izhod modela je lahko napačen. Preglejte ustvarjeno vsebino in konfigurirajte filtre vsebine uvedbe v oblaku glede na svoje zahteve.

- [Trenutni vzorci migracije OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Končna točka, različice, obseg žetona in RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Ukaz žetona Azure CLI](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Ukazi Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->