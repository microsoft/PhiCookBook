# Rychlý start Phi s Microsoft Foundry a OpenAI SDK

Provádějte základní, vícetahové a streamovací chatové požadavky s Microsoft Foundry Models, nebo použijte Microsoft Foundry Local na svém zařízení.

Tyto příklady dříve používaly GitHub Models, které bylo ukončeno v červenci 2026.

## Nastavte poskytovatele

Nejprve dokončete [sdílené nastavení Foundry](../../code/README-foundry.md). Pokrývá předpoklady pro Azure předplatné a projekt, nasazení, **Cognitive Services OpenAI User** RBAC, `az login`, lokální instalaci a hardware. Nastavte `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` a proměnné nasazení v procesovém prostředí před spuštěním příkladů.

Pro cloudové inferování použijte koncový bod zdroje `/openai/v1/`. Tato verze API je součástí URL; nepřidávejte zastaralý parametr `api-version` v dotazu. Pro lokální inferování zkopírujte veřejný koncový bod `/v1/` a plnou ID načteného modelu z CLI.

## Python

Ze základního adresáře repozitáře nainstalujte připnuté závislosti a zpřístupněte sdílený pomocný modul:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

V bashi použijte `export PYTHONPATH="$PWD/code"`. Uložte každý úryvek jako `sample.py` a spusťte `python sample.py` z tohoto terminálu.

### Proveďte základní požadavek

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

### Pokračujte v konverzaci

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

### Streamujte odpověď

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

Použijte testovanou [fabriku klienta TypeScript](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) pro stejný výběr poskytovatele a autentizaci. V [adresáři rozšíření](../../../../code/09.UpdateSamples/Aug/vscode/phiext/) spusťte:

```powershell
npm ci
npm run compile-tests
```

Uložte tento příklad JavaScriptu jako `sample.cjs` v dané složce a spusťte `node sample.cjs` z terminálu, kde jste nakonfigurovali proměnné prostředí:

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

Fabrika používá připnuté balíčky `openai` a `@azure/identity`. `.env` se mimo VS Code debugger nenačítá automaticky. Viz [README rozšíření](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) pro spuštění plného účastníka Copilot Chat.

## REST

Pro cloudové inferování použijte výchozí krátkodobý token Entra. V bashi s nainstalovaným a přihlášeným Azure CLI:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Pro vícetahový chat odesílejte uživatelské a asistenční zprávy konverzace tak, jak ukazuje příklad v Pythonu. Pro streaming přidejte `"stream": true` do těla JSON a použijte `curl --no-buffer`.

Pro explicitní náhradní řešení pomocí API klíče nahraďte hlavičku bearer za `-H "api-key: $FOUNDRY_API_KEY"`. Nevypisujte tokeny ani nezapínejte sledování shellu. Pro lokální inferenci použijte `FOUNDRY_LOCAL_ENDPOINT` a `FOUNDRY_LOCAL_MODEL` a hlavičku autentizace zcela vynechejte.

## Zodpovědné použití a odkazy

Výsledky modelu mohou být nesprávné. Přezkoumejte generovaný obsah a nakonfigurujte filtry obsahu cloudového nasazení podle svých požadavků.

- [Aktuální vzory migrace OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Koncové body, verzování, rozsah tokenu a RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Příkaz tokenu Azure CLI](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Příkazy Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->