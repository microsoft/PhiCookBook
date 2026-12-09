# Kør de migrerede Phi-eksempler med Microsoft Foundry

Disse eksempler bruger som standard OpenAI SDK med Microsoft Foundry Models eller Microsoft Foundry Local på din enhed. Denne eksempelsamling brugte tidligere GitHub Models, som blev udfaset i juli 2026.

## Opsæt cloud inference

1. Brug et Azure-abonnement og opret en ressource og projekt i [Microsoft Foundry](https://ai.azure.com). Følg [Deploy Foundry Models](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) for at implementere en chat-model. Implementer også en billedkapabel model til vision-eksemplerne.
2. Bed din ressourceadministrator om at give din identitet **Cognitive Services OpenAI User** på ressourcen for OpenAI v1-endpointet, som beskrevet i [v1-forudsætningerne](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). Projektadgang alene er ikke tilstrækkelig til inference på ressourceniveau.
3. Installer [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) og log ind med `az login`. Vælg abonnementet med din ressource med `az account set --subscription <subscription-id>`.
4. Kopiér ressourcens OpenAI-kompatible endpoint fra dens implementeringsdetaljer. Brug `https://<resource>.openai.azure.com/openai/v1/` eller `https://<resource>.services.ai.azure.com/openai/v1/`, ikke en projekt-URL eller et ældre inference-endpoint.
5. I terminalen, der starter din notebook-server eller VS Code, skal du sætte følgende variabler. Udskift pladsholderne med dine ressourcer og implementeringsnavne.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

I bash bruger du `export NAME="value"` for de samme variabler. Hjælperne bruger `DefaultAzureCredential` og en opfriskende token-udbyder med `https://ai.azure.com/.default`. [v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) indlejrer sin version i URL’en: ingen dateret `api-version`-forespørgselsparameter er påkrævet.

Hvis dit miljø kræver en nøgle, skal du eksplicit sætte `FOUNDRY_AUTH=api-key` og levere `FOUNDRY_API_KEY` via procesmiljø eller en hemmelig lager. En angivet nøgle overskriver aldrig Entra ID automatisk. Sæt ikke nøgler i VS Code-indstillinger, notebooks, outputceller eller versionskontrol. [Miljøskabelonen](../../../code/.env.sample) indeholder kun pladsholdere; Python læser procesvariabler, ikke `.env`-filer automatisk.

## Vælg den tilsvarende model

Implementeringsnavne er navne, du vælger, ikke katalog-ID’er. Tilgængelighed og implementeringstyper varierer efter region; bekræft, at din valgte implementering eksponerer v1 Chat Completions API'en, før du kører et eksempel.

| Tidligere model | Cloud-implementering til konfiguration | Lokal mulighed |
|---|---|---|
| `Phi-3.5-mini-instruct` | En implementering af `Phi-4-mini-instruct`, eller en understøttet tekst-chat ækvivalent | `phi-4-mini`-alias |
| `Phi-3.5-vision-instruct` | En implementering af `Phi-4-multimodal-instruct`, eller en understøttet billed-input-ækvivalent | En eksplicit konfigureret vision-model, såsom `qwen3.5-9b` hvis den er opført med visionsunderstøttelse |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | En implementering af den tilsvarende ræsonneringsmodel | En katalog-ræsonneringsmodel; `phi-4-mini` er kun en instruktions-baseline, ikke en ræsonneringsækvivalent erstatning |

Katalogen over [Microsoft-modeller](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) dokumenterer Phi’s inputfunktioner. Tekst-only modeller kan ikke erstatte vision-modeller. Copilot-eksemplet har ingen funktion-kaldende værktøjer: `/gen` og `/image` sender chatforespørgsler, mens `/help` fortsat bruger VS Code Copilot sprogsmodel-API'en.

> [!IMPORTANT]
> Tjek [model udfasningsplanen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) før du provisionerer en workshop. Som kontrolleret den 4. december 2026, er de listede Phi-4 cloud-tilbud planlagt til udfasning den 17. januar 2027. Disse kortlægninger beskriver aktuelle kapaciteter, ikke ubegrænset tilgængelighed. Den foreslåede Managed Compute-erstatning er ikke en drop-in resource-v1 endpoint for denne fabrik. Vælg en tilgængelig, kompatibel cloud-udrulning eller brug Foundry Local, og valider modelkapaciteterne igen før workshoppen.

## Opsæt lokal inferens

Følg [Foundry Local CLI-referencen](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). På Windows installeres med `winget install Microsoft.FoundryLocal`, og genåbn derefter din terminal. På macOS Apple Silicon bruges `brew tap microsoft/foundrylocal` efterfulgt af `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Alternativt downloader og starter `foundry run phi-4-mini` en interaktiv chat. Den nuværende CLI bruger `foundry model load` til serverinferens; der findes ikke nogen `foundry model run`-kommando. Kopiér den offentlige API-URL og den fulde indlæste model-ID, inklusive eventuelle versionssuffixer, i stedet for at sende aliaset til OpenAI SDK'en.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Endepunktet skal være loopback HTTP. Lokale forespørgsler bruger en dummy SDK-nøgle og sender aldrig cloud-legitimationsoplysninger eller falder tavst tilbage til skyen. Der kræves ikke noget Azure-abonnement til lokal modelinference.

For `/image` eller en vision-notesbog, undersøg først `foundry model info qwen3.5-9b`. Hvis kataloget rapporterer visionsupport, og dit hardware kan indlæse det, kør `foundry model load qwen3.5-9b` og indstil `FOUNDRY_LOCAL_VISION_MODEL` til dets fulde indlæste ID. Uden denne variabel mislykkes billedforespørgsler med en konfigurationsfejl. En tekstbaseret Phi-model er ikke en erstatning for billedforståelse.

### Hardware

Brug en understøttet Windows x64/Arm64 eller macOS Apple Silicon-enhed. En kompatibel CPU-variant kræver ikke en dedikeret GPU eller NPU; se [Foundry Local forudsætninger](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Til denne workshop, planlæg for **16 GB system-RAM** og tilstrækkelig ledig disk til den valgte model og runtime. Dette er en eksempelanbefaling, ikke et producent-certificeret minimum. Det gennemgåede katalog angiver et Phi-4-mini CPU download på omkring 4,8 GB og et Qwen3.5-9B CUDA download på omkring 7 GB. Til en mindre tekstbaseret røgtest er `qwen2.5-0.5b-instruct-generic-cpu:4` varianten på ca. 822 MB og undgår GPU-driver-afhængigheder; det er ikke en Phi- eller ræsonneringskvalitetsækvivalent. Downloadstørrelse er ikke peak RAM eller VRAM: kontekstens længde, billedinput og eksekveringsudbyder lægger overhead til. De officielle sider angiver ikke et universelt minimum pr. model; undersøg `foundry model info <alias>` og verificer en indlæsning på mål-hardware.

Qwen3.5-9B CUDA-varianten blev indlæst på valideringsmaskinen, men inferens fejlede med en cuDNN Flash Attention-fejl. Et mindre, cirka 1 GB `qwen3.5-0.8b-generic-cpu:3` alternativ returnerede tekst, men sagde, at der ikke var leveret noget billede, med både inline billeddata og udvidelsens image-URL-forespørgsel. Ingen af vision-stierne bestod på den installerede Foundry Local runtime. Brug en verificeret cloud-udrulning med billedunderstøttelse til vision-gennemgangen, indtil du validerer lokal billedforståelse på din mål-runtime. En succesfuld modelindlæsning eller HTTP 200-respons er ikke bevis på billedforståelse.

## Kør Python-notebookene

Fra depotets rod, opret et Python 3.12 eller nyere virtuelt miljø, og installer derefter de fastlåste inferensafhængigheder:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

På macOS eller Linux aktiveres det med `source .venv/bin/activate`. Indstil leverandørvariablerne, før du starter notebook-serveren. Åbn notebooken fra denne checkout og vælg dette miljøs kernel. Hver migreret notebook lokaliserer [foundry_client.py](../../../code/foundry_client.py) fra dens aktuelle arbejdskatalog, som skal være inde i checkouten. Kør cellerne i rækkefølge. Yderligere fastlåste pakker installeres af notebookens opsætningscelle efter behov.

Gennemgå genereret kode, før du udfører den, især vision-demonstrationens `exec` celle. Den er ikke sandboxed.

For at køre offline-factory og RAG regression checks fra depotets rod:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Disse checks bruger mocks til cloud inferens og søgning. De erstatter ikke en live-udrulning eller indeks-gennemgang.

## Codespaces og kontinuerlig integration

Depotets devcontainer leverer Python, ikke alle værktøjer til udvidelsesudvikling. For TypeScript-eksemplet, installer Node.js 22 LTS og Azure CLI i udviklingsmiljøet først. Log ind med `az login` inde i Codespaces, og konfigurer de samme ikke-hemmelige endpoint- og udrulningsvariabler. Cloud inferens medfører Azure-gebyrer; Codespaces tilbyder ikke gratis modelinferens.

Foundry Local kører på maskinen, der hoster udvidelsen eller notebook-kernen, ikke på din browsers computer. Peg ikke en Codespaces’ `localhost` mod en model, der kører på din bærbare. Brug et understøttet lokalt OS til on-device-stien.

Ingen eksempel-arbejdsgang kræver en modelhemmelighed. Til ubemannet cloud-tests, brug en federeret workload-identity med passende RBAC og miljøkonfiguration; indfør ikke en personlig adgangstoken. Hold offline tests adskilt fra frivillige betalbare live tests.

## Officielle API-referencer

| Emne | Reference bekræftet |
|---|---|
| OpenAI SDK-migration, Python og JavaScript-pakker | [Migreringsguide](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Endpoint, versionering, tokenscope og RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi-udrulningsnavne og resource-v1 forbrug | [Udrul modeller med Azure CLI eller Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Aktuel cloud-tilbuds livscyklus | [Model pensioneringsplan](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` og JavaScript-klient | [Understøttede sprog](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` installation, modelindlæsning, IDs og lokal API | [CLI reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python-klientfabrik og fokuserede kontroller | [Implementering](../../../code/foundry_client.py), [tests](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->