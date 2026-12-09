# AGENTS.md

## Přehled projektu

PhiCookBook je komplexní repozitář s kuchařkou obsahující praktické příklady, výukové materiály a dokumentaci pro práci s rodinou malých jazykových modelů (SLM) Phi od Microsoftu. Repozitář představuje různá použití včetně inference, dolaďování, kvantizace, implementací RAG a multimodálních aplikací na různých platformách a v různých frameworkách.

**Klíčové technologie:**
- **Jazyky:** Python, C#/.NET, JavaScript/Node.js
- **Frameworky:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Platformy:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Typy modelů:** Phi-3, Phi-3.5, Phi-4 (textové, obrazové, multimodální, varianty pro uvažování)

**Struktura repozitáře:**
- `/code/` - Příklady funkčního kódu a ukázkové implementace
- `/md/` - Podrobná dokumentace, výukové materiály a návody  
- `/translations/` - Překlady do více jazyků (více než 50 jazyků prostřednictvím automatizovaného pracovního postupu)
- `/.devcontainer/` - Konfigurace vývojového kontejneru (Python 3.12 s Ollama)

## Nastavení vývojového prostředí

### Použití GitHub Codespaces nebo Dev Containers (doporučeno)

1. Otevřete projekt v GitHub Codespaces (nejrychlejší možnost):
   - Klikněte na odznak „Open in GitHub Codespaces“ v README
   - Kontejner se automaticky nakonfiguruje s Pythonem 3.12 a Ollama s Phi-3

2. Otevřete projekt ve VS Code Dev Containers:
   - Použijte odznak „Open in Dev Containers“ v README
   - Kontejner vyžaduje alespoň 16 GB paměti hostitele

### Místní nastavení

