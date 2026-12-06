# Szybki start Phi z Microsoft Foundry i OpenAI SDK

Wykonuj podstawowe, wielokrotne i strumieniowe zapytania czatu za pomocą modeli Microsoft Foundry lub korzystaj z Microsoft Foundry Local na swoim urządzeniu.

Te przykłady wcześniej korzystały z modeli GitHub, które zostały wycofane w lipcu 2026.

## Skonfiguruj dostawcę

Najpierw zakończ [wspólną konfigurację Foundry](../../code/README-foundry.md). Obejmuje ona wymagania wstępne dotyczące subskrypcji Azure i projektu, wdrożenia, **Cognitive Services OpenAI User** RBAC, `az login`, instalację lokalną oraz sprzęt. Ustaw zmienne `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` oraz wdrożenia w środowisku procesu przed rozpoczęciem przykładów.

Użyj punktu końcowego zasobu `/openai/v1/` do inferencji w chmurze. Ta wersja API jest częścią adresu URL; nie dodawaj datowanego parametru zapytania `api-version`. Do inferencji lokalnej skopiuj publiczny punkt końcowy `/v1/` oraz pełny identyfikator załadowanego modelu z CLI.

## Python

Z katalogu głównego repozytorium zainstaluj przypięte zależności i upewnij się, że wspólny pomocnik jest importowalny:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

W bashu użyj `export PYTHONPATH="$PWD/code"`. Zapisz każdy fragment jako `sample.py` i uruchom `python sample.py` z tego terminala.

### Wykonaj podstawowe zapytanie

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

### Kontynuuj rozmowę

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

### Strumieniuj odpowiedź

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

Użyj przetestowanej [fabryki klienta TypeScript](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) dla tego samego wyboru dostawcy i uwierzytelnienia. W [folderze rozszerzenia](../../../../code/09.UpdateSamples/Aug/vscode/phiext/) uruchom:

```powershell
npm ci
npm run compile-tests
```

Zapisz ten przykład JavaScript jako `sample.cjs` w tym folderze i uruchom `node sample.cjs` z terminala, w którym skonfigurowałeś zmienne środowiskowe:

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

Fabryka używa przypiętych pakietów `openai` i `@azure/identity`. Nie ładuje automatycznie `.env` poza debugerem VS Code. Zobacz [README rozszerzenia](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md), aby uruchomić pełnego uczestnika Copilot Chat.

## REST

Do inferencji w chmurze domyślnie używaj krótkotrwałego tokenu Entra. W bash z zainstalowanym i zalogowanym Azure CLI:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Dla wielokrotnej rozmowy wyślij wiadomości użytkownika i asystenta tak jak w przykładzie Pythona. Aby strumieniować, dodaj `"stream": true` do ciała JSON i użyj `curl --no-buffer`.

Dla jawnego zastosowania klucza API zamień nagłówek tokena na `-H "api-key: $FOUNDRY_API_KEY"`. Nie wyświetlaj tokenów ani nie włączaj śledzenia shell. Dla inferencji lokalnej użyj `FOUNDRY_LOCAL_ENDPOINT` oraz `FOUNDRY_LOCAL_MODEL` i całkowicie pomiń nagłówek uwierzytelniania.

## Odpowiedzialne wykorzystanie i odniesienia

Wyniki modelu mogą być niepoprawne. Sprawdzaj wygenerowane treści i konfigurować filtry zawartości wdrożenia w chmurze zgodnie z wymaganiami.

- [Obecne wzorce migracji OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Punkt końcowy, wersjonowanie, zakres tokena i RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Polecenie tokena Azure CLI](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Polecenia Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->