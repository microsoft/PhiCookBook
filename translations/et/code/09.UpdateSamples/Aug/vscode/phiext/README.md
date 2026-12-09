# Phi koodiassistent keskkonnale Visual Studio Code

Loo Copilot Chat osaline, mis genereerib teksti või diagrammipildi põhjal koodi. Vaikepakkuja on Microsoft Foundry Models; valikuline seadmesisene pakkuja on Microsoft Foundry Local.

See näide kasutas varem teenust GitHub Models, mille kasutus lõpetati 2026. aasta juulis.

## Eeltingimused

Installi Node.js 22 LTS, npm ja Visual Studio Code 1.102 või uuem versioon ning veendu, et sul on juurdepääs teenusele GitHub Copilot Chat. Kindlatele versioonidele fikseeritud SDK-d nõuavad Node.js 22, sealhulgas laienduse hostis. Käsk `/help` kasutab Copiloti mudelit; käsud `/gen` ja `/image` kasutavad sinu valitud Foundry pakkujat.

Pilves järelduste tegemiseks on vaja Azure'i tellimust, Foundry ressurssi ja projekti, ühilduvaid teksti- ja pildimudeli juurutusi, Azure CLI ning ressursi **Cognitive Services OpenAI User** juurdepääsu. Juurutamise, RBAC, Entra ID autentimise, mudelivastenduste, kohaliku installimise, riistvara ja Codespaces juhised leiad [ühisest Foundry seadistusjuhendist](../../../../README-foundry.md).

## Seadistamine ja käivitamine

1. Ava terminalis oma hoidla töökoopiast see kaust:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Muuda failis `.env` oma ressursi lõpp-punkti ja juurutuste nimesid. Säilita `MODEL_PROVIDER=foundry` ja `FOUNDRY_AUTH=entra`. Logi selles keskkonnas sisse käsuga `az login`. Silur loeb faili `.env`; võtmeid ei salvestata VS Code sätetesse. V1 lõpp-punkt ei vaja kuupäevaga API versiooni sätet.
3. Ava see kaust rakenduses VS Code. Käivita `npm run compile` ja seejärel vajuta **F5**, et käivitada Extension Development Host.
4. Ava uues aknas Copilot Chat ja proovi käske `@phicoding /help`, `@phicoding /gen Write a Python sorting function` ja `@phicoding /image https://YOUR-HOST/chart.png`. Kasuta juurdepääsetavat PNG- või JPG-pildi URL-i, mis sisaldab mittetundlikke näidisandmeid.

Kui võtmega autentimine on vajalik, määra `FOUNDRY_AUTH=api-key` ja `FOUNDRY_API_KEY` selgesõnaliselt oma ignoreeritavas failis `.env`. Ära seda faili kunagi hoidlasse commiti.

## Kasuta Foundry Local

Installi CLI ja uuri kataloogi, nagu on kirjeldatud [kohalikus seadistusjuhendis](../../../../README-foundry.md#set-up-local-inference). Käivita `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` ja `foundry model list --loaded --verbose`. Uuenda `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Asenda `PORT` ja mudeli ID CLI väljundist saadud väärtustega ning taaskäivita Extension Development Host. Phi-4-mini toetab ainult teksti. Käsu `/image` jaoks laadi mudel, mille `foundry model info` väljund kinnitab pilditöötluse tuge, näiteks `qwen3.5-9b`, kui see on saadaval, ning määra `FOUNDRY_LOCAL_VISION_MODEL` väärtuseks selle laaditud mudeli täielik ID. Ilma selleta teatab käsk puuduvast konfiguratsioonist ega saada pilte tekstimudelile ega pilve.

## Näite kontrollimine

```powershell
npm run test:unit
npm run lint
npm run package
```

Ühiktestid kontrollivad tehast ja kõigi kolme käsu töötlejaid kohaliku HTTP lõpp-punkti ja VS Code API imitatsioonidega. Need ei tõenda tegelikku mudeliga järelduste tegemist ega päris Copiloti seanssi. Genereeritud väljundi kontrollimiseks käivita kõik kolm eespool toodud käsku käsitsi oma juurutuste ja kohalike mudelite vastu. `/gen` ja `/image` tagastavad koodi; need ei käivita genereeritud funktsioone.

[VAJALIK KUVATÕMMIS: Entra abil autenditud Foundry konfiguratsioon ja /gen väljund.]

[VAJALIK KUVATÕMMIS: Foundry Local pildimudeli konfiguratsioon ja /image väljund.]

## Teostus ja viited

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) sisaldab endiselt käske ja viipasid. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) koondab pakkuja valiku, identimisteabe ja mudelinimed. Vanad luba puudutavad sätted on eemaldatud.

Vaata [OpenAI SDK üleminekujuhendit](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [v1 autentimise teatmematerjali](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [Foundry Local CLI teatmematerjali](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) ja [VS Code'i vestluse API-t](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**: Tõlge on koostatud tehisintellekti abil. Erinevuste korral lähtuge ingliskeelsest originaalist.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->