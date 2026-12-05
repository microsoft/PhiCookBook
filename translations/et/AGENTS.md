# AGENTS.md

## Projekti ülevaade

PhiCookBook on põhjalik retseptiraamatute hoidla, mis sisaldab praktilisi näiteid, õpetusi ja dokumentatsiooni töö tegemiseks Microsofti Phi väikeste keelemudelite (SLM-ide) perega. Hoidla demonstreerib erinevaid kasutusjuhte, sealhulgas järeldamist, põhjalikku koolitamist, kvantimist, RAG rakendusi ja multimodaalseid rakendusi eri platvormidel ja raamistikutes.

**Põhitehnoloogiad:**
- **Keeled:** Python, C#/.NET, JavaScript/Node.js
- **Raamistikud:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Platvormid:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Mudelitüübid:** Phi-3, Phi-3.5, Phi-4 (teksti, nägemise, multimodaalsed, järeldamise variandid)

**Hoidla struktuur:**
- `/code/` - Töökorras koodinäited ja näidistarkvarad
- `/md/` - Üksikasjalik dokumentatsioon, õpetused ja juhendid  
- `/translations/` - Mitmekeelne tõlkimine (50+ keelt automaatse töövoo kaudu)
- `/.devcontainer/` - Arenduskonteineri konfiguratsioon (Python 3.12 koos Ollamaga)

## Arenduskeskkonna seadistamine

### GitHub Codespaces või arenduskonteinerite kasutamine (soovitatav)

1. Ava GitHub Codespaces (kiireim):
   - Klõpsa README failis märgil "Open in GitHub Codespaces"
   - Konteiner seadistub automaatselt Python 3.12 ja Ollama Phi-3-ga

2. Ava VS Code Dev Containers:
   - Kasuta README failis märki "Open in Dev Containers"
   - Konteiner nõuab vähemalt 16GB hostmäluruumi

### Kohalik seadistamine

