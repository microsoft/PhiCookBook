## GitHub-Modelle (eingestellt) - Phi Schnellstart mit dem OpenAI SDK

> [!IMPORTANT]
> **GitHub-Modelle wurden am 30. Juli 2026 eingestellt** ([GitHub-Changelog](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)). Der Playground, der Modellkatalog und die Inferenz-API sind nicht mehr verfügbar, sodass die alten `https://models.inference.ai.azure.com` und `https://models.github.ai/inference` Endpunkte nicht mehr funktionieren. Das Azure AI Inference Beta SDK (`azure-ai-inference`), das frühere Versionen dieser Seite verwendeten, wurde ebenfalls [am 26. August 2026 eingestellt](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> Die untenstehenden Beispiele verwenden jetzt das [OpenAI SDK](https://github.com/openai/openai-python) gegen einen OpenAI-kompatiblen Endpunkt. Sie können entweder Folgendes verwenden:
> - **Microsoft Foundry** (Cloud, erfordert ein Azure-Abonnement): Stellen Sie ein Phi-Modell bereit und verwenden Sie `https://<resource>.openai.azure.com/openai/v1/`. Siehe [Erste Schritte mit Microsoft Foundry](./AzureAIFoundry_QuickStart.md) und [Migration vom Azure AI Inference SDK zum OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
> - **Foundry Local** (läuft auf Ihrem eigenen Gerät, kein Azure-Abonnement erforderlich): siehe [Phi in Foundry Local](../01.Introduction/02/07.FoundryLocal.md).

## Einrichtung

Die Beispiele lesen drei Umgebungsvariablen:

| Variable | Microsoft Foundry | Foundry Local |
| --- | --- | --- |
| `OPENAI_BASE_URL` | `https://<resource>.openai.azure.com/openai/v1/` | `http://localhost:<port>/v1` (holen Sie den Port von `foundry server status`) |
| `OPENAI_API_KEY` | Der API-Schlüssel Ihrer Foundry-Ressource | Jeder nicht-leere Wert, zum Beispiel `none` |
| `MODEL` | Ihr Bereitstellungsname, zum Beispiel eine Bereitstellung von `Phi-4-mini-instruct` | Die Modell-ID, die von `foundry model list --loaded --verbose` angezeigt wird, nachdem Sie ein Modell wie `foundry run phi-4-mini` gestartet haben |

Wenn Sie bash verwenden:
```
export OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
export OPENAI_API_KEY="<your-api-key>"
export MODEL="<your-phi-deployment-name>"
```
Wenn Sie PowerShell verwenden:

```
$Env:OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
$Env:OPENAI_API_KEY="<your-api-key>"
$Env:MODEL="<your-phi-deployment-name>"
```

Wenn Sie die Eingabeaufforderung von Windows verwenden:

```
set OPENAI_BASE_URL=https://<resource>.openai.azure.com/openai/v1/
set OPENAI_API_KEY=<your-api-key>
set MODEL=<your-phi-deployment-name>
```

Um Microsoft Entra ID anstelle eines API-Schlüssels mit Microsoft Foundry zu verwenden, siehe die [Migrationsanleitung](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).

## Python-Beispiel

### Abhängigkeiten installieren
Installieren Sie das OpenAI SDK mit pip:

```
pip install openai
```
### Führen Sie ein einfaches Code-Beispiel aus

Dieses Beispiel zeigt einen einfachen Aufruf der Chat Completion API. Der Aufruf ist synchron.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the capital of France?"},
    ],
    model=os.environ["MODEL"],
    temperature=1.,
    max_tokens=1000,
    top_p=1.
)

print(response.choices[0].message.content)
```

### Führen Sie ein mehrstufiges Gespräch

Dieses Beispiel zeigt ein mehrstufiges Gespräch mit der Chat Completion API. Wenn Sie das Modell für eine Chat-Anwendung verwenden, müssen Sie den Verlauf dieses Gesprächs verwalten und die neuesten Nachrichten an das Modell senden.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is the capital of France?"},
    {"role": "assistant", "content": "The capital of France is Paris."},
    {"role": "user", "content": "What about Spain?"},
]

response = client.chat.completions.create(messages=messages, model=os.environ["MODEL"])

print(response.choices[0].message.content)
```

### Streamen Sie die Ausgabe

Für ein besseres Benutzererlebnis möchten Sie die Antwort des Modells streamen, damit das erste Token früh erscheint und Sie nicht auf lange Antworten warten müssen.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

response = client.chat.completions.create(
    stream=True,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Give me 5 good reasons why I should exercise every day."},
    ],
    model=os.environ["MODEL"],
)

