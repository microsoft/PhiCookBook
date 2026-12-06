# Create a Visual Studio Code Copilot Chat agent with Phi and Microsoft Foundry

Extend Copilot Chat with `@phicoding`, a participant that generates code from a natural-language prompt or a chart image. Use Microsoft Foundry Models for cloud inference, or Microsoft Foundry Local for on-device inference.

This sample previously used GitHub Models, which was retired in July 2026.

## Explore the commands

| Command | Behaviour |
|---|---|
| `@phicoding /help` | Introduces the assistant through the VS Code Copilot language-model API. Requires Copilot access. |
| `@phicoding /gen <prompt>` | Generates code using the configured text model. |
| `@phicoding /image <url>` | Generates chart-recreation code using a vision-capable model and a PNG or JPG URL. |

The participant registration, prompts and generation parameters remain in [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). These commands return generated text, not executable tool calls. Review generated code before running it.

## Set up the models

Follow the [Foundry setup and model mappings](../../../../code/README-foundry.md). Cloud prerequisites are an Azure subscription, a Foundry resource and project, compatible text and image model deployments, and **Cognitive Services OpenAI User** access on the resource for the OpenAI v1 endpoint. Sign in with `az login`. Entra ID is the default; an API key is an explicit fallback.

The former `Phi-3.5-mini-instruct` model maps to a text deployment such as `Phi-4-mini-instruct`. The former `Phi-3.5-vision-instruct` maps to an image-capable deployment such as `Phi-4-multimodal-instruct`. Check regional availability and v1 endpoint support for the deployment you choose; the configured value is your deployment name, not a provider-prefixed model ID.

For local use, install Foundry Local and inspect its catalogue. Start with `foundry model load phi-4-mini` for text. For images, select a model that explicitly advertises vision support, such as `qwen3.5-9b` where available. Hardware and download requirements are described in the shared setup; don't substitute a text-only model for `/image`.

## Run the extension

1. Clone this repository and open [the extension folder](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) in Visual Studio Code.
2. Install Node.js 22 LTS and npm. In the extension folder, run `npm ci`.
3. Copy `.env.sample` to `.env`. Set `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` and `FOUNDRY_VISION_DEPLOYMENT`, or select `MODEL_PROVIDER=foundry-local` and configure the local endpoint and full loaded model IDs.
4. Run `npm run compile`, then press **F5**. In the Extension Development Host, open Copilot Chat and try the three commands above.

The [sample README](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) contains complete configuration and validation steps. The debugger reads the ignored `.env`; secrets no longer belong in VS Code settings.

## Understand the client

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) is the single provider factory. It uses the OpenAI SDK and `DefaultAzureCredential` with a refreshing token provider for cloud inference. Local inference uses a loopback OpenAI-compatible endpoint and no cloud credentials. The factory rejects missing settings and never silently falls back between providers.

The v1 cloud endpoint ends in `/openai/v1/`; a dated `api-version` parameter isn't needed. See the [official migration guide](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) and [v1 authentication reference](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Try the related Python demonstrations:

- [Generate code from a prompt](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Generate code from a chart image](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Screenshots and references

The old provider screenshots no longer describe the setup and aren't shown here.

[SCREENSHOT NEEDED: Foundry deployment endpoint and Entra-authenticated extension configuration.]

[SCREENSHOT NEEDED: @phicoding /help and /gen in the Extension Development Host.]

[SCREENSHOT NEEDED: @phicoding /image using a vision-capable Foundry Local model.]

- [Foundry Local CLI reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Create a VS Code extension](https://code.visualstudio.com/api/get-started/your-first-extension).
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->