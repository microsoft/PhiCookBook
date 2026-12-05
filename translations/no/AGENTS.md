# AGENTS.md

## Prosjektoversikt

PhiCookBook er et omfattende oppskriftsarkiv som inneholder praktiske eksempler, opplæringsprogrammer og dokumentasjon for arbeid med Microsofts Phi-familie av Små Språkmodeller (SLMs). Arkivet demonstrerer ulike bruksområder inkludert inferens, finjustering, kvantisering, RAG-implementasjoner og multimodale applikasjoner på tvers av forskjellige plattformer og rammeverk.

**Nøkkelteknologier:**
- **Språk:** Python, C#/.NET, JavaScript/Node.js
- **Rammeverk:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Plattformer:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Modelltyper:** Phi-3, Phi-3.5, Phi-4 (tekst, syn, multimodal, resonneringsvarianter)

**Arkivstruktur:**
- `/code/` - Arbeidende kodeeksempler og prøveimplementeringer
- `/md/` - Detaljert dokumentasjon, opplæringsprogrammer og veiledninger  
- `/translations/` - Oversettelser til mange språk (50+ språk via automatisert arbeidsflyt)
- `/.devcontainer/` - Dev container-konfigurasjon (Python 3.12 med Ollama)

## Oppsett av utviklingsmiljø

### Bruke GitHub Codespaces eller Dev Containers (Anbefalt)

1. Åpne i GitHub Codespaces (raskest):
   - Klikk på "Open in GitHub Codespaces"-merket i README
   - Containeren konfigurerer seg automatisk med Python 3.12 og Ollama med Phi-3

2. Åpne i VS Code Dev Containers:
   - Bruk "Open in Dev Containers"-merket fra README
   - Containeren krever minimum 16GB vertsminne

### Lokalt oppsett