for update in response:
    if update.choices:
        print(update.choices[0].delta.content or "", end="")

client.close()
```
## JavaScript 

### Abhängigkeiten installieren

Installieren Sie Node.js, öffnen Sie dann ein Terminal in Ihrem Ordner und führen Sie aus:

```
npm install openai
```

Kopieren Sie für jeden der folgenden Codeausschnitte den Inhalt in eine Datei sample.mjs und führen Sie diese mit node sample.mjs aus.

### Führen Sie ein einfaches Code-Beispiel aus

Dieses Beispiel zeigt einen einfachen Aufruf der Chat Completion API.

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env["OPENAI_BASE_URL"],
  apiKey: process.env["OPENAI_API_KEY"],
});

const response = await client.chat.completions.create({
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "What is the capital of France?" }
  ],
  model: process.env["MODEL"],
  temperature: 1.,
  max_tokens: 1000,
  top_p: 1.
});

console.log(response.choices[0].message.content);
```

### Führen Sie ein mehrstufiges Gespräch

Dieses Beispiel zeigt ein mehrstufiges Gespräch mit der Chat Completion API. Wenn Sie das Modell für eine Chat-Anwendung verwenden, müssen Sie den Verlauf dieses Gesprächs verwalten und die neuesten Nachrichten an das Modell senden.

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env["OPENAI_BASE_URL"],
  apiKey: process.env["OPENAI_API_KEY"],
});

const response = await client.chat.completions.create({
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "What is the capital of France?" },
    { role: "assistant", content: "The capital of France is Paris." },
    { role: "user", content: "What about Spain?" },
  ],
  model: process.env["MODEL"],
});

for (const choice of response.choices) {
  console.log(choice.message.content);
}
```

### Streamen Sie die Ausgabe
Für ein besseres Benutzererlebnis möchten Sie die Antwort des Modells streamen, damit das erste Token früh erscheint und Sie nicht auf lange Antworten warten müssen.

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env["OPENAI_BASE_URL"],
  apiKey: process.env["OPENAI_API_KEY"],
});

const stream = await client.chat.completions.create({
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Give me 5 good reasons why I should exercise every day." },
  ],
  model: process.env["MODEL"],
  stream: true
});

for await (const chunk of stream) {
  process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
}
```

## REST 

### Führen Sie ein einfaches Code-Beispiel aus

Fügen Sie Folgendes in eine Bash-Shell ein. Microsoft Foundry liest den Schlüssel aus dem `api-key`-Header; Foundry Local ignoriert ihn.

```
curl -X POST "${OPENAI_BASE_URL%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "api-key: $OPENAI_API_KEY" \
    -d '{
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "What is the capital of France?"
            }
        ],
        "model": "'"$MODEL"'"
    }'
```
### Führen Sie ein mehrstufiges Gespräch

Rufen Sie die Chat Completion API auf und übergeben Sie den Chat-Verlauf:

```
curl -X POST "${OPENAI_BASE_URL%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "api-key: $OPENAI_API_KEY" \
    -d '{
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "What is the capital of France?"
            },
            {
                "role": "assistant",
                "content": "The capital of France is Paris."
            },
            {
                "role": "user",
                "content": "What about Spain?"
            }
        ],
        "model": "'"$MODEL"'"
    }'
```
### Streamen Sie die Ausgabe

Dies ist ein Beispiel für einen Aufruf des Endpunkts und das Streamen der Antwort.

```
curl -X POST "${OPENAI_BASE_URL%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "api-key: $OPENAI_API_KEY" \
    -d '{
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "Give me 5 good reasons why I should exercise every day."
            }
        ],
        "stream": true,
        "model": "'"$MODEL"'"
    }'
```

### Hinweise

Denken Sie daran, dass Sie bei der Interaktion mit einem Modell mit KI experimentieren und deshalb Inhaltsfehler möglich sind.

Wenn Sie Microsoft Foundry verwenden, konfigurieren Sie die Inhaltsfilter Ihrer Bereitstellung entsprechend Ihren Anforderungen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->