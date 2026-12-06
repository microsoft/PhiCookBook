# Phi coding assistant for Visual Studio Code

Create Copilot Chat participant wey dey generate code from text or chart image. Na Microsoft Foundry Models be di default provider; Microsoft Foundry Local na optional provider wey dey run for device.

Dis sample bin dey use GitHub Models before, wey dem retire for July 2026.

## Wetin you need before you start

Install Node.js 22 LTS, npm and Visual Studio Code 1.102 or later, wit access to GitHub Copilot Chat. Di pinned SDKs need Node.js 22, including for di extension host. Di `/help` command dey use Copilot model; di `/gen` and `/image` commands dey use di Foundry provider wey you select.

For cloud inference, you need Azure subscription, Foundry resource and project, compatible text and vision model deployments, di Azure CLI, and **Cognitive Services OpenAI User** access for di resource. Follow di [shared Foundry setup](../../../../README-foundry.md) for deployment, RBAC, Entra ID authentication, model mappings, local installation, hardware and Codespaces instructions.

## Configure and run am

1. For terminal, open dis folder from your checkout:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Edit `.env` wit your resource endpoint and deployment names. Keep `MODEL_PROVIDER=foundry` and `FOUNDRY_AUTH=entra`. Sign in wit `az login` for dis environment. Di debugger dey read `.env`; keys no dey stored for VS Code settings. Di v1 endpoint no need dated API-version setting.
3. Open dis folder for VS Code. Run `npm run compile`, then press **F5** to launch di Extension Development Host.
4. For di new window, open Copilot Chat and try `@phicoding /help`, `@phicoding /gen Write a Python sorting function`, and `@phicoding /image https://YOUR-HOST/chart.png`. Use PNG or JPG URL wey you fit reach and wey contain sample data wey no sensitive.

Only when key authentication dey required, explicitly set `FOUNDRY_AUTH=api-key` and `FOUNDRY_API_KEY` for your ignored `.env`. Never commit di file.

## Use Foundry Local

Install di CLI and check di catalogue as di [local setup](../../../../README-foundry.md#set-up-local-inference) describe. Run `foundry server start`, `foundry model load phi-4-mini`, `foundry server status`, and `foundry model list --loaded --verbose`. Update `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Replace `PORT` and di model ID wit di CLI output, then restart di Extension Development Host. Phi-4-mini na text-only. For `/image`, load model wey im `foundry model info` output confirm say e support vision, for example `qwen3.5-9b` where e dey available, and set `FOUNDRY_LOCAL_VISION_MODEL` to im full loaded ID. Without am, di command go report missing configuration instead of sending images to text model or di cloud.

## Check di sample

```powershell
npm run test:unit
npm run lint
npm run package
```

Di unit tests dey exercise di factory and all three command handlers wit mock local HTTP endpoint and mock VS Code API. Dem no be evidence of real model inference or real Copilot session. Manually run all three commands above against your deployments and local models to check di generated output. `/gen` and `/image` dey return code; dem no dey execute generated functions.

[SCREENSHOT DEY NEEDED: Foundry configuration wey use Entra authentication and /gen output.]

[SCREENSHOT DEY NEEDED: Foundry Local vision model configuration and /image output.]

## Implementation and references

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) still hold di commands and prompts. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) put provider selection, credentials and model names for one place. Dem don remove di old token settings.

Check di [OpenAI SDK migration guide](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [v1 authentication reference](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [Foundry Local CLI reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) and [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
Disclaimer:
Dis dokument na AI translate wit Co-op Translator (https://github.com/Azure/co-op-translator). Even though we dey try make am correct, abeg sabi say automatic translation fit get mistakes or wrong parts. Di original dokument for im native language na di main authoritative source. If na serious or important matter, make you use professional human translator. We no go responsible for any misunderstanding or wrong interpretation wey fit come from this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->