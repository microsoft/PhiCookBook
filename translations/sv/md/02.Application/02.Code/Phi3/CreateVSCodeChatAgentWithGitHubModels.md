# Skapa en Copilot Chat-agent för Visual Studio Code med Phi och Microsoft Foundry

Utöka Copilot Chat med `@phicoding`, en deltagare som genererar kod utifrån en prompt på naturligt språk eller en diagrambild. Använd Microsoft Foundry Models för inferens i molnet eller Microsoft Foundry Local för inferens på enheten.

Det här exemplet använde tidigare GitHub Models, som avvecklades i juli 2026.

## Utforska kommandona

| Kommando | Funktion |
|---|---|
| `@phicoding /help` | Presenterar assistenten via VS Code Copilots språkmodells-API. Kräver åtkomst till Copilot. |
| `@phicoding /gen <prompt>` | Genererar kod med den konfigurerade textmodellen. |
| `@phicoding /image <url>` | Genererar kod som återskapar ett diagram med hjälp av en modell med bildstöd och en PNG- eller JPG-URL. |

Registreringen av deltagaren, promptarna och genereringsparametrarna finns kvar i [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). Dessa kommandon returnerar genererad text, inte körbara verktygsanrop. Granska genererad kod innan du kör den.

## Konfigurera modellerna

Följ [installationsguiden och modellmappningarna för Foundry](../../../../code/README-foundry.md). Förutsättningarna för molnet är en Azure-prenumeration, en Foundry-resurs och ett projekt, kompatibla distributioner av text- och bildmodeller samt åtkomst till **Cognitive Services OpenAI User** på resursen för OpenAI v1-slutpunkten. Logga in med `az login`. Entra ID är standard; en API-nyckel är en uttryckligen angiven reservlösning.

Den tidigare modellen `Phi-3.5-mini-instruct` motsvarar en textdistribution som `Phi-4-mini-instruct`. Den tidigare modellen `Phi-3.5-vision-instruct` motsvarar en distribution med bildstöd som `Phi-4-multimodal-instruct`. Kontrollera regional tillgänglighet och stöd för v1-slutpunkten för den distribution du väljer; det konfigurerade värdet är ditt distributionsnamn, inte ett modell-ID med leverantörsprefix.

För lokal användning installerar du Foundry Local och undersöker dess katalog. Börja med `foundry model load phi-4-mini` för text. För bilder väljer du en modell som uttryckligen anger stöd för bildtolkning, till exempel `qwen3.5-9b` där den är tillgänglig. Krav på maskinvara och nedladdning beskrivs i den gemensamma installationsguiden; ersätt inte `/image` med en modell som endast hanterar text.

## Kör tillägget

1. Klona den här lagringsplatsen och öppna [tilläggsmappen](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) i Visual Studio Code.
2. Installera Node.js 22 LTS och npm. Kör `npm ci` i tilläggsmappen.
3. Kopiera `.env.sample` till `.env`. Ange `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` och `FOUNDRY_VISION_DEPLOYMENT`, eller välj `MODEL_PROVIDER=foundry-local` och konfigurera den lokala slutpunkten och de fullständiga laddade modell-ID:na.
4. Kör `npm run compile` och tryck sedan på **F5**. Öppna Copilot Chat i Extension Development Host och prova de tre kommandona ovan.

[Exemplets README-fil](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) innehåller fullständiga steg för konfiguration och validering. Felsökaren läser den ignorerade `.env`; hemligheter ska inte längre finnas i VS Code-inställningarna.

## Förstå klienten

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) är den gemensamma leverantörsfabriken. Den använder OpenAI SDK och `DefaultAzureCredential` med en tokenleverantör som förnyar token för molninferens. Lokal inferens använder en OpenAI-kompatibel loopback-slutpunkt och inga autentiseringsuppgifter för molnet. Fabriken avvisar saknade inställningar och växlar aldrig tyst mellan leverantörer.

Molnslutpunkten för v1 slutar med `/openai/v1/`; en daterad `api-version`-parameter behövs inte. Se den [officiella migreringsguiden](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) och [referensen för v1-autentisering](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Prova de relaterade Python-demonstrationerna:

- [Generera kod från en prompt](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Generera kod från en diagrambild](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Skärmbilder och referenser

De gamla skärmbilderna av leverantören beskriver inte längre konfigurationen och visas inte här.

[SKÄRMBILD BEHÖVS: Foundry-distributionens slutpunkt och Entra-autentiserad tilläggskonfiguration.]

[SKÄRMBILD BEHÖVS: @phicoding /help och /gen i Extension Development Host.]

[SKÄRMBILD BEHÖVS: @phicoding /image med en Foundry Local-modell som har stöd för bildtolkning.]

- [CLI-referens för Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Skapa ett VS Code-tillägg](https://code.visualstudio.com/api/get-started/your-first-extension).
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->