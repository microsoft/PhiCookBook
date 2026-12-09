# Die migrierten Phi-Beispiele mit Microsoft Foundry ausführen

Diese Beispiele verwenden standardmäßig das OpenAI SDK mit Microsoft Foundry Models oder Microsoft Foundry Local auf Ihrem Gerät. Diese Beispielsammlung verwendete zuvor GitHub Models, das im Juli 2026 eingestellt wurde.

## Cloudinferenz einrichten

1. Verwenden Sie ein Azure-Abonnement und erstellen Sie eine Ressource und ein Projekt in [Microsoft Foundry](https://ai.azure.com). Folgen Sie der Anleitung [Foundry-Modelle bereitstellen](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models), um ein Chatmodell bereitzustellen. Stellen Sie für die Vision-Beispiele außerdem ein bildfähiges Modell bereit.
2. Bitten Sie die Administration Ihrer Ressource, Ihrer Identität für den OpenAI v1-Endpunkt **Cognitive Services OpenAI User** auf der Ressource zuzuweisen, wie in den [v1-Voraussetzungen](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) beschrieben. Projektzugriff allein reicht für die Inferenz auf Ressourcenebene nicht aus.
3. Installieren Sie die [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) und melden Sie sich mit `az login` an. Wählen Sie mit `az account set --subscription <subscription-id>` das Abonnement aus, das Ihre Ressource enthält.
4. Kopieren Sie den OpenAI-kompatiblen Endpunkt der Ressource aus deren Bereitstellungsdetails. Verwenden Sie `https://<resource>.openai.azure.com/openai/v1/` oder `https://<resource>.services.ai.azure.com/openai/v1/`, keine Projekt-URL und keinen älteren Inferenzendpunkt.
5. Legen Sie im Terminal, das Ihren Notebookserver oder VS Code startet, die folgenden Variablen fest. Ersetzen Sie die Platzhalter durch die Namen Ihrer Ressource und Ihrer Bereitstellungen.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

Verwenden Sie in Bash `export NAME="value"` für dieselben Variablen. Die Hilfsfunktionen verwenden `DefaultAzureCredential` und einen Tokenanbieter, der Token mit `https://ai.azure.com/.default` erneuert. Die [v1-API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) enthält ihre Version in der URL: Ein datierter Abfrageparameter `api-version` ist nicht erforderlich.

Wenn Ihre Umgebung einen Schlüssel erfordert, legen Sie `FOUNDRY_AUTH=api-key` explizit fest und stellen Sie `FOUNDRY_API_KEY` über die Prozessumgebung oder einen Secretspeicher bereit. Ein vorhandener Schlüssel setzt Entra ID niemals automatisch außer Kraft. Speichern Sie Schlüssel nicht in VS Code-Einstellungen, Notebooks, Ausgabezellen oder der Versionsverwaltung. Die [Umgebungsvorlage](../../../code/.env.sample) enthält nur Platzhalter; Python liest Prozessvariablen und nicht automatisch Dateien vom Typ `.env`.

## Gleichwertiges Modell auswählen

Bereitstellungsnamen werden von Ihnen gewählt und sind keine Katalog-IDs. Verfügbarkeit und Bereitstellungstypen unterscheiden sich je nach Region. Prüfen Sie vor dem Ausführen eines Beispiels, ob Ihre gewählte Bereitstellung die v1 Chat Completions API verfügbar macht.

| Bisheriges Modell | Zu konfigurierende Cloudbereitstellung | Lokale Auswahl |
|---|---|---|
| `Phi-3.5-mini-instruct` | Eine Bereitstellung von `Phi-4-mini-instruct` oder ein unterstütztes gleichwertiges Text-Chatmodell | `phi-4-mini`-Alias |
| `Phi-3.5-vision-instruct` | Eine Bereitstellung von `Phi-4-multimodal-instruct` oder ein unterstütztes gleichwertiges Modell mit Bildeingabe | Ein explizit konfiguriertes Vision-Modell, beispielsweise `qwen3.5-9b`, sofern es mit Vision-Unterstützung aufgeführt ist |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Eine Bereitstellung des entsprechenden Reasoning-Modells | Ein Reasoning-Modell aus dem Katalog; `phi-4-mini` ist lediglich ein Instruct-Basismodell und kein gleichwertiger Ersatz für ein Reasoning-Modell |

Der [Microsoft-Modellkatalog](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) dokumentiert die von Phi unterstützten Eingaben. Modelle, die nur Text unterstützen, können Vision-Modelle nicht ersetzen. Das Copilot-Beispiel verfügt über keine Tools für Funktionsaufrufe: `/gen` und `/image` senden Chatanfragen, während `/help` weiterhin die Sprachmodell-API von VS Code Copilot verwendet.

> [!IMPORTANT]
> Prüfen Sie vor der Einrichtung eines Workshops den [Zeitplan für die Einstellung von Modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community). Nach dem Stand vom 4. Dezember 2026 sollen die aufgeführten Phi-4-Cloudangebote am 17. Januar 2027 eingestellt werden. Diese Zuordnungen beschreiben aktuelle Funktionen und keine unbegrenzte Verfügbarkeit. Der vorgeschlagene Managed Compute-Ersatz ist kein direkt austauschbarer Ressourcen-v1-Endpunkt für diese Factory. Wählen Sie eine verfügbare, kompatible Cloudbereitstellung oder verwenden Sie Foundry Local und prüfen Sie die Modellfunktionen vor dem Workshop erneut.

<a id="set-up-local-inference"></a>

## Lokale Inferenz einrichten

Folgen Sie der [Foundry Local CLI-Referenz](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). Installieren Sie unter Windows mit `winget install Microsoft.FoundryLocal` und öffnen Sie anschließend Ihr Terminal erneut. Verwenden Sie unter macOS mit Apple Silicon zunächst `brew tap microsoft/foundrylocal` und anschließend `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Alternativ lädt `foundry run phi-4-mini` ein Modell herunter und startet einen interaktiven Chat. Die aktuelle CLI verwendet `foundry model load` für die Serverinferenz; einen Befehl `foundry model run` gibt es nicht. Kopieren Sie die öffentliche API-URL und die vollständige ID des geladenen Modells einschließlich eines etwaigen Versionssuffixes, statt den Alias an das OpenAI SDK zu übergeben.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Der Endpunkt muss HTTP über Loopback verwenden. Lokale Anfragen verwenden einen SDK-Dummyschlüssel und senden niemals Cloud-Anmeldeinformationen oder greifen stillschweigend auf die Cloud zurück. Für die lokale Modellinferenz ist kein Azure-Abonnement erforderlich.

Prüfen Sie für `/image` oder ein Vision-Notebook zuerst `foundry model info qwen3.5-9b`. Wenn der Katalog Vision-Unterstützung ausweist und Ihre Hardware das Modell laden kann, führen Sie `foundry model load qwen3.5-9b` aus und setzen Sie `FOUNDRY_LOCAL_VISION_MODEL` auf dessen vollständige ID im geladenen Zustand. Ohne diese Variable schlagen Bildanfragen mit einem Konfigurationsfehler fehl. Ein Phi-Modell, das nur Text unterstützt, ist kein Ersatz für ein Modell zur Bildinterpretation.

### Hardware

Verwenden Sie ein unterstütztes Gerät mit Windows x64/Arm64 oder macOS mit Apple Silicon. Eine kompatible CPU-Variante erfordert keine dedizierte GPU oder NPU; siehe [Foundry Local-Voraussetzungen](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Planen Sie für diesen Workshop **16 GB System-RAM** und ausreichend freien Speicherplatz für das ausgewählte Modell und die Laufzeit ein. Dies ist eine Empfehlung für das Beispiel und keine vom Hersteller zertifizierte Mindestanforderung. Der geprüfte Katalog führt einen Phi-4-mini-CPU-Download von etwa 4,8 GB und einen Qwen3.5-9B-CUDA-Download von etwa 7 GB auf. Für einen kleineren Funktionstest mit reinem Text ist die Variante `qwen2.5-0.5b-instruct-generic-cpu:4` etwa 822 MB groß und vermeidet Abhängigkeiten von GPU-Treibern; sie ist weder ein Phi-Modell noch bietet sie eine gleichwertige Reasoning-Qualität. Die Downloadgröße entspricht nicht dem maximalen RAM- oder VRAM-Bedarf: Kontextlänge, Bildeingaben und Ausführungsanbieter verursachen zusätzlichen Bedarf. Die offiziellen Seiten nennen keine allgemeingültige Mindestanforderung pro Modell; prüfen Sie `foundry model info <alias>` und laden Sie das Modell testweise auf der Zielhardware.

Die Qwen3.5-9B-CUDA-Variante wurde auf dem Validierungsrechner geladen, die Inferenz schlug jedoch mit einem cuDNN Flash Attention-Fehler fehl. Eine kleinere, etwa 1 GB große Alternative `qwen3.5-0.8b-generic-cpu:3` gab Text zurück, meldete aber sowohl bei eingebetteten Bilddaten als auch bei der Bild-URL-Anfrage der Erweiterung, dass kein Bild bereitgestellt wurde. Keiner der beiden Vision-Wege bestand den Test mit der installierten Foundry Local-Laufzeit. Verwenden Sie für die Vision-Anleitung eine geprüfte bildfähige Cloudbereitstellung, bis Sie die lokale Bildinterpretation mit Ihrer Ziellaufzeit validiert haben. Das erfolgreiche Laden eines Modells oder eine HTTP-200-Antwort belegt keine Bildinterpretation.

## Python-Notebooks ausführen

Erstellen Sie im Stammverzeichnis des Repositorys eine virtuelle Umgebung mit Python 3.12 oder höher und installieren Sie anschließend die auf feste Versionen festgelegten Inferenzabhängigkeiten:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

Aktivieren Sie die Umgebung unter macOS oder Linux mit `source .venv/bin/activate`. Legen Sie die Anbietervariablen fest, bevor Sie den Notebookserver starten. Öffnen Sie das Notebook aus diesem ausgecheckten Repository und wählen Sie den Kernel dieser Umgebung aus. Jedes migrierte Notebook sucht [foundry_client.py](../../../code/foundry_client.py) ausgehend von seinem aktuellen Arbeitsverzeichnis, das innerhalb des ausgecheckten Repositorys liegen muss. Führen Sie die Zellen der Reihe nach aus. Weitere auf feste Versionen festgelegte Pakete werden bei Bedarf durch die Einrichtungszelle des Notebooks installiert.

Prüfen Sie generierten Code vor der Ausführung, insbesondere die Zelle `exec` der Vision-Demonstration. Sie wird nicht in einer Sandbox ausgeführt.

So führen Sie die Offline-Regressionsprüfungen für Factory und RAG vom Stammverzeichnis des Repositorys aus:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Diese Prüfungen verwenden Simulationen für Cloudinferenz und Suche. Sie ersetzen keinen Durchlauf mit einer aktiven Bereitstellung oder einem aktiven Index.

## Codespaces und kontinuierliche Integration

Der Devcontainer des Repositorys stellt Python bereit, aber nicht alle Tools für die Erweiterungsentwicklung. Installieren Sie für das TypeScript-Beispiel zunächst Node.js 22 LTS und die Azure CLI in der Entwicklungsumgebung. Melden Sie sich innerhalb von Codespaces mit `az login` an und konfigurieren Sie dieselben Variablen für Endpunkt und Bereitstellung, die keine Geheimnisse enthalten. Für Cloudinferenz fallen Azure-Gebühren an; Codespaces stellt keine kostenlose Modellinferenz bereit.

Foundry Local wird auf dem Rechner ausgeführt, der die Erweiterung oder den Notebookkernel hostet, nicht auf dem Computer Ihres Browsers. Richten Sie `localhost` eines Codespace nicht auf ein Modell, das auf Ihrem Laptop ausgeführt wird. Verwenden Sie für die Ausführung auf dem Gerät ein unterstütztes lokales Betriebssystem.

Kein Beispielworkflow erfordert ein Modellgeheimnis. Verwenden Sie für unbeaufsichtigte Cloudtests eine föderierte Workloadidentität mit geeigneter RBAC- und Umgebungskonfiguration; führen Sie kein persönliches Zugriffstoken ein. Halten Sie Offlinetests von kostenpflichtigen Live-Tests getrennt, die ausdrücklich aktiviert werden müssen.

## Offizielle API-Referenzen

| Element | Geprüfte Referenz |
|---|---|
| OpenAI SDK-Migration, Python- und JavaScript-Pakete | [Migrationsleitfaden](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Endpunkt, Versionierung, Tokengeltungsbereich und RBAC | [OpenAI v1-API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi-Bereitstellungsnamen und Nutzung über Ressourcen-v1 | [Modelle mit Azure CLI oder Bicep bereitstellen](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Aktueller Lebenszyklus der Cloudangebote | [Zeitplan für die Einstellung von Modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` und JavaScript-Client | [Unterstützte Sprachen](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| Installation von `foundry`, Laden von Modellen, IDs und lokale API | [CLI-Referenz](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python-Client-Factory und gezielte Prüfungen | [Implementierung](../../../code/foundry_client.py), [Tests](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**: Diese Übersetzung wurde mit KI-Unterstützung erstellt. Bei Abweichungen gilt das englische Original.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->