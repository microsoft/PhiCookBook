# Perkeltų Phi pavyzdžių paleidimas su Microsoft Foundry

Šie pavyzdžiai pagal numatytuosius nustatymus naudoja OpenAI SDK su Microsoft Foundry Models arba Microsoft Foundry Local jūsų įrenginyje. Anksčiau šiame pavyzdžių rinkinyje buvo naudojama GitHub Models, kurios veikla baigta 2026 m. liepą.

## Debesijos išvadų generavimo sąranka

1. Naudokite Azure prenumeratą ir sukurkite išteklių bei projektą [Microsoft Foundry](https://ai.azure.com). Pagal [Foundry Models diegimo instrukcijas](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) įdiekite pokalbių modelį. Vaizdų pavyzdžiams taip pat įdiekite vaizdus apdorojantį modelį.
2. Paprašykite ištekliaus administratoriaus suteikti jūsų tapatybei **Cognitive Services OpenAI User** prieigą prie ištekliaus OpenAI v1 galiniam taškui, kaip aprašyta [v1 būtinose sąlygose](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). Vien prieigos prie projekto išteklių lygmens išvadoms generuoti nepakanka.
3. Įdiekite [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) ir prisijunkite naudodami `az login`. Pasirinkite prenumeratą, kurioje yra jūsų išteklius, naudodami `az account set --subscription <subscription-id>`.
4. Iš diegimo informacijos nukopijuokite su OpenAI suderinamą ištekliaus galinį tašką. Naudokite `https://<resource>.openai.azure.com/openai/v1/` arba `https://<resource>.services.ai.azure.com/openai/v1/`, o ne projekto URL ar senąjį išvadų generavimo galinį tašką.
5. Terminale, kuriame paleisite užrašinės serverį arba VS Code, nustatykite šiuos kintamuosius. Vietoj pakaitinių reikšmių įrašykite savo ištekliaus ir diegimų pavadinimus.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

Bash aplinkoje tiems patiems kintamiesiems naudokite `export NAME="value"`. Pagalbinės funkcijos naudoja `DefaultAzureCredential` ir atnaujinamą atpažinimo ženklų teikėją su `https://ai.azure.com/.default`. [v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) versija įtraukta į URL, todėl datuoto `api-version` užklausos parametro nereikia.

Jei jūsų aplinkai reikia rakto, aiškiai nustatykite `FOUNDRY_AUTH=api-key` ir pateikite `FOUNDRY_API_KEY` proceso aplinkoje arba slaptųjų duomenų saugykloje. Esamas raktas niekada automatiškai nepakeičia Entra ID. Nedėkite raktų į VS Code nustatymus, užrašines, išvesties langelius ar versijų kontrolę. [Aplinkos šablone](../../../code/.env.sample) yra tik pakaitinės reikšmės; Python nuskaito proceso kintamuosius ir automatiškai neskaito `.env` failų.

## Lygiaverčio modelio pasirinkimas

Diegimų pavadinimus pasirenkate patys; tai nėra katalogo ID. Prieinamumas ir diegimo tipai skiriasi pagal regioną. Prieš paleisdami pavyzdį patikrinkite, ar jūsų pasirinktas diegimas teikia v1 Chat Completions API.

| Ankstesnis modelis | Konfigūruotinas debesijos diegimas | Vietinis pasirinkimas |
|---|---|---|
| `Phi-3.5-mini-instruct` | Įdiegtas `Phi-4-mini-instruct` arba palaikomas jam lygiavertis teksto pokalbių modelis | `phi-4-mini` alternatyvusis vardas |
| `Phi-3.5-vision-instruct` | Įdiegtas `Phi-4-multimodal-instruct` arba palaikomas jam lygiavertis vaizdų įvesties modelis | Aiškiai sukonfigūruotas vaizdų modelis, pavyzdžiui, `qwen3.5-9b`, jei kataloge nurodytas vaizdų palaikymas |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Įdiegtas atitinkamas samprotavimo modelis | Katalogo samprotavimo modelis; `phi-4-mini` yra tik instrukcijų vykdymo atskaitos modelis, o ne lygiavertis samprotavimo pakaitalas |

[Microsoft modelių kataloge](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) aprašytos Phi įvesties galimybės. Vien tekstą apdorojantys modeliai negali pakeisti vaizdų modelių. Copilot pavyzdyje nėra funkcijų iškvietimo įrankių: `/gen` ir `/image` siunčia pokalbių užklausas, o `/help` toliau naudoja VS Code Copilot kalbos modelio API.

> [!IMPORTANT]
> Prieš parengdami praktinį seminarą patikrinkite [modelių naudojimo pabaigos tvarkaraštį](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community). 2026 m. gruodžio 4 d. duomenimis, nurodytų debesijos Phi-4 pasiūlymų naudojimo pabaiga numatyta 2027 m. sausio 17 d. Šie atitikmenys aprašo dabartines galimybes, o ne neribotą prieinamumą. Siūlomas Managed Compute pakaitalas nėra tiesiogiai šiai kūrimo funkcijai tinkantis ištekliaus v1 galinis taškas. Pasirinkite prieinamą suderinamą debesijos diegimą arba naudokite Foundry Local ir prieš seminarą dar kartą patikrinkite modelių galimybes.

## Vietinio išvadų generavimo sąranka

Vadovaukitės [Foundry Local CLI dokumentacija](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). Windows aplinkoje įdiekite naudodami `winget install Microsoft.FoundryLocal`, tada iš naujo atverkite terminalą. macOS Apple Silicon aplinkoje naudokite `brew tap microsoft/foundrylocal`, po to `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Arba `foundry run phi-4-mini` atsisiunčia ir paleidžia interaktyvų pokalbį. Dabartinė CLI serverio išvadoms naudoja `foundry model load`; komandos `foundry model run` nėra. Nukopijuokite viešąjį API URL ir visą įkelto modelio ID, įskaitant bet kurią versijos priesagą, užuot perdavę OpenAI SDK alternatyvųjį vardą.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Galinis taškas turi naudoti vietinio grįžtamojo ryšio HTTP adresą. Vietinės užklausos naudoja fiktyvų SDK raktą ir niekada nesiunčia debesijos prisijungimo duomenų bei tyliai nepersijungia į debesiją. Vietiniam modelio išvadų generavimui Azure prenumeratos nereikia.

Prieš naudodami `/image` arba vaizdų užrašinę, patikrinkite `foundry model info qwen3.5-9b`. Jei kataloge nurodytas vaizdų palaikymas ir jūsų įranga gali įkelti modelį, paleiskite `foundry model load qwen3.5-9b` ir nustatykite `FOUNDRY_LOCAL_VISION_MODEL` į visą įkelto modelio ID. Be šio kintamojo vaizdų užklausos baigiamos konfigūracijos klaida. Tik tekstui skirtas Phi modelis neatstoja vaizdų supratimo modelio.

### Aparatinė įranga

Naudokite palaikomą Windows x64/Arm64 arba macOS Apple Silicon įrenginį. Suderinamam CPU variantui specialios GPU ar NPU nereikia; žr. [Foundry Local būtinas sąlygas](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Šiam seminarui numatykite **16 GB sisteminės RAM** ir pakankamai laisvos vietos pasirinktam modeliui bei vykdymo aplinkai. Tai pavyzdžio rekomendacija, o ne gamintojo patvirtintas minimumas. Patikrintame kataloge Phi-4-mini CPU atsisiuntimas yra apie 4,8 GB, o Qwen3.5-9B CUDA – apie 7 GB. Mažesniam tik tekstui skirtam bandomajam patikrinimui `qwen2.5-0.5b-instruct-generic-cpu:4` variantas užima apie 822 MB ir nereikalauja GPU tvarkyklių; jis nėra Phi ar lygiavertės samprotavimo kokybės modelis. Atsisiuntimo dydis nėra didžiausias RAM ar VRAM poreikis: konteksto ilgis, vaizdų įvestys ir vykdymo teikėjas didina sąnaudas. Oficialiuose puslapiuose nenurodytas universalus kiekvieno modelio minimumas; patikrinkite `foundry model info <alias>` ir išbandykite įkėlimą tikslinėje aparatinėje įrangoje.

Qwen3.5-9B CUDA variantas buvo įkeltas tikrinimo kompiuteryje, tačiau išvadų generavimas nepavyko dėl cuDNN Flash Attention klaidos. Mažesnis, maždaug 1 GB `qwen3.5-0.8b-generic-cpu:3` variantas grąžino tekstą, tačiau nurodė, kad vaizdas nepateiktas, tiek naudojant įterptinius vaizdo duomenis, tiek plėtinio vaizdo URL užklausą. Nė vienas vaizdų būdas neveikė įdiegtoje Foundry Local vykdymo aplinkoje. Kol nepatikrinote vietinio vaizdų supratimo tikslinėje vykdymo aplinkoje, vaizdų demonstracijai naudokite patikrintą debesijoje įdiegtą vaizdus apdorojantį modelį. Sėkmingas modelio įkėlimas ar HTTP 200 atsakymas neįrodo vaizdų supratimo.

## Python užrašinių paleidimas

Saugyklos šakniniame aplanke sukurkite Python 3.12 arba naujesnės versijos virtualią aplinką, tada įdiekite fiksuotų versijų išvadų generavimo priklausomybes:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

macOS arba Linux aplinkoje aktyvinkite naudodami `source .venv/bin/activate`. Prieš paleisdami užrašinės serverį nustatykite teikėjo kintamuosius. Atverkite užrašinę šioje saugyklos kopijoje ir pasirinkite šios aplinkos branduolį. Kiekviena perkelta užrašinė suranda [foundry_client.py](../../../code/foundry_client.py) pagal savo dabartinį darbinį aplanką, kuris turi būti saugyklos kopijoje. Vykdykite langelius eilės tvarka. Prireikus papildomus fiksuotų versijų paketus įdiegia užrašinės sąrankos langelis.

Prieš vykdydami peržiūrėkite sugeneruotą kodą, ypač vaizdų demonstracijos `exec` langelį. Jis nevykdomas izoliuotoje aplinkoje.

Norėdami saugyklos šakniniame aplanke paleisti neprisijungus veikiančius kūrimo funkcijos ir RAG regresijos patikrinimus:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Šiuose patikrinimuose debesijos išvadų generavimas ir paieška imituojami. Jie neatstoja praktinio patikrinimo su veikiančiu diegimu ar indeksu.

## Codespaces ir nuolatinė integracija

Saugyklos devcontainer pateikia Python, bet ne visus plėtinių kūrimo įrankius. TypeScript pavyzdžiui pirmiausia įdiekite Node.js 22 LTS ir Azure CLI kūrimo aplinkoje. Prisijunkite naudodami `az login` Codespaces viduje ir sukonfigūruokite tuos pačius neslaptus galinio taško ir diegimo kintamuosius. Debesijos išvadų generavimas kainuoja Azure mokesčius; Codespaces nesuteikia nemokamo modelio išvadų generavimo.

Foundry Local veikia kompiuteryje, kuriame veikia plėtinys arba užrašinės branduolys, o ne naršyklės kompiuteryje. Nenukreipkite Codespace `localhost` į nešiojamajame kompiuteryje veikiantį modelį. Įrenginio naudojimo atvejui pasirinkite palaikomą vietinę operacinę sistemą.

Jokiai pavyzdžių eigai nereikia slaptojo modelio rakto. Automatiniams debesijos testams naudokite federuotą darbo krūvio tapatybę su tinkama RBAC ir aplinkos konfigūracija; neįtraukite asmeninio prieigos rakto. Atskirai vykdykite neprisijungus veikiančius testus ir pasirinktinius mokamus testus su veikiančia paslauga.

## Oficialios API nuorodos

| Elementas | Patikrinta nuoroda |
|---|---|
| Perėjimas prie OpenAI SDK, Python ir JavaScript paketai | [Perėjimo vadovas](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Galinis taškas, versijos, atpažinimo ženklo aprėptis ir RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi diegimų pavadinimai ir ištekliaus v1 naudojimas | [Modelių diegimas naudojant Azure CLI arba Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Dabartinių debesijos pasiūlymų gyvavimo ciklas | [Modelių naudojimo pabaigos tvarkaraštis](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` ir JavaScript klientas | [Palaikomos kalbos](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` diegimas, modelių įkėlimas, ID ir vietinė API | [CLI dokumentacija](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python kliento kūrimo funkcija ir tiksliniai patikrinimai | [Įgyvendinimas](../../../code/foundry_client.py), [testai](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->