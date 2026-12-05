# Phi-koodiavustaja Visual Studio Codeen

Luo Copilot Chat -osallistuja, joka generoi koodia tekstistä tai kaavio kuvasta. Microsoft Foundry Models on oletustoimittaja; Microsoft Foundry Local on valinnainen laitteella suoritettava toimittaja.

Tämä esimerkki käytti aiemmin GitHub Modelsia, joka poistettiin käytöstä heinäkuussa 2026.

## Vaatimukset

Asenna Node.js 22 LTS, npm ja Visual Studio Code 1.102 tai uudempi, jossa on GitHub Copilot Chat -käyttöoikeus. Kiinnitetyt SDK:t vaativat Node.js 22:n, mukaan lukien laajennuksen isännässä. `/help`-komento käyttää Copilot-mallia; `/gen` ja `/image` -komennot käyttävät valittua Foundry-toimittajaa.

Pilvipäätelmä varten tarvitset Azure-tilauksen, Foundry-resurssin ja projektin, yhteensopivat teksti- ja näkömallien käyttöönotot, Azure CLI:n sekä **Cognitive Services OpenAI User** -käyttöoikeuden resurssilla. Noudata [jaettua Foundry-asennusta](../../../../README-foundry.md) käyttöönottoon, RBAC:iin, Entra ID -todennukseen, mallikartoituksiin, paikalliseen asennukseen, laitteistoon ja Codespaces-ohjeisiin.

## Määritä ja suorita

1. Avaa terminaalissa tämä kansio varastostasi:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Muokkaa `.env` omilla resurssin päätepisteilläsi ja käyttöönoton nimillä. Säilytä `MODEL_PROVIDER=foundry` ja `FOUNDRY_AUTH=entra`. Kirjaudu sisään `az login` tässä ympäristössä. Virheenetsijä lukee `.env`; avaimet eivät tallennu VS Code -asetuksiin. v1-päätepiste ei vaadi päivämääräistettyä API-versioasetusta.
3. Avaa tämä kansio VS Codessa. Suorita `npm run compile`, ja paina sitten **F5** käynnistääksesi laajennuksen kehityskäyttäjän.
4. Uudessa ikkunassa avaa Copilot Chat ja kokeile `@phicoding /help`, `@phicoding /gen Write a Python sorting function` ja `@phicoding /image https://YOUR-HOST/chart.png`. Käytä saavutettavissa olevaa PNG- tai JPG-URL:ia, joka sisältää ei-salaisia esimerkkitietoja.

Vain silloin, kun avaintodennus vaaditaan, aseta erikseen `FOUNDRY_AUTH=api-key` ja `FOUNDRY_API_KEY` ignored `.env` -tiedostossasi. Älä koskaan tallenna tiedostoa versionhallintaan.

## Käytä Foundry Localia

Asenna CLI ja tarkastele luetteloa kuvauksen mukaisesti [paikallisessa asennuksessa](../../../../README-foundry.md#set-up-local-inference). Suorita `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` ja `foundry model list --loaded --verbose`. Päivitä `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Korvaa `PORT` ja mallin tunnus CLI:n tulosteella, käynnistä sitten Extension Development Host uudelleen. Phi-4-mini on vain tekstiä varten. `/image` varten lataa malli, jonka `foundry model info` tuloste vahvistaa näkötuen, esimerkiksi `qwen3.5-9b`, jos saatavilla, ja aseta `FOUNDRY_LOCAL_VISION_MODEL` sen kokonaiseksi ladatuksi tunnukseksi. Ilman sitä komento raportoi puuttuvasta konfiguraatiosta lähettämisen sijaan kuvia tekstimallille tai pilveen.

## Tarkista esimerkki

```powershell
npm run test:unit
npm run lint
npm run package
```

Yksikkötestit harjoittavat tehdasta ja kaikkia kolmea komentokäsittelijää paikallisen HTTP-päätepisteen ja VS Code -API:n mallien kanssa. Ne eivät osoita oikeaa mallin päättelyä tai todellista Copilot-istuntoa. Suorita manuaalisesti kaikki kolme yllä olevaa komentoa omaan käyttöönottoosi ja paikallisiin malleihin tarkistaaksesi generoidun tulosteen. `/gen` ja `/image` palauttavat koodin; ne eivät suoriteta generoituna funktiona.

[KUVAKAAPPAA TARVITAAN: Entra-todennettu Foundry-konfiguraatio ja /gen-tuloste.]

[KUVAKAAPPAA TARVITAAN: Foundry Local -näkömallin konfiguraatio ja /image-tuloste.]

## Toteutus ja viitteet

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) säilyttää komennot ja kehotteet. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) keskittää toimittajan valinnan, tunnistautumiset ja mallin nimet. Vanha token-asetus on poistettu.

Katso [OpenAI SDK:n migrointiohje](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [v1-todennuksen viite](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [Foundry Local CLI -viite](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) ja [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->