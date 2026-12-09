# AGENTS.md

## Prehľad projektu

PhiCookBook je komplexný repozitár kuchárky obsahujúci praktické príklady, návody a dokumentáciu na prácu s rodinou malých jazykových modelov (SLM) Phi od spoločnosti Microsoft. Repozitár predstavuje rôzne prípady použitia vrátane inferencie, dolaďovania, kvantizácie, implementácií RAG a multimodálnych aplikácií na rôznych platformách a v rôznych frameworkoch.

**Kľúčové technológie:**
- **Jazyky:** Python, C#/.NET, JavaScript/Node.js
- **Frameworky:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Platformy:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Typy modelov:** Phi-3, Phi-3.5, Phi-4 (textové, vizuálne, multimodálne varianty a varianty zamerané na uvažovanie)

**Štruktúra repozitára:**
- `/code/` - Funkčné príklady kódu a ukážkové implementácie
- `/md/` - Podrobná dokumentácia, návody a príručky
- `/translations/` - Preklady do viacerých jazykov (viac než 50 jazykov prostredníctvom automatizovaného pracovného postupu)
- `/.devcontainer/` - Konfigurácia vývojového kontajnera (Python 3.12 s Ollama)

## Nastavenie vývojového prostredia

### Použitie GitHub Codespaces alebo Dev Containers (odporúčané)

1. Otvorenie v GitHub Codespaces (najrýchlejšie):
   - Kliknite na odznak „Open in GitHub Codespaces“ v súbore README
   - Kontajner sa automaticky nakonfiguruje s Pythonom 3.12 a Ollama s Phi-3

2. Otvorenie v Dev Containers vo VS Code:
   - Použite odznak „Open in Dev Containers“ zo súboru README
   - Kontajner vyžaduje minimálne 16 GB pamäte hostiteľského počítača

### Lokálne nastavenie

