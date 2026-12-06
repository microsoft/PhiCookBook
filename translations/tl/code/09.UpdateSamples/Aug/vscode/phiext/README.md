# Phi coding assistant para sa Visual Studio Code

Gumawa ng Copilot Chat participant na bumubuo ng code mula sa text o larawan ng chart. Ang Microsoft Foundry Models ang default na provider; ang Microsoft Foundry Local ang opsyonal na provider sa device.

Dati, GitHub Models ang gamit ng sample na ito, ngunit itinigil ito noong Hulyo 2026.

## Mga kinakailangan

I-install ang Node.js 22 LTS, npm at Visual Studio Code 1.102 o mas bago na may access sa GitHub Copilot Chat. Kinakailangan ng mga naka-pin na SDK ang Node.js 22, kasama na sa extension host. Gumagamit ang command na `/help` ng Copilot model; ginagamit naman ng mga command na `/gen` at `/image` ang napili mong Foundry provider.

Para sa cloud inference, kailangan mo ng Azure subscription, Foundry resource at project, mga compatible na text at vision model deployment, ang Azure CLI, at access sa **Cognitive Services OpenAI User** sa resource. Sundin ang [nakabahaging Foundry setup](../../../../README-foundry.md) para sa mga tagubilin sa deployment, RBAC, Entra ID authentication, model mapping, lokal na installation, hardware at Codespaces.

## I-configure at patakbuhin

1. Sa isang terminal, buksan ang folder na ito mula sa iyong checkout:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. I-edit ang `.env` gamit ang endpoint ng iyong resource at mga pangalan ng deployment. Panatilihin ang `MODEL_PROVIDER=foundry` at `FOUNDRY_AUTH=entra`. Mag-sign in gamit ang `az login` sa environment na ito. Binabasa ng debugger ang `.env`; hindi iniimbak ang mga key sa mga setting ng VS Code. Hindi kailangan ng v1 endpoint ang setting ng API version na may petsa.
3. Buksan ang folder na ito sa VS Code. Patakbuhin ang `npm run compile`, pagkatapos ay pindutin ang **F5** para ilunsad ang Extension Development Host.
4. Sa bagong window, buksan ang Copilot Chat at subukan ang `@phicoding /help`, `@phicoding /gen Write a Python sorting function`, at `@phicoding /image https://YOUR-HOST/chart.png`. Gumamit ng naaabot na PNG o JPG URL na may sample na data na hindi sensitibo.

Para lamang sa key authentication kapag kinakailangan, tahasang itakda ang `FOUNDRY_AUTH=api-key` at `FOUNDRY_API_KEY` sa iyong naka-ignore na `.env`. Huwag kailanman i-commit ang file.

## Gamitin ang Foundry Local

I-install ang CLI at suriin ang catalog gaya ng inilalarawan sa [lokal na setup](../../../../README-foundry.md#set-up-local-inference). Patakbuhin ang `foundry server start`, `foundry model load phi-4-mini`, `foundry server status`, at `foundry model list --loaded --verbose`. I-update ang `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Palitan ang `PORT` at ang model ID gamit ang output ng CLI, pagkatapos ay i-restart ang Extension Development Host. Para lamang sa text ang Phi-4-mini. Para sa `/image`, mag-load ng model na ang output ng `foundry model info` ay nagpapatunay na suportado nito ang vision, halimbawa ang `qwen3.5-9b` kung available, at itakda ang `FOUNDRY_LOCAL_VISION_MODEL` sa buong ID nito matapos i-load. Kung wala ito, mag-uulat ang command ng kulang na configuration sa halip na magpadala ng mga larawan sa text model o sa cloud.

## Suriin ang sample

```powershell
npm run test:unit
npm run lint
npm run package
```

Sinusubukan ng mga unit test ang factory at lahat ng tatlong command handler gamit ang mock na lokal na HTTP endpoint at mock na VS Code API. Hindi ito patunay ng aktuwal na model inference o tunay na Copilot session. Manu-manong patakbuhin ang lahat ng tatlong command sa itaas laban sa iyong mga deployment at lokal na model upang suriin ang nabuong output. Code ang ibinabalik ng `/gen` at `/image`; hindi nila pinapatakbo ang mga nabuong function.

[KINAKAILANGAN NG SCREENSHOT: Foundry configuration na gumagamit ng Entra authentication at output ng /gen.]

[KINAKAILANGAN NG SCREENSHOT: Configuration ng vision model sa Foundry Local at output ng /image.]

## Implementation at mga reference

Nananatili sa [extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) ang mga command at prompt. Sentralisado sa [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) ang pagpili ng provider, mga credential at pangalan ng model. Inalis na ang mga lumang setting ng token.

Tingnan ang [gabay sa paglipat sa OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [reference sa v1 authentication](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [reference sa Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) at [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**: Inihanda ang saling ito sa tulong ng AI. Kung may pagkakaiba, sumangguni sa orihinal na dokumento sa Ingles.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->