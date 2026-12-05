# Suorita siirretyt Phi-esimerkit Microsoft Foundryn kanssa

Nämä esimerkit käyttävät oletuksena OpenAI SDK:ta Microsoft Foundry -malleilla tai Microsoft Foundry Localia laitteellasi. Tämä esimerkkikokoelma käytti aiemmin GitHub-malleja, jotka lopetettiin heinäkuussa 2026.

## Pilvipohjaisen päättelyn käyttöönotto

1. Käytä Azure-tilausta ja luo resurssi ja projekti [Microsoft Foundryssa](https://ai.azure.com). Seuraa ohjeita [Deploy Foundry Models](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) ottaaksesi käyttöön keskustelumallin. Ota myös käyttöön kuvantamisen tuki sisältävä malli kuvaesimerkkejä varten.
2. Pyydä resurssin ylläpitäjää myöntämään identiteetillesi resurssilla **Cognitive Services OpenAI User** -rooli OpenAI v1 -päätepisteelle, kuten on kuvattu [v1-vaatimuksissa](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). Pelkkä projektiin pääsy ei riitä resurssitason päättelyyn.
3. Asenna [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) ja kirjaudu sisään komennolla `az login`. Valitse tilaus, jossa resurssisi sijaitsee, komennolla `az account set --subscription <subscription-id>`.
4. Kopioi resurssisi OpenAI-yhteensopiva päätepiste käyttöönoton tiedoista. Käytä komentoa `https://<resource>.openai.azure.com/openai/v1/` tai `https://<resource>.services.ai.azure.com/openai/v1/`, älä projektin URL-osoitetta tai vanhaa päättelypäätepistettä.
5. Avaa terminaali, joka käynnistää muistikirjapalvelimesi tai VS Coden, ja aseta seuraavat muuttujat. Korvaa paikkamerkit omilla resurssi- ja käyttöönottonimilläsi.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

Bashissa käytä samoihin muuttujiin komentoa `export NAME="value"`. Avustajat käyttävät `DefaultAzureCredential` ja uudistavaa token-palvelinta komennolla `https://ai.azure.com/.default`. [v1-API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) sisältää version URL-osoitteessa: erillistä päivämääräkohtaista `api-version`-kyselyparametria ei tarvita.

Jos ympäristösi vaatii avainta, määritä se eksplisiittisesti muuttujana `FOUNDRY_AUTH=api-key` ja anna `FOUNDRY_API_KEY` prosessin ympäristön tai salaisuudenhallinnan kautta. Käytettävissä oleva avain ei automaattisesti korvaa Entra ID:tä. Älä sijoita avaimia VS Codessa asetuksiin, muistikirjoihin, tulossoluihin tai lähdekoodin hallintaan. [Ympäristömalli](../../../code/.env.sample) sisältää vain paikkamerkkejä; Python lukee prosessin muuttujat, eikä `.env`-tiedostoja automaattisesti.

## Valitse vastaava malli

Käyttöönottonimet ovat omavalintaisia nimiä, eivät luettelotunnuksia. Saatavuus ja käyttöönottojen tyypit vaihtelevat alueittain; varmista, että valittu käyttöönotto tarjoaa v1 Chat Completions API:n ennen esimerkin suorittamista.

| Aiempi malli | Pilvikäyttöönotto määritettäväksi | Paikallinen valinta |
|---|---|---|
| `Phi-3.5-mini-instruct` | Käyttöönotto `Phi-4-mini-instruct`:sta tai tuettu tekstikeskustelumalli | `phi-4-mini` alias |
| `Phi-3.5-vision-instruct` | Käyttöönotto `Phi-4-multimodal-instruct`:sta tai tuettu kuvasyötteen malli | Eksplisiittisesti määritetty vision malli, kuten `qwen3.5-9b`, jos se on listattu vision tuella |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Käyttöönotto vastaavasta päättelymallista | Luettelon päättelymalli; `phi-4-mini` on ainoastaan ohjeistava perustaso, ei päättelymallin korvaava |

Phi-syöttöominaisuudet on dokumentoitu [Microsoft-malliluettelossa](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft). Pelkästään tekstimallit eivät voi korvata näkömalleja. Copilot-esimerkissä ei ole toimintokutsutyökaluja: `/gen` ja `/image` lähettävät chat-pyynnöt, kun taas `/help` käyttää edelleen VS Code Copilot -kielimallin API:a.

> [!IMPORTANT]
> Tarkista [mallin poistoaikataulu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) ennen työpajan valmistelua. Tarkistettuna 4. joulukuuta 2026, luetellut Phi-4 pilvitarjoukset on suunniteltu poistettavaksi 17. tammikuuta 2027. Nämä kartoitukset kuvaavat nykyisiä ominaisuuksia, eivät loputonta saatavuutta. Ehdotettu Managed Compute -korvike ei ole suora resource-v1-päätepiste tälle tehtaalle. Valitse käytettävissä oleva, yhteensopiva pilvijakelu tai käytä Foundry Localia ja varmista mallin ominaisuudet uudelleen ennen työpajaa.

## Paikallisen päättelyn asetukset

Seuraa [Foundry Local CLI -viitetta](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). Windowsilla asenna komennolla `winget install Microsoft.FoundryLocal` ja avaa terminaali uudelleen. macOS Apple Siliconilla käytä komentoja `brew tap microsoft/foundrylocal` ja `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Vaihtoehtoisesti `foundry run phi-4-mini` lataa ja käynnistää interaktiivisen chatin. Nykyinen CLI käyttää `foundry model load` palvelimen päättelyyn; `foundry model run`-komentoa ei ole. Kopioi julkinen API-URL ja ladatun mallin kokonainen tunniste, mukaan lukien versiolisäosa, äläkä käytä aliasia OpenAI SDK:ssa.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Päätepisteen on oltava loopback HTTP. Paikalliset pyynnöt käyttävät dummy SDK -avainta eivätkä koskaan lähetä pilviallekirjoituksia tai vaihda hiljaa pilveen. Paikalliseen mallin päättelyyn ei tarvitse Azure-tilausta.

`/image` tai visio-muistikirjaa varten tarkista ensin `foundry model info qwen3.5-9b`. Jos luettelo raportoi visiotuen ja laitteistosi pystyy lataamaan sen, suorita `foundry model load qwen3.5-9b` ja aseta `FOUNDRY_LOCAL_VISION_MODEL` sen täydelliseksi ladatuksi tunnisteeksi. Ilman tätä muuttujaa kuvapyyntö epäonnistuu konfiguraatiovirheeseen. Vain tekstipohjainen Phi-malli ei korvaa kuvan ymmärrystä.

### Laitteisto

Käytä tuettua Windows x64/Arm64- tai macOS Apple Silicon -laitetta. Yhteensopiva CPU-variantti ei vaadi omaa GPU:ta tai NPU:ta; katso [Foundry Local prerequisites](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Tälle työpajalle suunnittele **16 Gt järjestelmämuistia** ja riittävästi vapaata levytilaa valitulle mallille ja ajonaikaiselle ympäristölle. Tämä on esimerkkisuositus, ei valmistajan vahvistama minimi. Tarkasteltu luettelo sisältää Phi-4-mini CPU:n latauksen noin 4,8 Gt ja Qwen3.5-9B CUDA:n latauksen noin 7 Gt. Pienempään tekstipohjaiseen pikakokeiluun `qwen2.5-0.5b-instruct-generic-cpu:4`-variantti on noin 822 Mt eikä vaadi GPU-ajuririippuvuuksia; se ei ole Phi- tai päättelylaadultaan vastaava. Latauskoko ei ole huippu-RAM tai VRAM: kontekstin pituus, kuva-inputit ja suorituksen tarjoaja lisäävät kuormaa. Virallisilla sivuilla ei ole ilmoitettu yleispätevää mallikohtaista minimiä; tarkista `foundry model info <alias>` ja varmista kuormitus kohdelaitteistolla.

Qwen3.5-9B CUDA -versio ladattiin validointikoneelle, mutta päättely epäonnistui cuDNN Flash Attention -virheellä. Pienempi, noin 1 Gt `qwen3.5-0.8b-generic-cpu:3` vaihtoehto palautti tekstiä, mutta ilmoitti, ettei kuvaa toimitettu, vaikka mukana oli sekä sisäinen kuvatieto että laajennuksen kuva-URL-pyyntö. Kumpikaan näköpolku ei toiminut asennetulla Foundry Local -suoritusympäristöllä. Käytä varmennettua kuvatukea sisältävää pilvipalvelua näkökulman läpikäynnissä, kunnes varmistat paikallisen kuvan ymmärryksen kohdeympäristössäsi. Onnistunut mallin lataus tai HTTP 200 -vastaus eivät todista kuvantulkintaa.

## Suorita Python-muistiinpanot

Luo repositorion juuresta Python 3.12 tai uudempi virtuaaliympäristö ja asenna siinä kiinnitetyt päättelyriippuvuudet:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

macOS:ssä tai Linuxissa aktivoi `source .venv/bin/activate`. Määritä tarjoajamuuttujat ennen muistiinpanopalvelimen käynnistystä. Avaa muistiinpano tästä checkoutista ja valitse tämän ympäristön kernel. Jokainen siirretty muistiinpano löytää [foundry_client.py](../../../code/foundry_client.py) nykyisestä työhakemistostaan, joka pitää olla checkoutin sisällä. Suorita solut järjestyksessä. Lisää kiinnitettyjä paketteja asennetaan muistiinpanon aloitussolussa tarvittaessa.

Tarkista generoitu koodi ennen sen suorittamista, erityisesti näkökulman demon `exec` solu. Se ei ole hiekkalaatikossa.

Suorita offline-tehdas- ja RAG-regressiotarkistukset repositorion juuresta:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Nämä tarkistukset käyttävät pilvipäättely- ja hakumokkeja. Ne eivät korvaa live-käyttöönottoa tai indeksi- läpikäyntiä.

## Codespaces ja jatkuva integraatio

Repositorion devcontainer tarjoaa Pythonin, ei kaikkia laajennuskehitystyökaluja. TypeScript-esimerkkiä varten asenna ensin kehitysympäristöön Node.js 22 LTS ja Azure CLI. Kirjaudu sisään `az login` Codespacesin sisällä ja konfiguroi samat salaamattomat päätepiste- ja käyttöönotto-muuttujat. Pilvipäättely aiheuttaa Azure-maksuja; Codespaces ei tarjoa ilmaista mallipäättelyä.

Foundry Local toimii koneella, joka isännöi laajennusta tai muistiinpanokernelia, ei selainkäyttäjän tietokoneella. Älä osoita Codespace:n `localhost` malliin, joka pyörii kannettavallasi. Käytä tuettua paikallista käyttöjärjestelmää laitteen suorituspolussa.

Mikään esimerkkityönkulku ei vaadi mallisalaisuutta. Valvomattomiin pilvitesteihin käytä federoitua työkuormien identiteettiä, jossa on sopiva RBAC ja ympäristöasetukset; älä ota mukaan henkilökohtaista pääsytunnusta. Pidä offline-testit erillään opt-in laskutettavista live-testeistä.

## Viralliset API-viitteet

| Kohde | Tarkistettu viite |
|---|---|
| OpenAI SDK:n siirtymä, Python- ja JavaScript-paketit | [Siirtymäopas](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Päätepiste, versiointi, tokenin laajuus ja RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi-käyttöönottonimet ja resource-v1 kulutus | [Mallien käyttöönotto Azure CLI:llä tai Bicepillä](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Nykyinen pilvitarjonnan elinkaari | [Mallin eläkkeellejättöaikataulu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` ja JavaScript-asiakas | [Tuetut kielet](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` asennus, mallin lataus, tunnisteet ja paikallinen API | [CLI-viite](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python-asiakastehdas ja kohdistetut tarkistukset | [Toteutus](../../../code/foundry_client.py), [testit](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->