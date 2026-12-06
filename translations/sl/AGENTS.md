# AGENTS.md

## Pregled projekta

PhiCookBook je obsežen repozitorij kuharskih receptov, ki vsebuje praktične primere, vadnice in dokumentacijo za delo z Microsoftovo družino majhnih jezikovnih modelov (SLM) Phi. Repozitorij prikazuje različne načine uporabe, vključno z izvajanjem sklepanja, natančnim prilagajanjem, kvantizacijo, implementacijami RAG in multimodalnimi aplikacijami na različnih platformah in v različnih ogrodjih.

**Ključne tehnologije:**
- **Jeziki:** Python, C#/.NET, JavaScript/Node.js
- **Ogrodja:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Platforme:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Vrste modelov:** Phi-3, Phi-3.5, Phi-4 (besedilne, vidne, multimodalne različice in različice za sklepanje)

**Struktura repozitorija:**
- `/code/` - Delujoči primeri kode in vzorčne implementacije
- `/md/` - Podrobna dokumentacija, vadnice in vodniki z navodili  
- `/translations/` - Večjezični prevodi (več kot 50 jezikov prek avtomatiziranega poteka dela)
- `/.devcontainer/` - Konfiguracija razvojnega vsebnika (Python 3.12 z Ollama)

## Nastavitev razvojnega okolja

### Uporaba GitHub Codespaces ali razvojnih vsebnikov (priporočeno)

1. Odprite v GitHub Codespaces (najhitrejša možnost):
   - Kliknite značko »Open in GitHub Codespaces« v datoteki README
   - Vsebnik se samodejno konfigurira s Pythonom 3.12 in Ollama s Phi-3

2. Odprite v razvojnih vsebnikih VS Code:
   - Uporabite značko »Open in Dev Containers« v datoteki README
   - Vsebnik zahteva najmanj 16 GB pomnilnika gostitelja

### Lokalna nastavitev

