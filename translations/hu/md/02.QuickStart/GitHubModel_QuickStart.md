# Phi gyorsindítás a Microsoft Foundry és az OpenAI SDK segítségével

Alapvető, többfordulós és streaming chat kéréseket hajthat végre Microsoft Foundry modellekkel, vagy használhatja a Microsoft Foundry Local-t a készülékén.

Ezek a példák korábban GitHub modelleket használtak, amelyeket 2026 júliusában kivontak.

## A szolgáltató beállítása

Először fejezze be a [közös Foundry beállítást](../../code/README-foundry.md). Ez magában foglalja az Azure előfizetés és projekt előfeltételeket, telepítéseket, **Cognitive Services OpenAI User** RBAC-ot, `az login`, helyi telepítést és hardvert. A példák indítása előtt állítsa be a `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` és az üzembe helyezési változókat a folyamat környezetben.

A felhőalapú inferenciához használja a `/openai/v1/` erőforrás végpontot. Ez az API verzió része az URL-nek; ne adjon hozzá dátummal ellátott `api-version` lekérdezési paramétert. Helyi inferenciához másolja a nyilvános `/v1/` végpontot és a CLI-ből a teljes betöltött modellazonosítót.

## Python

A tárház gyökeréből telepítse a rögzített függőségeket, és tegye beimportálhatóvá a közös segédet:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

Bash-ben használja a `export PYTHONPATH="$PWD/code"`-t. Mentse el minden kódrészletet `sample.py` néven, majd futtassa a `python sample.py`-t ebből a terminálból.

### Alap kérelem készítése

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

### Beszélgetés folytatása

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

### Válasz streamelése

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

## JavaScript és TypeScript

Használja a kipróbált [TypeScript kliens gyárat](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) ugyanahhoz a szolgáltató kiválasztáshoz és hitelesítéshez. A [bővítmény mappájában](../../../../code/09.UpdateSamples/Aug/vscode/phiext/) futtassa:

```powershell
npm ci
npm run compile-tests
```

Mentse el ezt a JavaScript példát `sample.cjs` néven abban a mappában, majd futtassa a `node sample.cjs`-t abból a terminálból, ahol beállította a környezeti változókat:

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

A gyár a rögzített `openai` és `@azure/identity` csomagokat használja. A `.env` nem töltődik be automatikusan a VS Code hibakeresőjén kívül. Lásd a [bővítmény README-jét](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) a teljes Copilot Chat részvevő futtatásához.

## REST

Felhőalapú inferenciához alapértelmezés szerint rövid életű Entra tokent használ. Bash-ben, ha telepítve és bejelentkezve van az Azure CLI:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Többfordulós chathez küldje el a beszélgetés felhasználói és asszisztens üzeneteit, ahogy a Python példában látható. Streaminghez adjon hozzá `"stream": true`-t a JSON törzshöz, és használja a `curl --no-buffer`-t.

Az egyértelmű API-kulcs visszaeséshez cserélje ki a bearer fejlécet `-H "api-key: $FOUNDRY_API_KEY"`-ra. Ne nyomtassa ki a tokeneket, és ne engedélyezze a shell nyomkövetést. Helyi inferenciánál használja a `FOUNDRY_LOCAL_ENDPOINT`-t és `FOUNDRY_LOCAL_MODEL`-t, és hagyja el teljesen a hitelesítési fejlécet.

## Felelős használat és hivatkozások

A modell kimenete helytelen lehet. Nézze át a generált tartalmat, és konfigurálja a felhő üzembe helyezés tartalomszűrőit az igényeinek megfelelően.

- [Jelenlegi OpenAI SDK migrációs minták](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Végpont, verziózás, token jogosultságok és RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Azure CLI token parancs](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Foundry Local parancsok](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->