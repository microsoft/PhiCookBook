# Introducere rapidă Phi cu Microsoft Foundry și OpenAI SDK

Realizați cereri simple, cu mai multe tururi și streaming de chat cu modelele Microsoft Foundry sau utilizați Microsoft Foundry Local pe dispozitivul dvs.

Aceste exemple au folosit anterior modelele GitHub, care au fost retrase în iulie 2026.

## Configurați furnizorul

Finalizați mai întâi [configurarea comună Foundry](../../code/README-foundry.md). Aceasta acoperă abonamentul Azure și prerechizitele proiectului, implementările, **Cognitive Services OpenAI User** RBAC, `az login`, instalarea locală și hardware-ul. Setează `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` și variabilele de implementare în mediul de proces înainte de a începe exemplele.

Utilizați punctul final de resursă `/openai/v1/` pentru inferență în cloud. Această versiune de API face parte din URL; nu adăugați un parametru de interogare `api-version` datat. Pentru inferența locală, copiați punctul final public `/v1/` și ID-ul modelului complet încărcat din CLI.

## Python

Din rădăcina depozitului, instalați dependențele fixate și faceți helper-ul comun importabil:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

În bash, folosiți `export PYTHONPATH="$PWD/code"`. Salvați fiecare fragment ca `sample.py` și rulați `python sample.py` din acest terminal.

### Realizați o cerere simplă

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

### Continuați o conversație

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

### Transmiterea unui răspuns în flux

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

## JavaScript și TypeScript

Folosiți [fabrica client TypeScript](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) testată pentru aceeași selecție a furnizorului și autentificare. În [folderul extensiei](../../../../code/09.UpdateSamples/Aug/vscode/phiext/), rulați:

```powershell
npm ci
npm run compile-tests
```

Salvați acest exemplu JavaScript ca `sample.cjs` în acel folder și rulați `node sample.cjs` din terminalul în care ați configurat variabilele de mediu:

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

Fabrica folosește pachetele fixate `openai` și `@azure/identity`. Nu încarcă automat `.env` în afara depanatorului VS Code. Consultați [README-ul extensiei](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) pentru a rula participantul complet Copilot Chat.

## REST

Pentru inferența în cloud, folosiți implicit un token Entra cu durată scurtă de viață. În bash, cu Azure CLI instalat și autentificat:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Pentru chat cu mai multe tururi, trimiteți mesajele utilizatorului și asistentului din conversație așa cum se arată în exemplul Python. Pentru streaming, adăugați `"stream": true` în corpul JSON și folosiți `curl --no-buffer`.

Pentru opțiunea explicită de fallback cu cheia API, înlocuiți antetul bearer cu `-H "api-key: $FOUNDRY_API_KEY"`. Nu imprimați tokenii și nu activați urmărirea shell-ului. Pentru inferența locală, folosiți `FOUNDRY_LOCAL_ENDPOINT` și `FOUNDRY_LOCAL_MODEL` și omiteți complet antetul de autentificare.

## Utilizarea responsabilă și referințe

Rezultatul modelului poate fi incorect. Revizuiți conținutul generat și configurați filtrele de conținut ale implementării cloud conform cerințelor dvs.

- [Tiparele actuale de migrare OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Punctul final, versionarea, domeniul tokenului și RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Comanda token Azure CLI](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Comenzi Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->