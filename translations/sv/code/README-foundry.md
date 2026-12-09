# Kör de migrerade Phi-exemplen med Microsoft Foundry

Dessa exempel använder som standard OpenAI SDK med Microsoft Foundry Models, eller Microsoft Foundry Local på din enhet. Den här exempelsamlingen använde tidigare GitHub Models, som avvecklades i juli 2026.

## Konfigurera inferens i molnet

1. Använd en Azure-prenumeration och skapa en resurs och ett projekt i [Microsoft Foundry](https://ai.azure.com). Följ [Distribuera Foundry Models](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) för att distribuera en chattmodell. Distribuera även en modell med bildstöd för bildtolkningsexemplen.
2. Be resursadministratören att ge din identitet **Cognitive Services OpenAI User** på resursen för OpenAI v1-slutpunkten, enligt beskrivningen i [förutsättningarna för v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). Projektåtkomst räcker inte för inferens på resursnivå.
3. Installera [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) och logga in med `az login`. Välj prenumerationen som innehåller din resurs med `az account set --subscription <subscription-id>`.
4. Kopiera resursens OpenAI-kompatibla slutpunkt från distributionsinformationen. Använd `https://<resource>.openai.azure.com/openai/v1/` eller `https://<resource>.services.ai.azure.com/openai/v1/`, inte en projekt-URL eller en äldre inferensslutpunkt.
5. Ange följande variabler i terminalen som ska starta notebook-servern eller VS Code. Ersätt platshållarna med namnen på din resurs och dina distributioner.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

Använd `export NAME="value"` för samma variabler i bash. Hjälpfunktionerna använder `DefaultAzureCredential` och en tokenleverantör som förnyar token med `https://ai.azure.com/.default`. [v1-API:et](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) innehåller sin version i URL:en: ingen daterad frågeparameter `api-version` krävs.

Om din miljö kräver en nyckel anger du uttryckligen `FOUNDRY_AUTH=api-key` och tillhandahåller `FOUNDRY_API_KEY` via processmiljön eller ett lager för hemligheter. En befintlig nyckel åsidosätter aldrig Entra ID automatiskt. Lägg inte nycklar i VS Code-inställningar, notebook-filer, utdataceller eller versionshantering. [Miljömallen](../../../code/.env.sample) innehåller endast platshållare; Python läser processvariabler och läser inte `.env`-filer automatiskt.

## Välj motsvarande modell

Distributionsnamn är namn som du själv väljer, inte katalog-ID:n. Tillgänglighet och distributionstyper varierar mellan regioner. Kontrollera att den valda distributionen tillhandahåller v1 Chat Completions API innan du kör ett exempel.

| Tidigare modell | Molndistribution att konfigurera | Lokalt val |
|---|---|---|
| `Phi-3.5-mini-instruct` | En distribution av `Phi-4-mini-instruct` eller en motsvarande textbaserad chattmodell som stöds | Alias för `phi-4-mini` |
| `Phi-3.5-vision-instruct` | En distribution av `Phi-4-multimodal-instruct` eller en motsvarande modell med stöd för bildindata | En uttryckligen konfigurerad bildtolkningsmodell, till exempel `qwen3.5-9b` om den anges ha stöd för bildtolkning |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | En distribution av motsvarande resonemangsmodell | En resonemangsmodell från katalogen; `phi-4-mini` är endast en grundmodell av instruct-typ, inte en likvärdig ersättning för resonemang |

[Microsofts modellkatalog](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) dokumenterar vilka typer av indata Phi stöder. Modeller som endast hanterar text kan inte ersätta bildtolkningsmodeller. Copilot-exemplet har inga verktyg för funktionsanrop: `/gen` och `/image` skickar chattbegäranden, medan `/help` fortsätter att använda VS Code Copilots språkmodells-API.

> [!IMPORTANT]
> Kontrollera [schemat för modellavveckling](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) innan du etablerar resurser för en workshop. Vid kontroll den 4 december 2026 var de listade Phi-4-molnerbjudandena planerade att avvecklas den 17 januari 2027. Dessa mappningar beskriver aktuella funktioner, inte obegränsad tillgänglighet. Den föreslagna ersättningen Managed Compute är inte en direkt utbytbar resource-v1-slutpunkt för den här fabriken. Välj en tillgänglig och kompatibel molndistribution eller använd Foundry Local och kontrollera modellernas funktioner på nytt före workshopen.

<a id="set-up-local-inference"></a>

## Konfigurera lokal inferens

Följ [CLI-referensen för Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). Installera på Windows med `winget install Microsoft.FoundryLocal` och öppna sedan terminalen på nytt. På macOS med Apple Silicon använder du `brew tap microsoft/foundrylocal` följt av `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Alternativt laddar `foundry run phi-4-mini` ned och startar en interaktiv chatt. Det aktuella CLI-verktyget använder `foundry model load` för serverinferens; det finns inget `foundry model run`-kommando. Kopiera den publika API-URL:en och det fullständiga laddade modell-ID:t, inklusive eventuellt versionssuffix, i stället för att skicka aliaset till OpenAI SDK.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Slutpunkten måste använda HTTP via loopback. Lokala begäranden använder en fiktiv SDK-nyckel och skickar aldrig autentiseringsuppgifter för molnet eller växlar tyst till molnet. Ingen Azure-prenumeration krävs för lokal modellinferens.

För `/image` eller en notebook för bildtolkning ska du först undersöka `foundry model info qwen3.5-9b`. Om katalogen anger stöd för bildtolkning och din maskinvara kan ladda modellen kör du `foundry model load qwen3.5-9b` och anger dess fullständiga laddade ID i `FOUNDRY_LOCAL_VISION_MODEL`. Utan den här variabeln misslyckas bildbegäranden med ett konfigurationsfel. En Phi-modell som endast hanterar text kan inte ersätta bildförståelse.

### Maskinvara

Använd en enhet med Windows x64/Arm64 eller macOS med Apple Silicon som stöds. En kompatibel CPU-variant kräver ingen dedikerad GPU eller NPU; se [förutsättningarna för Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Planera för **16 GB system-RAM** och tillräckligt med ledigt diskutrymme för den valda modellen och körningsmiljön för den här workshopen. Detta är en rekommendation för exemplet, inte ett minimikrav som certifierats av tillverkaren. Den undersökta katalogen anger en nedladdning på cirka 4,8 GB för Phi-4-mini CPU och cirka 7 GB för Qwen3.5-9B CUDA. För ett mindre grundläggande test med enbart text är varianten `qwen2.5-0.5b-instruct-generic-cpu:4` cirka 822 MB och undviker beroenden till GPU-drivrutiner; den är inte likvärdig med Phi eller modeller avsedda för resonemang. Nedladdningsstorleken motsvarar inte maximal användning av RAM eller VRAM: kontextlängd, bildindata och körningsleverantör kräver ytterligare resurser. De officiella sidorna anger inget generellt minimikrav per modell; undersök `foundry model info <alias>` och kontrollera att modellen kan laddas på målmaskinvaran.

Varianten Qwen3.5-9B CUDA laddades på testdatorn, men inferensen misslyckades med ett cuDNN Flash Attention-fel. Ett mindre alternativ, `qwen3.5-0.8b-generic-cpu:3` på cirka 1 GB, returnerade text men uppgav att ingen bild hade skickats, både med inbäddade bilddata och med tilläggets begäran med bild-URL. Ingen av metoderna för bildtolkning klarade testet i den installerade Foundry Local-körningsmiljön. Använd en verifierad molndistribution med bildstöd för bildtolkningsgenomgången tills du har validerat lokal bildförståelse i din målkörningsmiljö. Att en modell laddas eller att svaret är HTTP 200 bevisar inte att bildförståelse fungerar.

## Kör Python-notebook-filerna

Skapa en virtuell miljö med Python 3.12 eller senare från lagringsplatsens rot och installera sedan de versionslåsta inferensberoendena:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

På macOS eller Linux aktiverar du med `source .venv/bin/activate`. Ange leverantörsvariablerna innan du startar notebook-servern. Öppna notebook-filen från den här utcheckade kopian och välj kärnan för den här miljön. Varje migrerad notebook hittar [foundry_client.py](../../../code/foundry_client.py) utifrån sin aktuella arbetskatalog, som måste finnas i den utcheckade kopian. Kör cellerna i ordning. Ytterligare versionslåsta paket installeras vid behov av notebook-filens installationscell.

Granska genererad kod innan du kör den, särskilt cellen `exec` i bildtolkningsdemonstrationen. Den körs inte i en sandlåda.

Så här kör du offlinekontrollerna för fabriken och RAG-regression från lagringsplatsens rot:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Dessa kontroller använder simulerade funktioner för molninferens och sökning. De ersätter inte en genomgång med en aktiv distribution eller ett aktivt index.

## Codespaces och kontinuerlig integration

Lagringsplatsens devcontainer innehåller Python, men inte alla verktyg för tilläggsutveckling. För TypeScript-exemplet ska du först installera Node.js 22 LTS och Azure CLI i utvecklingsmiljön. Logga in med `az login` i Codespaces och konfigurera samma variabler för slutpunkt och distribution som inte innehåller hemligheter. Molninferens medför Azure-kostnader; Codespaces tillhandahåller inte kostnadsfri modellinferens.

Foundry Local körs på datorn som är värd för tillägget eller notebook-kärnan, inte på datorn där webbläsaren körs. Rikta inte `localhost` i en Codespace mot en modell som körs på din bärbara dator. Använd ett lokalt operativsystem som stöds för körning på enheten.

Inget av exempelarbetsflödena kräver någon modellhemlighet. För obevakade molntester använder du en federerad arbetsbelastningsidentitet med lämplig RBAC och miljökonfiguration; inför inte en personlig åtkomsttoken. Håll offlinetester åtskilda från avgiftsbelagda tester mot aktiva tjänster som körs efter uttryckligt val.

## Officiella API-referenser

| Ämne | Kontrollerad referens |
|---|---|
| Migrering av OpenAI SDK, Python- och JavaScript-paket | [Migreringsguide](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Slutpunkt, versionshantering, tokenomfång och RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi-distributionsnamn och användning via resource-v1 | [Distribuera modeller med Azure CLI eller Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Livscykel för aktuella molnerbjudanden | [Schema för modellavveckling](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` och JavaScript-klient | [Språk som stöds](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| Installation av `foundry`, modellinläsning, ID:n och lokalt API | [CLI-referens](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python-klientfabrik och riktade kontroller | [Implementering](../../../code/foundry_client.py), [tester](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**: Översättningen har tagits fram med hjälp av AI. Vid skillnader gäller det engelska originalet.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->