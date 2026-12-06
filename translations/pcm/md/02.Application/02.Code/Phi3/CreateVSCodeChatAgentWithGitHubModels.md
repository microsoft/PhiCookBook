# Create Visual Studio Code Copilot Chat agent wit Phi and Microsoft Foundry

Extend Copilot Chat wit `@phicoding`, participant wey dey generate code from natural-language prompt or chart image. Use Microsoft Foundry Models for cloud inference, or Microsoft Foundry Local for inference wey dey run for device.

Dis sample bin dey use GitHub Models before, wey dem retire for July 2026.

## Explore di commands

| Command | How e dey behave |
|---|---|
| `@phicoding /help` | E dey introduce di assistant through di VS Code Copilot language-model API. E need Copilot access. |
| `@phicoding /gen <prompt>` | E dey generate code wit di configured text model. |
| `@phicoding /image <url>` | E dey generate code to recreate chart wit model wey support vision and PNG or JPG URL. |

Di participant registration, prompts and generation parameters still dey for [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). These commands dey return generated text, dem no dey return executable tool calls. Review generated code before you run am.

## Set up di models

Follow di [Foundry setup and model mappings](../../../../code/README-foundry.md). Wetin you need for cloud na Azure subscription, Foundry resource and project, compatible text and image model deployments, and **Cognitive Services OpenAI User** access for di resource for di OpenAI v1 endpoint. Sign in wit `az login`. Entra ID na di default; API key na explicit fallback.

Di former `Phi-3.5-mini-instruct` model map to text deployment like `Phi-4-mini-instruct`. Di former `Phi-3.5-vision-instruct` map to deployment wey fit handle image like `Phi-4-multimodal-instruct`. Check regional availability and v1 endpoint support for di deployment wey you choose; di configured value na your deployment name, e no be model ID wey get provider prefix.

For local use, install Foundry Local and check im catalogue. Start wit `foundry model load phi-4-mini` for text. For images, select model wey explicitly advertise vision support, like `qwen3.5-9b` where e dey available. Di shared setup describe hardware and download requirements; no use text-only model replace `/image`.

## Run di extension

1. Clone dis repository and open [di extension folder](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) for Visual Studio Code.
2. Install Node.js 22 LTS and npm. For di extension folder, run `npm ci`.
3. Copy `.env.sample` to `.env`. Set `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` and `FOUNDRY_VISION_DEPLOYMENT`, or select `MODEL_PROVIDER=foundry-local` and configure di local endpoint and full loaded model IDs.
4. Run `npm run compile`, then press **F5**. For di Extension Development Host, open Copilot Chat and try di three commands above.

Di [sample README](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) contain complete configuration and validation steps. Di debugger dey read di ignored `.env`; secrets no suppose dey for VS Code settings again.

## Understand di client

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) na di single provider factory. E dey use OpenAI SDK and `DefaultAzureCredential` wit token provider wey dey refresh for cloud inference. Local inference dey use loopback OpenAI-compatible endpoint and no dey use cloud credentials. Di factory dey reject missing settings and e no dey ever silently fall back between providers.

Di v1 cloud endpoint dey end wit `/openai/v1/`; dated `api-version` parameter no dey needed. Check di [official migration guide](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) and [v1 authentication reference](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Try di related Python demonstrations:

- [Generate code from prompt](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Generate code from chart image](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Screenshots and references

Di old provider screenshots no dey describe di setup again and dem no show dem here.

[SCREENSHOT DEY NEEDED: Foundry deployment endpoint and extension configuration wey use Entra authentication.]

[SCREENSHOT DEY NEEDED: @phicoding /help and /gen for di Extension Development Host.]

[SCREENSHOT DEY NEEDED: @phicoding /image wey dey use Foundry Local model wey support vision.]

- [Foundry Local CLI reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Create VS Code extension](https://code.visualstudio.com/api/get-started/your-first-extension).
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->