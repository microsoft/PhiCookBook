# Phi kodeassistent til Visual Studio Code

Opret en Copilot Chat-deltager, der genererer kode ud fra tekst eller et diagram billede. Microsoft Foundry Models er standardudbyderen; Microsoft Foundry Local er den valgfrie udbyder på enheden.

Denne prøve brugte tidligere GitHub Models, som blev udfaset i juli 2026.

## Forudsætninger

Installer Node.js 22 LTS, npm og Visual Studio Code 1.102 eller nyere med adgang til GitHub Copilot Chat. De fastlåste SDK'er kræver Node.js 22, også i udvidelsesværten. `/help`-kommandoen bruger en Copilot-model; `/gen` og `/image`-kommandoerne bruger din valgte Foundry-udbyder.

For cloud inference skal du have et Azure-abonnement, en Foundry-ressource og projekt, kompatible tekst- og synsmodel-udrulninger, Azure CLI og **Cognitive Services OpenAI User** adgang på ressourcen. Følg [fælles Foundry-opsætning](../../../../README-foundry.md) for udrulning, RBAC, Entra ID-godkendelse, modelkortlægninger, lokal installation, hardware og Codespaces instruktioner.

## Konfigurer og kør

1. Åbn denne mappe fra din checkout i en terminal:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Rediger `.env` med din ressourcens endepunkt og udrulningsnavne. Behold `MODEL_PROVIDER=foundry` og `FOUNDRY_AUTH=entra`. Log ind med `az login` i dette miljø. Debuggeren læser `.env`; nøgler gemmes ikke i VS Code-indstillinger. V1-endepunktet kræver ikke en dateret API-version.
3. Åbn denne mappe i VS Code. Kør `npm run compile`, og tryk så på **F5** for at starte Extension Development Host.
4. I det nye vindue, åbn Copilot Chat og prøv `@phicoding /help`, `@phicoding /gen Write a Python sorting function` og `@phicoding /image https://YOUR-HOST/chart.png`. Brug en tilgængelig PNG- eller JPG-URL med ikke-følsomme prøve data.

Til nøgle-godkendelse kun når nødvendigt, sæt eksplicit `FOUNDRY_AUTH=api-key` og `FOUNDRY_API_KEY` i din ignorerede `.env`. Committ aldrig denne fil.

## Brug Foundry Local

Installer CLI og undersøg kataloget som beskrevet i [lokal opsætning](../../../../README-foundry.md#set-up-local-inference). Kør `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` og `foundry model list --loaded --verbose`. Opdater `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Erstat `PORT` og model-ID'et med CLI-output, og genstart derefter Extension Development Host. Phi-4-mini er kun tekst. For `/image`, indlæs en model hvis `foundry model info` output bekræfter synsstøtte, for eksempel `qwen3.5-9b` hvor tilgængeligt, og sæt `FOUNDRY_LOCAL_VISION_MODEL` til dens fulde indlæste ID. Uden dette rapporterer kommandoen en manglende konfiguration i stedet for at sende billeder til en tekstmodel eller skyen.

## Test prøven

```powershell
npm run test:unit
npm run lint
npm run package
```

Enhedstestsne benytter fabrikken og alle tre kommandohåndterere med en mock lokal HTTP-endepunkt og en mock VS Code API. De er ikke bevis for reel modelinference eller en ægte Copilot-session. Kør manuelt alle tre kommandoer ovenfor mod dine udrulninger og lokale modeller for at kontrollere genereret output. `/gen` og `/image` returnerer kode; de udfører ikke genererede funktioner.

[SKÆRMBILLEDE NØDVENDIGT: Entra-godkendt Foundry konfiguration og /gen output.]

[SKÆRMBILLEDE NØDVENDIGT: Foundry Local synsmodel konfiguration og /image output.]

## Implementering og referencer

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) bevarer kommandoerne og prompts. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) centraliserer udbydervalg, legitimationsoplysninger og modelnavne. De gamle token-indstillinger er fjernet.

Se [OpenAI SDK migrationsvejledning](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [v1 godkendelsesreference](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [Foundry Local CLI reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) og [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->