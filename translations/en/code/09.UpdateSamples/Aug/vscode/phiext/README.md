# Phi coding assistant for Visual Studio Code

Create a Copilot Chat participant that generates code from text or a chart image. Microsoft Foundry Models is the default provider; Microsoft Foundry Local is the optional on-device provider.

This sample previously used GitHub Models, which was retired in July 2026.

## Prerequisites

Install Node.js 22 LTS, npm and Visual Studio Code 1.102 or later with GitHub Copilot Chat access. The pinned SDKs require Node.js 22, including in the extension host. The `/help` command uses a Copilot model; the `/gen` and `/image` commands use your selected Foundry provider.

For cloud inference, you need an Azure subscription, a Foundry resource and project, compatible text and vision model deployments, the Azure CLI, and **Cognitive Services OpenAI User** access on the resource. Follow the [shared Foundry setup](../../../../README-foundry.md) for deployment, RBAC, Entra ID authentication, model mappings, local installation, hardware and Codespaces instructions.

## Configure and run

1. In a terminal, open this folder from your checkout:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Edit `.env` with your resource endpoint and deployment names. Keep `MODEL_PROVIDER=foundry` and `FOUNDRY_AUTH=entra`. Sign in with `az login` in this environment. The debugger reads `.env`; keys aren't stored in VS Code settings. The v1 endpoint doesn't require a dated API-version setting.
3. Open this folder in VS Code. Run `npm run compile`, then press **F5** to launch the Extension Development Host.
4. In the new window, open Copilot Chat and try `@phicoding /help`, `@phicoding /gen Write a Python sorting function`, and `@phicoding /image https://YOUR-HOST/chart.png`. Use a reachable PNG or JPG URL containing non-sensitive sample data.

For key authentication only when required, explicitly set `FOUNDRY_AUTH=api-key` and `FOUNDRY_API_KEY` in your ignored `.env`. Never commit the file.

## Use Foundry Local

Install the CLI and inspect the catalogue as described in the [local setup](../../../../README-foundry.md#set-up-local-inference). Run `foundry server start`, `foundry model load phi-4-mini`, `foundry server status`, and `foundry model list --loaded --verbose`. Update `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Replace `PORT` and the model ID with the CLI output, then restart the Extension Development Host. Phi-4-mini is text-only. For `/image`, load a model whose `foundry model info` output confirms vision support, for example `qwen3.5-9b` where available, and set `FOUNDRY_LOCAL_VISION_MODEL` to its full loaded ID. Without it, the command reports a missing configuration instead of sending images to a text model or the cloud.

## Check the sample

```powershell
npm run test:unit
npm run lint
npm run package
```

The unit tests exercise the factory and all three command handlers with a mock local HTTP endpoint and a mock VS Code API. They aren't evidence of real model inference or a real Copilot session. Manually run all three commands above against your deployments and local models to check generated output. `/gen` and `/image` return code; they don't execute generated functions.

[SCREENSHOT NEEDED: Entra-authenticated Foundry configuration and /gen output.]

[SCREENSHOT NEEDED: Foundry Local vision model configuration and /image output.]

## Implementation and references

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) retains the commands and prompts. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) centralises provider selection, credentials and model names. The old token settings have been removed.

See the [OpenAI SDK migration guide](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [v1 authentication reference](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [Foundry Local CLI reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) and [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**: This English copy follows the source document.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->