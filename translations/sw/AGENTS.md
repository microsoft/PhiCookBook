# AGENTS.md

## Muhtasari wa Mradi

PhiCookBook ni hazina pana ya mapishi yenye mifano ya vitendo, mafunzo, na nyaraka za kufanya kazi na familia ya Microsoft's Phi ya Small Language Models (SLMs). Hazina hii inaonyesha matumizi mbalimbali yakiwemo inference, fine-tuning, quantization, utekelezaji wa RAG, na programu za multimodal katika majukwaa na mifumo mbalimbali.

**Teknolojia Muhimu:**
- **Lugha:** Python, C#/.NET, JavaScript/Node.js
- **Mifumo:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Majukwaa:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Aina za Modeli:** Phi-3, Phi-3.5, Phi-4 (matoleo ya maandishi, maono, multimodal, na reasoning)

**Muundo wa Hazina:**
- `/code/` - Mifano ya msimbo unaofanya kazi na utekelezaji wa sampuli
- `/md/` - Nyaraka za kina, mafunzo, na miongozo ya jinsi ya kufanya  
- `/translations/` - Tafsiri za lugha nyingi (zaidi ya lugha 50 kupitia mchakato wa kiotomatiki)
- `/.devcontainer/` - Mipangilio ya dev container (Python 3.12 yenye Ollama)

## Kuweka Mazingira ya Uendelezaji

### Kutumia GitHub Codespaces au Dev Containers (Inapendekezwa)

1. Fungua katika GitHub Codespaces (haraka zaidi):
   - Bofya beji ya "Open in GitHub Codespaces" katika README
   - Container husanidiwa kiotomatiki kwa Python 3.12 na Ollama yenye Phi-3

2. Fungua katika VS Code Dev Containers:
   - Tumia beji ya "Open in Dev Containers" kutoka README
   - Container inahitaji angalau 16GB ya kumbukumbu ya mashine mwenyeji

### Usanidi wa Ndani

