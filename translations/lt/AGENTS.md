# AGENTS.md

## Projekto apžvalga

PhiCookBook yra išsami receptų saugykla, kurioje pateikiami praktiniai pavyzdžiai, mokomosios medžiagos ir dokumentacija darbui su „Microsoft“ mažųjų kalbos modelių (SLM) šeima Phi. Saugykloje demonstruojami įvairūs naudojimo atvejai, įskaitant išvedimą, tikslinimą, kvantavimą, RAG diegimus ir multimodalines programas įvairiose platformose bei karkasuose.

**Pagrindinės technologijos:**
- **Kalbos:** Python, C#/.NET, JavaScript/Node.js
- **Karkasai:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Platformos:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Modelių tipai:** Phi-3, Phi-3.5, Phi-4 (teksto, regos, multimodaliniai, samprotavimo variantai)

**Saugyklos struktūra:**
- `/code/` – veikiantys kodo pavyzdžiai ir pavyzdiniai diegimai
- `/md/` – išsami dokumentacija, mokomosios medžiagos ir instrukcijos  
- `/translations/` – vertimai į kelias kalbas (daugiau nei 50 kalbų naudojant automatizuotą darbo eigą)
- `/.devcontainer/` – kūrimo konteinerio konfigūracija (Python 3.12 su Ollama)

## Kūrimo aplinkos nustatymas

### „GitHub Codespaces“ arba „Dev Containers“ naudojimas (rekomenduojama)

1. Atidarymas „GitHub Codespaces“ (greičiausias būdas):
   - Spustelėkite README esantį ženklelį „Open in GitHub Codespaces“
   - Konteineris automatiškai sukonfigūruojamas su Python 3.12 ir Ollama su Phi-3

2. Atidarymas „VS Code Dev Containers“:
   - Naudokite README esantį ženklelį „Open in Dev Containers“
   - Konteineriui reikia mažiausiai 16 GB pagrindinio kompiuterio atminties

### Vietinis nustatymas

