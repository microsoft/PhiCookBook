# Phi-Schnellstart mit Microsoft Foundry und dem OpenAI SDK

Senden Sie grundlegende Chatanfragen, Anfragen für Unterhaltungen mit mehreren Gesprächsrunden und Streaming-Anfragen mit Microsoft Foundry Models oder verwenden Sie Microsoft Foundry Local auf Ihrem Gerät.

Diese Beispiele verwendeten zuvor GitHub Models, das im Juli 2026 eingestellt wurde.

## Anbieter einrichten

Schließen Sie zuerst die [gemeinsame Foundry-Einrichtung](../../code/README-foundry.md) ab. Sie behandelt Voraussetzungen für Azure-Abonnement und Projekt, Bereitstellungen, **Cognitive Services OpenAI User**-RBAC, `az login`, lokale Installation und Hardware. Legen Sie `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` und die Bereitstellungsvariablen in der Prozessumgebung fest, bevor Sie die Beispiele starten.

Verwenden Sie für Cloudinferenz den Ressourcenendpunkt `/openai/v1/`. Diese API-Version ist Teil der URL; fügen Sie keinen datierten Abfrageparameter `api-version` hinzu. Kopieren Sie für die lokale Inferenz den öffentlichen Endpunkt `/v1/` und die vollständige ID des geladenen Modells aus der CLI.

## Python

Installieren Sie vom Stammverzeichnis des Repositorys aus die auf feste Versionen festgelegten Abhängigkeiten und machen Sie die gemeinsame Hilfsfunktion importierbar:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

Verwenden Sie in Bash `export PYTHONPATH="$PWD/code"`. Speichern Sie jedes Codebeispiel als `sample.py` und führen Sie `python sample.py` in diesem Terminal aus.

### Eine grundlegende Anfrage senden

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

### Eine Unterhaltung fortsetzen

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

### Eine Antwort streamen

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

## JavaScript und TypeScript

Verwenden Sie die getestete [TypeScript-Client-Factory](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) für dieselbe Anbieterauswahl und Authentifizierung. Führen Sie im [Erweiterungsordner](../../../../code/09.UpdateSamples/Aug/vscode/phiext/) Folgendes aus:

```powershell
npm ci
npm run compile-tests
```

Speichern Sie dieses JavaScript-Beispiel als `sample.cjs` in diesem Ordner und führen Sie `node sample.cjs` in dem Terminal aus, in dem Sie die Umgebungsvariablen konfiguriert haben:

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

Die Factory verwendet die auf feste Versionen festgelegten Pakete `openai` und `@azure/identity`. Außerhalb des VS Code-Debuggers lädt sie `.env` nicht automatisch. Informationen zum Ausführen des vollständigen Copilot Chat-Teilnehmers finden Sie in der [README-Datei der Erweiterung](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md).

## REST

Verwenden Sie für Cloudinferenz standardmäßig ein kurzlebiges Entra-Token. In Bash mit installierter Azure CLI und aktiver Anmeldung:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Senden Sie für einen Chat mit mehreren Gesprächsrunden die Benutzer- und Assistentennachrichten der Unterhaltung wie im Python-Beispiel gezeigt. Fügen Sie für Streaming `"stream": true` zum JSON-Body hinzu und verwenden Sie `curl --no-buffer`.

Ersetzen Sie für die explizite API-Schlüssel-Rückfalloption den Bearer-Header durch `-H "api-key: $FOUNDRY_API_KEY"`. Geben Sie keine Token aus und aktivieren Sie keine Shell-Ablaufverfolgung. Verwenden Sie für die lokale Inferenz `FOUNDRY_LOCAL_ENDPOINT` und `FOUNDRY_LOCAL_MODEL` und lassen Sie den Authentifizierungsheader vollständig weg.

## Verantwortungsvolle Nutzung und Referenzen

Modellausgaben können falsch sein. Prüfen Sie generierte Inhalte und konfigurieren Sie die Inhaltsfilter der Cloudbereitstellung entsprechend Ihren Anforderungen.

- [Aktuelle Migrationsmuster für das OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Endpunkt, Versionierung, Tokengeltungsbereich und RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Azure CLI-Befehl für Token](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Foundry Local-Befehle](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->