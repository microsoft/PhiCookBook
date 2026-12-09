# AGENTS.md

## Projectoverzicht

PhiCookBook is een uitgebreide kookboekrepository met praktische voorbeelden, tutorials en documentatie voor het werken met Microsofts Phi-familie van Kleine Taalmodellen (SLM's). De repository toont verschillende gebruiksscenario's, waaronder inferentie, fine-tuning, kwantisatie, RAG-implementaties en multimodale toepassingen op diverse platforms en frameworks.

**Belangrijke technologieën:**
- **Talen:** Python, C#/.NET, JavaScript/Node.js
- **Frameworks:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Platforms:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Modeltypen:** Phi-3, Phi-3.5, Phi-4 (tekst, visie, multimodaal, redeneervarianten)

**Structuur van de repository:**
- `/code/` - Werkende codevoorbeelden en voorbeeldimplementaties
- `/md/` - Gedetailleerde documentatie, tutorials en handleidingen  
- `/translations/` - Vertalingen in meerdere talen (50+ talen via geautomatiseerde workflow)
- `/.devcontainer/` - Dev containerconfiguratie (Python 3.12 met Ollama)

## Ontwikkelomgeving instellen

### Gebruik van GitHub Codespaces of Dev Containers (aanbevolen)

1. Open in GitHub Codespaces (snelste):
   - Klik op de badge "Open in GitHub Codespaces" in de README
   - Container configureert zichzelf automatisch met Python 3.12 en Ollama met Phi-3

2. Open in VS Code Dev Containers:
   - Gebruik de badge "Open in Dev Containers" uit de README
   - Container vereist minimaal 16GB werkgeheugen van de host

### Lokale installatie

**Vereisten:**
- Python 3.12 of hoger
- .NET 8.0 SDK (voor C#-voorbeelden)
- Node.js 18+ en npm (voor JavaScript-voorbeelden)
- Minimaal 16GB RAM aanbevolen

**Installatie:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Voor Python-voorbeelden:**
Navigeer naar specifieke voorbeeldmappen en installeer afhankelijkheden:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**Voor .NET-voorbeelden:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**Voor JavaScript/Web-voorbeelden:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## Organisatie van de repository

### Codevoorbeelden (`/code/`)

- **01.Introduce/** - Basisintroducties en startvoorbeelden
- **03.Finetuning/** en **04.Finetuning/** - Fine-tuning voorbeelden met diverse methodes
- **03.Inference/** - Inference-voorbeelden op verschillende hardware (AIPC, MLX)
- **06.E2E/** - End-to-end applicatievoorbeelden
- **07.Lab/** - Laboratorium-/experimentele implementaties
- **08.RAG/** - Retrieval-Augmented Generation voorbeelden
- **09.UpdateSamples/** - Recent bijgewerkte voorbeelden

### Documentatie (`/md/`)

- **01.Introduction/** - Introductiegidsen, omgeving-instelling, platformgidsen
- **02.Application/** - Applicatievoorbeelden gebaseerd op type (Tekst, Code, Visie, Audio, enz.)
- **02.QuickStart/** - Snelstartgidsen voor Microsoft Foundry en OpenAI SDK (`GitHubModel_QuickStart.md` werd gemigreerd na het stopzetten van GitHub Models)
- **03.FineTuning/** - Documentatie en tutorials voor fine-tuning
- **04.HOL/** - Hands-on labs (inclusief .NET-voorbeelden)

### Bestandsformaten

- **Jupyter Notebooks (`.ipynb`)** - Interactieve Python-tutorials gemarkeerd met 📓 in README
- **Python-scripts (`.py`)** - Losstaande Python-voorbeelden
- **C# Projecten (`.csproj`, `.sln`)** - .NET-applicaties en voorbeelden
- **JavaScript (`.js`, `package.json`)** - Web- en Node.js-voorbeelden
- **Markdown (`.md`)** - Documentatie en handleidingen

## Werken met voorbeelden

### Jupyter Notebooks uitvoeren

De meeste voorbeelden zijn beschikbaar als Jupyter-notebooks:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Python-scripts uitvoeren

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### .NET-voorbeelden uitvoeren

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Of de volledige solution bouwen:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### JavaScript/Web-voorbeelden uitvoeren

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Testen

Deze repository bevat voorbeeldcode en tutorials in plaats van een traditioneel softwareproject met unittests. Validatie wordt meestal gedaan door:

1. **De voorbeelden uit te voeren** - Elk voorbeeld moet foutloos draaien
2. **Output te verifiëren** - Controleren of modelantwoorden passend zijn
3. **Tutorials te volgen** - Stap-voor-stap gidsen moeten zoals gedocumenteerd werken

**Veelgebruikte validatiemethode:**
- Test de uitvoering van voorbeelden in de doelomgeving
- Controleer of afhankelijkheden correct worden geïnstalleerd
- Controleer of modeldownloads/-ladingen succesvol zijn
- Bevestig dat verwacht gedrag overeenkomt met documentatie

## Code stijl en conventies

### Algemene richtlijnen

- Voorbeelden moeten duidelijk, goed becommentarieerd en educatief zijn
- Volg taal-specifieke conventies (PEP 8 voor Python, C# standaarden voor .NET)
- Houd voorbeelden gefocust op het demonstreren van specifieke Phi-modelmogelijkheden
- Voeg opmerkingen toe met uitleg van kernconcepten en modelspecifieke parameters

### Documentatiestandaarden

**URL-formattering:**
- Gebruik `[text](../../url)` formaat zonder extra spaties
- Relatieve links: gebruik `./` voor huidige map, `../` voor bovenliggende
- Geen landspecifieke locale in URLs (vermijd `/en-us/`, `/en/`)

**Afbeeldingen:**
- Bewaar alle afbeeldingen in de `/imgs/` map
- Gebruik beschrijvende namen met Engelse karakters, cijfers en koppeltekens
- Voorbeeld: `phi-3-architecture.png`

**Markdown-bestanden:**
- Verwijs naar werkende voorbeelden in de `/code/` map
- Houd documentatie gesynchroniseerd met codewijzigingen
- Gebruik 📓 emoji om Jupyter-notebooklinks in README te markeren

### Bestandsorganisatie

- Codevoorbeelden in `/code/` gestructureerd per onderwerp/functionaliteit
- Documentatie in `/md/` weerspiegelt de codestructuur indien van toepassing
- Houd gerelateerde bestanden (notebooks, scripts, configuraties) samen in submappen

## Pull Request Richtlijnen

### Voor het indienen

1. **Fork de repository** naar je eigen account
2. **Scheid PR's per type:**
   - Bugfixes in één PR
   - Documentatie-updates in een andere
   - Nieuwe voorbeelden in aparte PR's
   - Typfouten mogen worden gecombineerd

3. **Los mergeconflicten op:**
   - Werk je lokale `main` branch bij voordat je wijzigingen maakt
   - Synchroniseer regelmatig met upstream

4. **Vertaal-PR's:**
   - Moeten vertalingen voor ALLE bestanden in de map bevatten
   - Houd structuur consistent met de originele taal

### Vereiste controles

PR's voeren automatisch GitHub-workflows uit ter validatie:

1. **Validatie van relatieve paden** - Alle interne links moeten werken
   - Test links lokaal: Ctrl+Klik in VS Code
   - Gebruik pad-suggesties van VS Code (`./` of `../`)

2. **Controle op URL-locale** - Web-URL's mogen geen landspecifieke locale bevatten
   - Verwijder `/en-us/`, `/en/` of andere taalcodes
   - Gebruik generieke internationale URL's

3. **Controle op gebroken URL's** - Alle URL's moeten status 200 teruggeven
   - Verifieer dat links toegankelijk zijn vóór het indienen
   - Let op: sommige fouten kunnen door netwerkbeperkingen komen

### Formaat PR-titel

```
[component] Brief description
```

Voorbeelden:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Veelvoorkomende ontwikkelpatronen

### Werken met Phi-modellen

**Modelloading:**
- Voorbeelden gebruiken diverse frameworks: Transformers, ONNX Runtime, MLX, OpenVINO
- Modellen worden meestal gedownload van Hugging Face of Azure, of lokaal uitgevoerd met Foundry Local
- Controleer modelcompatibiliteit met je hardware (CPU, GPU, NPU)

**Inferentiepatronen:**
- Tekstgeneratie: de meeste voorbeelden gebruiken chat-/instruct-varianten
- Visie: Phi-3-visie en Phi-4-multimodaal voor beeldbegrip
- Audio: Phi-4-multimodaal ondersteunt audio-input
- Redeneren: Phi-4-redeningsvarianten voor geavanceerde redeneertaken

### Platformspecifieke notities

**Microsoft Foundry:**
- Vereist Azure-abonnement en API-sleutels
- Zie `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (uitgefaseerd):**
- GitHub Models werd uitgefaseerd op 30 juli 2026, en de `azure-ai-inference` beta SDK op 26 augustus 2026; voeg geen nieuwe voorbeelden toe die deze gebruiken
- Gebruik de `openai` SDK met een Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) of Foundry Local endpoint in plaats daarvan
- Zie `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Lokale inferentie:**
- ONNX Runtime: Cross-platform, geoptimaliseerde inferentie
- Ollama: Gemakkelijk lokaal modelbeheer (vooraf geconfigureerd in dev container)
- Apple MLX: Geoptimaliseerd voor Apple Silicon

## Problemen oplossen

### Veelvoorkomende problemen

**Geheugenproblemen:**
- Phi-modellen vereisen aanzienlijk RAM (vooral visie/multimodale varianten)
- Gebruik gekwantiseerde modellen voor omgevingen met beperkte resources
- Zie `/md/01.Introduction/04/QuantifyingPhi.md`

**Afhankelijkheidsconflicten:**
- Python-voorbeelden kunnen specifieke versievereisten hebben
- Gebruik virtuele omgevingen voor elk voorbeeld
- Controleer individuele `requirements.txt` bestanden

**Model downloadfouten:**
- Grote modellen kunnen time-outs krijgen op trage verbindingen
- Overweeg gebruik van cloudomgevingen (Codespaces, Azure)
- Controleer Hugging Face cache: `~/.cache/huggingface/`

**.NET-projectproblemen:**
- Zorg dat .NET 8.0 SDK is geïnstalleerd
- Gebruik `dotnet restore` vóór het bouwen
- Sommige projecten hebben CUDA-specifieke configuraties (Debug_Cuda)

**JavaScript/Web-voorbeelden:**
- Gebruik Node.js 18+ voor compatibiliteit
- Maak `node_modules` leeg en installeer opnieuw als problemen blijven
- Controleer browserconsole op WebGPU-compatibiliteitsproblemen

### Hulp krijgen

- **Discord:** Word lid van de Microsoft Foundry Community Discord
- **GitHub Issues:** Meld bugs en problemen in de repository
- **GitHub Discussions:** Stel vragen en deel kennis

## Extra context

### Verantwoordelijke AI

Het gebruik van alle Phi-modellen moet voldoen aan Microsoft's principes voor Verantwoordelijke AI:
- Eerlijkheid, betrouwbaarheid, veiligheid
- Privacy en beveiliging  
- Inclusiviteit, transparantie, verantwoordelijkheid
- Gebruik Azure AI Content Safety voor productie-applicaties
- Zie `/md/01.Introduction/01/01.AISafety.md`

### Vertalingen

- 50+ talen ondersteund via geautomatiseerde GitHub Action
- Vertalingen in `/translations/` map
- Onderhouden door co-op-translator workflow
- Bewerk vertaalde bestanden niet handmatig (automatisch gegenereerd)

### Bijdragen

- Volg richtlijnen in `CONTRIBUTING.md`
- Stem in met Contributor License Agreement (CLA)
- Houd je aan Microsoft Open Source Code of Conduct
- Houd beveiligings- en inloggegevens uit commits

### Meertalige ondersteuning

Dit is een polyglot repository met voorbeelden in:
- **Python** - ML/AI-workflows, Jupyter notebooks, fine-tuning
- **C#/.NET** - Enterprise-applicaties, ONNX Runtime-integratie
- **JavaScript** - Webgebaseerde AI, browserinference met WebGPU

Kies de taal die het beste past bij je gebruiksscenario en doeldistributie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->