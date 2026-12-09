# AGENTS.md

## Projektin yleiskuvaus

PhiCookBook on kattava keittokirjavarasto, joka sisältää käytännön esimerkkejä, opetusohjelmia ja dokumentaatiota Microsoftin Phi-perheen pienten kielimallien (SLM) kanssa työskentelystä. Varasto esittelee erilaisia käyttötapauksia, kuten päättelyä, hienosäätöä, kvantisointia, RAG-toteutuksia sekä multimodaalisia sovelluksia eri alustoilla ja kehysympäristöissä.

**Keskeiset teknologiat:**
- **Kielet:** Python, C#/.NET, JavaScript/Node.js
- **Kehykset:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Alustat:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Mallityypit:** Phi-3, Phi-3.5, Phi-4 (teksti, näkö, multimodaalinen, päättelyvariantit)

**Varaston rakenne:**
- `/code/` - Toimivat koodiesimerkit ja näytetoteutukset
- `/md/` - Yksityiskohtainen dokumentaatio, opetusohjelmat ja ohjeet
- `/translations/` - Monikieliset käännökset (yli 50 kieltä automatisoidun työnkulun avulla)
- `/.devcontainer/` - Dev-konttikokoonpano (Python 3.12 Ollamaa käyttäen)

## Kehitysympäristön asetukset

### GitHub Codespacesin tai Dev Containersin käyttö (suositeltu)

1. Avaa GitHub Codespacesissa (nopein):
   - Klikkaa README-tiedostosta löytyvää "Open in GitHub Codespaces" -merkkiä
   - Kontti konfiguroituu automaattisesti Python 3.12:lla ja Ollamalla käyttäen Phi-3:a

2. Avaa VS Code Dev Containersilla:
   - Käytä README-tiedostosta löytyvää "Open in Dev Containers" -merkkiä
   - Kontille suositellaan vähintään 16Gt isäntämuistia

### Paikallinen asennus

