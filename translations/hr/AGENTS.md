# AGENTS.md

## Pregled projekta

PhiCookBook sveobuhvatno je repozitorij kuharica koji sadrži praktične primjere, vodiče i dokumentaciju za rad s Microsoftovom obitelji malih jezičnih modela (SLM) Phi. Repozitorij prikazuje razne slučajeve upotrebe, uključujući izvođenje, fino podešavanje, kvantizaciju, implementacije RAG-a i multimodalne aplikacije na različitim platformama i okvirima.

**Ključne tehnologije:**
- **Jezici:** Python, C#/.NET, JavaScript/Node.js
- **Okviri:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Platforme:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Vrste modela:** Phi-3, Phi-3.5, Phi-4 (tekstualne, vizualne, multimodalne varijante i varijante za zaključivanje)

**Struktura repozitorija:**
- `/code/` - Primjeri radnog koda i ogledne implementacije
- `/md/` - Detaljna dokumentacija, vodiči i upute  
- `/translations/` - Višejezični prijevodi (više od 50 jezika putem automatiziranog tijeka rada)
- `/.devcontainer/` - Konfiguracija razvojnog spremnika (Python 3.12 s Ollamom)

## Postavljanje razvojnog okruženja

### Korištenje GitHub Codespacesa ili razvojnih spremnika (preporučeno)

1. Otvorite u GitHub Codespacesu (najbrže):
   - Kliknite značku "Open in GitHub Codespaces" u README-u
   - Spremnik se automatski konfigurira s Pythonom 3.12 i Ollamom s Phi-3

2. Otvorite u razvojnim spremnicima VS Codea:
   - Upotrijebite značku "Open in Dev Containers" iz README-a
   - Spremnik zahtijeva najmanje 16 GB memorije računala domaćina

### Lokalno postavljanje