**Būtinosios sąlygos:**
- Python 3.12 arba naujesnė versija
- .NET 8.0 SDK (C# pavyzdžiams)
- Node.js 18+ ir npm (JavaScript pavyzdžiams)
- Rekomenduojama mažiausiai 16 GB RAM

**Diegimas:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Python pavyzdžiams:**
Eikite į konkrečių pavyzdžių katalogus ir įdiekite priklausomybes:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**.NET pavyzdžiams:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**JavaScript / žiniatinklio pavyzdžiams:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## Saugyklos organizavimas

### Kodo pavyzdžiai (`/code/`)

- **01.Introduce/** – pagrindiniai įvadiniai ir darbo pradžios pavyzdžiai
- **03.Finetuning/** ir **04.Finetuning/** – įvairių metodų tikslinimo pavyzdžiai
- **03.Inference/** – išvedimo pavyzdžiai skirtingoje aparatinėje įrangoje (AIPC, MLX)
- **06.E2E/** – viso proceso programų pavyzdžiai
- **07.Lab/** – laboratoriniai / eksperimentiniai įgyvendinimai
- **08.RAG/** – generavimo su papildyta paieška pavyzdžiai
- **09.UpdateSamples/** – naujausi atnaujinti pavyzdžiai

### Dokumentacija (`/md/`)

- **01.Introduction/** – įvadiniai vadovai, aplinkos nustatymas, platformų vadovai
- **02.Application/** – pagal tipą suskirstyti programų pavyzdžiai (tekstas, kodas, rega, garsas ir kt.)
- **02.QuickStart/** – greitojo paleidimo vadovai, skirti „Microsoft Foundry“ ir „OpenAI SDK“ (`GitHubModel_QuickStart.md` buvo perkeltas nutraukus „GitHub Models“)
- **03.FineTuning/** – tikslinimo dokumentacija ir mokomosios medžiagos
- **04.HOL/** – praktinės laboratorijos (įskaitant .NET pavyzdžius)

### Failų formatai

- **Jupyter bloknotai (`.ipynb`)** – interaktyvios Python mokomosios medžiagos, README pažymėtos 📓
- **Python scenarijai (`.py`)** – atskiri Python pavyzdžiai
- **C# projektai (`.csproj`, `.sln`)** – .NET programos ir pavyzdžiai
- **JavaScript (`.js`, `package.json`)** – žiniatinklio ir Node.js pavyzdžiai
- **Markdown (`.md`)** – dokumentacija ir vadovai

## Darbas su pavyzdžiais

### Jupyter bloknotų vykdymas

Dauguma pavyzdžių pateikiami kaip Jupyter bloknotai:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Python scenarijų vykdymas

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### .NET pavyzdžių vykdymas

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Arba sukurkite visą sprendimą:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### JavaScript / žiniatinklio pavyzdžių vykdymas

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Testavimas

Šioje saugykloje pateikiami kodo pavyzdžiai ir mokomosios medžiagos, o ne tradicinis programinės įrangos projektas su vienetų testais. Paprastai tinkamumas patvirtinamas taip:

1. **Vykdykite pavyzdžius** – kiekvienas pavyzdys turėtų veikti be klaidų
2. **Patikrinkite išvestis** – įsitikinkite, kad modelio atsakymai yra tinkami
3. **Vadovaukitės mokomąja medžiaga** – nuoseklūs vadovai turėtų veikti taip, kaip aprašyta

**Įprastas tinkamumo patvirtinimo būdas:**
- Patikrinkite pavyzdžio vykdymą tikslinėje aplinkoje
- Patikrinkite, ar priklausomybės įdiegiamos tinkamai
- Patikrinkite, ar modeliai sėkmingai atsisiunčiami / įkeliami
- Įsitikinkite, kad tikėtina elgsena atitinka dokumentaciją

## Kodo stilius ir konvencijos

### Bendrosios gairės

- Pavyzdžiai turi būti aiškūs, su išsamiais komentarais ir informatyvūs
- Laikykitės konkrečiai kalbai taikomų konvencijų (Python atveju PEP 8, .NET atveju C# standartų)
- Pavyzdžiuose sutelkite dėmesį į konkrečių Phi modelių galimybių demonstravimą
- Komentaruose paaiškinkite pagrindines sąvokas ir konkrečių modelių parametrus

### Dokumentacijos standartai

**URL formatavimas:**
- Naudokite `[text](../../url)` formatą be papildomų tarpų
- Santykinės nuorodos: dabartiniam katalogui naudokite `./`, pirminiam katalogui – `../`
- URL adresuose nenaudokite konkrečioms šalims skirtų lokalės kodų (venkite `/en-us/`, `/en/`)

**Vaizdai:**
- Visus vaizdus saugokite kataloge `/imgs/`
- Naudokite aprašomuosius pavadinimus su angliškais rašmenimis, skaičiais ir brūkšneliais
- Pavyzdys: `phi-3-architecture.png`

**Markdown failai:**
- Nurodykite realiai veikiančius pavyzdžius kataloge `/code/`
- Sinchronizuokite dokumentaciją su kodo pakeitimais
- README naudokite jaustuką 📓 Jupyter bloknotų nuorodoms pažymėti

### Failų organizavimas

- Kodo pavyzdžiai kataloge `/code/` suskirstyti pagal temas / funkcijas
- Dokumentacija kataloge `/md/`, kai taikoma, atspindi kodo struktūrą
- Susijusius failus (bloknotus, scenarijus, konfigūracijas) laikykite kartu pakatalogiuose

## Gairės dėl „pull request“

### Prieš pateikiant

1. **Sukurkite saugyklos atšaką** savo paskyroje
2. **Atskirkite PR pagal tipą:**
   - Klaidų taisymus pateikite atskirame PR
   - Dokumentacijos atnaujinimus pateikite kitame PR
   - Naujus pavyzdžius pateikite atskiruose PR
   - Rašybos klaidų taisymus galima sujungti

3. **Išspręskite sujungimo konfliktus:**
   - Prieš atlikdami pakeitimus atnaujinkite vietinę `main` šaką
   - Dažnai sinchronizuokite su pirminiu šaltiniu

4. **Vertimų PR:**
   - Turi būti išversti VISI aplanke esantys failai
   - Išlaikykite tokią pačią struktūrą kaip originalo kalboje

### Privalomos patikros

PR automatiškai vykdomos „GitHub“ darbo eigos, skirtos patikrinti:

1. **Santykinių kelių tikrinimas** – visos vidinės nuorodos turi veikti
   - Patikrinkite nuorodas vietoje: VS Code spustelėkite laikydami nuspaudę Ctrl
   - Naudokite VS Code siūlomus kelius (`./` arba `../`)

2. **URL lokalės tikrinimas** – žiniatinklio URL adresuose neturi būti šalių lokalės kodų
   - Pašalinkite `/en-us/`, `/en/` ar kitus kalbų kodus
   - Naudokite bendruosius tarptautinius URL adresus

3. **Neveikiančių URL tikrinimas** – visi URL adresai turi grąžinti būseną 200
   - Prieš pateikdami patikrinkite, ar nuorodos pasiekiamos
   - Pastaba: kai kurias klaidas gali lemti tinklo apribojimai

### PR pavadinimo formatas

```
[component] Brief description
```

Pavyzdžiai:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Įprasti kūrimo šablonai

### Darbas su Phi modeliais

**Modelio įkėlimas:**
- Pavyzdžiuose naudojami įvairūs karkasai: Transformers, ONNX Runtime, MLX, OpenVINO
- Modeliai paprastai atsisiunčiami iš Hugging Face arba Azure, arba vykdomi vietoje naudojant Foundry Local
- Patikrinkite modelio suderinamumą su savo aparatine įranga (CPU, GPU, NPU)

**Išvedimo šablonai:**
- Teksto generavimas: daugumoje pavyzdžių naudojami pokalbių / instrukcijų variantai
- Rega: Phi-3-vision ir Phi-4-multimodal vaizdams suprasti
- Garsas: Phi-4-multimodal palaiko garso įvestis
- Samprotavimas: Phi-4-reasoning variantai sudėtingoms samprotavimo užduotims

### Platformoms skirtos pastabos

**Microsoft Foundry:**
- Reikalinga Azure prenumerata ir API raktai
- Žr. `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (nutraukta):**
- „GitHub Models“ veikla nutraukta 2026 m. liepos 30 d., o beta SDK `azure-ai-inference` – 2026 m. rugpjūčio 26 d.; nekurkite naujų pavyzdžių, kuriuose jie naudojami
- Vietoj jų naudokite `openai` SDK su Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) arba Foundry Local galiniu punktu
- Žr. `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Vietinis išvedimas:**
- ONNX Runtime: įvairioms platformoms pritaikytas, optimizuotas išvedimas
- Ollama: paprastas vietinis modelių valdymas (iš anksto sukonfigūruota kūrimo konteineryje)
- Apple MLX: optimizuota Apple Silicon

## Trikčių šalinimas

### Dažniausios problemos

**Atminties problemos:**
- Phi modeliams reikia daug RAM (ypač regos / multimodaliniams variantams)
- Ribotų išteklių aplinkose naudokite kvantuotus modelius
- Žr. `/md/01.Introduction/04/QuantifyingPhi.md`

**Priklausomybių konfliktai:**
- Python pavyzdžiams gali būti taikomi konkretūs versijų reikalavimai
- Kiekvienam pavyzdžiui naudokite virtualias aplinkas
- Peržiūrėkite atskirus `requirements.txt` failus

**Modelių atsisiuntimo klaidos:**
- Lėtu ryšiu didelių modelių atsisiuntimas gali užtrukti per ilgai
- Apsvarstykite galimybę naudoti debesijos aplinkas („Codespaces“, Azure)
- Patikrinkite Hugging Face talpyklą: `~/.cache/huggingface/`

**.NET projektų problemos:**
- Įsitikinkite, kad įdiegtas .NET 8.0 SDK
- Prieš kurdami projektą naudokite `dotnet restore`
- Kai kuriuose projektuose yra konkrečiai CUDA skirtų konfigūracijų (Debug_Cuda)

**JavaScript / žiniatinklio pavyzdžiai:**
- Suderinamumui užtikrinti naudokite Node.js 18+
- Jei problemos išlieka, išvalykite `node_modules` ir įdiekite iš naujo
- Patikrinkite naršyklės konsolę, ar nėra WebGPU suderinamumo problemų

### Kaip gauti pagalbos

- **Discord:** prisijunkite prie „Microsoft Foundry Community“ Discord serverio
- **„GitHub“ problemos:** praneškite apie saugyklos klaidas ir problemas
- **„GitHub“ diskusijos:** užduokite klausimų ir dalykitės žiniomis

## Papildoma informacija

### Atsakingas DI

Naudojant bet kurį Phi modelį reikia laikytis „Microsoft“ atsakingo DI principų:
- Sąžiningumas, patikimumas, sauga
- Privatumas ir saugumas  
- Įtraukumas, skaidrumas, atskaitomybė
- Produkcinėse programose naudokite „Azure AI Content Safety“
- Žr. `/md/01.Introduction/01/01.AISafety.md`

### Vertimai

- Naudojant automatizuotą „GitHub Action“ palaikoma daugiau nei 50 kalbų
- Vertimai pateikiami kataloge `/translations/`
- Prižiūrima naudojant co-op-translator darbo eigą
- Neredaguokite išverstų failų rankiniu būdu (jie generuojami automatiškai)

### Prisidėjimas

- Laikykitės gairių, pateiktų faile `CONTRIBUTING.md`
- Sutikite su „Contributor License Agreement“ (CLA)
- Laikykitės „Microsoft Open Source Code of Conduct“
- Į įrašus neįtraukite saugos duomenų ir kredencialų

### Kelių programavimo kalbų palaikymas

Tai kelių programavimo kalbų saugykla, kurioje pateikiami pavyzdžiai:
- **Python** – ML / DI darbo eigos, Jupyter bloknotai, tikslinimas
- **C#/.NET** – įmonių programos, ONNX Runtime integracija
- **JavaScript** – žiniatinklio DI, išvedimas naršyklėje naudojant WebGPU

Pasirinkite kalbą, kuri geriausiai atitinka jūsų naudojimo atvejį ir diegimo aplinką.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->