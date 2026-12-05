# Phi kodingassist til Visual Studio Code

Lag en Copilot Chat-deltaker som genererer kode fra tekst eller et diagrambilde. Microsoft Foundry Models er standardleverandør; Microsoft Foundry Local er det valgfrie lokale leverandøralternativet.

Denne eksempelkoden brukte tidligere GitHub Models, som ble avviklet i juli 2026.

## Forutsetninger

Installer Node.js 22 LTS, npm og Visual Studio Code 1.102 eller nyere med tilgang til GitHub Copilot Chat. De fastpinnede SDK-ene krever Node.js 22, inkludert i utvidelseshost. Kommandoen `/help` bruker en Copilot-modell; kommandoene `/gen` og `/image` bruker din valgte Foundry-leverandør.

For skybasert inferens trenger du et Azure-abonnement, en Foundry-ressurs og prosjekt, kompatible tekst- og visjonsmodellutrullinger, Azure CLI og **Cognitive Services OpenAI-bruker**-tilgang på ressursen. Følg den [delte Foundry-oppsettet](../../../../README-foundry.md) for utrulling, RBAC, Entra ID autentisering, modellkartlegginger, lokal installasjon, maskinvare og Codespaces-instruksjoner.

## Konfigurer og kjør

1. Åpne denne mappen fra utsjekket ditt i en terminal:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Rediger `.env` med endepunktet til din ressurs og navn på utrullingene. Behold `MODEL_PROVIDER=foundry` og `FOUNDRY_AUTH=entra`. Logg på med `az login` i dette miljøet. Feilsøkeren leser `.env`; nøkler lagres ikke i VS Code-innstillinger. v1-endepunktet krever ikke en datert API-versjonsinnstilling.
3. Åpne denne mappen i VS Code. Kjør `npm run compile`, trykk deretter **F5** for å starte extension development host.
4. I det nye vinduet, åpne Copilot Chat og prøv `@phicoding /help`, `@phicoding /gen Write a Python sorting function` og `@phicoding /image https://YOUR-HOST/chart.png`. Bruk en tilgjengelig PNG- eller JPG-URL som inneholder ikke-sensitiv eksempeldata.

For nøkkelautentisering kun når nødvendig, sett eksplisitt `FOUNDRY_AUTH=api-key` og `FOUNDRY_API_KEY` i din ignorerte `.env`. Aldri sjekk inn filen.

## Bruk Foundry Local

Installer CLI og inspiser katalogen som beskrevet i [lokalt oppsett](../../../../README-foundry.md#set-up-local-inference). Kjør `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` og `foundry model list --loaded --verbose`. Oppdater `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Erstatt `PORT` og modell-ID med CLI-utdataene, og start extension development host på nytt. Phi-4-mini er kun tekstmodell. For `/image`, last inn en modell hvis `foundry model info`-utdata bekrefter støtte for visjon, for eksempel `qwen3.5-9b` der tilgjengelig, og sett `FOUNDRY_LOCAL_VISION_MODEL` til dens fulle lastede ID. Uten dette rapporterer kommandoen manglende konfigurering i stedet for å sende bilder til en tekstmodell eller skyen.

## Sjekk eksemplet

```powershell
npm run test:unit
npm run lint
npm run package
```

Enhetstestene bruker fabrikken og alle tre kommandobehandlerne med et falskt lokalt HTTP-endepunkt og en falsk VS Code API. De er ikke bevis på ekte modellinferens eller en ekte Copilot-økt. Kjør alle tre kommandoene manuelt mot dine utrullinger og lokale modeller for å sjekke generert output. `/gen` og `/image` returnerer kode; de kjører ikke genererte funksjoner.

[SKJERMBILDE TRENGER: Entra-autentisert Foundry-konfigurasjon og /gen-utdata.]

[SKJERMBILDE TRENGER: Foundry Local visjonsmodellkonfigurasjon og /image-utdata.]

## Implementering og referanser

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) inneholder kommandoer og prompt. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) samler leverandørvalg, legitimasjon og modellnavn. De gamle token-innstillingene er fjernet.

Se [OpenAI SDK migrasjonsguide](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [v1 autentiseringsreferanse](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [Foundry Local CLI referanse](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) og [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->