**Forutsetninger:**
- Python 3.12 eller nyere
- .NET 8.0 SDK (for C# eksempler)
- Node.js 18+ og npm (for JavaScript eksempler)
- Minimum anbefalt 16GB RAM

**Installasjon:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**For Python-eksempler:**
Naviger til spesifikke eksempelmapper og installer avhengigheter:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**For .NET-eksempler:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**For JavaScript/Web-eksempler:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## Arkivreorganisering

### Kodeeksempler (`/code/`)

- **01.Introduce/** - Grunnleggende introduksjoner og kom-i-gang-eksempler
- **03.Finetuning/** og **04.Finetuning/** - Finjusteringseksempler med flere metoder
- **03.Inference/** - Inferenseksempler på ulik maskinvare (AIPC, MLX)
- **06.E2E/** - End-to-end applikasjonseksempler
- **07.Lab/** - Laboratorie-/eksperimentelle implementeringer
- **08.RAG/** - Retrieval-Augmented Generation-eksempler
- **09.UpdateSamples/** - Nyeste oppdaterte eksempler

### Dokumentasjon (`/md/`)

- **01.Introduction/** - Introduksjonsguides, miljøoppsett, plattformguider
- **02.Application/** - Applikasjonsprøver organisert etter type (Tekst, Kode, Syn, Lyd, etc.)
- **02.QuickStart/** - Hurtigstartguider for Microsoft Foundry og OpenAI SDK (`GitHubModel_QuickStart.md` ble migrert etter GitHub Models ble avviklet)
- **03.FineTuning/** - Finjusteringsdokumentasjon og opplæringsprogrammer
- **04.HOL/** - Praktiske laboratorier (inkluderer .NET-eksempler)

### Filformater

- **Jupyter Notebooks (`.ipynb`)** - Interaktive Python-opplæringsprogrammer merket med 📓 i README
- **Python Scripts (`.py`)** - Frittstående Python-eksempler
- **C# Projects (`.csproj`, `.sln`)** - .NET-applikasjoner og eksempler
- **JavaScript (`.js`, `package.json`)** - Webbaserte og Node.js-eksempler
- **Markdown (`.md`)** - Dokumentasjon og veiledninger

## Arbeide med eksempler

### Kjøre Jupyter Notebooks

De fleste eksempler leveres som Jupyter notebooks:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Kjøre Python-skript

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### Kjøre .NET-eksempler

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Eller bygg hele løsningen:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### Kjøre JavaScript/Web-eksempler

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Testing

Dette arkivet inneholder eksempel-kode og opplæringsprogrammer i stedet for et tradisjonelt programvareprosjekt med enhetstester. Validering gjøres vanligvis ved:

1. **Kjøre eksemplene** - Hvert eksempel bør kjøre uten feil
2. **Verifisere output** - Sjekk at modellresponsene er passende
3. **Følge opplæringsprogrammer** - Steg-for-steg guider skal fungere som dokumentert

**Vanlig valideringstilnærming:**
- Test eksempelkjøring i mål-miljøet
- Verifiser at avhengigheter installeres korrekt
- Sjekk at modeller lastes ned/lastes opp uten problemer
- Bekreft at forventet oppførsel samsvarer med dokumentasjonen

## Kodeformatering og konvensjoner

### Generelle retningslinjer

- Eksemplene skal være klare, godt kommenterte og pedagogiske
- Følg språkspesifikke konvensjoner (PEP 8 for Python, C#-standarder for .NET)
- Hold eksemplene fokusert på å demonstrere spesifikke Phi-modellfunksjoner
- Inkluder kommentarer som forklarer nøkkelbegreper og modellspesifikke parametere

### Dokumentasjonsstandarder

**URL-formatering:**
- Bruk `[text](../../url)` format uten ekstra mellomrom
- Relative lenker: Bruk `./` for gjeldende mappe, `../` for overordnet mappe
- Ikke bruk lands-spesifikke lokaler i URL-er (unngå `/en-us/`, `/en/`)

**Bilder:**
- Lagre alle bilder i `/imgs/` katalog
- Bruk beskrivende navn med engelske tegn, tall og bindestreker
- Eksempel: `phi-3-architecture.png`

**Markdown-filer:**
- Referer til faktiske fungerende eksempler i `/code/` katalog
- Oppretthold dokumentasjon synkronisert med kodeendringer
- Bruk 📓 emoji for å merke Jupyter notebook-lenker i README

### Filorganisering

- Kodeeksempler i `/code/` organisert etter tema/funksjon
- Dokumentasjonen i `/md/` speiler kode-struktur når relevant
- Hold relaterte filer (notebooker, skript, konfigurasjoner) samlet i undermapper

## Retningslinjer for Pull Requests

### Før innsending

1. **Fork arkivet** til din konto
2. **Del PR-er etter type:**
   - Feilrettinger i en PR
   - Dokumentasjonsoppdateringer i en annen
   - Nye eksempler i separate PR-er
   - Typografifeil kan kombineres

3. **Håndter merge-konflikter:**
   - Oppdater din lokale `main`-gren før du gjør endringer
   - Synkroniser ofte med upstream

4. **Oversettelses-PR-er:**
   - Må inkludere oversettelser for ALLE filer i mappen
   - Oppretthold konsistent struktur med originalspråket

### Obligatoriske kontroller

PR-er kjører automatisk GitHub arbeidsflyter for validering:

1. **Validering av relative stier** - Alle interne lenker må fungere
   - Test lenker lokalt: Ctrl+Klikk i VS Code
   - Bruk sti-forslag fra VS Code (`./` eller `../`)

2. **Sjekk for URL-lokalisering** - Nettadresser må ikke inneholde landsspesifikke lokaler
   - Fjern `/en-us/`, `/en/` eller andre språkkoder
   - Bruk generiske internasjonale URL-er

3. **Sjekk for ødelagte URL-er** - Alle URL-er må returnere status 200
   - Verifiser at lenker er tilgjengelige før innsending
   - Merk: Noen feil kan skyldes nettverksbegrensninger

### PR-tittel format

```
[component] Brief description
```

Eksempler:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Vanlige utviklingsmønstre

### Arbeide med Phi-modeller

**Modelllasting:**
- Eksemplene bruker ulike rammeverk: Transformers, ONNX Runtime, MLX, OpenVINO
- Modeller lastes typisk ned fra Hugging Face eller Azure, eller kjører lokalt med Foundry Local
- Sjekk modellkompatibilitet med din maskinvare (CPU, GPU, NPU)

**Inferensmønstre:**
- Tekstgenerering: De fleste eksempler bruker chat-/instruksjonsvarianter
- Syn: Phi-3-vision og Phi-4-multimodal for bildeforståelse
- Lyd: Phi-4-multimodal støtter lydinnganger
- Resonnering: Phi-4-resonneringsvarianter for avanserte resonneringsoppgaver

### Plattformspesifikke notater

**Microsoft Foundry:**
- Krever Azure-abonnement og API-nøkler
- Se `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (avviklet):**
- GitHub Models ble avviklet 30. juli 2026, og `azure-ai-inference` beta SDK 26. august 2026; ikke legg til nye eksempler som bruker disse
- Bruk `openai` SDK med en Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) eller Foundry Local-endepunkt i stedet
- Se `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Lokal inferens:**
- ONNX Runtime: Plattformuavhengig, optimalisert inferens
- Ollama: Enkel lokal modellhåndtering (forhåndskonfigurert i dev container)
- Apple MLX: Optimalisert for Apple Silicon

## Feilsøking

### Vanlige problemer

**Minneproblemer:**
- Phi-modeller krever betydelig RAM (spesielt syn-/multimodale varianter)
- Bruk kvantiserte modeller for miljøer med begrensede ressurser
- Se `/md/01.Introduction/04/QuantifyingPhi.md`

**Avhengighetskonflikter:**
- Python-eksempler kan ha spesifikke versjonskrav
- Bruk virtuelle miljøer for hvert eksempel
- Sjekk individuelle `requirements.txt` filer

**Modellnedlastingsfeil:**
- Store modeller kan tidsavslutte ved langsomme forbindelser
- Vurder å bruke sky-miljøer (Codespaces, Azure)
- Sjekk Hugging Face-cache: `~/.cache/huggingface/`

**.NET-prosjektproblemer:**
- Sørg for at .NET 8.0 SDK er installert
- Bruk `dotnet restore` før bygging
- Noen prosjekter har CUDA-spesifikke konfigurasjoner (Debug_Cuda)

**JavaScript/Web-eksempler:**
- Bruk Node.js 18+ for kompatibilitet
- Tøm `node_modules` og installer på nytt hvis problemer vedvarer
- Sjekk nettleserkonsollen for WebGPU-kompatibilitetsproblemer

### Få hjelp

- **Discord:** Bli med i Microsoft Foundry Community Discord
- **GitHub Issues:** Rapporter feil og problemer i arkivet
- **GitHub Discussions:** Still spørsmål og del kunnskap

## Tilleggsinformasjon

### Ansvarlig AI

All bruk av Phi-modeller bør følge Microsofts prinsipper for Ansvarlig AI:
- Rettferdighet, pålitelighet, sikkerhet
- Personvern og sikkerhet  
- Inkludering, åpenhet, ansvarlighet
- Bruk Azure AI Content Safety for produksjonsapplikasjoner
- Se `/md/01.Introduction/01/01.AISafety.md`

### Oversettelser

- Støtter 50+ språk via automatisert GitHub Action
- Oversettelser i `/translations/` katalog
- Vedlikeholdt av co-op-translator arbeidsflyt
- Ikke rediger oversatte filer manuelt (automatisk generert)

### Bidrag

- Følg retningslinjer i `CONTRIBUTING.md`
- Godta bidragsgiverlisensavtale (CLA)
- Følg Microsofts åpen kildekode-adferdskodeks
- Hold sikkerhet og legitimasjon utenfor commits

### Støtte for flere språk

Dette er et språkmessig mangfoldig arkiv med eksempler i:
- **Python** - ML/AI arbeidsflyter, Jupyter Notebooks, finjustering
- **C#/.NET** - Enterprise-applikasjoner, ONNX Runtime-integrasjon
- **JavaScript** - Web-basert AI, nettleserinferens med WebGPU

Velg språket som passer best til din brukstilfelle og distribusjonsmål.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->