**Mahitaji ya Awali:**
- Python 3.12 au matoleo ya baadaye
- .NET 8.0 SDK (kwa mifano ya C#)
- Node.js 18+ na npm (kwa mifano ya JavaScript)
- Inapendekezwa angalau 16GB RAM

**Usakinishaji:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Kwa Mifano ya Python:**
Nenda kwenye saraka za mifano husika na usakinishe vitegemezi:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**Kwa Mifano ya .NET:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**Kwa Mifano ya JavaScript/Web:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## Mpangilio wa Hazina

### Mifano ya Msimbo (`/code/`)

- **01.Introduce/** - Utangulizi wa msingi na sampuli za kuanza
- **03.Finetuning/** na **04.Finetuning/** - Mifano ya fine-tuning kwa kutumia mbinu mbalimbali
- **03.Inference/** - Mifano ya inference kwenye maunzi tofauti (AIPC, MLX)
- **06.E2E/** - Sampuli za programu kamili kuanzia mwanzo hadi mwisho
- **07.Lab/** - Utekelezaji wa maabara/majaribio
- **08.RAG/** - Sampuli za Retrieval-Augmented Generation
- **09.UpdateSamples/** - Sampuli zilizosasishwa hivi karibuni

### Nyaraka (`/md/`)

- **01.Introduction/** - Miongozo ya utangulizi, usanidi wa mazingira, miongozo ya majukwaa
- **02.Application/** - Sampuli za programu zilizopangwa kulingana na aina (Maandishi, Msimbo, Maono, Sauti, n.k.)
- **02.QuickStart/** - Miongozo ya kuanza haraka ya Microsoft Foundry na OpenAI SDK (`GitHubModel_QuickStart.md` ilihamishwa baada ya GitHub Models kusitishwa)
- **03.FineTuning/** - Nyaraka na mafunzo ya fine-tuning
- **04.HOL/** - Mafunzo ya vitendo (yanajumuisha mifano ya .NET)

### Miundo ya Faili

- **Jupyter Notebooks (`.ipynb`)** - Mafunzo shirikishi ya Python yaliyowekwa alama ya 📓 katika README
- **Python Scripts (`.py`)** - Mifano ya Python inayojitegemea
- **Miradi ya C# (`.csproj`, `.sln`)** - Programu na sampuli za .NET
- **JavaScript (`.js`, `package.json`)** - Mifano inayotumia wavuti na Node.js
- **Markdown (`.md`)** - Nyaraka na miongozo

## Kufanya Kazi na Mifano

### Kuendesha Jupyter Notebooks

Mifano mingi imetolewa kama Jupyter notebooks:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Kuendesha Python Scripts

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### Kuendesha Mifano ya .NET

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Au jenga suluhisho zima:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### Kuendesha Mifano ya JavaScript/Web

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Majaribio

Hazina hii ina msimbo wa mifano na mafunzo badala ya kuwa mradi wa kawaida wa programu wenye majaribio ya unit. Uthibitishaji kwa kawaida hufanywa kwa:

1. **Kuendesha mifano** - Kila mfano unapaswa kutekelezwa bila hitilafu
2. **Kuthibitisha matokeo** - Hakikisha majibu ya modeli yanafaa
3. **Kufuata mafunzo** - Miongozo ya hatua kwa hatua inapaswa kufanya kazi kama ilivyoelezwa

**Mbinu ya kawaida ya uthibitishaji:**
- Jaribu utekelezaji wa mfano katika mazingira lengwa
- Thibitisha kuwa vitegemezi vinasakinishwa kwa usahihi
- Hakikisha upakuaji/upakiaji wa modeli unafanikiwa
- Thibitisha kuwa tabia inayotarajiwa inalingana na nyaraka

## Mtindo na Kanuni za Msimbo

### Miongozo ya Jumla

- Mifano inapaswa kuwa wazi, yenye maelezo mazuri ya maoni, na ya kufundisha
- Fuata kanuni za lugha husika (PEP 8 kwa Python, viwango vya C# kwa .NET)
- Hakikisha mifano inalenga kuonyesha uwezo mahususi wa modeli za Phi
- Jumuisha maoni yanayoeleza dhana muhimu na vigezo mahususi vya modeli

### Viwango vya Nyaraka

**Uumbizaji wa URL:**
- Tumia umbizo la `[text](../../url)` bila nafasi za ziada
- Viungo vya jamaa: Tumia `./` kwa saraka ya sasa, `../` kwa saraka ya mzazi
- Usitumie maeneo maalum ya nchi katika URL (epuka `/en-us/`, `/en/`)

**Picha:**
- Hifadhi picha zote katika saraka ya `/imgs/`
- Tumia majina yenye maelezo yanayotumia herufi za Kiingereza, nambari, na vistari
- Mfano: `phi-3-architecture.png`

**Faili za Markdown:**
- Rejelea mifano halisi inayofanya kazi katika saraka ya `/code/`
- Hakikisha nyaraka zinalingana na mabadiliko ya msimbo
- Tumia emoji ya 📓 kuashiria viungo vya Jupyter notebook katika README

### Mpangilio wa Faili

- Mifano ya msimbo katika `/code/` imepangwa kulingana na mada/kipengele
- Nyaraka katika `/md/` zinaakisi muundo wa msimbo inapofaa
- Weka faili zinazohusiana (notebooks, scripts, configs) pamoja katika saraka ndogo

## Miongozo ya Pull Request

### Kabla ya Kuwasilisha

1. **Fork hazina** kwenye akaunti yako
2. **Tenganisha PR kulingana na aina:**
   - Marekebisho ya hitilafu katika PR moja
   - Masasisho ya nyaraka katika PR nyingine
   - Mifano mipya katika PR tofauti
   - Marekebisho ya makosa ya uchapaji yanaweza kuunganishwa

3. **Shughulikia migongano ya merge:**
   - Sasisha tawi lako la ndani la `main` kabla ya kufanya mabadiliko
   - Sawazisha na upstream mara kwa mara

4. **PR za tafsiri:**
   - Lazima zijumuishe tafsiri za faili ZOTE katika folda
   - Dumisha muundo thabiti unaolingana na lugha asilia

### Ukaguzi Unaohitajika

PR huendesha kiotomatiki GitHub workflows ili kuthibitisha:

1. **Uthibitishaji wa njia za jamaa** - Viungo vyote vya ndani lazima vifanye kazi
   - Jaribu viungo ndani ya mashine: Ctrl+Bofya katika VS Code
   - Tumia mapendekezo ya njia kutoka VS Code (`./` au `../`)

2. **Ukaguzi wa eneo la URL** - URL za wavuti hazipaswi kuwa na maeneo ya nchi
   - Ondoa `/en-us/`, `/en/`, au misimbo mingine ya lugha
   - Tumia URL za kimataifa za jumla

3. **Ukaguzi wa URL zilizovunjika** - URL zote lazima zirudishe hali ya 200
   - Thibitisha kuwa viungo vinafikiwa kabla ya kuwasilisha
   - Kumbuka: Baadhi ya hitilafu zinaweza kusababishwa na vizuizi vya mtandao

### Muundo wa Kichwa cha PR

```
[component] Brief description
```

Mifano:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Miundo ya Kawaida ya Uendelezaji

### Kufanya Kazi na Modeli za Phi

**Kupakia Modeli:**
- Mifano hutumia mifumo mbalimbali: Transformers, ONNX Runtime, MLX, OpenVINO
- Modeli kwa kawaida hupakuliwa kutoka Hugging Face au Azure, au huendeshwa ndani ya mashine kwa Foundry Local
- Hakikisha modeli inaendana na maunzi yako (CPU, GPU, NPU)

**Miundo ya Inference:**
- Uzalishaji wa maandishi: Mifano mingi hutumia matoleo ya chat/instruct
- Maono: Phi-3-vision na Phi-4-multimodal kwa uelewa wa picha
- Sauti: Phi-4-multimodal inasaidia ingizo la sauti
- Reasoning: Matoleo ya Phi-4-reasoning kwa kazi za reasoning za hali ya juu

### Vidokezo Mahususi vya Jukwaa

**Microsoft Foundry:**
- Inahitaji usajili wa Azure na funguo za API
- Tazama `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (imesitishwa):**
- GitHub Models ilisitishwa tarehe 30 Julai 2026, na beta SDK ya `azure-ai-inference` tarehe 26 Agosti 2026; usiongeze sampuli mpya zinazozitumia
- Tumia SDK ya `openai` pamoja na endpoint ya Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) au Foundry Local badala yake
- Tazama `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Inference ya Ndani:**
- ONNX Runtime: Inference iliyoboreshwa kwa majukwaa mbalimbali
- Ollama: Usimamizi rahisi wa modeli za ndani (imesanidiwa awali katika dev container)
- Apple MLX: Imeboreshwa kwa Apple Silicon

## Utatuzi wa Matatizo

### Matatizo ya Kawaida

**Matatizo ya Kumbukumbu:**
- Modeli za Phi zinahitaji RAM nyingi (hasa matoleo ya maono/multimodal)
- Tumia modeli zilizofanyiwa quantization kwa mazingira yenye rasilimali chache
- Tazama `/md/01.Introduction/04/QuantifyingPhi.md`

**Migongano ya Vitegemezi:**
- Mifano ya Python inaweza kuwa na mahitaji mahususi ya matoleo
- Tumia mazingira pepe kwa kila mfano
- Angalia faili za `requirements.txt` mahususi

**Hitilafu za Upakuaji wa Modeli:**
- Modeli kubwa zinaweza kuisha muda wa kusubiri kwenye miunganisho ya polepole
- Fikiria kutumia mazingira ya wingu (Codespaces, Azure)
- Angalia akiba ya Hugging Face: `~/.cache/huggingface/`

**Matatizo ya Miradi ya .NET:**
- Hakikisha .NET 8.0 SDK imesakinishwa
- Tumia `dotnet restore` kabla ya kujenga
- Baadhi ya miradi ina mipangilio mahususi ya CUDA (Debug_Cuda)

**Mifano ya JavaScript/Web:**
- Tumia Node.js 18+ kwa uoanifu
- Futa `node_modules` na usakinishe upya ikiwa matatizo yataendelea
- Angalia console ya kivinjari kwa matatizo ya uoanifu wa WebGPU

### Kupata Usaidizi

- **Discord:** Jiunge na Discord ya Microsoft Foundry Community
- **GitHub Issues:** Ripoti hitilafu na matatizo katika hazina
- **GitHub Discussions:** Uliza maswali na ushiriki maarifa

## Muktadha wa Ziada

### AI Inayowajibika

Matumizi yote ya modeli za Phi yanapaswa kufuata kanuni za Microsoft's Responsible AI:
- Haki, kutegemewa, usalama
- Faragha na usalama  
- Ujumuishi, uwazi, uwajibikaji
- Tumia Azure AI Content Safety kwa programu za uzalishaji
- Tazama `/md/01.Introduction/01/01.AISafety.md`

### Tafsiri

- Lugha zaidi ya 50 zinatumika kupitia GitHub Action ya kiotomatiki
- Tafsiri ziko katika saraka ya `/translations/`
- Hudumishwa na workflow ya co-op-translator
- Usihariri mwenyewe faili zilizotafsiriwa (hutengenezwa kiotomatiki)

### Kuchangia

- Fuata miongozo katika `CONTRIBUTING.md`
- Kubali Mkataba wa Leseni ya Wachangiaji (CLA)
- Fuata Kanuni za Maadili za Microsoft Open Source
- Usijumuishe taarifa za usalama na kitambulisho katika commits

### Usaidizi wa Lugha Nyingi

Hii ni hazina ya lugha nyingi yenye mifano katika:
- **Python** - Michakato ya ML/AI, Jupyter notebooks, fine-tuning
- **C#/.NET** - Programu za biashara, muunganisho wa ONNX Runtime
- **JavaScript** - AI inayotumia wavuti, inference katika kivinjari kwa WebGPU

Chagua lugha inayofaa zaidi kwa matumizi yako na jukwaa la utekelezaji unalolenga.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->