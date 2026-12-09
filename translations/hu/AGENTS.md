# AGENTS.md

## A projekt áttekintése

A PhiCookBook egy átfogó szakácskönyv-repozitórium, amely gyakorlati példákat, oktatóanyagokat és dokumentációt tartalmaz a Microsoft Phi kis nyelvi modellcsaládjával (SLM-ek) való munkához. A repozitórium különféle felhasználási eseteket mutat be, többek között a következtetést, a finomhangolást, a kvantálást, a RAG-megvalósításokat és a multimodális alkalmazásokat különböző platformokon és keretrendszerekben.

**Fő technológiák:**
- **Nyelvek:** Python, C#/.NET, JavaScript/Node.js
- **Keretrendszerek:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Platformok:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Modelltípusok:** Phi-3, Phi-3.5, Phi-4 (szöveges, vizuális, multimodális és következtetési változatok)

**A repozitórium felépítése:**
- `/code/` - Működő kódpéldák és mintaimplementációk
- `/md/` - Részletes dokumentáció, oktatóanyagok és útmutatók  
- `/translations/` - Többnyelvű fordítások (több mint 50 nyelv automatizált munkafolyamattal)
- `/.devcontainer/` - Fejlesztői konténer konfigurációja (Python 3.12 Ollamával)

## Fejlesztői környezet beállítása

### GitHub Codespaces vagy Dev Containers használata (ajánlott)

1. Megnyitás GitHub Codespacesben (a leggyorsabb):
   - Kattints a README-ben az "Open in GitHub Codespaces" jelvényre
   - A konténer automatikusan konfigurálódik Python 3.12-vel és Phi-3-at futtató Ollamával

2. Megnyitás VS Code Dev Containersben:
   - Használd a README-ben található "Open in Dev Containers" jelvényt
   - A konténerhez legalább 16 GB gazdagép-memória szükséges

### Helyi beállítás

