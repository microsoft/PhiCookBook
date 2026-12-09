# AGENTS.md

## Pangkalahatang Ideya ng Proyekto

Ang PhiCookBook ay isang komprehensibong repositoryo ng cookbook na naglalaman ng mga praktikal na halimbawa, tutorial, at dokumentasyon para sa paggamit ng Phi family ng Microsoft ng Small Language Models (SLMs). Ipinapakita ng repositoryo ang iba't ibang gamit kabilang ang inference, fine-tuning, quantization, mga implementasyon ng RAG, at multimodal na aplikasyon sa iba't ibang plataporma at framework.

**Pangunahing Teknolohiya:**
- **Mga Wika:** Python, C#/.NET, JavaScript/Node.js
- **Mga Framework:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Mga Plataporma:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Mga Uri ng Modelo:** Phi-3, Phi-3.5, Phi-4 (teksto, bisyon, multimodal, reasoning na mga variant)

**Estruktura ng Repositoryo:**
- `/code/` - Mga gumaganang halimbawa ng code at mga sample na implementasyon
- `/md/` - Detalyadong dokumentasyon, mga tutorial, at mga gabay kung paano gumawa  
- `/translations/` - Mga pagsasalin sa maraming wika (mahigit 50 wika gamit ang automated workflow)
- `/.devcontainer/` - Konfigurasyon ng dev container (Python 3.12 gamit ang Ollama)

## Pagsasaayos ng Kapaligiran ng Pag-unlad

### Paggamit ng GitHub Codespaces o Dev Containers (Inirerekomenda)

1. Buksan sa GitHub Codespaces (pinakamabilis):
   - I-click ang badge na "Open in GitHub Codespaces" sa README
   - Kusang naka-configure ang container gamit ang Python 3.12 at Ollama na may Phi-3

2. Buksan sa VS Code Dev Containers:
   - Gamitin ang badge na "Open in Dev Containers" mula sa README
   - Nangangailangan ng minimum na 16GB host na memorya ang container

### Lokal na Pagsasaayos