**Predpogoji:**
- Python 3.12 ali novejši
- .NET 8.0 SDK (za primere v C#)
- Node.js 18+ in npm (za primere v JavaScriptu)
- Priporočeno najmanj 16 GB RAM-a

**Namestitev:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Za primere v Pythonu:**
Pomaknite se do imenikov posameznih primerov in namestite odvisnosti:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**Za primere v .NET:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**Za primere v JavaScriptu/spletu:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## Organizacija repozitorija

### Primeri kode (`/code/`)

- **01.Introduce/** - Osnovne predstavitve in vzorčni primeri za začetek
- **03.Finetuning/** in **04.Finetuning/** - Primeri natančnega prilagajanja z različnimi metodami
- **03.Inference/** - Primeri sklepanja na različni strojni opremi (AIPC, MLX)
- **06.E2E/** - Vzorčne aplikacije od začetka do konca
- **07.Lab/** - Laboratorijske/eksperimentalne implementacije
- **08.RAG/** - Vzorčni primeri generiranja z dopolnjevanjem z iskanjem
- **09.UpdateSamples/** - Najnovejši posodobljeni vzorčni primeri

### Dokumentacija (`/md/`)

- **01.Introduction/** - Uvodni vodniki, nastavitev okolja, vodniki za platforme
- **02.Application/** - Vzorčne aplikacije, razvrščene po vrsti (besedilo, koda, vid, zvok itd.)
- **02.QuickStart/** - Vodniki za hiter začetek uporabe Microsoft Foundry in OpenAI SDK (`GitHubModel_QuickStart.md` je bil preseljen po ukinitvi GitHub Models)
- **03.FineTuning/** - Dokumentacija in vadnice za natančno prilagajanje
- **04.HOL/** - Praktične vaje (vključujejo primere za .NET)

### Oblike datotek

- **Beležnice Jupyter (`.ipynb`)** - Interaktivne vadnice za Python, v datoteki README označene z 📓
- **Skripte Python (`.py`)** - Samostojni primeri v Pythonu
- **Projekti C# (`.csproj`, `.sln`)** - Aplikacije in vzorčni primeri za .NET
- **JavaScript (`.js`, `package.json`)** - Spletni primeri in primeri za Node.js
- **Markdown (`.md`)** - Dokumentacija in vodniki

## Delo s primeri

### Zagon beležnic Jupyter

Večina primerov je na voljo v obliki beležnic Jupyter:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Zagon skript Python

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### Zagon primerov za .NET

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Ali pa zgradite celotno rešitev:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### Zagon primerov za JavaScript/splet

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Testiranje

Ta repozitorij vsebuje vzorčno kodo in vadnice, ne pa tradicionalnega programskega projekta s testi enot. Preverjanje se običajno izvaja tako:

1. **Zagon primerov** - Vsak primer bi se moral izvesti brez napak
2. **Preverjanje izhodnih rezultatov** - Preverite, ali so odgovori modela ustrezni
3. **Sledenje vadnicam** - Navodila po korakih bi morala delovati tako, kot je opisano

**Običajen pristop k preverjanju:**
- Preizkusite izvajanje primera v ciljnem okolju
- Preverite, ali se odvisnosti pravilno namestijo
- Preverite, ali se modeli uspešno prenesejo/naložijo
- Potrdite, da se pričakovano delovanje ujema z dokumentacijo

## Slog kode in konvencije

### Splošne smernice

- Primeri naj bodo jasni, dobro komentirani in poučni
- Upoštevajte konvencije za posamezne jezike (PEP 8 za Python, standardi C# za .NET)
- Primeri naj bodo osredotočeni na prikaz specifičnih zmožnosti modelov Phi
- Dodajte komentarje, ki pojasnjujejo ključne koncepte in parametre, specifične za model

### Standardi dokumentacije

**Oblikovanje URL-jev:**
- Uporabljajte obliko `[text](../../url)` brez dodatnih presledkov
- Relativne povezave: uporabite `./` za trenutni imenik, `../` za nadrejeni imenik
- V URL-jih ne uporabljajte lokalnih oznak za posamezne države (izogibajte se `/en-us/`, `/en/`)

**Slike:**
- Vse slike shranjujte v imeniku `/imgs/`
- Uporabljajte opisna imena z angleškimi črkami, številkami in vezaji
- Primer: `phi-3-architecture.png`

**Datoteke Markdown:**
- Sklicujte se na dejanske delujoče primere v imeniku `/code/`
- Dokumentacijo vzdržujte usklajeno s spremembami kode
- Za označevanje povezav do beležnic Jupyter v datoteki README uporabite emoji 📓

### Organizacija datotek

- Primeri kode v `/code/` so organizirani po temah/zmožnostih
- Dokumentacija v `/md/` po potrebi odraža strukturo kode
- Povezane datoteke (beležnice, skripte, konfiguracije) hranite skupaj v podimenikih

## Smernice za zahteve za povlečenje

### Pred oddajo

1. **Ustvarite razcep repozitorija** v svojem računu
2. **Ločite zahteve za povlečenje glede na vrsto:**
   - Popravke napak vključite v eno zahtevo za povlečenje
   - Posodobitve dokumentacije vključite v drugo
   - Nove primere vključite v ločene zahteve za povlečenje
   - Popravke tipkarskih napak lahko združite

3. **Reševanje sporov pri združevanju:**
   - Pred spremembami posodobite lokalno vejo `main`
   - Pogosto sinhronizirajte z izvornim repozitorijem

4. **Zahteve za povlečenje s prevodi:**
   - Vključevati morajo prevode VSEH datotek v mapi
   - Ohranite dosledno strukturo glede na izvirni jezik

### Zahtevana preverjanja

Zahteve za povlečenje samodejno sprožijo poteke dela GitHub za preverjanje:

1. **Preverjanje relativnih poti** - Vse notranje povezave morajo delovati
   - Povezave preverite lokalno: Ctrl+klik v VS Code
   - Uporabite predloge poti v VS Code (`./` ali `../`)

2. **Preverjanje lokalnih oznak v URL-jih** - Spletni URL-ji ne smejo vsebovati lokalnih oznak za posamezne države
   - Odstranite `/en-us/`, `/en/` ali druge jezikovne kode
   - Uporabljajte splošne mednarodne URL-je

3. **Preverjanje nedelujočih URL-jev** - Vsi URL-ji morajo vrniti status 200
   - Pred oddajo preverite, ali so povezave dostopne
   - Opomba: Nekatere napake so lahko posledica omrežnih omejitev

### Oblika naslova zahteve za povlečenje

```
[component] Brief description
```

Primeri:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Pogosti razvojni vzorci

### Delo z modeli Phi

**Nalaganje modelov:**
- Primeri uporabljajo različna ogrodja: Transformers, ONNX Runtime, MLX, OpenVINO
- Modele običajno prenesemo s platform Hugging Face ali Azure oziroma jih izvajamo lokalno s Foundry Local
- Preverite združljivost modela s svojo strojno opremo (CPU, GPU, NPU)

**Vzorci sklepanja:**
- Generiranje besedila: Večina primerov uporablja različice chat/instruct
- Vid: Phi-3-vision in Phi-4-multimodal za razumevanje slik
- Zvok: Phi-4-multimodal podpira zvočne vhode
- Sklepanje: Različice Phi-4-reasoning za zahtevna opravila sklepanja

### Opombe za posamezne platforme

**Microsoft Foundry:**
- Zahteva naročnino na Azure in ključe API
- Glejte `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (ukinjeno):**
- GitHub Models je bil ukinjen 30. julija 2026, beta SDK `azure-ai-inference` pa 26. avgusta 2026; ne dodajajte novih vzorčnih primerov, ki ju uporabljajo
- Namesto tega uporabite SDK `openai` s končno točko Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) ali Foundry Local
- Glejte `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Lokalno sklepanje:**
- ONNX Runtime: Večplatformno, optimizirano sklepanje
- Ollama: Preprosto lokalno upravljanje modelov (vnaprej konfigurirano v razvojnem vsebniku)
- Apple MLX: Optimizirano za Apple Silicon

## Odpravljanje težav

### Pogoste težave

**Težave s pomnilnikom:**
- Modeli Phi zahtevajo precej RAM-a (zlasti vidne/multimodalne različice)
- V okoljih z omejenimi viri uporabite kvantizirane modele
- Glejte `/md/01.Introduction/04/QuantifyingPhi.md`

**Spori med odvisnostmi:**
- Primeri v Pythonu imajo lahko specifične zahteve glede različic
- Za vsak primer uporabite navidezno okolje
- Preverite posamezne datoteke `requirements.txt`

**Napake pri prenosu modelov:**
- Pri počasnih povezavah lahko prenos velikih modelov poteče
- Razmislite o uporabi oblačnih okolij (Codespaces, Azure)
- Preverite predpomnilnik Hugging Face: `~/.cache/huggingface/`

**Težave s projekti .NET:**
- Prepričajte se, da je nameščen .NET 8.0 SDK
- Pred gradnjo uporabite `dotnet restore`
- Nekateri projekti imajo konfiguracije, specifične za CUDA (Debug_Cuda)

**Primeri za JavaScript/splet:**
- Za združljivost uporabite Node.js 18+
- Če težave ne izginejo, počistite `node_modules` in znova namestite
- V konzoli brskalnika preverite težave z združljivostjo z WebGPU

### Pridobivanje pomoči

- **Discord:** Pridružite se strežniku Discord skupnosti Microsoft Foundry
- **Težave GitHub:** Prijavite napake in težave v repozitoriju
- **Razprave GitHub:** Postavljajte vprašanja in delite znanje

## Dodatni kontekst

### Odgovorna umetna inteligenca

Pri uporabi vseh modelov Phi je treba upoštevati Microsoftova načela odgovorne umetne inteligence:
- Pravičnost, zanesljivost, varnost
- Zasebnost in zaščita  
- Vključenost, preglednost, odgovornost
- Za produkcijske aplikacije uporabite Azure AI Content Safety
- Glejte `/md/01.Introduction/01/01.AISafety.md`

### Prevodi

- Samodejno dejanje GitHub podpira več kot 50 jezikov
- Prevodi so v imeniku `/translations/`
- Vzdržuje jih potek dela co-op-translator
- Prevedenih datotek ne urejajte ročno (ustvarijo se samodejno)

### Prispevanje

- Upoštevajte smernice v `CONTRIBUTING.md`
- Sprejmite pogodbo o licenci za prispevke (CLA)
- Upoštevajte Microsoftov kodeks ravnanja za odprto kodo
- V objave ne vključujte varnostnih podatkov in poverilnic

### Podpora za več jezikov

To je večjezični repozitorij s primeri v naslednjih jezikih:
- **Python** - Poteki dela ML/AI, beležnice Jupyter, natančno prilagajanje
- **C#/.NET** - Poslovne aplikacije, integracija z ONNX Runtime
- **JavaScript** - Spletna umetna inteligenca, sklepanje v brskalniku z WebGPU

Izberite jezik, ki najbolj ustreza vašemu primeru uporabe in ciljnemu okolju za uvedbo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->