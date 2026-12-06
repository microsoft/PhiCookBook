# Run the migrated Phi samples with Microsoft Foundry

These samples use the OpenAI SDK with Microsoft Foundry Models by default, or Microsoft Foundry Local on your device. This sample collection previously used GitHub Models, which was retired in July 2026.

## Set up cloud inference

1. Use an Azure subscription and create a resource and project in [Microsoft Foundry](https://ai.azure.com). Follow [Deploy Foundry Models](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) to deploy a chat model. Deploy an image-capable model as well for the vision examples.
2. Ask your resource administrator to grant your identity **Cognitive Services OpenAI User** on the resource for the OpenAI v1 endpoint, as described in the [v1 prerequisites](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). Project access alone isn't sufficient for resource-level inference.
3. Install the [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) and sign in with `az login`. Select the subscription containing your resource with `az account set --subscription <subscription-id>`.
4. Copy the resource's OpenAI-compatible endpoint from its deployment details. Use `https://<resource>.openai.azure.com/openai/v1/` or `https://<resource>.services.ai.azure.com/openai/v1/`, not a project URL or a legacy inference endpoint.
5. In the terminal that will start your notebook server or VS Code, set the following variables. Replace the placeholders with your resource and deployment names.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

In bash, use `export NAME="value"` for the same variables. The helpers use `DefaultAzureCredential` and a refreshing token provider with `https://ai.azure.com/.default`. The [v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) embeds its version in the URL: no dated `api-version` query parameter is required.

If your environment requires a key, explicitly set `FOUNDRY_AUTH=api-key` and supply `FOUNDRY_API_KEY` through the process environment or a secret store. A present key never overrides Entra ID automatically. Don't put keys in VS Code settings, notebooks, output cells or source control. The [environment template](../../../code/.env.sample) contains placeholders only; Python reads process variables, not `.env` files automatically.

## Choose the equivalent model

Deployment names are names you choose, not catalogue IDs. Availability and deployment types vary by region; verify that your selected deployment exposes the v1 Chat Completions API before running a sample.

| Previous model | Cloud deployment to configure | Local choice |
|---|---|---|
| `Phi-3.5-mini-instruct` | A deployment of `Phi-4-mini-instruct`, or a supported text chat equivalent | `phi-4-mini` alias |
| `Phi-3.5-vision-instruct` | A deployment of `Phi-4-multimodal-instruct`, or a supported image-input equivalent | An explicitly configured vision model, such as `qwen3.5-9b` if listed with vision support |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | A deployment of the corresponding reasoning model | A catalogue reasoning model; `phi-4-mini` is only an instruct baseline, not a reasoning-equivalent replacement |

The [Microsoft model catalogue](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) documents Phi input capabilities. Text-only models can't replace vision models. The Copilot sample has no function-calling tools: `/gen` and `/image` send chat requests, while `/help` continues to use the VS Code Copilot language-model API.

> [!IMPORTANT]
> Check the [model retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) before provisioning a workshop. As checked on 4 December 2026, the listed Phi-4 cloud offers are scheduled to retire on 17 January 2027. These mappings describe current capabilities, not indefinite availability. The suggested Managed Compute replacement isn't a drop-in resource-v1 endpoint for this factory. Select an available, compatible cloud deployment or use Foundry Local, and revalidate model capabilities before the workshop.

<a id="set-up-local-inference"></a>

## Set up local inference

Follow the [Foundry Local CLI reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). On Windows, install with `winget install Microsoft.FoundryLocal`, then reopen your terminal. On macOS Apple Silicon, use `brew tap microsoft/foundrylocal` followed by `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Alternatively, `foundry run phi-4-mini` downloads and starts an interactive chat. The current CLI uses `foundry model load` for server inference; there is no `foundry model run` command. Copy the public API URL and the full loaded model ID, including any version suffix, rather than passing the alias to the OpenAI SDK.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

The endpoint must be loopback HTTP. Local requests use a dummy SDK key and never send cloud credentials or silently fall back to the cloud. No Azure subscription is required for local model inference.

For `/image` or a vision notebook, first inspect `foundry model info qwen3.5-9b`. If the catalogue reports vision support and your hardware can load it, run `foundry model load qwen3.5-9b` and set `FOUNDRY_LOCAL_VISION_MODEL` to its full loaded ID. Without this variable, image requests fail with a configuration error. A text-only Phi model isn't a replacement for image understanding.

### Hardware

Use a supported Windows x64/Arm64 or macOS Apple Silicon device. A compatible CPU variant doesn't require a dedicated GPU or NPU; see [Foundry Local prerequisites](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

For this workshop, plan for **16 GB system RAM** and enough free disk for the selected model and runtime. This is a sample recommendation, not a manufacturer-certified minimum. The inspected catalogue lists a Phi-4-mini CPU download of about 4.8 GB and a Qwen3.5-9B CUDA download of about 7 GB. For a smaller text-only smoke test, the `qwen2.5-0.5b-instruct-generic-cpu:4` variant is about 822 MB and avoids GPU-driver dependencies; it isn't a Phi or reasoning-quality equivalent. Download size isn't peak RAM or VRAM: context length, image inputs and execution provider add overhead. The official pages don't specify a universal per-model minimum; inspect `foundry model info <alias>` and verify a load on the target hardware.

The Qwen3.5-9B CUDA variant loaded on the validation machine but inference failed with a cuDNN Flash Attention error. A smaller, approximately 1 GB `qwen3.5-0.8b-generic-cpu:3` alternative returned text but said no image was supplied, with both inline image data and the extension's image-URL request. Neither vision path passed on the installed Foundry Local runtime. Use a verified image-capable cloud deployment for the vision walkthrough until you validate local image understanding on your target runtime. A successful model load or HTTP 200 response isn't proof of image understanding.

## Run the Python notebooks

From the repository root, create a Python 3.12 or later virtual environment, then install the pinned inference dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

On macOS or Linux, activate with `source .venv/bin/activate`. Set the provider variables before starting the notebook server. Open the notebook from this checkout and select this environment's kernel. Each migrated notebook locates [foundry_client.py](../../../code/foundry_client.py) from its current working directory, which must be inside the checkout. Run cells in order. Additional pinned packages are installed by the notebook's setup cell where needed.

Review generated code before executing it, especially the vision demonstration's `exec` cell. It isn't sandboxed.

To run the offline factory and RAG regression checks from the repository root:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

These checks use mocks for cloud inference and search. They don't replace a live deployment or index walkthrough.

## Codespaces and continuous integration

The repository devcontainer provides Python, not all extension-development tools. For the TypeScript sample, install Node.js 22 LTS and the Azure CLI in the development environment first. Sign in with `az login` inside Codespaces, and configure the same non-secret endpoint and deployment variables. Cloud inference incurs Azure charges; Codespaces doesn't provide free model inference.

Foundry Local runs on the machine hosting the extension or notebook kernel, not on your browser's computer. Don't point a Codespace's `localhost` at a model running on your laptop. Use a supported local OS for the on-device path.

No sample workflow requires a model secret. For unattended cloud tests, use a federated workload identity with appropriate RBAC and environment configuration; don't introduce a personal access token. Keep offline tests separate from opt-in billable live tests.

## Official API references

| Item | Reference checked |
|---|---|
| OpenAI SDK migration, Python and JavaScript packages | [Migration guide](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Endpoint, versioning, token scope and RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi deployment names and resource-v1 consumption | [Deploy models with Azure CLI or Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Current cloud offer lifecycle | [Model retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` and JavaScript client | [Supported languages](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` installation, model loading, IDs and local API | [CLI reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python client factory and focused checks | [Implementation](../../../code/foundry_client.py), [tests](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**: This English copy follows the source document.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->