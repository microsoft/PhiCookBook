# Lag en Visual Studio Code Copilot Chat-agent med Phi og Microsoft Foundry

Utvid Copilot Chat med `@phicoding`, en deltaker som genererer kode fra et naturlig språk-prompt eller et diagrambilde. Bruk Microsoft Foundry Models for skybasert inferens, eller Microsoft Foundry Local for inferens på enheten.

Denne prøven brukte tidligere GitHub Models, som ble avviklet i juli 2026.

## Utforsk kommandoene

| Kommando | Oppførsel |
|---|---|
| `@phicoding /help` | Introduserer assistenten gjennom VS Code Copilot språkmodell-API. Krever Copilot-tilgang. |
| `@phicoding /gen <prompt>` | Genererer kode ved bruk av den konfigurerte tekstmodellen. |
| `@phicoding /image <url>` | Genererer kode for gjenoppretting av diagram ved hjelp av en visjonskompatibel modell og en PNG- eller JPG-URL. |

Deltakerregistreringen, promptene og generasjonsparametrene ligger i [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). Disse kommandoene returnerer generert tekst, ikke kjørbare verktøykommandoer. Gjennomgå generert kode før kjøring.

## Sett opp modellene

Følg [Foundry-oppsett og modellkartlegginger](../../../../code/README-foundry.md). Forutsetninger i skyen er et Azure-abonnement, en Foundry-ressurs og prosjekt, kompatible tekst- og bildemodellutplasseringer, og **Cognitive Services OpenAI User**-tilgang på ressursen for OpenAI v1-endepunktet. Logg inn med `az login`. Entra ID er standard; en API-nøkkel er et eksplisitt fallback.

Den tidligere `Phi-3.5-mini-instruct`-modellen kartlegges til en tekstutplassering som for eksempel `Phi-4-mini-instruct`. Den tidligere `Phi-3.5-vision-instruct` kartlegges til en bildekompatibel utplassering som for eksempel `Phi-4-multimodal-instruct`. Sjekk regional tilgjengelighet og v1-endepunktstøtte for den utplasseringen du velger; den konfigurerte verdien er ditt utplasseringsnavn, ikke en tilbydere-prefikset modell-ID.

For lokal bruk, installer Foundry Local og undersøk katalogen. Start med `foundry model load phi-4-mini` for tekst. For bilder, velg en modell som eksplisitt annonserer visjonsstøtte, slik som `qwen3.5-9b` der tilgjengelig. Maskinvare- og nedlastingskrav er beskrevet i delt oppsett; ikke erstatt en tekstbare modell med `/image`.

## Kjør utvidelsen

1. Klon dette depotet og åpne [utvidelsesmappen](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext) i Visual Studio Code.
2. Installer Node.js 22 LTS og npm. I utvidelsesmappen kjør `npm ci`.
3. Kopier `.env.sample` til `.env`. Sett `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` og `FOUNDRY_VISION_DEPLOYMENT`, eller velg `MODEL_PROVIDER=foundry-local` og konfigurer det lokale endepunktet og fullstendige lastede model-IDer.
4. Kjør `npm run compile`, trykk deretter **F5**. I Extension Development Host åpne Copilot Chat og prøv de tre kommandoene ovenfor.

Den [eksempel README](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) inneholder fullstendige konfigurasjons- og valideringstrinn. Feilsøkeren leser den ignorerte `.env`; hemmeligheter hører ikke lenger hjemme i VS Code-innstillinger.

## Forstå klienten

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) er den eneste leverandørfabrikken. Den bruker OpenAI SDK og `DefaultAzureCredential` med en token-oppdateringsleverandør for skyinferencia. Lokal inferens bruker en loopback OpenAI-kompatibel endepunkt og ingen sky-legitimasjon. Fabrikken avviser manglende innstillinger og faller aldri stillevoksende tilbake mellom leverandører.

V1 skyendepunktet slutter med `/openai/v1/`; en utdatert `api-version`-parameter er ikke nødvendig. Se den [offisielle migreringsguiden](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) og [v1 autentiseringsreferansen](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Prøv de relaterte Python-demonstrasjonene:

- [Generer kode fra en prompt](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Generer kode fra et diagram bilde](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Skjermbilder og referanser

De gamle skjermbildene fra leverandøren beskriver ikke lenger oppsettet og vises ikke her.

[SKJERMBILDE NØDVENDIG: Foundry distribusjonsendepunkt og Entra-autentisert utvidelseskonfigurasjon.]

[SKJERMBILDE NØDVENDIG: @phicoding /help og /gen i Extension Development Host.]

[SKJERMBILDE NØDVENDIG: @phicoding /image med en vision-aktivert Foundry Local-modell.]

- [Foundry Local CLI-referanse](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Lag en VS Code-utvidelse](https://code.visualstudio.com/api/get-started/your-first-extension).
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->