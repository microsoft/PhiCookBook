# Rýchly štart Phi s Microsoft Foundry a OpenAI SDK

Vykonávajte základné, viackolové a streamované chatovacie požiadavky pomocou modelov Microsoft Foundry alebo použite Microsoft Foundry Local na svojom zariadení.

Tieto príklady predtým používali GitHub Models, ktorý bol ukončený v júli 2026.

## Nastavte poskytovateľa

Najprv dokončite [zdieľané nastavenie Foundry](../../code/README-foundry.md). Pokrýva požiadavky na predplatné Azure a projekt, nasadenia, **Cognitive Services OpenAI User** RBAC, `az login`, lokálnu inštaláciu a hardvér. Nastavte `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` a premenné nasadenia v prostredí procesu pred spustením príkladov.

Na cloudové inferencovanie používajte zdrojový endpoint `/openai/v1/`. Táto verzia API je súčasťou URL; nepridávajte dátovaný parameter dotazu `api-version`. Pre lokálne inferencovanie skopírujte verejný endpoint `/v1/` a plný identifikátor načítaného modelu z CLI.

## Python

Z koreňového adresára repozitára nainštalujte pripnuté závislosti a umožnite import zdieľaného pomocníka:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

V bashe používajte `export PYTHONPATH="$PWD/code"`. Uložte každý útržok ako `sample.py` a spustite `python sample.py` z tohto terminálu.

### Vykonajte základnú požiadavku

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

### Pokračujte v konverzácii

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

### Streamujte odpoveď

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

## JavaScript a TypeScript

Použite testovanú [TypeScript client factory](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) pre rovnaký výber poskytovateľa a autentifikáciu. V [rozšírení priečinka](../../../../code/09.UpdateSamples/Aug/vscode/phiext/) spustite:

```powershell
npm ci
npm run compile-tests
```

Tento JavaScript príklad uložte ako `sample.cjs` v tom priečinku a spustite `node sample.cjs` z terminálu, kde ste nastavili premenné prostredia:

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

Factory používa pripnuté balíčky `openai` a `@azure/identity`. Automaticky nenačíta `.env` mimo debuggra VS Code. Pozrite si [README rozšírenia](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md), aby ste spustili plného účastníka Copilot Chat.

## REST

Pre cloudové inferencovanie používajte predvolene krátkodobý token Entra. V bashe s nainštalovaným a prihláseným Azure CLI:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Pre viackolový chat odošlite užívateľské a asistenčné správy konverzácie, ako je to ukázané v príklade Python. Na streamovanie pridajte `"stream": true` do JSON tela a použite `curl --no-buffer`.

Pre explicitné záložné riešenie API kľúčom nahraďte hlavičku "bearer" s `-H "api-key: $FOUNDRY_API_KEY"`. Netlačte tokeny ani nezapínajte sledovanie shellu. Pre lokálne inferencovanie používajte `FOUNDRY_LOCAL_ENDPOINT` a `FOUNDRY_LOCAL_MODEL` a úplne vynechajte autentifikačnú hlavičku.

## Zodpovedné používanie a odkazy

Výstup modelu môže byť nesprávny. Skontrolujte vygenerovaný obsah a nastavte obsahové filtre cloudového nasadenia podľa vašich požiadaviek.

- [Aktuálne vzory migrácie OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Endpoint, verzovanie, rozsah tokenov a RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Príkaz tokenu Azure CLI](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Príkazy Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->