# Kjør de migrerte Phi-eksemplene med Microsoft Foundry

Disse eksemplene bruker OpenAI SDK med Microsoft Foundry-modeller som standard, eller Microsoft Foundry Local på enheten din. Denne eksempelsamlingen brukte tidligere GitHub-modeller, som ble faset ut i juli 2026.

## Sett opp skybasert inferens

1. Bruk et Azure-abonnement og opprett en ressurs og et prosjekt i [Microsoft Foundry](https://ai.azure.com). Følg [Deploy Foundry Models](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) for å distribuere en chatmodell. Distribuer også en bildekapabel modell for visjonseksemplene.
2. Be ressursadministratoren om å gi din identitet **Cognitive Services OpenAI User** på ressursen for OpenAI v1-endepunktet, som beskrevet i [v1 forutsetninger](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). Prosjekt-tilgang alene er ikke tilstrekkelig for inferens på ressursnivå.
3. Installer [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) og logg inn med `az login`. Velg abonnementet som inneholder ressursen din med `az account set --subscription <subscription-id>`.
4. Kopier ressursens OpenAI-kompatible endepunkt fra distribusjonsdetaljene. Bruk `https://<resource>.openai.azure.com/openai/v1/` eller `https://<resource>.services.ai.azure.com/openai/v1/`, ikke en prosjekt-URL eller et gammelt inferensendepunkt.
5. I terminalen som starter notatbokserveren eller VS Code, sett følgende variabler. Erstatt plassholderne med navnene på ressursen og distribusjonen din.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

I bash kan du bruke `export NAME="value"` for de samme variablene. Hjelperne bruker `DefaultAzureCredential` og en oppdaterende token-leverandør med `https://ai.azure.com/.default`. [v1 API-et](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) innebygger versjonen i URL-en: ingen datert `api-version` spørringsparameter kreves.

Hvis miljøet ditt krever en nøkkel, sett eksplisitt `FOUNDRY_AUTH=api-key` og oppgi `FOUNDRY_API_KEY` gjennom prosessmiljøet eller en hemmelig lagring. En tilstedeværende nøkkel overstyrer aldri automatisk Entra ID. Ikke legg nøkler i VS Code-innstillinger, notatbøker, utdata-celler eller kildekontroll. [Miljømalen](../../../code/.env.sample) inneholder bare plassholdere; Python leser prosessvariabler, ikke `.env` filer automatisk.

## Velg tilsvarende modell

Distribusjonsnavn er navn du velger, ikke katalog-IDer. Tilgjengelighet og distribusjonstyper varierer etter region; bekreft at den valgte distribusjonen eksponerer v1 Chat Completions API før du kjører et eksempel.

| Tidligere modell | Sky-distribusjon å konfigurere | Lokalt valg |
|---|---|---|
| `Phi-3.5-mini-instruct` | En distribusjon av `Phi-4-mini-instruct`, eller et støttet tekstdialogekvivalent | `phi-4-mini` alias |
| `Phi-3.5-vision-instruct` | En distribusjon av `Phi-4-multimodal-instruct`, eller et støttet bilde-inngangsekvivalent | En eksplisitt konfigurert visjonsmodell, som `qwen3.5-9b` hvis listet med visjonsstøtte |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | En distribusjon av den tilsvarende resonneringsmodellen | En katalogresonneringsmodell; `phi-4-mini` er bare en instruksjonsbaseline, ikke en resonneringsekvivalent erstatning |

Katalogen for [Microsoft-modeller](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) dokumenterer Phi-inndatamuligheter. Tekst-only-modeller kan ikke erstatte synsmodeller. Copilot-eksempelet har ingen funksjonskallingsverktøy: `/gen` og `/image` sender chatteforespørsler, mens `/help` fortsatt bruker VS Code Copilot språksmodell-API.

> [!IMPORTANT]
> Sjekk [planen for utfasing av modeller](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) før du setter opp en workshop. Per 4. desember 2026 er de oppførte Phi-4 skyløsningene planlagt avviklet 17. januar 2027. Disse kartleggingene beskriver nåværende kapasiteter, ikke uendelig tilgjengelighet. Den foreslåtte erstatningen Managed Compute er ikke en drop-in resource-v1 endepunkt for denne fabrikken. Velg en tilgjengelig, kompatibel skybasert utrulling eller bruk Foundry Local, og valider modellkapasitetene på nytt før workshopen.

## Sett opp lokal inferens

Følg [Foundry Local CLI-referansen](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). På Windows, installer med `winget install Microsoft.FoundryLocal`, og åpne deretter terminalen på nytt. På macOS Apple Silicon, bruk `brew tap microsoft/foundrylocal` etterfulgt av `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Alternativt laster `foundry run phi-4-mini` ned og starter en interaktiv chat. Gjeldende CLI bruker `foundry model load` for server-inferens; det finnes ingen `foundry model run`-kommando. Kopier den offentlige API-URL-en og den fullstendige lastede modell-ID-en, inkludert eventuelle versjonssuffikser, i stedet for å sende aliaset til OpenAI SDK.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Endepunktet må være loopback HTTP. Lokale forespørsler bruker en dummy SDK-nøkkel og sender aldri skylagringslegitimasjon eller faller stilltiende tilbake til skyen. Ingen Azure-abonnement kreves for lokal modell-inferens.

For `/image` eller en visjonsnotatbok, undersøk først `foundry model info qwen3.5-9b`. Hvis katalogen rapporterer synsstøtte og maskinvaren din kan laste den, kjør `foundry model load qwen3.5-9b` og sett `FOUNDRY_LOCAL_VISION_MODEL` til dens fullstendige lastede ID. Uten denne variabelen feiler bildeforspørsler med en konfigurasjonsfeil. En tekst-only Phi-modell kan ikke erstatte bildeforståelse.

### Maskinvare

Bruk en støttet Windows x64/Arm64 eller macOS Apple Silicon-enhet. En kompatibel CPU-variant krever ikke dedikert GPU eller NPU; se [Forutsetninger for Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

For denne workshopen bør du planlegge for **16 GB system-RAM** og nok ledig diskplass for den valgte modellen og kjøretiden. Dette er en eksempelanbefaling, ikke et produsentsertifisert minimum. Den inspiserte katalogen oppgir en Phi-4-mini CPU-nedlasting på ca. 4,8 GB og en Qwen3.5-9B CUDA-nedlasting på ca. 7 GB. For en mindre tekst-only røyktest er `qwen2.5-0.5b-instruct-generic-cpu:4`-varianten ca. 822 MB og unngår GPU-driveravhengigheter; den er ikke en Phi- eller resonneringskvalitets-ekvivalent. Nedlastingsstørrelse er ikke topp RAM eller VRAM: Kontekstlengde, bildeinnspill og utførelsesleverandør legger til overhead. De offisielle sidene spesifiserer ikke et universelt minimum per modell; undersøk `foundry model info <alias>` og verifiser lasting på målmaskinvaren.

Qwen3.5-9B CUDA-varianten lastet på valideringsmaskinen, men inferens feilet med en cuDNN Flash Attention-feil. Et mindre, omtrent 1 GB `qwen3.5-0.8b-generic-cpu:3` alternativ returnerte tekst, men sa at det ikke var levert noe bilde, med både inline bildedata og utvidelsens bilde-URL-forespørsel. Ingen av visjonsbanene passerte på den installerte Foundry Local runtime. Bruk en verifisert sky-distribusjon med bildekapasitet for visjonsgjennomgangen inntil du validerer lokal bildeforståelse på din mål-runtime. En vellykket modellinnlasting eller HTTP 200-respons er ikke bevis på bildeforståelse.

## Kjør Python-notatbøkene

Fra depotets rotmappe, lag et Python 3.12 eller nyere virtuelt miljø, og installer deretter de fastsatte inferensavhengighetene:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

På macOS eller Linux, aktiver med `source .venv/bin/activate`. Sett leverandørvariablene før du starter notatbokserveren. Åpne notatboken fra denne checkout og velg kjernen til dette miljøet. Hver migrert notatbok lokaliserer [foundry_client.py](../../../code/foundry_client.py) fra sin nåværende arbeidsmappe, som må være innenfor checkout. Kjør cellene i rekkefølge. Ytterligere fastsatte pakker installeres av notatbokens oppsettscelle der det trengs.

Gå gjennom generert kode før kjøring, spesielt visjonsdemonstrasjonens `exec`-celle. Den er ikke isolert.

For å kjøre de offline fabrikk- og RAG-regresjonstestene fra depotets rotmappe:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Disse testene bruker mocks for skyinferens og søk. De erstatter ikke en live distribusjon eller indeksgjennomgang.

## Codespaces og kontinuerlig integrasjon

Depotets devcontainer tilbyr Python, ikke alle utviklingsverktøy for utvidelser. For TypeScript-eksempelet, installer Node.js 22 LTS og Azure CLI i utviklingsmiljøet først. Logg inn med `az login` inne i Codespaces, og konfigurer de samme ikke-hemmelige endepunkts- og distribusjonsvariablene. Skyinferens medfører Azure-kostnader; Codespaces gir ikke gratis modelinferens.

Foundry Local kjører på maskinen som hoster utvidelsen eller notatbokkjernen, ikke på nettleserens datamaskin. Ikke pek en Codespace sin `localhost` mot en modell som kjører på laptopen din. Bruk et støttet lokalt OS for on-device banen.

Ingen eksempelarbeidsflyt krever en modellhemmelighet. For ubemannet skytesting, bruk identitetsføderert arbeidsbelastning med passende RBAC og miljøkonfigurasjon; ikke innfør en personlig tilgangstoken. Hold offline tester atskilt fra frivillige fakturerbare live-tester.

## Offisielle API-referanser

| Element | Referanse sjekket |
|---|---|
| OpenAI SDK-migrasjon, Python- og JavaScript-pakker | [Migrasjonsguide](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Endepunkt, versjonering, tokenomfang og RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi distribusjonsnavn og ressurs-v1-forbruk | [Distribuer modeller med Azure CLI eller Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Nåværende skytilbuds livssyklus | [Modellutfasingsplan](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` og JavaScript-klient | [Støttede språk](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` installasjon, modellinnlasting, IDer og lokal API | [CLI-referanse](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python-klientfabrikk og fokuserte sjekker | [Implementering](../../../code/foundry_client.py), [tester](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->