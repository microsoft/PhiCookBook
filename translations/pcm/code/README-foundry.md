# Run di migrated Phi samples wit Microsoft Foundry

These samples dey use OpenAI SDK wit Microsoft Foundry Models by default, or Microsoft Foundry Local for your device. Dis sample collection bin dey use GitHub Models before, wey dem retire for July 2026.

## Set up cloud inference

1. Use Azure subscription and create resource and project for [Microsoft Foundry](https://ai.azure.com). Follow [Deploy Foundry Models](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) to deploy chat model. Deploy model wey fit handle image too for di vision examples.
2. Ask your resource administrator to grant your identity **Cognitive Services OpenAI User** for di resource for di OpenAI v1 endpoint, as di [v1 prerequisites](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) describe. Project access alone no enough for resource-level inference.
3. Install di [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) and sign in wit `az login`. Select di subscription wey contain your resource wit `az account set --subscription <subscription-id>`.
4. Copy di resource OpenAI-compatible endpoint from im deployment details. Use `https://<resource>.openai.azure.com/openai/v1/` or `https://<resource>.services.ai.azure.com/openai/v1/`, no use project URL or legacy inference endpoint.
5. For di terminal wey go start your notebook server or VS Code, set these variables. Replace di placeholders wit your resource and deployment names.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

For bash, use `export NAME="value"` for di same variables. Di helpers dey use `DefaultAzureCredential` and token provider wey dey refresh wit `https://ai.azure.com/.default`. Di [v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) put im version inside di URL: dated `api-version` query parameter no dey required.

If your environment need key, explicitly set `FOUNDRY_AUTH=api-key` and supply `FOUNDRY_API_KEY` through di process environment or secret store. Key wey dey present no dey automatically override Entra ID. No put keys for VS Code settings, notebooks, output cells or source control. Di [environment template](../../../code/.env.sample) contain only placeholders; Python dey read process variables, e no dey automatically read `.env` files.

## Choose di equivalent model

Deployment names na names wey you choose, dem no be catalogue IDs. Availability and deployment types dey vary by region; confirm say di deployment wey you select expose di v1 Chat Completions API before you run sample.

| Previous model | Cloud deployment to configure | Local choice |
|---|---|---|
| `Phi-3.5-mini-instruct` | Deployment of `Phi-4-mini-instruct`, or supported text chat equivalent | `phi-4-mini` alias |
| `Phi-3.5-vision-instruct` | Deployment of `Phi-4-multimodal-instruct`, or supported image-input equivalent | Vision model wey you explicitly configure, like `qwen3.5-9b` if dem list am wit vision support |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Deployment of di corresponding reasoning model | Reasoning model from di catalogue; `phi-4-mini` na only instruct baseline, e no be equivalent replacement for reasoning |

Di [Microsoft model catalogue](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) document di input capabilities of Phi. Text-only models no fit replace vision models. Di Copilot sample no get function-calling tools: `/gen` and `/image` dey send chat requests, while `/help` still dey use di VS Code Copilot language-model API.

> [!IMPORTANT]
> Check di [model retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) before you provision workshop. As dem check am on 4 December 2026, dem schedule di listed Phi-4 cloud offers to retire on 17 January 2027. These mappings describe current capabilities, dem no mean say di models go dey available forever. Di Managed Compute replacement wey dem suggest no be drop-in resource-v1 endpoint for dis factory. Select compatible cloud deployment wey dey available or use Foundry Local, and validate di model capabilities again before di workshop.

<a id="set-up-local-inference"></a>

## Set up local inference

Follow di [Foundry Local CLI reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). For Windows, install wit `winget install Microsoft.FoundryLocal`, then reopen your terminal. For macOS Apple Silicon, use `brew tap microsoft/foundrylocal` followed by `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

You fit also use `foundry run phi-4-mini` to download and start interactive chat. Di current CLI dey use `foundry model load` for server inference; `foundry model run` command no dey. Copy di public API URL and di full loaded model ID, including any version suffix, instead of passing di alias to di OpenAI SDK.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Di endpoint must be loopback HTTP. Local requests dey use dummy SDK key and dem no dey ever send cloud credentials or silently fall back to di cloud. Azure subscription no dey required for local model inference.

For `/image` or vision notebook, first check `foundry model info qwen3.5-9b`. If di catalogue report vision support and your hardware fit load am, run `foundry model load qwen3.5-9b` and set `FOUNDRY_LOCAL_VISION_MODEL` to im full loaded ID. Without dis variable, image requests go fail wit configuration error. Text-only Phi model no fit replace model for image understanding.

### Hardware

Use supported Windows x64/Arm64 or macOS Apple Silicon device. Compatible CPU variant no need dedicated GPU or NPU; check [Foundry Local prerequisites](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

For dis workshop, plan for **16 GB system RAM** and enough free disk space for di model and runtime wey you select. Dis na sample recommendation, e no be manufacturer-certified minimum. Di catalogue wey dem inspect list Phi-4-mini CPU download of about 4.8 GB and Qwen3.5-9B CUDA download of about 7 GB. For smaller text-only smoke test, di `qwen2.5-0.5b-instruct-generic-cpu:4` variant na about 822 MB and e no need GPU-driver dependencies; e no be equivalent for Phi or reasoning quality. Download size no be peak RAM or VRAM: context length, image inputs and execution provider dey add overhead. Di official pages no specify universal minimum for each model; check `foundry model info <alias>` and confirm say e fit load for di target hardware.

Di Qwen3.5-9B CUDA variant load for di validation machine but inference fail wit cuDNN Flash Attention error. Smaller `qwen3.5-0.8b-generic-cpu:3` alternative of approximately 1 GB return text but talk say dem no supply image, both wit inline image data and di extension image-URL request. Neither of di two vision paths pass for di Foundry Local runtime wey dem install. Use verified cloud deployment wey fit handle image for di vision walkthrough until you validate local image understanding for your target runtime. Successful model load or HTTP 200 response no prove say e understand image.

## Run di Python notebooks

From di repository root, create Python 3.12 or later virtual environment, then install di pinned inference dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

For macOS or Linux, activate wit `source .venv/bin/activate`. Set di provider variables before you start di notebook server. Open di notebook from dis checkout and select dis environment kernel. Each migrated notebook dey locate [foundry_client.py](../../../code/foundry_client.py) from im current working directory, wey must dey inside di checkout. Run cells in order. Di notebook setup cell dey install additional pinned packages where dem dey needed.

Review generated code before you execute am, especially di vision demonstration `exec` cell. E no dey sandboxed.

To run di offline factory and RAG regression checks from di repository root:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

These checks dey use mocks for cloud inference and search. Dem no replace live deployment or index walkthrough.

## Codespaces and continuous integration

Di repository devcontainer provide Python, but e no provide all extension-development tools. For di TypeScript sample, first install Node.js 22 LTS and Azure CLI for di development environment. Sign in wit `az login` inside Codespaces, and configure di same endpoint and deployment variables wey no be secrets. Cloud inference dey incur Azure charges; Codespaces no provide free model inference.

Foundry Local dey run for di machine wey host di extension or notebook kernel, no be for your browser computer. No point Codespace `localhost` to model wey dey run for your laptop. Use supported local OS for di on-device path.

No sample workflow need model secret. For unattended cloud tests, use federated workload identity wit appropriate RBAC and environment configuration; no introduce personal access token. Keep offline tests separate from billable live tests wey person choose to run.

## Official API references

| Item | Reference wey dem check |
|---|---|
| OpenAI SDK migration, Python and JavaScript packages | [Migration guide](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Endpoint, versioning, token scope and RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi deployment names and resource-v1 consumption | [Deploy models wit Azure CLI or Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Lifecycle of current cloud offers | [Model retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` and JavaScript client | [Languages wey dem support](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` installation, model loading, IDs and local API | [CLI reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python client factory and focused checks | [Implementation](../../../code/foundry_client.py), [tests](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**: AI help prepare dis translation. If any difference dey, use di original English document.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->