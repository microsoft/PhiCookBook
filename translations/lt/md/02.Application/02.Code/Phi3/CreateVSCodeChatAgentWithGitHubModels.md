# Sukurkite Visual Studio Code Copilot Chat agentą su Phi ir Microsoft Foundry

Papildykite Copilot Chat dalyviu `@phicoding`, kuris generuoja kodą pagal natūralios kalbos užklausą arba diagramos vaizdą. Išvadoms debesijoje naudokite Microsoft Foundry Models, o įrenginyje – Microsoft Foundry Local.

Anksčiau šiame pavyzdyje buvo naudojama GitHub Models, kurios veikla baigta 2026 m. liepą.

## Susipažinkite su komandomis

| Komanda | Veiksmas |
|---|---|
| `@phicoding /help` | Pristato asistentą per VS Code Copilot kalbos modelio API. Reikia prieigos prie Copilot. |
| `@phicoding /gen <prompt>` | Generuoja kodą naudodama sukonfigūruotą teksto modelį. |
| `@phicoding /image <url>` | Generuoja diagramos atkūrimo kodą naudodama vaizdus apdorojantį modelį ir PNG arba JPG URL. |

Dalyvio registracija, užklausos ir generavimo parametrai lieka faile [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). Šios komandos grąžina sugeneruotą tekstą, o ne vykdomus įrankių iškvietimus. Prieš vykdydami sugeneruotą kodą jį peržiūrėkite.

## Modelių nustatymas

Vadovaukitės [Foundry sąrankos ir modelių susiejimo instrukcijomis](../../../../../../code/README-foundry.md). Debesijoje reikia Azure prenumeratos, Foundry ištekliaus ir projekto, suderinamų įdiegtų teksto ir vaizdų modelių bei **Cognitive Services OpenAI User** prieigos prie ištekliaus OpenAI v1 galiniam taškui. Prisijunkite naudodami `az login`. Pagal numatytuosius nustatymus naudojamas Entra ID; API raktas yra aiškiai pasirenkamas atsarginis būdas.

Ankstesnis `Phi-3.5-mini-instruct` modelis susiejamas su įdiegtu teksto modeliu, pavyzdžiui, `Phi-4-mini-instruct`. Ankstesnis `Phi-3.5-vision-instruct` susiejamas su įdiegtu vaizdus apdorojančiu modeliu, pavyzdžiui, `Phi-4-multimodal-instruct`. Patikrinkite pasirinkto diegimo prieinamumą regione ir v1 galinio taško palaikymą; konfigūracijoje nurodykite savo diegimo pavadinimą, o ne modelio ID su teikėjo priešdėliu.

Norėdami naudoti vietoje, įdiekite Foundry Local ir peržiūrėkite jo katalogą. Tekstui pradėkite nuo `foundry model load phi-4-mini`. Vaizdams pasirinkite modelį, kurio apraše aiškiai nurodytas vaizdų palaikymas, pavyzdžiui, `qwen3.5-9b`, jei jis prieinamas. Aparatinės įrangos ir atsisiuntimo reikalavimai pateikti bendrame sąrankos vadove; nenaudokite vien tekstui skirto modelio komandai `/image`.

## Plėtinio paleidimas

1. Klonuokite šią saugyklą ir Visual Studio Code atverkite [plėtinio aplanką](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/).
2. Įdiekite Node.js 22 LTS ir npm. Plėtinio aplanke paleiskite `npm ci`.
3. Nukopijuokite `.env.sample` į `.env`. Nustatykite `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` ir `FOUNDRY_VISION_DEPLOYMENT` arba pasirinkite `MODEL_PROVIDER=foundry-local` ir sukonfigūruokite vietinį galinį tašką bei visus įkeltų modelių ID.
4. Paleiskite `npm run compile`, tada paspauskite **F5**. Extension Development Host lange atverkite Copilot Chat ir išbandykite tris pirmiau nurodytas komandas.

[Pavyzdžio README](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) pateikti visi konfigūravimo ir tikrinimo veiksmai. Derintuvas nuskaito į Git neįtraukiamą `.env`; slaptųjų duomenų VS Code nustatymuose nebesaugokite.

## Kaip veikia klientas

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) yra bendra teikėjo kūrimo funkcija. Debesijos išvadoms ji naudoja OpenAI SDK ir `DefaultAzureCredential` su atnaujinamu atpažinimo ženklų teikėju. Vietinės išvados naudoja su OpenAI suderinamą lokalaus grįžtamojo ryšio galinį tašką, be debesijos prisijungimo duomenų. Jei trūksta nustatymų, funkcija grąžina klaidą ir niekada tyliai nepersijungia tarp teikėjų.

Debesijos v1 galinis taškas baigiasi `/openai/v1/`; datuotas `api-version` parametras nereikalingas. Žr. [oficialų perėjimo vadovą](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) ir [v1 autentifikavimo dokumentaciją](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Išbandykite susijusius Python pavyzdžius:

- [Generuokite kodą pagal užklausą](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Generuokite kodą pagal diagramos vaizdą](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Ekrano kopijos ir nuorodos

Ankstesnio teikėjo ekrano kopijos nebeatitinka sąrankos, todėl čia nerodomos.

[REIKIA EKRANO KOPIJOS: Foundry diegimo galinis taškas ir plėtinio konfigūracija su Entra autentifikavimu.]

[REIKIA EKRANO KOPIJOS: @phicoding /help ir /gen Extension Development Host lange.]

[REIKIA EKRANO KOPIJOS: @phicoding /image naudojant vaizdus apdorojantį Foundry Local modelį.]

- [Foundry Local CLI dokumentacija](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [VS Code plėtinio kūrimas](https://code.visualstudio.com/api/get-started/your-first-extension).
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->