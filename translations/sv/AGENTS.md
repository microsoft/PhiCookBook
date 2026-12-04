# AGENTS.md

## Projektöversikt

PhiCookBook är ett omfattande kokboksförråd som innehåller praktiska exempel, handledningar och dokumentation för arbete med Microsofts Phi-familj av Small Language Models (SLMs). Förrådet visar olika användningsfall inklusive inferens, finjustering, kvantisering, RAG-implementationer och multimodala applikationer över olika plattformar och ramverk.

**Nyckelteknologier:**
- **Språk:** Python, C#/.NET, JavaScript/Node.js
- **Ramverk:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Plattformar:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Modelltyper:** Phi-3, Phi-3.5, Phi-4 (text, vision, multimodal, resonemangsvarianter)

**Förrådsstruktur:**
- `/code/` - Arbetskodexempel och exempelimplementationer
- `/md/` - Detaljerad dokumentation, handledningar och guider  
- `/translations/` - Översättningar på flera språk (50+ språk via automatiserad arbetsflöde)
- `/.devcontainer/` - Konfiguration för utvecklingscontainer (Python 3.12 med Ollama)

## Utvecklingsmiljöuppsättning

### Använda GitHub Codespaces eller Dev Containers (Rekommenderat)

1. Öppna i GitHub Codespaces (snabbast):
   - Klicka på "Open in GitHub Codespaces"-badge i README
   - Containern konfigureras automatiskt med Python 3.12 och Ollama med Phi-3

2. Öppna i VS Code Dev Containers:
   - Använd "Open in Dev Containers"-badge från README
   - Containern kräver minst 16GB värddatorns minne

### Lokal Uppsättning