**Preduvjeti:**
- Python 3.12 ili noviji
- .NET 8.0 SDK (za primjere u C#-u)
- Node.js 18+ i npm (za primjere u JavaScriptu)
- Preporučuje se najmanje 16 GB RAM-a

**Instalacija:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Za primjere u Pythonu:**
Dođite do direktorija određenog primjera i instalirajte ovisnosti:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**Za primjere u .NET-u:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**Za primjere u JavaScriptu/webu:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## Organizacija repozitorija

### Primjeri koda (`/code/`)

- **01.Introduce/** - Osnovna predstavljanja i primjeri za početak
- **03.Finetuning/** i **04.Finetuning/** - Primjeri finog podešavanja različitim metodama
- **03.Inference/** - Primjeri izvođenja na različitom hardveru (AIPC, MLX)
- **06.E2E/** - Primjeri aplikacija od početka do kraja
- **07.Lab/** - Laboratorijske/eksperimentalne implementacije
- **08.RAG/** - Primjeri generiranja uz dohvaćanje podataka
- **09.UpdateSamples/** - Najnoviji ažurirani primjeri

### Dokumentacija (`/md/`)

- **01.Introduction/** - Uvodni vodiči, postavljanje okruženja, vodiči za platforme
- **02.Application/** - Primjeri aplikacija organizirani po vrsti (tekst, kod, vizualni sadržaj, zvuk itd.)
- **02.QuickStart/** - Vodiči za brzi početak rada s Microsoft Foundryjem i OpenAI SDK-om (`GitHubModel_QuickStart.md` migriran je nakon povlačenja GitHub Modelsa)
- **03.FineTuning/** - Dokumentacija i vodiči za fino podešavanje
- **04.HOL/** - Praktične radionice (uključuju primjere za .NET)

### Formati datoteka

- **Jupyterove bilježnice (`.ipynb`)** - Interaktivni vodiči za Python označeni s 📓 u README-u
- **Python skripte (`.py`)** - Samostalni primjeri u Pythonu
- **C# projekti (`.csproj`, `.sln`)** - .NET aplikacije i primjeri
- **JavaScript (`.js`, `package.json`)** - Primjeri za web i Node.js
- **Markdown (`.md`)** - Dokumentacija i vodiči

## Rad s primjerima

### Pokretanje Jupyterovih bilježnica

Većina primjera dostupna je kao Jupyterove bilježnice:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Pokretanje Python skripti

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### Pokretanje .NET primjera

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Ili izgradite cijelo rješenje:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### Pokretanje JavaScript/web primjera

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Testiranje

Ovaj repozitorij sadrži primjere koda i vodiče, a ne tradicionalni softverski projekt s jediničnim testovima. Provjera se obično provodi na sljedeće načine:

1. **Pokretanjem primjera** - Svaki bi se primjer trebao izvršiti bez pogrešaka
2. **Provjerom izlaza** - Provjerite jesu li odgovori modela primjereni
3. **Praćenjem vodiča** - Upute korak po korak trebale bi funkcionirati kako je opisano

**Uobičajeni pristup provjeri:**
- Testirajte izvršavanje primjera u ciljnom okruženju
- Provjerite jesu li ovisnosti ispravno instalirane
- Provjerite jesu li preuzimanja/učitavanja modela uspješna
- Potvrdite da se očekivano ponašanje podudara s dokumentacijom

## Stil i konvencije koda

### Opće smjernice

- Primjeri trebaju biti jasni, dobro komentirani i edukativni
- Slijedite konvencije specifične za jezik (PEP 8 za Python, C# standarde za .NET)
- Usredotočite primjere na prikazivanje određenih mogućnosti modela Phi
- Uključite komentare koji objašnjavaju ključne koncepte i parametre specifične za model

### Standardi dokumentacije

**Oblikovanje URL-ova:**
- Koristite format `[text](../../url)` bez dodatnih razmaka
- Relativne poveznice: Koristite `./` za trenutačni direktorij, `../` za nadređeni direktorij
- U URL-ovima nemojte koristiti lokalizacije za pojedine zemlje (izbjegavajte `/en-us/`, `/en/`)

**Slike:**
- Pohranite sve slike u direktorij `/imgs/`
- Koristite opisne nazive s engleskim slovima, brojevima i crticama
- Primjer: `phi-3-architecture.png`

**Markdown datoteke:**
- Navedite stvarne funkcionalne primjere u direktoriju `/code/`
- Usklađujte dokumentaciju s promjenama koda
- Koristite emoji 📓 za označavanje poveznica na Jupyterove bilježnice u README-u

### Organizacija datoteka

- Primjeri koda u `/code/` organizirani su prema temi/funkcionalnosti
- Dokumentacija u `/md/` zrcali strukturu koda kada je to primjenjivo
- Povezane datoteke (bilježnice, skripte, konfiguracije) držite zajedno u poddirektorijima

## Smjernice za zahtjeve za povlačenje

### Prije slanja

1. **Forkajte repozitorij** na svoj račun
2. **Razdvojite zahtjeve za povlačenje prema vrsti:**
   - Ispravke pogrešaka u jednom zahtjevu za povlačenje
   - Ažuriranja dokumentacije u drugom
   - Nove primjere u zasebnim zahtjevima za povlačenje
   - Ispravke tipfelera mogu se objediniti

3. **Riješite sukobe pri spajanju:**
   - Ažurirajte svoju lokalnu granu `main` prije unošenja promjena
   - Često sinkronizirajte s izvornim repozitorijem

4. **Zahtjevi za povlačenje prijevoda:**
   - Moraju uključivati prijevode SVIH datoteka u mapi
   - Održavajte dosljednu strukturu s izvornim jezikom

### Obavezne provjere

Zahtjevi za povlačenje automatski pokreću GitHubove tijekove rada radi provjere:

1. **Provjera relativnih putanja** - Sve interne poveznice moraju raditi
   - Lokalno testirajte poveznice: Ctrl+klik u VS Codeu
   - Koristite prijedloge putanja iz VS Codea (`./` ili `../`)

2. **Provjera lokalizacije URL-ova** - Web-URL-ovi ne smiju sadržavati lokalizacije za pojedine zemlje
   - Uklonite `/en-us/`, `/en/` ili druge jezične kodove
   - Koristite generičke međunarodne URL-ove

3. **Provjera neispravnih URL-ova** - Svi URL-ovi moraju vraćati status 200
   - Prije slanja provjerite jesu li poveznice dostupne
   - Napomena: Neki neuspjesi mogu biti posljedica mrežnih ograničenja

### Oblik naslova zahtjeva za povlačenje

```
[component] Brief description
```

Primjeri:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Uobičajeni razvojni obrasci

### Rad s modelima Phi

**Učitavanje modela:**
- Primjeri koriste različite okvire: Transformers, ONNX Runtime, MLX, OpenVINO
- Modeli se obično preuzimaju s Hugging Facea ili Azurea, ili se lokalno pokreću uz Foundry Local
- Provjerite kompatibilnost modela s vašim hardverom (CPU, GPU, NPU)

**Obrasci izvođenja:**
- Generiranje teksta: Većina primjera koristi varijante za razgovor/upute
- Vizualni sadržaj: Phi-3-vision i Phi-4-multimodal za razumijevanje slika
- Zvuk: Phi-4-multimodal podržava zvučne ulaze
- Zaključivanje: Varijante Phi-4-reasoning za napredne zadatke zaključivanja

### Napomene specifične za platformu

**Microsoft Foundry:**
- Zahtijeva pretplatu na Azure i API ključeve
- Pogledajte `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (povučen iz upotrebe):**
- GitHub Models povučen je iz upotrebe 30. srpnja 2026., a beta SDK `azure-ai-inference` 26. kolovoza 2026.; nemojte dodavati nove primjere koji ih koriste
- Umjesto toga koristite SDK `openai` s krajnjom točkom Microsoft Foundryja (`https://<resource>.openai.azure.com/openai/v1/`) ili Foundry Local
- Pogledajte `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Lokalno izvođenje:**
- ONNX Runtime: Višeplatformsko, optimizirano izvođenje
- Ollama: Jednostavno lokalno upravljanje modelima (unaprijed konfigurirano u razvojnom spremniku)
- Apple MLX: Optimiziran za Apple Silicon

## Otklanjanje poteškoća

### Uobičajeni problemi

**Problemi s memorijom:**
- Modeli Phi zahtijevaju znatnu količinu RAM-a (osobito vizualne/multimodalne varijante)
- U okruženjima s ograničenim resursima koristite kvantizirane modele
- Pogledajte `/md/01.Introduction/04/QuantifyingPhi.md`

**Sukobi ovisnosti:**
- Primjeri u Pythonu mogu imati specifične zahtjeve za verzijama
- Za svaki primjer koristite virtualna okruženja
- Provjerite pojedinačne datoteke `requirements.txt`

**Neuspjela preuzimanja modela:**
- Preuzimanja velikih modela mogu isteći na sporim vezama
- Razmotrite korištenje okruženja u oblaku (Codespaces, Azure)
- Provjerite predmemoriju Hugging Facea: `~/.cache/huggingface/`

**Problemi s .NET projektima:**
- Provjerite je li instaliran .NET 8.0 SDK
- Prije izgradnje upotrijebite `dotnet restore`
- Neki projekti imaju konfiguracije specifične za CUDA (Debug_Cuda)

**Primjeri za JavaScript/web:**
- Za kompatibilnost koristite Node.js 18+
- Ako se problemi nastave, očistite `node_modules` i ponovno instalirajte
- U konzoli preglednika provjerite postoje li problemi s kompatibilnošću s WebGPU-om

### Zatražite pomoć

- **Discord:** Pridružite se Discord zajednici Microsoft Foundryja
- **GitHub Issues:** Prijavite pogreške i probleme u repozitoriju
- **GitHub Discussions:** Postavljajte pitanja i dijelite znanje

## Dodatni kontekst

### Odgovorna umjetna inteligencija

Pri svakoj upotrebi modela Phi treba slijediti Microsoftova načela odgovorne umjetne inteligencije:
- Pravednost, pouzdanost, sigurnost
- Privatnost i zaštita  
- Uključivost, transparentnost, odgovornost
- Za produkcijske aplikacije koristite Azure AI Content Safety
- Pogledajte `/md/01.Introduction/01/01.AISafety.md`

### Prijevodi

- Više od 50 jezika podržano je putem automatizirane GitHubove akcije
- Prijevodi se nalaze u direktoriju `/translations/`
- Održava ih tijek rada co-op-translator
- Nemojte ručno uređivati prevedene datoteke (automatski se generiraju)

### Doprinos

- Slijedite smjernice u `CONTRIBUTING.md`
- Prihvatite Ugovor o licenci za doprinositelje (CLA)
- Pridržavajte se Microsoftova kodeksa ponašanja za otvoreni kod
- Uklonite sigurnosne podatke i vjerodajnice iz commitova

### Podrška za više jezika

Ovo je višejezični repozitorij s primjerima u:
- **Python** - Radni tijekovi strojnog učenja/umjetne inteligencije, Jupyterove bilježnice, fino podešavanje
- **C#/.NET** - Poslovne aplikacije, integracija s ONNX Runtimeom
- **JavaScript** - Umjetna inteligencija temeljena na webu, izvođenje u pregledniku uz WebGPU

Odaberite jezik koji najbolje odgovara vašem slučaju upotrebe i ciljnom okruženju za implementaciju.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->