**Požiadavky:**
- Python 3.12 alebo novší
- .NET 8.0 SDK (pre príklady v C#)
- Node.js 18+ a npm (pre príklady v JavaScripte)
- Odporúča sa minimálne 16 GB RAM

**Inštalácia:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Pre príklady v Pythone:**
Prejdite do adresárov konkrétnych príkladov a nainštalujte závislosti:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**Pre príklady v .NET:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**Pre príklady v JavaScripte/webe:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## Organizácia repozitára

### Príklady kódu (`/code/`)

- **01.Introduce/** - Základné úvodné a začiatočnícke ukážky
- **03.Finetuning/** a **04.Finetuning/** - Príklady dolaďovania pomocou rôznych metód
- **03.Inference/** - Príklady inferencie na rôznom hardvéri (AIPC, MLX)
- **06.E2E/** - Ukážky aplikácií od začiatku do konca
- **07.Lab/** - Laboratórne/experimentálne implementácie
- **08.RAG/** - Ukážky generovania rozšíreného o vyhľadávanie
- **09.UpdateSamples/** - Najnovšie aktualizované ukážky

### Dokumentácia (`/md/`)

- **01.Introduction/** - Úvodné príručky, nastavenie prostredia, príručky k platformám
- **02.Application/** - Ukážky aplikácií usporiadané podľa typu (text, kód, obraz, zvuk atď.)
- **02.QuickStart/** - Príručky na rýchly začiatok pre Microsoft Foundry a OpenAI SDK (`GitHubModel_QuickStart.md` bolo presunuté po ukončení podpory GitHub Models)
- **03.FineTuning/** - Dokumentácia a návody na dolaďovanie
- **04.HOL/** - Praktické laboratórne cvičenia (vrátane príkladov v .NET)

### Formáty súborov

- **Poznámkové bloky Jupyter (`.ipynb`)** - Interaktívne návody v Pythone označené v súbore README symbolom 📓
- **Skripty v Pythone (`.py`)** - Samostatné príklady v Pythone
- **Projekty v C# (`.csproj`, `.sln`)** - Aplikácie a ukážky v .NET
- **JavaScript (`.js`, `package.json`)** - Webové príklady a príklady pre Node.js
- **Markdown (`.md`)** - Dokumentácia a príručky

## Práca s príkladmi

### Spúšťanie poznámkových blokov Jupyter

Väčšina príkladov je k dispozícii ako poznámkové bloky Jupyter:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Spúšťanie skriptov v Pythone

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### Spúšťanie príkladov v .NET

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Alebo zostavte celé riešenie:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### Spúšťanie príkladov v JavaScripte/webe

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Testovanie

Tento repozitár obsahuje ukážkový kód a návody, nie tradičný softvérový projekt s jednotkovými testami. Overovanie sa zvyčajne vykonáva takto:

1. **Spúšťaním príkladov** - Každý príklad by sa mal spustiť bez chýb
2. **Overovaním výstupov** - Skontrolujte, či sú odpovede modelu vhodné
3. **Postupovaním podľa návodov** - Návody krok za krokom by mali fungovať podľa dokumentácie

**Bežný postup overovania:**
- Otestujte spustenie príkladu v cieľovom prostredí
- Overte, či sa závislosti správne nainštalujú
- Skontrolujte, či sa modely úspešne stiahnu/načítajú
- Potvrďte, že očakávané správanie zodpovedá dokumentácii

## Štýl kódu a konvencie

### Všeobecné pokyny

- Príklady by mali byť zrozumiteľné, dobre okomentované a poučné
- Dodržiavajte konvencie špecifické pre daný jazyk (PEP 8 pre Python, štandardy C# pre .NET)
- Zamerajte príklady na demonštráciu konkrétnych možností modelov Phi
- Pridajte komentáre vysvetľujúce kľúčové koncepty a parametre špecifické pre model

### Štandardy dokumentácie

**Formátovanie URL:**
- Používajte formát `[text](../../url)` bez medzier navyše
- Relatívne odkazy: Použite `./` pre aktuálny adresár, `../` pre nadradený adresár
- V URL nepoužívajte miestne nastavenia špecifické pre krajinu (vyhnite sa `/en-us/`, `/en/`)

**Obrázky:**
- Všetky obrázky ukladajte do adresára `/imgs/`
- Používajte výstižné názvy s anglickými znakmi, číslicami a pomlčkami
- Príklad: `phi-3-architecture.png`

**Súbory Markdown:**
- Odkazujte na skutočné funkčné príklady v adresári `/code/`
- Udržiavajte dokumentáciu v súlade so zmenami kódu
- Na označenie odkazov na poznámkové bloky Jupyter v súbore README používajte emoji 📓

### Organizácia súborov

- Príklady kódu v `/code/` sú usporiadané podľa témy/funkcie
- Dokumentácia v `/md/` zrkadlí štruktúru kódu, ak je to vhodné
- Súvisiace súbory (poznámkové bloky, skripty, konfigurácie) ukladajte spolu do podadresárov

## Pokyny pre žiadosti o stiahnutie

### Pred odoslaním

1. **Rozvetvite repozitár** do svojho účtu
2. **Rozdeľte žiadosti o stiahnutie podľa typu:**
   - Opravy chýb v jednej žiadosti o stiahnutie
   - Aktualizácie dokumentácie v inej
   - Nové príklady v samostatných žiadostiach
   - Opravy preklepov možno zlúčiť

3. **Riešte konflikty pri zlučovaní:**
   - Pred vykonaním zmien aktualizujte svoju lokálnu vetvu `main`
   - Pravidelne synchronizujte s nadradeným repozitárom

4. **Žiadosti o stiahnutie preklady:**
   - Musia obsahovať preklady VŠETKÝCH súborov v priečinku
   - Zachovajte konzistentnú štruktúru s pôvodným jazykom

### Povinné kontroly

Žiadosti o stiahnutie automaticky spúšťajú pracovné postupy GitHubu na overenie:

1. **Overenie relatívnych ciest** - Všetky interné odkazy musia fungovať
   - Otestujte odkazy lokálne: Ctrl+Kliknutie vo VS Code
   - Použite návrhy ciest vo VS Code (`./` alebo `../`)

2. **Kontrola miestnych nastavení v URL** - Webové URL nesmú obsahovať miestne nastavenia krajiny
   - Odstráňte `/en-us/`, `/en/` alebo iné kódy jazykov
   - Používajte všeobecné medzinárodné URL

3. **Kontrola nefunkčných URL** - Všetky URL musia vracať stav 200
   - Pred odoslaním overte, či sú odkazy dostupné
   - Poznámka: Niektoré zlyhania môžu byť spôsobené obmedzeniami siete

### Formát názvu žiadosti o stiahnutie

```
[component] Brief description
```

Príklady:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Bežné vývojové postupy

### Práca s modelmi Phi

**Načítavanie modelov:**
- Príklady používajú rôzne frameworky: Transformers, ONNX Runtime, MLX, OpenVINO
- Modely sa zvyčajne sťahujú z Hugging Face alebo Azure, prípadne sa spúšťajú lokálne pomocou Foundry Local
- Skontrolujte kompatibilitu modelu s hardvérom (CPU, GPU, NPU)

**Vzory inferencie:**
- Generovanie textu: Väčšina príkladov používa varianty chat/instruct
- Obraz: Phi-3-vision a Phi-4-multimodal na porozumenie obrázkom
- Zvuk: Phi-4-multimodal podporuje zvukové vstupy
- Uvažovanie: Varianty Phi-4-reasoning na pokročilé úlohy uvažovania

### Poznámky špecifické pre platformy

**Microsoft Foundry:**
- Vyžaduje predplatné Azure a kľúče API
- Pozrite si `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (ukončené):**
- Podpora GitHub Models bola ukončená 30. júla 2026 a beta SDK `azure-ai-inference` 26. augusta 2026; nepridávajte nové ukážky, ktoré ich používajú
- Namiesto toho použite SDK `openai` s koncovým bodom Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) alebo Foundry Local
- Pozrite si `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Lokálna inferencia:**
- ONNX Runtime: multiplatformová, optimalizovaná inferencia
- Ollama: jednoduchá lokálna správa modelov (vopred nakonfigurovaná vo vývojovom kontajneri)
- Apple MLX: optimalizované pre Apple Silicon

## Riešenie problémov

### Bežné problémy

**Problémy s pamäťou:**
- Modely Phi vyžadujú značné množstvo RAM (najmä varianty pre obraz a multimodálne varianty)
- V prostrediach s obmedzenými zdrojmi používajte kvantizované modely
- Pozrite si `/md/01.Introduction/04/QuantifyingPhi.md`

**Konflikty závislostí:**
- Príklady v Pythone môžu mať špecifické požiadavky na verzie
- Pre každý príklad používajte virtuálne prostredia
- Skontrolujte jednotlivé súbory `requirements.txt`

**Zlyhania pri sťahovaní modelov:**
- Sťahovanie veľkých modelov môže pri pomalom pripojení vypršať
- Zvážte použitie cloudových prostredí (Codespaces, Azure)
- Skontrolujte vyrovnávaciu pamäť Hugging Face: `~/.cache/huggingface/`

**Problémy s projektmi .NET:**
- Skontrolujte, či je nainštalované .NET 8.0 SDK
- Pred zostavením použite `dotnet restore`
- Niektoré projekty majú konfigurácie špecifické pre CUDA (Debug_Cuda)

**Príklady v JavaScripte/webe:**
- Pre zaistenie kompatibility používajte Node.js 18+
- Ak problémy pretrvávajú, vymažte `node_modules` a závislosti znova nainštalujte
- Skontrolujte konzolu prehliadača, či neobsahuje problémy s kompatibilitou WebGPU

### Kde získať pomoc

- **Discord:** Pridajte sa ku komunitnému serveru Microsoft Foundry na Discorde
- **Problémy na GitHube:** Nahlasujte chyby a problémy v repozitári
- **Diskusie na GitHube:** Pýtajte sa a zdieľajte poznatky

## Ďalšie informácie

### Zodpovedná AI

Každé použitie modelov Phi by malo byť v súlade so zásadami spoločnosti Microsoft pre zodpovednú AI:
- Spravodlivosť, spoľahlivosť, bezpečnosť
- Súkromie a zabezpečenie
- Inkluzívnosť, transparentnosť, zodpovednosť
- V produkčných aplikáciách používajte Azure AI Content Safety
- Pozrite si `/md/01.Introduction/01/01.AISafety.md`

### Preklady

- Automatizovaná akcia GitHub podporuje viac než 50 jazykov
- Preklady sa nachádzajú v adresári `/translations/`
- Spravuje ich pracovný postup co-op-translator
- Neupravujte preložené súbory ručne (generujú sa automaticky)

### Prispievanie

- Dodržiavajte pokyny v `CONTRIBUTING.md`
- Súhlaste s licenčnou zmluvou prispievateľa (CLA)
- Dodržiavajte kódex správania pre open source od spoločnosti Microsoft
- V commitoch neuvádzajte bezpečnostné údaje ani prihlasovacie údaje

### Podpora viacerých jazykov

Ide o repozitár s príkladmi vo viacerých jazykoch:
- **Python** - Pracovné postupy ML/AI, poznámkové bloky Jupyter, dolaďovanie
- **C#/.NET** - Podnikové aplikácie, integrácia ONNX Runtime
- **JavaScript** - Webová AI, inferencia v prehliadači pomocou WebGPU

Vyberte jazyk, ktorý najlepšie vyhovuje vášmu prípadu použitia a cieľovému prostrediu nasadenia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->