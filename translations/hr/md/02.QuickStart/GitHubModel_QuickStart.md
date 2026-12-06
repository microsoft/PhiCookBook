# Phi brzi početak uz Microsoft Foundry i OpenAI SDK

Uputite osnovne, višekružne i streaming zahtjeve za chat pomoću modela Microsoft Foundry ili upotrijebite Microsoft Foundry Local na svom uređaju.

Ovi su primjeri prije koristili GitHub Models, koji je ukinut u srpnju 2026.

## Postavljanje davatelja usluge

Najprije dovršite [zajedničko postavljanje Foundryja](../../code/README-foundry.md). Obuhvaća preduvjete za pretplatu na Azure i projekt, implementacije, RBAC ulogu **Cognitive Services OpenAI User**, `az login`, lokalnu instalaciju i hardver. Postavite `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` i varijable implementacije u okruženju procesa prije pokretanja primjera.

Za inferenciju u oblaku upotrijebite krajnju točku resursa `/openai/v1/`. Ta je verzija API-ja dio URL-a; nemojte dodavati datirani parametar upita `api-version`. Za lokalnu inferenciju kopirajte javnu krajnju točku `/v1/` i puni ID učitanog modela iz CLI-ja.

## Python

U korijenu repozitorija instalirajte ovisnosti sa zaključanim verzijama i omogućite uvoz zajedničkog pomoćnog modula:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

U bashu upotrijebite `export PYTHONPATH="$PWD/code"`. Spremite svaki isječak kao `sample.py` i pokrenite `python sample.py` iz ovog terminala.

### Uputite osnovni zahtjev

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

### Nastavite razgovor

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

### Strujno šaljite odgovor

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

## JavaScript i TypeScript

Upotrijebite provjerenu [tvornicu klijenata za TypeScript](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) za isti odabir davatelja usluge i provjeru autentičnosti. U [mapi proširenja](../../../../code/09.UpdateSamples/Aug/vscode/phiext) pokrenite:

```powershell
npm ci
npm run compile-tests
```

Spremite ovaj primjer JavaScripta kao `sample.cjs` u tu mapu i pokrenite `node sample.cjs` iz terminala u kojem ste konfigurirali varijable okruženja:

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

Tvornica upotrebljava pakete `openai` i `@azure/identity` sa zaključanim verzijama. Ne učitava automatski `.env` izvan programa za ispravljanje pogrešaka VS Codea. Pogledajte [README proširenja](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) da biste pokrenuli punog sudionika Copilot Chata.

## REST

Za inferenciju u oblaku zadano upotrijebite kratkotrajni token Entra. U bashu s instaliranim i prijavljenim Azure CLI-jem:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Za višekružni chat pošaljite korisničke i asistentove poruke razgovora kao što je prikazano u primjeru za Python. Za strujno slanje dodajte `"stream": true` u JSON tijelo i upotrijebite `curl --no-buffer`.

Za izričitu zamjensku mogućnost API ključa zamijenite zaglavlje bearer s `-H "api-key: $FOUNDRY_API_KEY"`. Nemojte ispisivati tokene ni omogućiti praćenje ljuske. Za lokalnu inferenciju upotrijebite `FOUNDRY_LOCAL_ENDPOINT` i `FOUNDRY_LOCAL_MODEL` te u potpunosti izostavite zaglavlje za provjeru autentičnosti.

## Odgovorna upotreba i reference

Izlaz modela može biti netočan. Pregledajte generirani sadržaj i konfigurirajte filtre sadržaja implementacije u oblaku prema svojim zahtjevima.

- [Aktualni obrasci migracije OpenAI SDK-a](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Krajnja točka, upravljanje verzijama, opseg tokena i RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Naredba tokena za Azure CLI](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Naredbe za Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->