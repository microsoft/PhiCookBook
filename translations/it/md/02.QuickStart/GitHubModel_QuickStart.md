# Avvio rapido Phi con Microsoft Foundry e l'SDK OpenAI

Esegui richieste chattate base, multi-turn e in streaming con i modelli Microsoft Foundry, oppure usa Microsoft Foundry Local sul tuo dispositivo.

Questi esempi usavano precedentemente i modelli GitHub, ritirati nel luglio 2026.

## Configura il provider

Completa prima la [configurazione condivisa Foundry](../../code/README-foundry.md). Copre i prerequisiti per abbonamento Azure e progetto, distribuzioni, **Cognitive Services OpenAI User** RBAC, `az login`, installazione locale e hardware. Imposta `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` e le variabili di distribuzione nell'ambiente di processo prima di avviare gli esempi.

Usa l'endpoint di risorsa `/openai/v1/` per l'inferenza cloud. Questa versione API fa parte dell'URL; non aggiungere un parametro di query `api-version` datato. Per l'inferenza locale, copia l'endpoint pubblico `/v1/` e l'ID completo del modello caricato dal CLI.

## Python

Dalla radice del repository, installa le dipendenze bloccate e rendi importabile l'aiutante condiviso:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

In bash, usa `export PYTHONPATH="$PWD/code"`. Salva ogni frammento come `sample.py` ed esegui `python sample.py` da questo terminale.

### Esegui una richiesta base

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

### Continua una conversazione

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

### Streaming di una risposta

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

## JavaScript e TypeScript

Usa la [factory client TypeScript](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) testata per la stessa selezione del provider e autenticazione. Nella [cartella dell'estensione](../../../../code/09.UpdateSamples/Aug/vscode/phiext/), esegui:

```powershell
npm ci
npm run compile-tests
```

Salva questo esempio JavaScript come `sample.cjs` in quella cartella ed esegui `node sample.cjs` dal terminale dove hai configurato le variabili d'ambiente:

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

La factory usa i pacchetti `openai` e `@azure/identity` bloccati. Non carica `.env` automaticamente fuori dal debugger VS Code. Vedi il [README dell'estensione](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) per eseguire il partecipante completo Copilot Chat.

## REST

Per l'inferenza cloud, usa un token Entra a breve scadenza come predefinito. In bash con Azure CLI installato e autenticato:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Per chat multi-turn, invia i messaggi dell'utente e dell'assistente come mostrato nell'esempio Python. Per lo streaming, aggiungi `"stream": true` al corpo JSON e usa `curl --no-buffer`.

Per il fallback con chiave API esplicita, sostituisci l'header bearer con `-H "api-key: $FOUNDRY_API_KEY"`. Non stampare token o abilitare il tracing shell. Per inferenza locale, usa `FOUNDRY_LOCAL_ENDPOINT` e `FOUNDRY_LOCAL_MODEL`, e ometti completamente l'header di autenticazione.

## Uso responsabile e riferimenti

L'output del modello può essere errato. Rivedi il contenuto generato e configura i filtri dei contenuti della distribuzione cloud in base alle tue esigenze.

- [Modelli attuali di migrazione SDK OpenAI](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Endpoint, versioning, ambito token e RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Comando token CLI Azure](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Comandi Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->