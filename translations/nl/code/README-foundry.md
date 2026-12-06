# De gemigreerde Phi-voorbeelden uitvoeren met Microsoft Foundry

Deze voorbeelden gebruiken standaard de OpenAI SDK met Microsoft Foundry Models, of Microsoft Foundry Local op je apparaat. Deze verzameling voorbeelden gebruikte eerder GitHub Models, dat in juli 2026 is beëindigd.

## Inferentie in de cloud instellen

1. Gebruik een Azure-abonnement en maak een resource en project in [Microsoft Foundry](https://ai.azure.com). Volg [Foundry-modellen implementeren](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) om een chatmodel te implementeren. Implementeer ook een model dat afbeeldingen ondersteunt voor de vision-voorbeelden.
2. Vraag je resourcebeheerder om je identiteit **Cognitive Services OpenAI User** toe te kennen op de resource voor het OpenAI v1-eindpunt, zoals beschreven in de [v1-vereisten](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). Alleen toegang tot het project is niet voldoende voor inferentie op resourceniveau.
3. Installeer de [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) en meld je aan met `az login`. Selecteer het abonnement met je resource met `az account set --subscription <subscription-id>`.
4. Kopieer het OpenAI-compatibele eindpunt van de resource uit de implementatiedetails. Gebruik `https://<resource>.openai.azure.com/openai/v1/` of `https://<resource>.services.ai.azure.com/openai/v1/`, geen project-URL of verouderd inferentie-eindpunt.
5. Stel de volgende variabelen in de terminal in waarmee je de notebookserver of VS Code start. Vervang de tijdelijke aanduidingen door de namen van je resource en implementaties.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

Gebruik in bash `export NAME="value"` voor dezelfde variabelen. De hulpfuncties gebruiken `DefaultAzureCredential` en een tokenprovider die tokens vernieuwt met `https://ai.azure.com/.default`. De [v1-API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) bevat de versie in de URL: een gedateerde queryparameter `api-version` is niet nodig.

Als je omgeving een sleutel vereist, stel je `FOUNDRY_AUTH=api-key` expliciet in en geef je `FOUNDRY_API_KEY` door via de procesomgeving of een geheimenarchief. Een aanwezige sleutel krijgt nooit automatisch voorrang op Entra ID. Plaats geen sleutels in VS Code-instellingen, notebooks, uitvoercellen of versiebeheer. De [omgevingssjabloon](../../../code/.env.sample) bevat alleen tijdelijke aanduidingen; Python leest procesvariabelen en niet automatisch `.env`-bestanden.

## Het equivalente model kiezen

Implementatienamen zijn namen die je zelf kiest, geen catalogus-ID's. Beschikbaarheid en implementatietypen verschillen per regio; controleer voordat je een voorbeeld uitvoert of de geselecteerde implementatie de v1 Chat Completions API beschikbaar stelt.

| Vorig model | Te configureren cloudimplementatie | Lokale keuze |
|---|---|---|
| `Phi-3.5-mini-instruct` | Een implementatie van `Phi-4-mini-instruct`, of een ondersteund equivalent voor tekstchat | Alias `phi-4-mini` |
| `Phi-3.5-vision-instruct` | Een implementatie van `Phi-4-multimodal-instruct`, of een ondersteund equivalent voor afbeeldingsinvoer | Een expliciet geconfigureerd vision-model, zoals `qwen3.5-9b` als dit met vision-ondersteuning wordt vermeld |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Een implementatie van het bijbehorende redeneermodel | Een redeneermodel uit de catalogus; `phi-4-mini` is alleen een instruct-basismodel en geen gelijkwaardige vervanging voor een redeneermodel |

De [Microsoft-modelcatalogus](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) beschrijft de invoermogelijkheden van Phi. Modellen die alleen tekst ondersteunen, kunnen vision-modellen niet vervangen. Het Copilot-voorbeeld heeft geen tools voor het aanroepen van functies: `/gen` en `/image` verzenden chatverzoeken, terwijl `/help` de VS Code Copilot-taalmodel-API blijft gebruiken.

> [!IMPORTANT]
> Controleer het [schema voor het beëindigen van modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) voordat je resources voor een workshop inricht. Bij controle op 4 december 2026 stond de beëindiging van de vermelde Phi-4-cloudaanbiedingen gepland voor 17 januari 2027. Deze toewijzingen beschrijven de huidige mogelijkheden, geen onbeperkte beschikbaarheid. De voorgestelde vervanging via Managed Compute is geen direct uitwisselbaar resource-v1-eindpunt voor deze factory. Selecteer een beschikbare, compatibele cloudimplementatie of gebruik Foundry Local en controleer de modelmogelijkheden opnieuw vóór de workshop.

<a id="set-up-local-inference"></a>

## Lokale inferentie instellen

Volg de [CLI-referentie voor Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). Installeer op Windows met `winget install Microsoft.FoundryLocal` en open daarna je terminal opnieuw. Gebruik op macOS met Apple Silicon `brew tap microsoft/foundrylocal` gevolgd door `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Je kunt ook `foundry run phi-4-mini` gebruiken om een interactieve chatsessie te downloaden en te starten. De huidige CLI gebruikt `foundry model load` voor serverinferentie; er is geen opdracht `foundry model run`. Kopieer de openbare API-URL en de volledige ID van het geladen model, inclusief een eventueel versieachtervoegsel, in plaats van de alias aan de OpenAI SDK door te geven.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Het eindpunt moet loopback-HTTP gebruiken. Lokale verzoeken gebruiken een fictieve SDK-sleutel en sturen nooit cloudreferenties mee of vallen ongemerkt terug op de cloud. Voor lokale modelinferentie is geen Azure-abonnement vereist.

Bekijk voor `/image` of een vision-notebook eerst `foundry model info qwen3.5-9b`. Als de catalogus vision-ondersteuning vermeldt en je hardware het model kan laden, voer je `foundry model load qwen3.5-9b` uit en stel je `FOUNDRY_LOCAL_VISION_MODEL` in op de volledige ID van het geladen model. Zonder deze variabele mislukken afbeeldingsverzoeken met een configuratiefout. Een Phi-model dat alleen tekst ondersteunt, is geen vervanging voor afbeeldingsbegrip.

### Hardware

Gebruik een ondersteund Windows x64/Arm64-apparaat of een Mac met Apple Silicon. Een compatibele CPU-variant vereist geen specifieke GPU of NPU; zie [Vereisten voor Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Reken voor deze workshop op **16 GB systeem-RAM** en voldoende vrije schijfruimte voor het geselecteerde model en de runtime. Dit is een aanbeveling voor het voorbeeld, geen door de fabrikant gecertificeerd minimum. De geraadpleegde catalogus vermeldt een Phi-4-mini CPU-download van ongeveer 4,8 GB en een Qwen3.5-9B CUDA-download van ongeveer 7 GB. Voor een kleinere rooktest met alleen tekst is de variant `qwen2.5-0.5b-instruct-generic-cpu:4` ongeveer 822 MB en zijn geen GPU-stuurprogramma's nodig; deze is niet gelijkwaardig aan Phi of aan een redeneermodel. De downloadgrootte is niet gelijk aan het maximale RAM- of VRAM-gebruik: contextlengte, afbeeldingsinvoer en uitvoeringsprovider brengen extra geheugengebruik met zich mee. De officiële pagina's vermelden geen universeel minimum per model; bekijk `foundry model info <alias>` en controleer of het model op de doelhardware kan worden geladen.

De Qwen3.5-9B CUDA-variant werd op de validatiemachine geladen, maar de inferentie mislukte met een cuDNN Flash Attention-fout. Een kleiner alternatief van ongeveer 1 GB, `qwen3.5-0.8b-generic-cpu:3`, retourneerde tekst maar meldde dat er geen afbeelding was opgegeven, zowel bij inline afbeeldingsgegevens als bij het afbeeldings-URL-verzoek van de extensie. Geen van beide vision-routes slaagde met de geïnstalleerde Foundry Local-runtime. Gebruik een geverifieerde cloudimplementatie die afbeeldingen ondersteunt voor de vision-oefening totdat je lokaal afbeeldingsbegrip op je doelruntime hebt gevalideerd. Het succesvol laden van een model of een HTTP 200-respons bewijst niet dat het model afbeeldingen begrijpt.

## De Python-notebooks uitvoeren

Maak vanuit de hoofdmap van de repository een virtuele omgeving met Python 3.12 of hoger en installeer vervolgens de vastgepinde inferentieafhankelijkheden:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

Activeer op macOS of Linux met `source .venv/bin/activate`. Stel de providervariabelen in voordat je de notebookserver start. Open de notebook vanuit deze lokale kopie van de repository en selecteer de kernel van deze omgeving. Elke gemigreerde notebook zoekt [foundry_client.py](../../../code/foundry_client.py) vanuit de huidige werkmap, die zich in de lokale kopie moet bevinden. Voer de cellen op volgorde uit. Waar nodig installeert de installatiecel van de notebook aanvullende vastgepinde pakketten.

Controleer gegenereerde code voordat je deze uitvoert, vooral de cel `exec` in de vision-demonstratie. Deze wordt niet in een sandbox uitgevoerd.

De offline regressiecontroles voor de factory en RAG uitvoeren vanuit de hoofdmap van de repository:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Deze controles gebruiken mocks voor cloudinferentie en zoeken. Ze vervangen geen oefening met een werkende implementatie of index.

## Codespaces en continue integratie

De devcontainer van de repository bevat Python, maar niet alle tools voor extensieontwikkeling. Installeer voor het TypeScript-voorbeeld eerst Node.js 22 LTS en de Azure CLI in de ontwikkelomgeving. Meld je binnen Codespaces aan met `az login` en configureer dezelfde variabelen voor eindpunten en implementaties die geen geheimen bevatten. Aan cloudinferentie zijn Azure-kosten verbonden; Codespaces biedt geen gratis modelinferentie.

Foundry Local wordt uitgevoerd op de machine waarop de extensie of notebookkernel draait, niet op de computer waarop je browser draait. Laat `localhost` van een Codespace niet verwijzen naar een model dat op je laptop draait. Gebruik een ondersteund lokaal besturingssysteem voor uitvoering op het apparaat.

Geen enkele voorbeeldworkflow vereist een modelgeheim. Gebruik voor onbemande cloudtests een federatieve workloadidentiteit met de juiste RBAC- en omgevingsconfiguratie; voeg geen persoonlijk toegangstoken toe. Houd offline tests gescheiden van betaalde tests met werkende services waarvoor expliciet is gekozen.

## Officiële API-referenties

| Onderdeel | Geraadpleegde referentie |
|---|---|
| Migratie van de OpenAI SDK, Python- en JavaScript-pakketten | [Migratiehandleiding](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Eindpunt, versiebeheer, tokenbereik en RBAC | [OpenAI v1-API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi-implementatienamen en gebruik via resource-v1 | [Modellen implementeren met Azure CLI of Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Huidige levenscyclus van cloudaanbiedingen | [Schema voor het beëindigen van modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` en JavaScript-client | [Ondersteunde talen](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| Installatie van `foundry`, modellen laden, ID's en lokale API | [CLI-referentie](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python-clientfactory en gerichte controles | [Implementatie](../../../code/foundry_client.py), [tests](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**: Deze vertaling is met hulp van AI gemaakt. Bij verschillen is het Engelse origineel leidend.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->