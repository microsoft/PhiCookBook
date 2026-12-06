# Luo Visual Studio Code Copilot Chat -agentti Phillä ja Microsoft Foundrylla

Laajenna Copilot Chatia osallistujalla `@phicoding`, joka luo koodia luonnollisen kielen kehotteesta tai kaavion kuvasta. Käytä pilvipäättelyyn Microsoft Foundry Modelsia tai laitteessa tapahtuvaan päättelyyn Microsoft Foundry Localia.

Tämä esimerkki käytti aiemmin GitHub Modelsia, joka poistui käytöstä heinäkuussa 2026.

## Tutustu komentoihin

| Komento | Toiminta |
|---|---|
| `@phicoding /help` | Esittelee avustajan VS Code Copilotin kielimallirajapinnan kautta. Edellyttää Copilot-käyttöoikeutta. |
| `@phicoding /gen <prompt>` | Luo koodia määritetyllä tekstimallilla. |
| `@phicoding /image <url>` | Luo kaavion uudelleen tuottavaa koodia kuvamallin ja PNG- tai JPG-URL-osoitteen avulla. |

Osallistujan rekisteröinti, kehotteet ja generointiparametrit ovat edelleen tiedostossa [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). Komennot palauttavat luotua tekstiä eivätkä suoritettavia työkalukutsuja. Tarkista luotu koodi ennen suorittamista.

## Määritä mallit

Noudata [Foundryn asennus- ja mallien vastaavuusohjeita](../../../../code/README-foundry.md). Pilvikäyttö edellyttää Azure-tilausta, Foundry-resurssia ja projektia, yhteensopivia käyttöönotettuja teksti- ja kuvamalleja sekä **Cognitive Services OpenAI User**-oikeutta resurssiin OpenAI v1 -päätepistettä varten. Kirjaudu komennolla `az login`. Entra ID on oletusarvo; API-avain on erikseen valittava varavaihtoehto.

Aiempi malli `Phi-3.5-mini-instruct` vastaa käyttöönotettua tekstimallia, kuten `Phi-4-mini-instruct`. Aiempi `Phi-3.5-vision-instruct` vastaa kuvia käsittelevää mallia, kuten `Phi-4-multimodal-instruct`. Tarkista valitsemasi käyttöönoton alueellinen saatavuus ja v1-päätepisteen tuki; asetukseen annetaan käyttöönoton nimi, ei palveluntarjoajan etuliitteellä varustettua mallin tunnusta.

Paikallista käyttöä varten asenna Foundry Local ja tarkastele sen luetteloa. Aloita tekstissä mallilla `foundry model load phi-4-mini`. Valitse kuville malli, jonka kuvatuki on nimenomaisesti ilmoitettu, kuten saatavilla oleva `qwen3.5-9b`. Laitteisto- ja latausvaatimukset kuvataan yhteisissä asennusohjeissa; älä korvaa komennon `/image` kuvamallia pelkällä tekstimallilla.

## Suorita laajennus

1. Kloonaa tämä säilö ja avaa [laajennuksen kansio](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) Visual Studio Codessa.
2. Asenna Node.js 22 LTS ja npm. Suorita laajennuksen kansiossa `npm ci`.
3. Kopioi `.env.sample` tiedostoksi `.env`. Aseta `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` ja `FOUNDRY_VISION_DEPLOYMENT` tai valitse `MODEL_PROVIDER=foundry-local` ja määritä paikallinen päätepiste sekä ladattujen mallien täydelliset tunnukset.
4. Suorita `npm run compile` ja paina sitten **F5**. Avaa Extension Development Hostissa Copilot Chat ja kokeile yllä olevia kolmea komentoa.

[Esimerkin README](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) sisältää kaikki määritys- ja tarkistusvaiheet. Virheenkorjain lukee versionhallinnasta pois jätetyn tiedoston `.env`; salaisuuksia ei enää tallenneta VS Coden asetuksiin.

## Asiakkaan toiminta

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) on yhteinen palveluntarjoajan asiakastehdas. Pilvipäättelyssä se käyttää OpenAI SDK:ta ja `DefaultAzureCredential`-komponenttia sekä tunnusta päivittävää palveluntarjoajaa. Paikallinen päättely käyttää OpenAI-yhteensopivaa loopback-päätepistettä ilman pilven tunnistetietoja. Tehdas hylkää puuttuvat asetukset eikä vaihda palveluntarjoajaa huomaamatta.

Pilven v1-päätepiste päättyy arvoon `/openai/v1/`; päivättyä `api-version`-parametria ei tarvita. Katso [virallinen siirtymisopas](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) ja [v1-todennuksen viite](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Kokeile liittyviä Python-esimerkkejä:

- [Luo koodia kehotteesta](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Luo koodia kaavion kuvasta](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Näyttökuvat ja viitteet

Vanhan palveluntarjoajan näyttökuvat eivät enää vastaa asetuksia, joten niitä ei näytetä.

[NÄYTTÖKUVA TARVITAAN: Foundryn käyttöönoton päätepiste ja Entra-todennetun laajennuksen asetukset.]

[NÄYTTÖKUVA TARVITAAN: @phicoding /help ja /gen Extension Development Hostissa.]

[NÄYTTÖKUVA TARVITAAN: @phicoding /image käyttäen kuvia käsittelevää Foundry Local -mallia.]

- [Foundry Local CLI -viite](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Luo VS Code -laajennus](https://code.visualstudio.com/api/get-started/your-first-extension).
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->