**Požadavky:**
- Python 3.12 nebo novější
- .NET 8.0 SDK (pro příklady v C#)
- Node.js 18+ a npm (pro příklady v JavaScriptu)
- Doporučujeme alespoň 16 GB RAM

**Instalace:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Pro příklady v Pythonu:**
Přejděte do adresářů s konkrétními příklady a nainstalujte závislosti:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**Pro příklady v .NET:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**Pro příklady v JavaScriptu/webové příklady:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## Organizace repozitáře

### Příklady kódu (`/code/`)

- **01.Introduce/** - Základní úvody a ukázky pro začátečníky
- **03.Finetuning/** a **04.Finetuning/** - Příklady dolaďování různými metodami
- **03.Inference/** - Příklady inference na různém hardwaru (AIPC, MLX)
- **06.E2E/** - Ukázky aplikací od začátku do konce
- **07.Lab/** - Laboratorní/experimentální implementace
- **08.RAG/** - Ukázky generování s rozšířeným vyhledáváním
- **09.UpdateSamples/** - Nejnovější aktualizované ukázky

### Dokumentace (`/md/`)

- **01.Introduction/** - Úvodní návody, nastavení prostředí, průvodci platformami
- **02.Application/** - Ukázky aplikací uspořádané podle typu (text, kód, obraz, zvuk atd.)
- **02.QuickStart/** - Rychlé úvodní návody pro Microsoft Foundry a OpenAI SDK (`GitHubModel_QuickStart.md` bylo po ukončení GitHub Models přesunuto)
- **03.FineTuning/** - Dokumentace a výukové materiály k dolaďování
- **04.HOL/** - Praktická cvičení (včetně příkladů v .NET)

### Formáty souborů

- **Jupyter Notebooks (`.ipynb`)** - Interaktivní výukové materiály v Pythonu označené v README symbolem 📓
- **Skripty v Pythonu (`.py`)** - Samostatné příklady v Pythonu
- **Projekty v C# (`.csproj`, `.sln`)** - Aplikace a ukázky pro .NET
- **JavaScript (`.js`, `package.json`)** - Webové příklady a příklady pro Node.js
- **Markdown (`.md`)** - Dokumentace a návody

## Práce s příklady

### Spouštění Jupyter notebooků

Většina příkladů je k dispozici jako Jupyter notebooky:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Spouštění skriptů v Pythonu

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### Spouštění příkladů v .NET

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Nebo sestavte celé řešení:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### Spouštění příkladů v JavaScriptu/webových příkladů

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Testování

Tento repozitář obsahuje příklady kódu a výukové materiály, nikoli tradiční softwarový projekt s jednotkovými testy. Ověřování obvykle probíhá takto:

1. **Spuštění příkladů** - Každý příklad by měl proběhnout bez chyb
2. **Ověření výstupů** - Zkontrolujte, zda jsou odpovědi modelu vhodné
3. **Postup podle výukových materiálů** - Návody krok za krokem by měly fungovat podle dokumentace

**Běžný postup ověřování:**
- Otestujte spuštění příkladu v cílovém prostředí
- Ověřte, že se závislosti správně nainstalují
- Zkontrolujte, zda se modely úspěšně stáhnou/načtou
- Potvrďte, že očekávané chování odpovídá dokumentaci

## Styl kódu a konvence

### Obecné pokyny

- Příklady by měly být srozumitelné, dobře okomentované a poučné
- Dodržujte konvence příslušného jazyka (PEP 8 pro Python, standardy C# pro .NET)
- Zaměřte příklady na předvedení konkrétních možností modelů Phi
- Přidejte komentáře vysvětlující klíčové koncepty a parametry specifické pro model

### Standardy dokumentace

**Formátování URL:**
- Používejte formát `[text](../../url)` bez mezer navíc
- Relativní odkazy: Pro aktuální adresář použijte `./`, pro nadřazený adresář `../`
- V URL nepoužívejte lokalizaci pro konkrétní země (vyhněte se `/en-us/`, `/en/`)

**Obrázky:**
- Všechny obrázky ukládejte do adresáře `/imgs/`
- Používejte popisné názvy s anglickými znaky, číslicemi a pomlčkami
- Příklad: `phi-3-architecture.png`

**Soubory Markdown:**
- Odkazujte na skutečné funkční příklady v adresáři `/code/`
- Udržujte dokumentaci synchronizovanou se změnami kódu
- V README označujte odkazy na Jupyter notebooky emoji 📓

### Organizace souborů

- Příklady kódu v `/code/` jsou uspořádány podle tématu/funkce
- Dokumentace v `/md/` podle potřeby kopíruje strukturu kódu
- Související soubory (notebooky, skripty, konfigurace) uchovávejte pohromadě v podadresářích

## Pokyny pro žádosti o začlenění změn

### Před odesláním

1. **Vytvořte fork repozitáře** do svého účtu
2. **Rozdělte žádosti o začlenění změn podle typu:**
   - Opravy chyb v jedné žádosti
   - Aktualizace dokumentace v jiné žádosti
   - Nové příklady v samostatných žádostech
   - Opravy překlepů lze kombinovat

3. **Vyřešte konflikty při slučování:**
   - Před prováděním změn aktualizujte místní větev `main`
   - Často synchronizujte změny z nadřazeného repozitáře

4. **Žádosti o začlenění překladů:**
   - Musí obsahovat překlady VŠECH souborů ve složce
   - Zachovejte jednotnou strukturu odpovídající původnímu jazyku

### Povinné kontroly

Žádosti o začlenění změn automaticky spouštějí pracovní postupy GitHubu, které ověřují:

1. **Ověření relativních cest** - Všechny interní odkazy musí fungovat
   - Otestujte odkazy místně: Ctrl+kliknutí ve VS Code
   - Využívejte návrhy cest z VS Code (`./` nebo `../`)

2. **Kontrola lokalizace URL** - Webové URL nesmějí obsahovat lokalizaci pro konkrétní země
   - Odstraňte `/en-us/`, `/en/` nebo jiné jazykové kódy
   - Používejte obecné mezinárodní URL

3. **Kontrola nefunkčních URL** - Všechna URL musí vracet stav 200
   - Před odesláním ověřte, zda jsou odkazy dostupné
   - Poznámka: Některá selhání mohou být způsobena síťovými omezeními

### Formát názvu žádosti o začlenění změn

```
[component] Brief description
```

Příklady:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Běžné vývojové postupy

### Práce s modely Phi

**Načítání modelů:**
- Příklady využívají různé frameworky: Transformers, ONNX Runtime, MLX, OpenVINO
- Modely se obvykle stahují z Hugging Face nebo Azure, případně se spouštějí místně pomocí Foundry Local
- Ověřte kompatibilitu modelu s vaším hardwarem (CPU, GPU, NPU)

**Postupy při inferenci:**
- Generování textu: Většina příkladů používá varianty chat/instruct
- Obraz: Phi-3-vision a Phi-4-multimodal pro porozumění obrazům
- Zvuk: Phi-4-multimodal podporuje zvukové vstupy
- Uvažování: Varianty Phi-4-reasoning pro pokročilé úlohy uvažování

### Poznámky ke konkrétním platformám

**Microsoft Foundry:**
- Vyžaduje předplatné Azure a klíče API
- Viz `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (ukončeno):**
- GitHub Models byl ukončen 30. července 2026 a beta SDK `azure-ai-inference` 26. srpna 2026; nepřidávejte nové ukázky, které je používají
- Místo toho použijte SDK `openai` s koncovým bodem Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) nebo Foundry Local
- Viz `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Místní inference:**
- ONNX Runtime: multiplatformní, optimalizovaná inference
- Ollama: snadná místní správa modelů (předkonfigurovaná ve vývojovém kontejneru)
- Apple MLX: optimalizováno pro Apple Silicon

## Řešení potíží

### Běžné problémy

**Problémy s pamětí:**
- Modely Phi vyžadují značné množství RAM (zejména varianty pro obraz a multimodální varianty)
- V prostředích s omezenými prostředky používejte kvantizované modely
- Viz `/md/01.Introduction/04/QuantifyingPhi.md`

**Konflikty závislostí:**
- Příklady v Pythonu mohou mít konkrétní požadavky na verze
- Pro každý příklad používejte virtuální prostředí
- Zkontrolujte jednotlivé soubory `requirements.txt`

**Neúspěšné stahování modelů:**
- U pomalého připojení mohou stahování velkých modelů vypršet
- Zvažte použití cloudových prostředí (Codespaces, Azure)
- Zkontrolujte mezipaměť Hugging Face: `~/.cache/huggingface/`

**Problémy s projekty .NET:**
- Ujistěte se, že je nainstalováno .NET 8.0 SDK
- Před sestavením použijte `dotnet restore`
- Některé projekty mají konfigurace specifické pro CUDA (Debug_Cuda)

**Příklady v JavaScriptu/webové příklady:**
- Kvůli kompatibilitě používejte Node.js 18+
- Pokud problémy přetrvávají, vymažte `node_modules` a znovu jej nainstalujte
- V konzoli prohlížeče zkontrolujte problémy s kompatibilitou WebGPU

### Jak získat pomoc

- **Discord:** Připojte se na Discord komunity Microsoft Foundry
- **Problémy na GitHubu:** Nahlaste chyby a problémy v repozitáři
- **Diskuze na GitHubu:** Ptejte se a sdílejte znalosti

## Další informace

### Odpovědná AI

Veškeré používání modelů Phi by mělo být v souladu se zásadami Microsoftu pro odpovědnou AI:
- Spravedlnost, spolehlivost, bezpečnost
- Ochrana soukromí a zabezpečení  
- Inkluzivita, transparentnost, odpovědnost
- Pro produkční aplikace používejte Azure AI Content Safety
- Viz `/md/01.Introduction/01/01.AISafety.md`

### Překlady

- Automatizovaná akce GitHubu podporuje více než 50 jazyků
- Překlady jsou v adresáři `/translations/`
- Spravuje je pracovní postup co-op-translator
- Neupravujte překládané soubory ručně (generují se automaticky)

### Přispívání

- Dodržujte pokyny v `CONTRIBUTING.md`
- Souhlaste s licenční smlouvou přispěvatele (CLA)
- Dodržujte pravidla chování Microsoft Open Source
- Do commitů nezařazujte bezpečnostní údaje ani přihlašovací údaje

### Podpora více jazyků

Jde o vícejazyčný repozitář s příklady v těchto jazycích:
- **Python** - Pracovní postupy ML/AI, Jupyter notebooky, dolaďování
- **C#/.NET** - Podnikové aplikace, integrace ONNX Runtime
- **JavaScript** - Webová AI, inference v prohlížeči s WebGPU

Zvolte jazyk, který nejlépe odpovídá vašemu případu použití a cílovému prostředí nasazení.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->