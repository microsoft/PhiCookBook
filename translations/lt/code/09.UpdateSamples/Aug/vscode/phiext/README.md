# Phi programavimo asistentas, skirtas Visual Studio Code

Sukurkite Copilot Chat dalyvį, kuris generuoja kodą iš teksto arba diagramos vaizdo. Numatytasis teikėjas yra Microsoft Foundry Models; pasirinktinai įrenginyje galima naudoti Microsoft Foundry Local.

Anksčiau šiame pavyzdyje buvo naudojama GitHub Models, kurios veikla baigta 2026 m. liepą.

## Būtinos sąlygos

Įdiekite Node.js 22 LTS, npm ir Visual Studio Code 1.102 arba naujesnę versiją ir turėkite prieigą prie GitHub Copilot Chat. Fiksuotų versijų SDK reikia Node.js 22, taip pat ir plėtinio pagrindiniame procese. Komanda `/help` naudoja Copilot modelį, o `/gen` ir `/image` – pasirinktą Foundry teikėją.

Debesijos išvadoms reikia Azure prenumeratos, Foundry ištekliaus ir projekto, suderinamų įdiegtų teksto ir vaizdų modelių, Azure CLI ir **Cognitive Services OpenAI User** prieigos prie ištekliaus. Diegimo, RBAC, Entra ID autentifikavimo, modelių susiejimo, vietinio diegimo, aparatinės įrangos ir Codespaces instrukcijas rasite [bendrame Foundry sąrankos vadove](../../../../../../../code/README-foundry.md).

## Konfigūravimas ir paleidimas

1. Terminale atverkite šį aplanką savo saugyklos kopijoje:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Faile `.env` įrašykite savo ištekliaus galinį tašką ir diegimų pavadinimus. Palikite `MODEL_PROVIDER=foundry` ir `FOUNDRY_AUTH=entra`. Šioje aplinkoje prisijunkite naudodami `az login`. Derintuvas nuskaito `.env`; raktai VS Code nustatymuose nesaugomi. V1 galiniam taškui nereikia datuoto API versijos nustatymo.
3. Atverkite šį aplanką programoje VS Code. Paleiskite `npm run compile`, tada paspauskite **F5**, kad paleistumėte Extension Development Host.
4. Naujame lange atverkite Copilot Chat ir išbandykite `@phicoding /help`, `@phicoding /gen Write a Python sorting function` ir `@phicoding /image https://YOUR-HOST/chart.png`. Naudokite pasiekiamą PNG arba JPG URL su nekonfidencialiais pavyzdiniais duomenimis.

Tik kai būtinas autentifikavimas raktu, aiškiai nustatykite `FOUNDRY_AUTH=api-key` ir `FOUNDRY_API_KEY` į Git neįtraukiamame faile `.env`. Niekada neįtraukite šio failo į įsipareigojimą.

## Naudokite Foundry Local

Įdiekite CLI ir peržiūrėkite katalogą, kaip aprašyta [vietinės sąrankos vadove](../../../../../../../code/README-foundry.md#set-up-local-inference). Paleiskite `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` ir `foundry model list --loaded --verbose`. Atnaujinkite `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Pakeiskite `PORT` ir modelio ID CLI išvesties reikšmėmis, tada paleiskite Extension Development Host iš naujo. Phi-4-mini skirtas tik tekstui. Komandai `/image` įkelkite modelį, kurio `foundry model info` išvestis patvirtina vaizdų palaikymą, pavyzdžiui, `qwen3.5-9b`, jei prieinamas, ir nustatykite `FOUNDRY_LOCAL_VISION_MODEL` į visą jo įkelto modelio ID. Jei ši reikšmė nenustatyta, komanda praneša apie trūkstamą konfigūraciją ir nesiunčia vaizdų teksto modeliui ar į debesiją.

## Pavyzdžio tikrinimas

```powershell
npm run test:unit
npm run lint
npm run package
```

Vienetų testai tikrina kūrimo funkciją ir visus tris komandų apdorojimo komponentus naudodami imitacinį vietinį HTTP galinį tašką ir imitacinę VS Code API. Jie neįrodo tikro modelio išvadų generavimo ar tikros Copilot sesijos veikimo. Rankiniu būdu paleiskite visas tris pirmiau nurodytas komandas su savo įdiegtais ir vietiniais modeliais ir patikrinkite sugeneruotą išvestį. `/gen` ir `/image` grąžina kodą; jos nevykdo sugeneruotų funkcijų.

[REIKIA EKRANO KOPIJOS: Foundry konfigūracija su Entra autentifikavimu ir /gen išvestis.]

[REIKIA EKRANO KOPIJOS: Foundry Local vaizdų modelio konfigūracija ir /image išvestis.]

## Įgyvendinimas ir nuorodos

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) lieka komandos ir užklausos. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) centralizuotai tvarko teikėjo pasirinkimą, prisijungimo duomenis ir modelių pavadinimus. Senieji atpažinimo ženklų nustatymai pašalinti.

Žr. [perėjimo prie OpenAI SDK vadovą](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [v1 autentifikavimo dokumentaciją](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [Foundry Local CLI dokumentaciją](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) ir [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->