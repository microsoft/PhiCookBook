# Opret en Visual Studio Code Copilot Chat-agent med Phi og Microsoft Foundry

Udvid Copilot Chat med `@phicoding`, en deltager der genererer kode fra en naturligt sprogprompt eller et diagrambillede. Brug Microsoft Foundry Models til cloud-inferens eller Microsoft Foundry Local til inferens på enheden.

Dette eksempel brugte tidligere GitHub Models, som blev udfaset i juli 2026.

## Udforsk kommandoerne

| Kommando | Adfærd |
|---|---|
| `@phicoding /help` | Introducerer assistenten gennem VS Code Copilot sprogmodel-API. Kræver Copilot-adgang. |
| `@phicoding /gen <prompt>` | Genererer kode ved hjælp af den konfigurerede tekstmodel. |
| `@phicoding /image <url>` | Genererer kode til genskabelse af diagrammer ved hjælp af en vision-kompatibel model og en PNG- eller JPG-URL. |

Deltagerregistreringen, prompts og genereringsparametre findes i [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). Disse kommandoer returnerer genereret tekst, ikke eksekverbare værktøjsopkald. Gennemse genereret kode før kørsel.

## Opsæt modellerne

Følg [Foundry opsætning og modelkortlægninger](../../../../code/README-foundry.md). Cloud-forudsætninger er et Azure-abonnement, en Foundry-ressource og projekt, kompatible tekst- og billedmodel-udrulninger, og **Cognitive Services OpenAI User** adgang på ressourcen til OpenAI v1-endpointet. Log ind med `az login`. Entra ID er standard; en API-nøgle er et klart fallback.

Den tidligere `Phi-3.5-mini-instruct` model kortlægges til en tekstudrulning såsom `Phi-4-mini-instruct`. Den tidligere `Phi-3.5-vision-instruct` kortlægges til en billedkompatibel udrulning såsom `Phi-4-multimodal-instruct`. Tjek regional tilgængelighed og v1-endpoint support for den udrulning du vælger; den konfigurerede værdi er dit udrulningsnavn, ikke et udbyder-præfiks model-ID.

Til lokal brug, installer Foundry Local og undersøg kataloget. Start med `foundry model load phi-4-mini` til tekst. For billeder, vælg en model der eksplicit annoncerer vision-support, såsom `qwen3.5-9b` hvor tilgængelig. Hardware- og download-krav er beskrevet i den fælles opsætning; erstat ikke en ren tekstmodel for `/image`.

## Kør udvidelsen

1. Klon dette repository og åbn [udvidelsesmappen](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext) i Visual Studio Code.
2. Installer Node.js 22 LTS og npm. I udvidelsesmappen, kør `npm ci`.
3. Kopiér `.env.sample` til `.env`. Sæt `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` og `FOUNDRY_VISION_DEPLOYMENT`, eller vælg `MODEL_PROVIDER=foundry-local` og konfigurér det lokale endpoint og fuldt indlæste model-id'er.
4. Kør `npm run compile`, og tryk derefter på **F5**. I Extension Development Host, åbn Copilot Chat og prøv de tre kommandoer ovenfor.

Den [eksempel README](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) indeholder komplette konfigurations- og valideringstrin. Debuggeren læser den ignorerede `.env`; hemmeligheder hører ikke længere til i VS Code-indstillinger.

## Forstå klienten

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) er den eneste udbyderfabrik. Den bruger OpenAI SDK og `DefaultAzureCredential` med en fornyende token-udbyder til cloud-inferens. Lokal inferens bruger et loopback OpenAI-kompatibelt endpoint og ingen cloud-legitimationsoplysninger. Fabrikken afviser manglende indstillinger og falder aldrig lydløst tilbage mellem udbydere.

V1 cloud-endpointet ender på `/openai/v1/`; en forældet `api-version`-parameter er ikke nødvendig. Se [den officielle migrationsvejledning](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) og [v1 autentificeringsreference](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Prøv de relaterede Python-demonstrationer:

- [Generer kode fra en prompt](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Generer kode fra et diagrambillede](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Skærmbilleder og referencer

De gamle udbyder-skærmbilleder beskriver ikke længere opsætningen og vises ikke her.

[SKÆRMBILLEDE PÅKRÆVET: Foundry udrulnings-endpoint og Entra-autentificeret udvidelseskonfiguration.]

[SKÆRMBILLEDE PÅKRÆVET: @phicoding /help og /gen i Extension Development Host.]

[SKÆRMBILLEDE PÅKRÆVET: @phicoding /image med en vision-kompatibel Foundry Local model.]

- [Foundry Local CLI reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Opret en VS Code-udvidelse](https://code.visualstudio.com/api/get-started/your-first-extension).
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->