**Esivaatimukset:**
- Python 3.12 tai uudempi
- .NET 8.0 SDK (C# esimerkkejä varten)
- Node.js 18+ ja npm (JavaScript-esimerkkejä varten)
- Suositeltu vähintään 16Gt RAM-muistia

**Asennus:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Python-esimerkkien osalta:**
Siirry haluttu esimerkkihakemistoon ja asenna riippuvuudet:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**.NET-esimerkeille:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**JavaScript/Web-esimerkeille:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## Varaston organisointi

### Koodiesimerkit (`/code/`)

- **01.Introduce/** - Perusteet ja aloitusesimerkit
- **03.Finetuning/** ja **04.Finetuning/** - Hienosäätöesimerkkejä eri menetelmillä
- **03.Inference/** - Päättelyesimerkkejä eri laitteilla (AIPC, MLX)
- **06.E2E/** - Päätepäästä päähän sovellusesimerkit
- **07.Lab/** - Laboratorio-/kokeelliset toteutukset
- **08.RAG/** - Hakuun perustuvat generointiesimerkit
- **09.UpdateSamples/** - Viimeisimmät päivitykset esimerkeissä

### Dokumentaatio (`/md/`)

- **01.Introduction/** - Johdanto-oppaat, ympäristön asetukset, alustaoppaat
- **02.Application/** - Sovellusesimerkit järjestetty tyyppien mukaan (Teksti, Koodi, Näkö, Ääni jne.)
- **02.QuickStart/** - Pikakäynnistysoppaat Microsoft Foundrylle ja OpenAI SDK:lle (`GitHubModel_QuickStart.md` siirrettiin GitHub Modelsin poistumisen jälkeen)
- **03.FineTuning/** - Hienosäätöön liittyvät dokumentaatiot ja opetusohjelmat
- **04.HOL/** - Käytännön laboratoriot (sisältää .NET-esimerkkejä)

### Tiedostomuodot

- **Jupyter-muistikirjat (`.ipynb`)** - Interaktiiviset Python-opetusohjelmat, 📓 merkattu READMEssä
- **Python-skriptit (`.py`)** - Itsenäiset Python-esimerkit
- **C# projektit (`.csproj`, `.sln`)** - .NET-sovellukset ja esimerkit
- **JavaScript (`.js`, `package.json`)** - Selainsovellukset ja Node.js-esimerkit
- **Markdown (`.md`)** - Dokumentaatio ja ohjeet

## Työskentely esimerkkien kanssa

### Jupyter-muistikirjojen suorittaminen

Suurin osa esimerkeistä on tarjolla Jupyter-muistikirjoina:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Python-skriptien suorittaminen

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### .NET-esimerkkien suorittaminen

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Tai rakenna koko ratkaisu:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### JavaScript/Web-esimerkkien suorittaminen

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Testaus

Tämä varasto sisältää esimerkkikoodia ja opetusohjelmia perinteisen yksikkötestejä sisältävän ohjelmistoprojektin sijaan. Validointi suoritetaan tyypillisesti seuraavasti:

1. **Esimerkkien suorittaminen** - Jokainen esimerkki tulisi suorittaa ilman virheitä
2. **Tulosten tarkistaminen** - Varmista, että mallin vastaukset ovat asianmukaisia
3. **Opastusohjelmien seuraaminen** - Vaiheittaiset oppaat toimivat dokumentaation mukaisesti

**Yleinen validointimenetelmä:**
- Testaa esimerkkien suoritus kohdeympäristössä
- Varmista, että riippuvuudet asennetaan oikein
- Tarkista, että malli latautuu onnistuneesti
- Vahvista, että odotettu toiminta vastaa dokumentaatiota

## Koodityyli ja käytänteet

### Yleiset ohjeet

- Esimerkkien tulee olla selkeitä, hyvin kommentoituja ja opettavaisia
- Noudata kielelle tyypillisiä käytäntöjä (PEP 8 Pythonille, C# standardit .NET:lle)
- Pidä esimerkit keskittyneinä Phi mallien erityisominaisuuksien esittelyyn
- Sisällytä kommentit, jotka selittävät keskeiset käsitteet ja mallikohtaiset parametrit

### Dokumentaation standardit

**URL-muotoilu:**
- Käytä `[text](../../url)` -muotoilua ilman ylimääräisiä välilyöntejä
- Relatiiviset linkit: Käytä `./` nykyiselle hakemistolle, `../` yläkansiolle
- Ei maa-kohtaisia paikallisia osoitteita URL:ssä (välttää `/en-us/`, `/en/`)

**Kuvat:**
- Säilytä kaikki kuvat `/imgs/` hakemistossa
- Käytä kuvaavia nimiä englanninkielisin merkein, numeroin ja tavuviivoin
- Esimerkki: `phi-3-architecture.png`

**Markdown-tiedostot:**
- Viittaa todellisiin toimiviin esimerkkeihin `/code/` hakemistossa
- Pidä dokumentaatio synkronoituna koodimuutosten kanssa
- Käytä 📓-emojia Jupyter-muistikirjalinkeissä READMEssä

### Tiedostojen järjestely

- Koodiesimerkit `/code/` järjestetty aihe-/ominaisuuskohtaisesti
- Dokumentaatio `/md/` peilaa koodin rakennetta tarvittaessa
- Pidä liittyvät tiedostot (muistikirjat, skriptit, konfiguraatiot) yhdessä alihakemistoissa

## Pull Requestin ohjeet

### Ennen lähettämistä

1. **Haarauta varasto** omaan tiliisi
2. **Erottele PR:t tyypin mukaan:**
   - Bugikorjaukset omassa PR:ssä
   - Dokumentaatiopäivitykset toisessa
   - Uudet esimerkit eri PR:issä
   - Kirjoitusvirheiden korjaukset voi yhdistää

3. **Ratkaise yhdistämiskonfliktit:**
   - Päivitä paikallinen `main` haara ennen muutosten tekemistä
   - Synkronoi usein yläpuolisen haaran kanssa

4. **Käännös-PR:t:**
   - Pitää sisältää käännökset KAIKISTA kansion tiedostoista
   - Säilytä yhtenäinen rakenne alkuperäisen kielen kanssa

### Vaatimukset tarkistuksille

PR:t suorittavat automaattisesti GitHub työnkulkuja validointiin:

1. **Relatiivisen polun tarkastus** - Kaikkien sisäisten linkkien tulee toimia
   - Testaa linkkejä paikallisesti: Ctrl+Klikkaa VS Codessa
   - Käytä polkujen ehdotuksia VS Codesta (`./` tai `../`)

2. **URL-paikallistarkistus** - Verkkourleissa ei saa olla maa-kohtaisia paikallisia osoitteita
   - Poista `/en-us/`, `/en/` ja muut kielikoodit
   - Käytä yleisiä kansainvälisiä URL-osoitteita

3. **Rikkoutuneiden URL:ien tarkastus** - Kaikki URL-osoitteet tulee palauttaa tilakoodilla 200
   - Varmista linkkien toimivuus ennen lähettämistä
   - Huomaa: Joissain tapauksissa virheet voivat johtua verkkorajoituksista

### PR:n otsikon muotoilu

```
[component] Brief description
```

Esimerkkejä:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Yleisiä kehityskäytäntöjä

### Phi-mallien kanssa työskentely

**Mallin lataaminen:**
- Esimerkeissä käytetään eri kehyksiä: Transformers, ONNX Runtime, MLX, OpenVINO
- Mallit yleensä ladataan Hugging Facesta tai Azuresta, tai suoritetaan paikallisesti Foundry Localilla
- Tarkista mallin yhteensopivuus laitteesi kanssa (CPU, GPU, NPU)

**Päättelykäytännöt:**
- Tekstintuotto: Useimmat esimerkit käyttävät chat-/instruct-versioita
- Näkö: Phi-3-vision ja Phi-4-multimodaalisia kuvan ymmärtämiseen
- Ääni: Phi-4-multimodaalinen tukee ääniinputteja
- Päättely: Phi-4-reasoning variantit kehittyneitä päättelytehtäviä varten

### Alustakohtaiset huomautukset

**Microsoft Foundry:**
- Vaatimus Azure-tilaus ja API-avaimet
- Katso `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (poistettu käytöstä):**
- GitHub Models poistettiin 30. heinäkuuta 2026 ja `azure-ai-inference` beta SDK 26. elokuuta 2026; älä lisää uusia näytteitä, jotka käyttävät niitä
- Käytä `openai` SDK:ta Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) tai Foundry Local -päätepisteen kanssa sijaan
- Katso `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Paikallinen päättely:**
- ONNX Runtime: Alustariippumaton, optimoitu päättely
- Ollama: Helppo paikallinen mallien hallinta (valmiiksi konfiguroitu dev-kontissa)
- Apple MLX: Optimoitu Apple Siliconille

## Vianmääritys

### Yleiset ongelmat

**Muistiin liittyvät ongelmat:**
- Phi-mallit vaativat huomattavasti RAMia (erityisesti näkö- ja multimodaalivariantit)
- Käytä kvantisoituja malleja resurssirajoitetuissa ympäristöissä
- Katso `/md/01.Introduction/04/QuantifyingPhi.md`

**Riippuvuusristiriidat:**
- Python-esimerkeillä voi olla tiettyjä versiotarpeita
- Käytä virtuaaliympäristöjä kutakin esimerkkiä varten
- Tarkista yksittäiset `requirements.txt` tiedostot

**Mallin latauksen epäonnistumiset:**
- Suuret mallit voivat aikakatkaista hitkailla yhteyksillä
- Harkitse pilviympäristöjen käyttöä (Codespaces, Azure)
- Tarkista Hugging Facen välimuisti: `~/.cache/huggingface/`

**.NET-projektin ongelmat:**
- Varmista .NET 8.0 SDK:n asennus
- Käytä `dotnet restore` ennen käännöstä
- Joissakin projekteissa on CUDA-spesifisiä asetuksia (Debug_Cuda)

**JavaScript/Web-esimerkeissä:**
- Käytä Node.js 18+:aa yhteensopivuuden takaamiseksi
- Tyhjennä `node_modules` ja asenna uudelleen, jos ongelmat jatkuvat
- Tarkista selaimen konsoli WebGPU-yhteensopivuusvirheiden varalta

### Avun saanti

- **Discord:** Liity Microsoft Foundry Community Discordiin
- **GitHub Issues:** Raportoi bugeja ja ongelmia varastossa
- **GitHub Discussions:** Kysy kysymyksiä ja jaa tietoa

## Lisäkonteksti

### Vastuullinen tekoäly

Kaiken Phi-mallien käytön tulee noudattaa Microsoftin vastuullisen tekoälyn periaatteita:
- Reiluus, luotettavuus, turvallisuus
- Yksityisyys ja turvallisuus
- Osallisuus, läpinäkyvyys, vastuullisuus
- Käytä Azure AI Content Safety -palvelua tuotantosovelluksissa
- Katso `/md/01.Introduction/01/01.AISafety.md`

### Käännökset

- Yli 50 kieltä tuettu automatisoidun GitHub Actionin kautta
- Käännökset sijaitsevat `/translations/` hakemistossa
- Ylläpidetty co-op-translator-työnkulun avulla
- Älä muokkaa käännettyjä tiedostoja manuaalisesti (automaattisesti luotuja)

### Osallistuminen

- Noudata ohjeita `CONTRIBUTING.md`
- Hyväksy Contributor License Agreement (CLA)
- Noudata Microsoftin avoimen lähdekoodin käytännesääntöjä
- Pidä turvallisuus ja tunnistetiedot poissa commit-viesteistä

### Monikielinen tuki

Tämä on polyglotti-varasto, jossa esimerkkejä on:
- **Python** - ML/AI työnkulut, Jupyter-muistikirjat, hienosäätö
- **C#/.NET** - Yrityssovellukset, ONNX Runtime -integraatio
- **JavaScript** - Web-pohjainen tekoäly, selaimen päättely WebGPU:lla

Valitse kieli, joka parhaiten sopii käyttötarkoitukseesi ja käyttöönottoympäristöön.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->