**Eeltingimused:**
- Python 3.12 või uuem versioon
- .NET 8.0 SDK (C# näidete jaoks)
- Node.js 18+ ja npm (JavaScripti näidete jaoks)
- Soovitavalt vähemalt 16GB RAM-i

**Paigaldus:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Python näidete jaoks:**
Liigu konkreetsetesse näidiste kaustadesse ja paigalda sõltuvused:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**.NET näidete jaoks:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**JavaScripti/Veebinäidete jaoks:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## Hoidla organiseerimine

### Koodinäited (`/code/`)

- **01.Introduce/** - Põhilised sissejuhatused ja algusnäited
- **03.Finetuning/** ja **04.Finetuning/** - Põhjaliku koolituse näited erinevate meetoditega
- **03.Inference/** - Järeldamise näited erinevatel riistvaradel (AIPC, MLX)
- **06.E2E/** - Lõpuni ulatuvad rakenduse näited
- **07.Lab/** - Labori/katselised rakendused
- **08.RAG/** - Taasesitust tugevdavate generatsiooninäidete komplekt
- **09.UpdateSamples/** - Hiljutised uuendatud näited

### Dokumentatsioon (`/md/`)

- **01.Introduction/** - Sissejuhatavad juhendid, keskkonna seadistamine, platvormi juhised
- **02.Application/** - Rakenduse näited tüübi järgi organiseeritud (tekst, kood, nägemine, heli jt)
- **02.QuickStart/** - Kiirkäivitusjuhendid Microsoft Foundry ja OpenAI SDK jaoks (`GitHubModel_QuickStart.md` viidi pärast GitHub Modelsi pensionile jäämist siia)
- **03.FineTuning/** - Põhjaliku koolituse dokumentatsioon ja õpetused
- **04.HOL/** - Praktilised laborid (sisaldab .NET näiteid)

### Failivormingud

- **Jupyter märkmikud (`.ipynb`)** - Interaktiivsed Python õpetused märgitud README failis 📓 emojiga
- **Python skriptid (`.py`)** - Iseseisvad Python näited
- **C# projektid (`.csproj`, `.sln`)** - .NET rakendused ja näited
- **JavaScript (`.js`, `package.json`)** - Veebipõhised ja Node.js näited
- **Markdown (`.md`)** - Dokumentatsioon ja juhendid

## Näidete kasutamine

### Jupyter märkmike käivitamine

Enamik näiteid on esitatud Jupyter märkmikena:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Python skriptide käivitamine

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### .NET näidete käivitamine

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Või kogu lahenduse kompileerimine:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### JavaScripti/veebi näidete käivitamine

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Testimine

See hoidla sisaldab näitekoodi ja õpetusi, mitte traditsioonilist tarkvaraprojekti ühikutestidega. Kinnitamine toimub tavaliselt:

1. **Näidete käivitamine** - Iga näide peaks jooksma vigadeta
2. **Väljundite kontrollimine** - Kontrollige, et mudeli vastused oleksid sobivad
3. **Õpetuste järgimine** - Samm-sammult juhendid peaksid toimima vastavalt dokumentatsioonile

**Tavaline kinnitusprotseduur:**
- Testi näidete käivitamist sihtkeskkonnas
- Kinnita, et sõltuvused installitakse korrektselt
- Kontrolli, et mudelid alla laaditakse/kaalutakse edukalt
- Kinnita, et oodatud käitumine vastab dokumentatsioonile

## Koodi stiil ja tavad

### Üldised juhised

- Näited peaksid olema selged, hästi kommenteeritud ja harivad
- Järgi keele spetsiifilisi tavasid (PEP 8 Pythoni jaoks, C# standardid .NET jaoks)
- Hoia näited keskendununa konkreetsete Phi mudelite võimetele
- Lisa kommentaarid, mis selgitavad peamisi mõisteid ja mudelipõhiseid parameetreid

### Dokumentatsiooni standardid

**URL vormindus:**
- Kasuta vormingut `[text](../../url)` ilma lisatühikuteta
- Relatiivsed lingid: Kasuta `./` praeguse kataloogi jaoks, `../` ema-kataloogi jaoks
- URL-ides ei kasutata riigispetsiifilisi kohalikke keeli (väldi `/en-us/`, `/en/`)

**Pildid:**
- Säilita kõik pildid kaustas `/imgs/`
- Kasuta kirjeldavaid nimesid inglise tähestiku, numbrite ja kriipsega
- Näide: `phi-3-architecture.png`

**Markdown failid:**
- Viita tegelikele töötavatele näidetele kaustas `/code/`
- Hoia dokumentatsioon sünkroonis koodi muudatustega
- Kasuta 📓 emotikoni, et märkida README-s Jupyter märkmike lingid

### Failide organiseerimine

- Koodinäited asuvad kaustas `/code/`, korraldatud teema/funktsiooni kaupa
- Dokumentatsioon kaustas `/md/` peegeldab koodi struktuuri, kui see on asjakohane
- Hoia seotud failid (märkmikud, skriptid, konfiguratsioonid) alamkaustades koos

## Pull request'i juhised

### Enne esitamist

1. **Tehtle hoidla oma kontole**
2. **Erinevad PR-id vastavalt tüübile:**
   - Veaparandused ühes PR-is
   - Dokumentatsiooni uuendused teises
   - Uued näited eraldi PR-idena
   - Trükiveaparandused võib ühendada

3. **Lahenda ühenduskonfliktid:**
   - Uuenda oma kohalikku `main` haru enne muudatusi
   - Sünkroniseeri regulaarselt ülemvärava haruga

4. **Tõlke PR-id:**
   - Peavad sisaldama tõlkeid KÕIGILE kausta failidele
   - Säilita algkeele struktuuri järjekindlus

### Nõutavad kontrollid

PR-id käivitavad automaatselt GitHubi töövood kinnitamaks:

1. **Relatiivse tee valideerimine** - Kõik siselingid peavad töötama
   - Testi linke lokaalselt: Ctrl+Click VS Code'is
   - Kasuta VS Code'i teeesituse soovitusi (`./` või `../`)

2. **URL keeleseade kontroll** - Veebi URL-id ei tohi sisaldada riigi keelekoodi
   - Eemalda `/en-us/`, `/en/` või muud keeleseadistused
   - Kasuta üldisi rahvusvahelisi URL-e

3. **Katkiste URL-ide kontroll** - Kõik URL-id peavad tagastama staatuse 200
   - Kontrolli, et lingid oleksid ligipääsetavad enne esitamist
   - Märkus: Mõned vead võivad tuleneda võrgupiirangutest

### PR pealkirja vorming

```
[component] Brief description
```

Näited:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Levinumad arendusmustrid

### Töötamine Phi mudelitega

**Mudelite laadimine:**
- Näited kasutavad erinevaid raamistikke: Transformers, ONNX Runtime, MLX, OpenVINO
- Mudelid laaditakse tavaliselt Hugging Face'ist või Azure'st või jooksutatakse kohapeal Foundry Localiga
- Kontrolli mudeli ühilduvust sinu riistvaraga (CPU, GPU, NPU)

**Järelduste mustrid:**
- Teksti genereerimine: Enamik näiteid kasutab vestlus-/juhendamis variante
- Nägemine: Phi-3-vision ja Phi-4-multimodal pildituvastuseks
- Heli: Phi-4-multimodal toetab helisisendeid
- Põhjendamine: Phi-4-reasoning variandid keerukate järeldustüüpide jaoks

### Platvormispetsiifilised märkused

**Microsoft Foundry:**
- Nõuab Azure tellimust ja API võtmeid
- Vaata `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (pensionil):**
- GitHub Models läks pensionile 30. juulil 2026 ja `azure-ai-inference` beetaversiooni SDK 26. augustil 2026; ära lisa uusi näiteid, mis neid kasutavad
- Kasuta asemel `openai` SDK-d koos Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) või Foundry Local lõpp-punktiga
- Vaata `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Kohalik järeldamine:**
- ONNX Runtime: Platvormideülene, optimeeritud järeldus
- Ollama: Lihtne lokaalse mudeli haldamine (enne konfigureeritud arenduskonteineris)
- Apple MLX: Optimeeritud Apple Siliconi jaoks

## Tõrkeotsing

### Levinumad probleemid

**Mälu probleemid:**
- Phi mudelid nõuavad märkimisväärset RAM-i (eriti nägemise/multimodaali variandid)
- Kasuta kvantiseeritud mudeleid ressurssikitsastes tingimustes
- Vaata `/md/01.Introduction/04/QuantifyingPhi.md`

**Sõltuvuste konfliktid:**
- Python näidetel võivad olla spetsiifilised versiooninõuded
- Kasuta iga näite jaoks virtuaalseid keskkondi
- Kontrolli iga `requirements.txt` faili

**Mudeli allalaadimise vead:**
- Suured mudelid võivad aeglastel ühendustel aeguda
- Kaalu pilvekeskkondi (Codespaces, Azure) kasutamist
- Kontrolli Hugging Face'i vahemälu: `~/.cache/huggingface/`

**.NET projektide probleemid:**
- Veendu, et .NET 8.0 SDK on installitud
- Kasuta `dotnet restore` enne kompileerimist
- Mõnel projektil on CUDA-spetsiifilised konfiguratsioonid (Debug_Cuda)

**JavaScript/veebinäited:**
- Kasuta Node.js 18+ ühilduvuse tagamiseks
- Tühjenda `node_modules` ja paigalda uuesti, kui probleemid püsivad
- Kontrolli brauseri konsooli WebGPU ühilduvuse vigade jaoks

### Abi saamine

- **Discord:** Liitu Microsoft Foundry kogukonna Discordiga
- **GitHub Issues:** Teata hoidlas vigadest ja probleemidest
- **GitHub Discussions:** Küsi küsimusi ja jaga teadmisi

## Lisateave

### Vastutustundlik tehisintellekt

Kõik Phi mudelite kasutamine peab järgima Microsofti Vastutustundliku AI põhimõtteid:
- Ausus, usaldusväärsus, ohutus
- Privaatsus ja turvalisus  
- Kaasatus, läbipaistvus, vastutustundlikkus
- Kasuta Azure AI sisu turvalisuse teenust tootmisrakenduste jaoks
- Vaata `/md/01.Introduction/01/01.AISafety.md`

### Tõlked

- Toetab 50+ keelt automaatse GitHub Actioni kaudu
- Tõlked asuvad kaustas `/translations/`
- Säilitab co-op-translator töövoog
- Ära muuda tõlgitud faile käsitsi (neid genereeritakse automaatselt)

### Panustamine

- Järgi juhiseid kaustas `CONTRIBUTING.md`
- Nõustu panustaja litsentsilepinguga (CLA)
- Järgi Microsofti avatud lähtekoodi käitumisreegleid
- Hoia turvalisus ja mandaat välja commit'idest

### Mitmekeelne tugi

See hoidla on polüglott ja sisaldab näiteid keeltes:
- **Python** - ML/AI töövood, Jupyter märkmikud, põhjalik koolitus
- **C#/.NET** - Ettevõtte rakendused, ONNX Runtime integratsioon
- **JavaScript** - Veebipõhine tehisintellekt, brauseri järeldus WebGPU-ga

Vali keel, mis sobib kõige paremini sinu kasutusjuhu ja juurutuse sihtmärgiga.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->