**Förutsättningar:**
- Python 3.12 eller senare
- .NET 8.0 SDK (för C#-exempel)
- Node.js 18+ och npm (för JavaScript-exempel)
- Minst 16GB RAM rekommenderas

**Installation:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**För Python-exempel:**
Navigera till specifika exempelmappar och installera beroenden:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**För .NET-exempel:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**För JavaScript/Webb-exempel:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## Förrådsorganisation

### Kodexempel (`/code/`)

- **01.Introduce/** - Grundläggande introduktioner och startexempel
- **03.Finetuning/** och **04.Finetuning/** - Finjusterings-exempel med olika metoder
- **03.Inference/** - Inferensexempel på olika hårdvara (AIPC, MLX)
- **06.E2E/** - End-to-end applikationsexempel
- **07.Lab/** - Laboratorie-/experimentella implementationer
- **08.RAG/** - Retrieval-Augmented Generation-exempel
- **09.UpdateSamples/** - Senaste uppdaterade exempel

### Dokumentation (`/md/`)

- **01.Introduction/** - Introduktionsguider, miljöuppsättning, plattformsanvisningar
- **02.Application/** - Applikationsexempel organiserade efter typ (Text, Code, Vision, Audio, etc.)
- **02.QuickStart/** - Snabbstartsguider för Microsoft Foundry och OpenAI SDK (`GitHubModel_QuickStart.md` migrerades efter GitHub Models pensionering)
- **03.FineTuning/** - Dokumentation och handledningar för finjustering
- **04.HOL/** - Praktiska labb (inkluderar .NET-exempel)

### Filformat

- **Jupyter Notebooks (`.ipynb`)** - Interaktiva Python-handledningar markerade med 📓 i README
- **Python Scripts (`.py`)** - Självständiga Python-exempel
- **C# Projects (`.csproj`, `.sln`)** - .NET-applikationer och exempel
- **JavaScript (`.js`, `package.json`)** - Webbaserade och Node.js-exempel
- **Markdown (`.md`)** - Dokumentation och guider

## Arbeta med exempel

### Köra Jupyter Notebooks

De flesta exempel tillhandahålls som Jupyter notebooks:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Köra Python-skript

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### Köra .NET-exempel

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Eller bygg hela lösningen:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### Köra JavaScript/Webb-exempel

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Testning

Detta förråd innehåller exempel på kod och handledningar snarare än ett traditionellt mjukvaruprojekt med enhetstester. Validering görs vanligtvis genom:

1. **Kör exemplen** - Varje exempel bör exekveras utan fel
2. **Verifiera utdata** - Kontrollera att modellens svar är lämpliga
3. **Följ handledningarna** - Steg-för-steg-guider ska fungera som dokumenterat

**Vanlig valideringsmetod:**
- Testa exekvering av exempel i målmiljön
- Verifiera att beroenden installeras korrekt
- Kontrollera att modeller laddas/nedladdas framgångsrikt
- Bekräfta att förväntat beteende överensstämmer med dokumentationen

## Kodstil och konventioner

### Allmänna riktlinjer

- Exempel bör vara tydliga, välkommenterade och pedagogiska
- Följ språk-specifika konventioner (PEP 8 för Python, C#-standarder för .NET)
- Håll exempel fokuserade på att demonstrera specifika Phi-modellfunktioner
- Inkludera kommentarer som förklarar viktiga koncept och modell-specifika parametrar

### Dokumentationsstandarder

**URL-formattering:**
- Använd `[text](../../url)` format utan extra mellanslag
- Relativa länkar: Använd `./` för aktuell katalog, `../` för överordnad
- Inga landspecifika lokalinställningar i URLs (undvik `/en-us/`, `/en/`)

**Bilder:**
- Lagra alla bilder i `/imgs/`-katalogen
- Använd beskrivande namn med engelska tecken, siffror och bindestreck
- Exempel: `phi-3-architecture.png`

**Markdown-filer:**
- Referera till faktiska fungerande exempel i `/code/`-katalogen
- Håll dokumentationen synkroniserad med kodändringar
- Använd 📓 emoji för att markera Jupyter notebook-länkar i README

### Filorganisation

- Kodexempel i `/code/` organiserade efter ämne/funktion
- Dokumentation i `/md/` speglar kodstrukturen när tillämpligt
- Håll relaterade filer (notebooks, skript, konfigurationer) tillsammans i undermappar

## Pull Request-riktlinjer

### Innan inskickning

1. **Forka förrådet** till ditt konto
2. **Separera PRs efter typ:**
   - Buggfixar i en PR
   - Dokumentationsuppdateringar i en annan
   - Nya exempel i separata PRs
   - Stavfel kan kombineras

3. **Hantera sammanslagningskonflikter:**
   - Uppdatera din lokala `main`-gren innan ändringar
   - Synkronisera ofta med upstream

4. **Översättnings-PRs:**
   - Måste inkludera översättningar för ALLA filer i mappen
   - Behåll konsekvent struktur med originalspråket

### Obligatoriska kontroller

PRs kör automatiskt GitHub-arbetsflöden för validering:

1. **Validering av relativ sökväg** - Alla interna länkar måste fungera
   - Testa länkar lokalt: Ctrl+Click i VS Code
   - Använd sökvägsförslag från VS Code (`./` eller `../`)

2. **Kontroll av URL-lokal** - Webb-URL:er får inte innehålla landslokaler
   - Ta bort `/en-us/`, `/en/` eller andra språkkoder
   - Använd generiska internationella URL:er

3. **Kontroll av brutna URL:er** - Alla URL:er måste returnera status 200
   - Verifiera att länkar är åtkomliga innan inskickning
   - Obs: Vissa fel kan bero på nätverksbegränsningar

### Format för PR-titel

```
[component] Brief description
```

Exempel:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Vanliga utvecklingsmönster

### Arbeta med Phi-modeller

**Modellinladdning:**
- Exempel använder olika ramverk: Transformers, ONNX Runtime, MLX, OpenVINO
- Modeller laddas vanligtvis ner från Hugging Face eller Azure, eller körs lokalt med Foundry Local
- Kontrollera modellkompatibilitet med din hårdvara (CPU, GPU, NPU)

**Inferensmönster:**
- Textgenerering: De flesta exempel använder chat/instruktionsvarianter
- Vision: Phi-3-vision och Phi-4-multimodal för bildförståelse
- Audio: Phi-4-multimodal stöder ljudingångar
- Resonemang: Phi-4-resonemangsvarianter för avancerade resonemangsuppgifter

### Plattformsspecifika anteckningar

**Microsoft Foundry:**
- Kräver Azure-prenumeration och API-nycklar
- Se `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (pensionerade):**
- GitHub Models togs ur bruk den 30 juli 2026 och `azure-ai-inference` beta SDK den 26 augusti 2026; lägg inte till nya exempel som använder dem
- Använd `openai` SDK med en Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) eller Foundry Local-endpoint istället
- Se `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Lokal inferens:**
- ONNX Runtime: Plattformoberoende, optimerad inferens
- Ollama: Enkel lokal modellhantering (förkonfigurerad i utvecklingscontainer)
- Apple MLX: Optimerad för Apple Silicon

## Felsökning

### Vanliga problem

**Minnesproblem:**
- Phi-modeller kräver betydande RAM (speciellt vision-/multimodala varianter)
- Använd kvantiserade modeller för resursbegränsade miljöer
- Se `/md/01.Introduction/04/QuantifyingPhi.md`

**Beroendekonflikter:**
- Python-exempel kan ha specifika versionskrav
- Använd virtuella miljöer för varje exempel
- Kontrollera individuella `requirements.txt`-filer

**Misslyckade modellnedladdningar:**
- Stora modeller kan få timeout på långsamma anslutningar
- Överväg att använda molnmiljöer (Codespaces, Azure)
- Kontrollera Hugging Face-cache: `~/.cache/huggingface/`

**.NET-projektproblem:**
- Säkerställ att .NET 8.0 SDK är installerat
- Använd `dotnet restore` innan byggning
- Vissa projekt har CUDA-specifika konfigurationer (Debug_Cuda)

**JavaScript/Webb-exempel:**
- Använd Node.js 18+ för kompatibilitet
- Rensa `node_modules` och installera om om problem kvarstår
- Kontrollera webbläsarkonsolen för WebGPU-kompatibilitetsproblem

### Få hjälp

- **Discord:** Gå med i Microsoft Foundry Community Discord
- **GitHub Issues:** Rapportera buggar och problem i förrådet
- **GitHub Discussions:** Ställ frågor och dela kunskap

## Ytterligare kontext

### Ansvarsfull AI

All användning av Phi-modeller ska följa Microsofts principer för Ansvarsfull AI:
- Rättvisa, tillförlitlighet, säkerhet
- Sekretess och säkerhet  
- Inkluderande, transparens, ansvarighet
- Använd Azure AI Content Safety för produktionsapplikationer
- Se `/md/01.Introduction/01/01.AISafety.md`

### Översättningar

- 50+ språk stöds via automatiserad GitHub Action
- Översättningar i `/translations/`-katalogen
- Underhålls av co-op-translator arbetsflöde
- Redigera inte manuellt översatta filer (auto-genererade)

### Bidra

- Följ riktlinjer i `CONTRIBUTING.md`
- Acceptera Contributor License Agreement (CLA)
- Följ Microsofts kod för öppen källkodsuppförande
- Håll säkerhet och referenser utanför commits

### Fler-språkstöd

Detta är ett polyglott förråd med exempel i:
- **Python** - ML/AI-arbetsflöden, Jupyter notebooks, finjustering
- **C#/.NET** - Företagsapplikationer, ONNX Runtime-integration
- **JavaScript** - Webbaserad AI, inferens i webbläsare med WebGPU

Välj det språk som bäst passar ditt användningsfall och distributionsmål.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->