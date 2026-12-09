# AGENTS.md

## Projektoversigt

PhiCookBook er et omfattende kogebogsrepository, der indeholder praktiske eksempler, vejledninger og dokumentation til arbejde med Microsofts Phi-familie af Small Language Models (SLM'er). Repositoryet demonstrerer forskellige anvendelsestilfælde, herunder inferens, finjustering, kvantisering, RAG-implementeringer og multimodale applikationer på tværs af forskellige platforme og frameworks.

**Nøgle teknologier:**
- **Sprog:** Python, C#/.NET, JavaScript/Node.js
- **Frameworks:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Platforme:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Modeller Typer:** Phi-3, Phi-3.5, Phi-4 (tekst, vision, multimodal, ræsonneringsvarianter)

**Repository Struktur:**
- `/code/` - Arbejdende kodeeksempler og prøveimplementeringer
- `/md/` - Detaljeret dokumentation, vejledninger og how-to guides  
- `/translations/` - Oversættelser til flere sprog (50+ sprog via automatiseret workflow)
- `/.devcontainer/` - Dev-container konfiguration (Python 3.12 med Ollama)

## Opsætning af udviklingsmiljø

### Brug af GitHub Codespaces eller Dev Containers (anbefalet)

1. Åbn i GitHub Codespaces (hurtigst):
   - Klik på "Open in GitHub Codespaces" badge i README
   - Container konfigureres automatisk med Python 3.12 og Ollama med Phi-3

2. Åbn i VS Code Dev Containers:
   - Brug "Open in Dev Containers" badge fra README
   - Container kræver mindst 16GB værtshukommelse

### Lokal opsætning

**Forudsætninger:**
- Python 3.12 eller nyere
- .NET 8.0 SDK (til C# eksempler)
- Node.js 18+ og npm (til JavaScript eksempler)
- Mindst 16GB RAM anbefales

**Installation:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Til Python Eksempler:**
Naviger til specifikke eksempelkataloger og installer afhængigheder:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**Til .NET Eksempler:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**Til JavaScript/Web Eksempler:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## Repository Organisation

### Kodeeksempler (`/code/`)

- **01.Introduce/** - Grundlæggende introduktioner og komme i gang prøver
- **03.Finetuning/** og **04.Finetuning/** - Finjusteringseksempler med forskellige metoder
- **03.Inference/** - Inferenseksempler på forskellig hardware (AIPC, MLX)
- **06.E2E/** - End-to-end applikationseksempler
- **07.Lab/** - Laboratorie-/eksperimentelle implementeringer
- **08.RAG/** - Retrieval-Augmented Generation eksempler
- **09.UpdateSamples/** - Seneste opdaterede prøver

### Dokumentation (`/md/`)

- **01.Introduction/** - Introduktionsvejledninger, miljøopsætning, platformvejledninger
- **02.Application/** - Applikationseksempler organiseret efter type (Tekst, Kode, Vision, Audio, osv.)
- **02.QuickStart/** - Hurtig start vejledninger til Microsoft Foundry og OpenAI SDK (`GitHubModel_QuickStart.md` blev migreret efter GitHub Models blev pensioneret)
- **03.FineTuning/** - Dokumentation og vejledninger til finjustering
- **04.HOL/** - Hands-on laboratorier (inkluderer .NET eksempler)

### Filformater

- **Jupyter Notebooks (`.ipynb`)** - Interaktive Python-vejledninger markeret med 📓 i README
- **Python Scripts (`.py`)** - Selvstændige Python-eksempler
- **C# Projekter (`.csproj`, `.sln`)** - .NET applikationer og prøver
- **JavaScript (`.js`, `package.json`)** - Webbaserede og Node.js eksempler
- **Markdown (`.md`)** - Dokumentation og vejledninger

## Arbejde med eksempler

### Kørsel af Jupyter Notebooks

De fleste eksempler leveres som Jupyter notebooks:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Kørsel af Python Scripts

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### Kørsel af .NET Eksempler

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Eller byg hele løsningen:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### Kørsel af JavaScript/Web Eksempler

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Testning

Dette repository indeholder eksempel kode og vejledninger fremfor et traditionelt softwareprojekt med unit tests. Validering sker typisk ved:

1. **Kørsel af eksempler** - Hvert eksempel skal kunne køre uden fejl
2. **Verificering af output** - Tjek at modelresponser er passende
3. **Følge vejledninger** - Trin-for-trin guider skal fungere som dokumenteret

**Almindelig valideringsmetode:**
- Test eksekvering af eksempler i målmiljøet
- Verificer korrekt installation af afhængigheder
- Tjek at model downloads/indlæsninger lykkes
- Bekræft forventet adfærd stemmer overens med dokumentationen

## Kode Stil og Konventioner

### Generelle Retningslinjer

- Eksempler bør være klare, velkommenterede og læringsorienterede
- Følg sprog-specifikke konventioner (PEP 8 for Python, C# standarder for .NET)
- Hold eksempler fokuseret på at demonstrere specifikke Phi model-funktionaliteter
- Inkluder kommentarer der forklarer nøglekoncepter og modelspecifikke parametre

### Dokumentationsstandarder

**URL-formatering:**
- Brug `[text](../../url)` format uden ekstra mellemrum
- Relative links: Brug `./` for nuværende mappe, `../` for overordnet
- Ingen landespecifikke lokaliteter i URLs (undgå `/en-us/`, `/en/`)

**Billeder:**
- Gem alle billeder i `/imgs/` mappen
- Brug beskrivende navne med engelske bogstaver, tal og bindestreger
- Eksempel: `phi-3-architecture.png`

**Markdown filer:**
- Referer til faktiske arbejdende eksempler i `/code/` mappen
- Hold dokumentationen synkroniseret med kodeændringer
- Brug 📓 emoji til at markere Jupyter notebook links i README

### Fil Organisation

- Kodeeksempler i `/code/` organiseret efter emne/funktion
- Dokumentation i `/md/` spejler kode struktur hvor muligt
- Hold relaterede filer (notebooks, scripts, configs) samlet i undermapper

## Retningslinjer for Pull Requests

### Før indsendelse

1. **Fork repositoryet** til din konto
2. **Adskil PR'er efter type:**
   - Fejlrettelser i én PR
   - Dokumentationsopdateringer i en anden
   - Nye eksempler i separate PR'er
   - Fejlrettelser kan kombineres

3. **Håndter merge konflikter:**
   - Opdater din lokale `main` gren inden ændringer
   - Synkroniser ofte med upstream

4. **Oversættelses PR'er:**
   - Skal inkludere oversættelser for ALLE filer i mappen
   - Oprethold konsistent struktur med originalsprog

### Obligatoriske tjek

PR'er kører automatisk GitHub workflows for validering:

1. **Validation af relative stier** - Alle interne links skal fungere
   - Test links lokalt: Ctrl+Klik i VS Code
   - Brug sti-forslag fra VS Code (`./` eller `../`)

2. **Tjek af URL-lokalitet** - Web-URLs må ikke indeholde landelokaliteter
   - Fjern `/en-us/`, `/en/` eller andre sproglige koder
   - Brug generiske internationale URLs

3. **Tjek for ødelagte URLs** - Alle URLs skal returnere status 200
   - Verificer tilgængelighed før indsendelse
   - Bemærk: Nogle fejl kan skyldes netværksbegrænsninger

### PR Titel Format

```
[component] Brief description
```

Eksempler:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Almindelige udviklingsmønstre

### Arbejde med Phi Modeller

**Modelindlæsning:**
- Eksempler bruger forskellige frameworks: Transformers, ONNX Runtime, MLX, OpenVINO
- Modeller downloades typisk fra Hugging Face eller Azure, eller køres lokalt med Foundry Local
- Tjek modelkompatibilitet med dit hardware (CPU, GPU, NPU)

**Inferensmønstre:**
- Tekstgenerering: De fleste eksempler bruger chat/instruct varianter
- Vision: Phi-3-vision og Phi-4-multimodal til billedforståelse
- Audio: Phi-4-multimodal understøtter audio input
- Ræsonnering: Phi-4-ræsonneringsvarianter til avancerede ræsonneringsopgaver

### Platform-specifikke noter

**Microsoft Foundry:**
- Kræver Azure abonnement og API-nøgler
- Se `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (pensioneret):**
- GitHub Models blev pensioneret den 30. juli 2026, og `azure-ai-inference` beta SDK den 26. august 2026; tilføj ikke nye eksempler der bruger dem
- Brug `openai` SDK med en Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) eller Foundry Local endpoint i stedet
- Se `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Lokal inferens:**
- ONNX Runtime: Platform-uafhængig, optimeret inferens
- Ollama: Nem lokal modelstyring (forkonfigureret i dev container)
- Apple MLX: Optimeret til Apple Silicon

## Fejlfinding

### Almindelige problemer

**Hukommelsesproblemer:**
- Phi modeller kræver betydelig RAM (især vision/multimodale varianter)
- Brug kvantiserede modeller i ressourcebegrænsede miljøer
- Se `/md/01.Introduction/04/QuantifyingPhi.md`

**Afhængighedskonflikter:**
- Python-eksempler kan have specifikke versionskrav
- Brug virtuelle miljøer for hvert eksempel
- Tjek individuelle `requirements.txt` filer

**Modeldownloadfejl:**
- Store modeller kan tidsafslutte på langsomme forbindelser
- Overvej at bruge cloud-miljøer (Codespaces, Azure)
- Tjek Hugging Face cache: `~/.cache/huggingface/`

**.NET projektproblemer:**
- Sørg for, at .NET 8.0 SDK er installeret
- Brug `dotnet restore` før bygning
- Nogle projekter har CUDA-specifikke konfigurationer (Debug_Cuda)

**JavaScript/Web eksempler:**
- Brug Node.js 18+ for kompatibilitet
- Ryd `node_modules` og geninstaller, hvis problemer fortsætter
- Tjek browserkonsollen for WebGPU kompatibilitetsproblemer

### Få hjælp

- **Discord:** Deltag i Microsoft Foundry Community Discord
- **GitHub Issues:** Rapportér fejl og problemer i repositoryet
- **GitHub Discussions:** Stil spørgsmål og del viden

## Yderligere kontekst

### Ansvarlig AI

Al brug af Phi modeller bør følge Microsofts principper for Ansvarlig AI:
- Retfærdighed, pålidelighed, sikkerhed
- Privatliv og sikkerhed  
- Inklusion, gennemsigtighed, ansvarlighed
- Brug Azure AI Content Safety til produktionsapplikationer
- Se `/md/01.Introduction/01/01.AISafety.md`

### Oversættelser

- 50+ sprog understøttet via automatiseret GitHub Action
- Oversættelser i `/translations/` mappen
- Vedligeholdes af co-op-translator workflow
- Rediger ikke manuelt oversatte filer (auto-genereret)

### Bidrag

- Følg retningslinjer i `CONTRIBUTING.md`
- Accepter Contributor License Agreement (CLA)
- Overhold Microsoft Open Source Code of Conduct
- Hold sikkerhed og legitimationsoplysninger ude af commits

### Multisprog support

Dette er et polyglot repository med eksempler i:
- **Python** - ML/AI workflows, Jupyter notebooks, finjustering
- **C#/.NET** - Enterprise applikationer, ONNX Runtime integration
- **JavaScript** - Webbaseret AI, browser inferens med WebGPU

Vælg det sprog, der bedst passer til din anvendelsessag og deployment-mål.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->