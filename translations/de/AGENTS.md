# AGENTS.md

## Projektübersicht

PhiCookBook ist ein umfassendes Kochbuch-Repository, das praktische Beispiele, Tutorials und Dokumentationen für die Arbeit mit Microsofts Phi-Familie von Small Language Models (SLMs) enthält. Das Repository zeigt verschiedene Anwendungsfälle, einschließlich Inferenz, Feinabstimmung, Quantisierung, RAG-Implementierungen und multimodale Anwendungen auf verschiedenen Plattformen und Frameworks.

**Schlüsseltechnologien:**
- **Sprachen:** Python, C#/.NET, JavaScript/Node.js
- **Frameworks:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Plattformen:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Modelltypen:** Phi-3, Phi-3.5, Phi-4 (Text-, Vision-, Multimodal- und Reasoning-Varianten)

**Repository-Struktur:**
- `/code/` - Funktionierende Codebeispiele und Beispielimplementierungen
- `/md/` - Detaillierte Dokumentation, Tutorials und Anleitungen  
- `/translations/` - Mehrsprachige Übersetzungen (50+ Sprachen über automatisierten Workflow)
- `/.devcontainer/` - Dev-Container-Konfiguration (Python 3.12 mit Ollama)

## Entwicklungsumgebung einrichten

### Verwendung von GitHub Codespaces oder Dev Containers (Empfohlen)

1. Öffnen in GitHub Codespaces (am schnellsten):
   - Klicke auf das "Open in GitHub Codespaces"-Badge in der README
   - Container konfiguriert sich automatisch mit Python 3.12 und Ollama mit Phi-3

2. Öffnen in VS Code Dev Containers:
   - Nutze das "Open in Dev Containers"-Badge aus der README
   - Container benötigt mindestens 16 GB Host-RAM

### Lokale Einrichtung