**Előfeltételek:**
- Python 3.12 vagy újabb
- .NET 8.0 SDK (C#-példákhoz)
- Node.js 18+ és npm (JavaScript-példákhoz)
- Ajánlott minimum 16 GB RAM

**Telepítés:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Python-példákhoz:**
Navigálj az adott példakönyvtárakba, és telepítsd a függőségeket:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**.NET-példákhoz:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**JavaScript/webes példákhoz:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## A repozitórium felépítése

### Kódpéldák (`/code/`)

- **01.Introduce/** - Alapvető bevezetők és kezdő példák
- **03.Finetuning/** és **04.Finetuning/** - Különféle módszereket bemutató finomhangolási példák
- **03.Inference/** - Következtetési példák különböző hardvereken (AIPC, MLX)
- **06.E2E/** - Végpontok közötti alkalmazásminták
- **07.Lab/** - Laboratóriumi/kísérleti implementációk
- **08.RAG/** - Visszakereséssel kiegészített generálási példák
- **09.UpdateSamples/** - Legújabb frissített példák

### Dokumentáció (`/md/`)

- **01.Introduction/** - Bevezető útmutatók, környezetbeállítás, platformútmutatók
- **02.Application/** - Típus szerint rendezett alkalmazásminták (szöveg, kód, látás, hang stb.)
- **02.QuickStart/** - Gyorsútmutatók a Microsoft Foundryhoz és az OpenAI SDK-hoz (`GitHubModel_QuickStart.md` a GitHub Models kivezetése után került át)
- **03.FineTuning/** - Finomhangolási dokumentáció és oktatóanyagok
- **04.HOL/** - Gyakorlati laborok (.NET-példákat is tartalmaz)

### Fájlformátumok

- **Jupyter-jegyzetfüzetek (`.ipynb`)** - Interaktív Python-oktatóanyagok, amelyeket a README-ben 📓 jelöl
- **Python-szkriptek (`.py`)** - Önálló Python-példák
- **C#-projektek (`.csproj`, `.sln`)** - .NET-alkalmazások és -példák
- **JavaScript (`.js`, `package.json`)** - Webes és Node.js-példák
- **Markdown (`.md`)** - Dokumentáció és útmutatók

## Munka a példákkal

### Jupyter-jegyzetfüzetek futtatása

A legtöbb példa Jupyter-jegyzetfüzetként érhető el:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Python-szkriptek futtatása

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### .NET-példák futtatása

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Vagy a teljes megoldás összeállítása:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### JavaScript/webes példák futtatása

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Tesztelés

Ez a repozitórium példakódokat és oktatóanyagokat tartalmaz, nem pedig hagyományos, egységtesztekkel rendelkező szoftverprojektet. Az ellenőrzés jellemzően a következőképpen történik:

1. **Példák futtatása** - Minden példának hiba nélkül kell lefutnia
2. **Kimenetek ellenőrzése** - Ellenőrizd, hogy a modell válaszai megfelelőek-e
3. **Oktatóanyagok követése** - A lépésenkénti útmutatóknak a leírtak szerint kell működniük

**Gyakori ellenőrzési módszer:**
- Teszteld a példák futását a célkörnyezetben
- Ellenőrizd, hogy a függőségek megfelelően települnek-e
- Ellenőrizd, hogy a modellek sikeresen letöltődnek-e és betöltődnek-e
- Győződj meg róla, hogy a várt viselkedés megfelel a dokumentációnak

## Kódstílus és konvenciók

### Általános irányelvek

- A példák legyenek világosak, jól kommenteltek és oktató jellegűek
- Kövesd az adott nyelvre vonatkozó konvenciókat (Python esetén PEP 8, .NET esetén C#-szabványok)
- A példák középpontjában egy-egy Phi modell képességének bemutatása álljon
- A fontos fogalmakat és a modellspecifikus paramétereket magyarázd meg megjegyzésekben

### Dokumentációs szabványok

**URL-formázás:**
- Használd a `[text](../../url)` formátumot extra szóközök nélkül
- Relatív hivatkozások: az aktuális könyvtárhoz használd a `./`, a szülőkönyvtárhoz pedig a `../` formátumot
- Az URL-ekben ne használj országspecifikus területi kódokat (kerüld a `/en-us/` és a `/en/` formátumot)

**Képek:**
- Minden képet a `/imgs/` könyvtárban tárolj
- Használj leíró neveket angol betűkkel, számokkal és kötőjelekkel
- Példa: `phi-3-architecture.png`

**Markdown-fájlok:**
- Hivatkozz ténylegesen működő példákra a `/code/` könyvtárban
- Tartsd naprakészen a dokumentációt a kódmódosításokkal
- A README-ben a 📓 emojival jelöld a Jupyter-jegyzetfüzetekre mutató hivatkozásokat

### Fájlok rendszerezése

- A kódpéldák a `/code/` könyvtárban téma/funkció szerint vannak rendezve
- A `/md/` könyvtár dokumentációja lehetőség szerint a kód felépítését tükrözi
- A kapcsolódó fájlokat (jegyzetfüzeteket, szkripteket, konfigurációkat) együtt, alkönyvtárakban tartsd

## Pull requestekre vonatkozó irányelvek

### Beküldés előtt

1. **Forkold a repozitóriumot** a saját fiókodba
2. **A PR-eket típus szerint különítsd el:**
   - A hibajavítások külön PR-be kerüljenek
   - A dokumentációs frissítések egy másik PR-be kerüljenek
   - Az új példák külön PR-ekbe kerüljenek
   - Az elgépelések javításai összevonhatók

3. **Ütközések kezelése:**
   - A módosítások előtt frissítsd a helyi `main` ágat
   - Gyakran szinkronizálj a forrásrepozitóriummal

4. **Fordítási PR-ek:**
   - A mappa MINDEN fájljának fordítását tartalmazniuk kell
   - Tartsd meg az eredeti nyelv szerkezetével való összhangot

### Kötelező ellenőrzések

A PR-ek automatikusan GitHub-munkafolyamatokat futtatnak az alábbiak ellenőrzésére:

1. **Relatív útvonalak ellenőrzése** - Minden belső hivatkozásnak működnie kell
   - Teszteld helyben a hivatkozásokat: Ctrl+kattintás a VS Code-ban
   - Használd a VS Code útvonaljavaslatait (`./` vagy `../`)

2. **URL-ek területikód-ellenőrzése** - A webes URL-ek nem tartalmazhatnak országspecifikus területi kódokat
   - Távolítsd el a `/en-us/`, `/en/` vagy más nyelvi kódokat
   - Használj általános, nemzetközi URL-eket

3. **Hibás URL-ek ellenőrzése** - Minden URL-nek 200-as állapotkódot kell visszaadnia
   - Beküldés előtt ellenőrizd, hogy a hivatkozások elérhetők-e
   - Megjegyzés: Egyes hibákat hálózati korlátozások okozhatnak

### PR-cím formátuma

```
[component] Brief description
```

Példák:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Gyakori fejlesztési minták

### Munka a Phi modellekkel

**Modellbetöltés:**
- A példák különféle keretrendszereket használnak: Transformers, ONNX Runtime, MLX, OpenVINO
- A modelleket jellemzően a Hugging Face-ről vagy az Azure-ból töltik le, illetve helyben futtatják a Foundry Local használatával
- Ellenőrizd a modell hardverrel való kompatibilitását (CPU, GPU, NPU)

**Következtetési minták:**
- Szöveggenerálás: A legtöbb példa chat/instruct változatokat használ
- Látás: A Phi-3-vision és a Phi-4-multimodal képfeldolgozáshoz használható
- Hang: A Phi-4-multimodal hangbemeneteket támogat
- Következtetés: A Phi-4-reasoning változatok összetett következtetési feladatokhoz valók

### Platformfüggő megjegyzések

**Microsoft Foundry:**
- Azure-előfizetésre és API-kulcsokra van szükség
- Lásd: `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (kivezetve):**
- A GitHub Modelst 2026. július 30-án, a `azure-ai-inference` béta SDK-t pedig 2026. augusztus 26-án vezették ki; ne adj hozzájuk új mintákat
- Használd helyettük a `openai` SDK-t Microsoft Foundry- (`https://<resource>.openai.azure.com/openai/v1/`) vagy Foundry Local-végponttal
- Lásd: `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Helyi következtetés:**
- ONNX Runtime: platformfüggetlen, optimalizált következtetés
- Ollama: egyszerű helyi modellkezelés (előre konfigurálva a fejlesztői konténerben)
- Apple MLX: Apple Siliconra optimalizálva

## Hibaelhárítás

### Gyakori problémák

**Memóriaproblémák:**
- A Phi modellek jelentős mennyiségű RAM-ot igényelnek (különösen a látási/multimodális változatok)
- Erőforrás-korlátozott környezetekben használj kvantált modelleket
- Lásd: `/md/01.Introduction/04/QuantifyingPhi.md`

**Függőségi ütközések:**
- A Python-példákhoz előfordulhat, hogy meghatározott verziók szükségesek
- Minden példához használj virtuális környezetet
- Nézd meg az egyes `requirements.txt` fájlokat

**Modellletöltési hibák:**
- Lassú kapcsolaton a nagy modellek letöltése időtúllépésbe ütközhet
- Érdemes felhőalapú környezetet használni (Codespaces, Azure)
- Ellenőrizd a Hugging Face gyorsítótárát: `~/.cache/huggingface/`

**.NET-projektekkel kapcsolatos problémák:**
- Győződj meg róla, hogy a .NET 8.0 SDK telepítve van
- Összeállítás előtt használd a `dotnet restore` parancsot
- Egyes projektek CUDA-specifikus konfigurációkkal rendelkeznek (Debug_Cuda)

**JavaScript/webes példák:**
- A kompatibilitás érdekében használj Node.js 18+-t
- Ha a probléma továbbra is fennáll, töröld a `node_modules` könyvtárat, majd telepítsd újra a függőségeket
- WebGPU-kompatibilitási problémákért ellenőrizd a böngésző konzolját

### Segítség kérése

- **Discord:** Csatlakozz a Microsoft Foundry Community Discordhoz
- **GitHub Issues:** Jelentsd a hibákat és problémákat a repozitóriumban
- **GitHub Discussions:** Tegyél fel kérdéseket és oszd meg a tudásodat

## További tudnivalók

### Felelős MI

A Phi modellek használatakor be kell tartani a Microsoft felelős MI-re vonatkozó alapelveit:
- Méltányosság, megbízhatóság, biztonság
- Adatvédelem és biztonság  
- Befogadás, átláthatóság, elszámoltathatóság
- Éles alkalmazásokhoz használd az Azure AI Content Safetyt
- Lásd: `/md/01.Introduction/01/01.AISafety.md`

### Fordítások

- Több mint 50 nyelv támogatott automatizált GitHub Action használatával
- A fordítások a `/translations/` könyvtárban találhatók
- A co-op-translator munkafolyamat tartja karban őket
- Ne szerkeszd manuálisan a lefordított fájlokat (automatikusan generálódnak)

### Közreműködés

- Kövesd a `CONTRIBUTING.md` útmutatójában foglaltakat
- Fogadd el a Közreműködői Licencszerződést (CLA)
- Tartsd be a Microsoft nyílt forráskódú magatartási kódexét
- Ne tegyél biztonsági adatokat és hitelesítő adatokat a commitokba

### Többnyelvű támogatás

Ez egy több programozási nyelvet használó repozitórium, amely az alábbi nyelveken tartalmaz példákat:
- **Python** - ML/MI-munkafolyamatok, Jupyter-jegyzetfüzetek, finomhangolás
- **C#/.NET** - Vállalati alkalmazások, ONNX Runtime-integráció
- **JavaScript** - Webalapú MI, böngészőben végzett következtetés WebGPU-val

Válaszd azt a nyelvet, amely a legjobban megfelel a felhasználási esetednek és az üzembe helyezés célplatformjának.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->