**Mga Kinakailangan:**
- Python 3.12 o mas bago
- .NET 8.0 SDK (para sa mga halimbawa ng C#)
- Node.js 18+ at npm (para sa mga halimbawa ng JavaScript)
- Inirerekomenda ang 16GB RAM minimum

**Pag-install:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Para sa Mga Halimbawa ng Python:**
Pumunta sa mga tiyak na directory ng halimbawa at i-install ang mga dependencies:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**Para sa Mga Halimbawa ng .NET:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**Para sa Mga Halimbawa ng JavaScript/Web:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## Organisasyon ng Repositoryo

### Mga Halimbawa ng Code (`/code/`)

- **01.Introduce/** - Mga batayang pagpapakilala at mga simulang sample
- **03.Finetuning/** at **04.Finetuning/** - Mga halimbawa ng fine-tuning gamit ang iba't ibang pamamaraan
- **03.Inference/** - Mga halimbawa ng inference sa iba't ibang hardware (AIPC, MLX)
- **06.E2E/** - Mga sample ng end-to-end na aplikasyon
- **07.Lab/** - Mga implementasyong pang-laboratoryo/eksperimental
- **08.RAG/** - Mga sample ng Retrieval-Augmented Generation
- **09.UpdateSamples/** - Pinakabagong mga halimbawa na na-update

### Dokumentasyon (`/md/`)

- **01.Introduction/** - Mga gabay sa pagpapakilala, pagsasaayos ng kapaligiran, mga gabay ng plataporma
- **02.Application/** - Mga sample ng aplikasyon na inayos ayon sa uri (Teksto, Code, Bisyon, Audio, atbp.)
- **02.QuickStart/** - Mga gabay sa mabilisang pagsisimula para sa Microsoft Foundry at ang OpenAI SDK (`GitHubModel_QuickStart.md` ay inilipat pagkatapos i-retire ang GitHub Models)
- **03.FineTuning/** - Dokumentasyon at mga tutorial ng fine-tuning
- **04.HOL/** - Hands-on lab (kasama ang mga halimbawa ng .NET)

### Mga Format ng File

- **Jupyter Notebooks (`.ipynb`)** - Interactive na mga tutorial ng Python na tinandaan ng 📓 sa README
- **Python Scripts (`.py`)** - Mga standalone na halimbawa ng Python
- **Mga Proyekto ng C# (`.csproj`, `.sln`)** - Mga aplikasyon at sample ng .NET
- **JavaScript (`.js`, `package.json`)** - Mga web-based at Node.js na halimbawa
- **Markdown (`.md`)** - Dokumentasyon at mga gabay

## Pagtatrabaho sa Mga Halimbawa

### Pagpapatakbo ng Jupyter Notebooks

Karamihan sa mga halimbawa ay ibinibigay bilang mga Jupyter notebook:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Pagpapatakbo ng Mga Python Script

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### Pagpapatakbo ng .NET na Mga Halimbawa

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

O gumawa ng buong solusyon:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### Pagpapatakbo ng Mga Halimbawa ng JavaScript/Web

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Pagsusuri

Ang repositoryong ito ay naglalaman ng mga halimbawa ng code at tutorial sa halip na tradisyunal na proyekto ng software na may mga unit test. Karaniwan ang beripikasyon ay ginagawa sa pamamagitan ng:

1. **Pagpapatakbo ng mga halimbawa** - Dapat walang error ang bawat halimbawa kapag pinatakbo
2. **Pagberipika ng mga output** - Suriin na ang mga tugon ng modelo ay angkop
3. **Pagsunod sa mga tutorial** - Dapat gumana ayon sa dokumentasyon ang mga gabay

**Karaniwang paraan ng beripikasyon:**
- Subukan ang pagpapatakbo ng halimbawa sa target na kapaligiran
- Siguraduhing tama ang pag-install ng mga dependencies
- Suriin na matagumpay na nade-download/na-load ang modelo
- Kumpirmahin na tugma ang inaasahang pag-uugali sa dokumentasyon

## Estilo ng Code at Mga Konbensyon

### Pangkalahatang Patnubay

- Dapat malinaw, may komento, at pang-edukasyon ang mga halimbawa
- Sundin ang mga konbensyon na espesipiko sa wika (PEP 8 para sa Python, mga pamantayan ng C# para sa .NET)
- I-focus ang mga halimbawa sa pagpapakita ng partikular na kakayahan ng Phi model
- Isama ang mga komento na nagpapaliwanag ng mga mahahalagang konsepto at mga parametro ng modelo

### Pamantayan sa Dokumentasyon

**Pag-format ng URL:**
- Gumamit ng `[text](../../url)` format nang walang dagdag na espasyo
- Mga relative na link: Gumamit ng `./` para sa kasalukuyang direktoryo, `../` para sa parent
- Iwasan ang mga bansa-sa-lokasyon na locale sa URLs (iwasan ang `/en-us/`, `/en/`)

**Mga Imahe:**
- Iimbak ang lahat ng mga imahe sa `/imgs/` na direktoryo
- Gumamit ng mga mapanuring pangalan na may English na mga karakter, numero, at mga gitling
- Halimbawa: `phi-3-architecture.png`

**Mga Markdown File:**
- I-refer ang mga tunay na gumaganang halimbawa sa `/code/` na direktoryo
- Panatilihing synchronized ang dokumentasyon sa mga pagbabago ng code
- Gumamit ng 📓 na emoji upang markahan ang mga link ng Jupyter notebook sa README

### Organisasyon ng File

- Ang mga halimbawa ng code sa `/code/` ay inayos ayon sa paksa/tampok
- Ang dokumentasyon sa `/md/` ay sumusunod sa estruktura ng code kung naaangkop
- Panatilihing magkakasama ang mga kaugnay na file (notebooks, script, configs) sa mga subdirectory

## Mga Patnubay sa Pull Request

### Bago Mag-submit

1. **I-fork ang repositoryo** sa iyong account
2. **Paghiwalayin ang mga PR ayon sa uri:**
   - Mga pag-aayos ng bug sa isang PR
   - Mga update sa dokumentasyon sa isa pa
   - Mga bagong halimbawa sa hiwalay na mga PR
   - Maaaring pagsamahin ang mga pag-aayos sa typographical errors

3. **Harapin ang mga merge conflict:**
   - I-update ang lokal na sangay mo sa `main` bago gumawa ng mga pagbabago
   - Mag-sync nang madalas sa upstream

4. **Mga PR para sa Pagsasalin:**
   - Dapat isama ang mga pagsasalin para sa LAHAT ng mga file sa folder
   - Panatilihin ang pare-parehong estruktura sa orihinal na wika

### Mga Kailangan na Suriin

Kusang nagpapatakbo ang mga PR ng mga GitHub workflow para sa beripikasyon:

1. **Pagsuri ng relative na path** - Dapat gumana ang lahat ng internal na link
   - Subukan ang mga link nang lokal: Ctrl+Click sa VS Code
   - Gamitin ang mga mungkahi sa path mula sa VS Code (`./` o `../`)

2. **Pagsuri ng locale ng URL** - Hindi dapat maglaman ang mga web URL ng mga bansa-sa-lokasyon na mga locale
   - Alisin ang `/en-us/`, `/en/`, o iba pang mga wika na kodigo
   - Gumamit ng pangkalahatang international na mga URL

3. **Pagsuri ng sirang URL** - Dapat bumalik ang lahat ng URL ng status 200
   - Siguraduhing ma-access ang mga link bago magsumite
   - Tandaan: Maaaring dahil sa mga restriksiyon sa network ang ilan sa mga kabiguan

### Format ng Pamagat ng PR

```
[component] Brief description
```

Mga Halimbawa:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Karaniwang Pattern sa Pag-unlad

### Pagtatrabaho sa Mga Phi Model

**Pag-load ng Modelo:**
- Gumagamit ang mga halimbawa ng iba't ibang framework: Transformers, ONNX Runtime, MLX, OpenVINO
- Kadalasang dinadownload ang mga modelo mula sa Hugging Face o Azure, o ginagamit nang lokal gamit ang Foundry Local
- Suriin ang pagiging tugma ng modelo sa iyong hardware (CPU, GPU, NPU)

**Mga Pattern ng Inference:**
- Pagbuo ng teksto: Karamihan sa mga halimbawa ay gumagamit ng mga variant ng chat/instruct
- Bisyon: Phi-3-vision at Phi-4-multimodal para sa pag-unawa ng larawan
- Audio: Suportado ng Phi-4-multimodal ang mga input na audio
- Pagsusuri ng lohika: Mga variant ng Phi-4-reasoning para sa mga sopistikadong gawain sa pag-iisip

### Mga Tala na Espesipiko sa Plataporma

**Microsoft Foundry:**
- Nangangailangan ng Azure subscription at mga API key
- Tingnan ang `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (na-retire):**
- Na-retire ang GitHub Models noong Hulyo 30, 2026, at ang beta SDK ng `azure-ai-inference` noong Agosto 26, 2026; huwag magdagdag ng mga bagong sample na gumagamit nito
- Gamitin ang `openai` SDK gamit ang Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) o Foundry Local na endpoint imbes
- Tingnan ang `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Lokal na Inference:**
- ONNX Runtime: Cross-platform, optimized na inference
- Ollama: Madaling lokal na pamamahala ng modelo (pre-configured sa dev container)
- Apple MLX: Optimized para sa Apple Silicon

## Pag-aayos ng Suliranin

### Karaniwang Suliranin

**Mga Suliranin sa Memorya:**
- Nangangailangan ng malaking RAM ang mga Phi model (lalo na ang bisyon/multimodal na mga variant)
- Gumamit ng mga quantized na modelo para sa mga kapaligirang may limitadong resources
- Tingnan ang `/md/01.Introduction/04/QuantifyingPhi.md`

**Mga Salungatan sa Dependency:**
- Maaaring may partikular na bersyon na kinakailangan ang mga halimbawa ng Python
- Gumamit ng mga virtual na kapaligiran para sa bawat halimbawa
- Suriin ang mga indibidwal na file ng `requirements.txt`

**Mga Kabiguan sa Pag-download ng Modelo:**
- Maaaring mag-timeout ang malalaking modelo sa mabagal na koneksyon
- Isaalang-alang ang paggamit ng mga cloud enviroments (Codespaces, Azure)
- Suriin ang Hugging Face cache: `~/.cache/huggingface/`

**Mga Suliranin sa .NET na Proyekto:**
- Siguraduhing naka-install ang .NET 8.0 SDK
- Gumamit ng `dotnet restore` bago mag-build
- Ang ilang mga proyekto ay may mga konfigurasyong espesipiko sa CUDA (Debug_Cuda)

**Mga Halimbawa ng JavaScript/Web:**
- Gumamit ng Node.js 18+ para sa pagiging tugma
- I-clear ang `node_modules` at i-reinstall kung may mga problema
- Suriin ang console ng browser para sa mga isyu sa WebGPU compatibility

### Paghahanap ng Tulong

- **Discord:** Sumali sa Microsoft Foundry Community Discord
- **GitHub Issues:** I-report ang mga bug at mga problema sa repositoryo
- **GitHub Discussions:** Magtanong at magbahagi ng kaalaman

## Karagdagang Konteksto

### Responsableng AI

Dapat sundin ang lahat ng paggamit ng Phi model ang mga prinsipyo ng Responsible AI ng Microsoft:
- Katarungan, pagiging mapagkakatiwalaan, kaligtasan
- Privacy at seguridad  
- Pagkabilang, transparency, pananagutan
- Gumamit ng Azure AI Content Safety para sa mga aplikasyon sa produksyon
- Tingnan ang `/md/01.Introduction/01/01.AISafety.md`

### Mga Pagsasalin

- Suportado ang mahigit 50 wika gamit ang automated GitHub Action
- Nasa `/translations/` na direktoryo ang mga pagsasalin
- Pinamamahalaan ng co-op-translator workflow
- Huwag manu-manong i-edit ang mga na-translate na file (auto-generated)

### Pag-aambag

- Sundin ang mga patnubay sa `CONTRIBUTING.md`
- Sumang-ayon sa Contributor License Agreement (CLA)
- Sundin ang Microsoft Open Source Code of Conduct
- Huwag isama ang seguridad at mga credentials sa mga commit

### Suporta sa Maraming Wika

Ito ay isang polyglot na repositoryo na may mga halimbawa sa:
- **Python** - ML/AI workflows, Jupyter notebooks, fine-tuning
- **C#/.NET** - Enterprise applications, ONNX Runtime integration
- **JavaScript** - Web-based AI, browser inference gamit ang WebGPU

Piliin ang wikang pinaka-angkop sa iyong gamit at target na deployment.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->