**Voraussetzungen:**
- Python 3.12 oder neuer
- .NET 8.0 SDK (für C#-Beispiele)
- Node.js 18+ und npm (für JavaScript-Beispiele)
- Mindestens 16 GB RAM empfohlen

**Installation:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Für Python-Beispiele:**
Navigiere zu spezifischen Beispielverzeichnissen und installiere Abhängigkeiten:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**Für .NET-Beispiele:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**Für JavaScript/Web-Beispiele:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## Organisationsstruktur des Repositories

### Codebeispiele (`/code/`)

- **01.Introduce/** - Grundlegende Einführungen und Einstiegsmuster
- **03.Finetuning/** und **04.Finetuning/** - Beispiele für Feinabstimmung mit verschiedenen Methoden
- **03.Inference/** - Inferenzbeispiele auf unterschiedlicher Hardware (AIPC, MLX)
- **06.E2E/** - Ende-zu-Ende-Anwendungsbeispiele
- **07.Lab/** - Labor- und experimentelle Implementierungen
- **08.RAG/** - Beispiele für Retrieval-Augmented Generation
- **09.UpdateSamples/** - Zuletzt aktualisierte Beispiele

### Dokumentation (`/md/`)

- **01.Introduction/** - Einführung, Umgebungssetup, Plattformanleitungen
- **02.Application/** - Anwendungsbeispiele nach Typ organisiert (Text, Code, Vision, Audio, usw.)
- **02.QuickStart/** - Schnellstart-Anleitungen für Microsoft Foundry und das OpenAI SDK (`GitHubModel_QuickStart.md` wurde nach der Einstellung von GitHub Models migriert)
- **03.FineTuning/** - Dokumentation und Tutorials zur Feinabstimmung
- **04.HOL/** - Hands-on-Labs (inklusive .NET-Beispiele)

### Dateiformate

- **Jupyter Notebooks (`.ipynb`)** - Interaktive Python-Tutorials, im README mit 📓 markiert
- **Python-Skripte (`.py`)** - Eigenständige Python-Beispiele
- **C#-Projekte (`.csproj`, `.sln`)** - .NET-Anwendungen und -Beispiele
- **JavaScript (`.js`, `package.json`)** - Web- und Node.js-Beispiele
- **Markdown (`.md`)** - Dokumentation und Anleitungen

## Arbeiten mit Beispielen

### Ausführen von Jupyter Notebooks

Die meisten Beispiele sind als Jupyter Notebooks verfügbar:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Ausführen von Python-Skripten

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### Ausführen von .NET-Beispielen

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Oder komplette Lösung bauen:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### Ausführen von JavaScript/Web-Beispielen

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Tests

Dieses Repository enthält Beispielcode und Tutorials anstelle eines traditionellen Softwareprojekts mit Unit-Tests. Die Validierung erfolgt typischerweise durch:

1. **Ausführen der Beispiele** - Jedes Beispiel sollte ohne Fehler laufen
2. **Überprüfen der Ausgaben** - Sicherstellen, dass die Modellantworten geeignet sind
3. **Folgen der Tutorials** - Schritt-für-Schritt-Anleitungen sollten wie dokumentiert funktionieren

**Übliche Validierungsansätze:**
- Testen der Beispielausführung in der Zielumgebung
- Überprüfen, ob Abhängigkeiten korrekt installiert wurden
- Prüfen, ob Modelle korrekt heruntergeladen/geladen werden
- Bestätigen, dass das erwartete Verhalten der Dokumentation entspricht

## Code-Stil und Konventionen

### Allgemeine Richtlinien

- Beispiele sollten klar, gut kommentiert und lehrreich sein
- Folge den sprachspezifischen Konventionen (PEP 8 für Python, C#-Standards für .NET)
- Halte Beispiele darauf fokussiert, spezifische Phi-Modellfähigkeiten zu demonstrieren
- Füge Kommentare hinzu, die Schlüsselkonzepte und modell-spezifische Parameter erklären

### Dokumentationsstandards

**URL-Formatierung:**
- Verwende das `[text](../../url)` Format ohne zusätzliche Leerzeichen
- Relative Links: Nutze `./` für das aktuelle Verzeichnis, `../` für das übergeordnete
- Keine länderspezifischen Locales in URLs (vermeide `/en-us/`, `/en/`)

**Bilder:**
- Speichere alle Bilder im `/imgs/` Verzeichnis
- Nutze beschreibende Namen mit englischen Buchstaben, Zahlen und Bindestrichen
- Beispiel: `phi-3-architecture.png`

**Markdown-Dateien:**
- Verweise auf tatsächlich funktionierende Beispiele im `/code/` Verzeichnis
- Halte Dokumentation synchron zu Codeänderungen
- Verwende das 📓 Emoji, um Jupyter-Notebook-Links in README zu markieren

### Datei-Organisation

- Codebeispiele im `/code/` nach Themen/Features organisiert
- Dokumentation im `/md/` spiegelt, wenn möglich, die Code-Struktur wider
- Bewahre zusammengehörige Dateien (Notebooks, Skripte, Konfigurationen) in Unterverzeichnissen auf

## Richtlinien für Pull Requests

### Vor dem Einreichen

1. **Repository zu deinem Account forken**
2. **PRs nach Typ trennen:**
   - Bugfixes in einem PR
   - Dokumentationsupdates in einem anderen
   - Neue Beispiele in separaten PRs
   - Tippfehlerkorrekturen können kombiniert werden

3. **Merge-Konflikte bearbeiten:**
   - Aktualisiere deinen lokalen `main`-Branch vor Änderungen
   - Synchronisiere häufig mit upstream

4. **Übersetzungs-PRs:**
   - Müssen Übersetzungen für ALLE Dateien im Ordner enthalten
   - Struktur muss konsistent mit der Originalsprache bleiben

### Erforderliche Prüfungen

PRs führen automatisch GitHub-Workflows zur Validierung aus:

1. **Relative Pfadvalidierung** - Alle internen Links müssen funktionieren
   - Teste Links lokal: Strg+Klick in VS Code
   - Verwende Pfadvorschläge von VS Code (`./` oder `../`)

2. **URL-Locale-Prüfung** - Web-URLs dürfen keine Landes-Locale enthalten
   - Entferne `/en-us/`, `/en/` oder andere Sprachcodes
   - Verwende generische internationale URLs

3. **Broken-URL-Prüfung** - Alle URLs müssen einen 200-Status zurückgeben
   - Überprüfe Links vor dem Einreichen auf Erreichbarkeit
   - Hinweis: Einige Fehler können durch Netzwerkeinschränkungen verursacht sein

### Format des PR-Titels

```
[component] Brief description
```

Beispiele:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Häufige Entwicklungsmuster

### Arbeiten mit Phi-Modellen

**Modellladung:**
- Beispiele verwenden verschiedene Frameworks: Transformers, ONNX Runtime, MLX, OpenVINO
- Modelle werden typischerweise von Hugging Face oder Azure heruntergeladen oder lokal mit Foundry Local ausgeführt
- Prüfe die Modellkompatibilität mit deiner Hardware (CPU, GPU, NPU)

**Inferenzmuster:**
- Textgenerierung: Die meisten Beispiele verwenden Chat-/Instruct-Varianten
- Vision: Phi-3-Vision und Phi-4-Multimodal für Bildverstehen
- Audio: Phi-4-Multimodal unterstützt Audioeingaben
- Reasoning: Phi-4-Reasoning-Varianten für komplexe logische Aufgaben

### Plattform-spezifische Hinweise

**Microsoft Foundry:**
- Erfordert Azure-Abonnement und API-Schlüssel
- Siehe `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (eingestellt):**
- GitHub Models wurden am 30. Juli 2026 eingestellt, das `azure-ai-inference` Beta SDK am 26. August 2026; füge keine neuen Beispiele ein, die diese verwenden
- Nutze stattdessen das `openai` SDK mit einem Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) oder Foundry Local-Endpunkt
- Siehe `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Lokale Inferenz:**
- ONNX Runtime: Plattformübergreifend, optimierte Inferenz
- Ollama: Einfache lokale Modellverwaltung (voreingestellt im Dev-Container)
- Apple MLX: Optimiert für Apple Silicon

## Fehlerbehebung

### Häufige Probleme

**Speicherprobleme:**
- Phi-Modelle benötigen viel RAM (insbesondere Vision/Multimodal-Varianten)
- Verwende quantisierte Modelle in ressourcenbeschränkten Umgebungen
- Siehe `/md/01.Introduction/04/QuantifyingPhi.md`

**Abhängigkeitskonflikte:**
- Python-Beispiele können spezifische Versionsanforderungen haben
- Nutze virtuelle Umgebungen für jedes Beispiel
- Prüfe individuelle `requirements.txt` Dateien

**Fehler beim Modell-Download:**
- Große Modelle können bei langsamen Verbindungen Timeouts haben
- Ziehe Cloud-Umgebungen (Codespaces, Azure) in Betracht
- Prüfe Hugging Face Cache: `~/.cache/huggingface/`

**Probleme mit .NET-Projekten:**
- Stelle sicher, dass das .NET 8.0 SDK installiert ist
- Nutze `dotnet restore` vor dem Bauen
- Einige Projekte haben CUDA-spezifische Konfigurationen (Debug_Cuda)

**JavaScript/Web-Beispiele:**
- Verwende Node.js 18+ für Kompatibilität
- Leere `node_modules` und installiere neu, falls Probleme fortbestehen
- Prüfe die Browserkonsole auf WebGPU-Kompatibilitätsprobleme

### Unterstützung erhalten

- **Discord:** Tritt dem Microsoft Foundry Community Discord bei
- **GitHub Issues:** Melde Bugs und Probleme im Repository
- **GitHub Discussions:** Stelle Fragen und teile Wissen

## Zusätzlicher Kontext

### Verantwortungsbewusste KI

Die Verwendung aller Phi-Modelle sollte Microsofts Prinzipien für verantwortungsbewusste KI folgen:
- Fairness, Zuverlässigkeit, Sicherheit
- Datenschutz und Sicherheit  
- Inklusivität, Transparenz, Verantwortlichkeit
- Für Produktionsanwendungen Azure AI Content Safety verwenden
- Siehe `/md/01.Introduction/01/01.AISafety.md`

### Übersetzungen

- 50+ unterstützte Sprachen über automatisierte GitHub Action
- Übersetzungen im `/translations/` Verzeichnis
- Pflege durch co-op-translator Workflow
- Bitte übersetzte Dateien nicht manuell bearbeiten (automatisch generiert)

### Mitwirken

- Folge den Richtlinien in `CONTRIBUTING.md`
- Stimme der Contributor License Agreement (CLA) zu
- Halte dich an den Microsoft Open Source Code of Conduct
- Halte Sicherheit und Zugangsdaten aus Commits heraus

### Mehrsprachige Unterstützung

Dies ist ein mehrsprachiges Repository mit Beispielen in:
- **Python** - ML/AI-Workflows, Jupyter Notebooks, Feinabstimmung
- **C#/.NET** - Unternehmensanwendungen, ONNX Runtime Integration
- **JavaScript** - Webbasierte KI, Browser-Inferenz mit WebGPU

Wähle die Sprache, die am besten zu deinem Anwendungsfall und Zielbereitstellung passt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->