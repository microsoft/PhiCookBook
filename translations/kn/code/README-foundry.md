# ವಲಸೆ ಮಾಡಲಾದ Phi ಮಾದರಿಗಳನ್ನು Microsoft Foundry ಜೊತೆಗೆ ರನ್ ಮಾಡಿ

ಈ ಮಾದರಿಗಳು ಡೀಫಾಲ್ಟ್ ಆಗಿ Microsoft Foundry Models ಜೊತೆಗೆ OpenAI SDK ಅನ್ನು ಅಥವಾ ನಿಮ್ಮ ಸಾಧನದಲ್ಲಿ Microsoft Foundry Local ಅನ್ನು ಬಳಸುತ್ತವೆ. ಈ ಮಾದರಿ ಸಂಗ್ರಹವು ಹಿಂದೆ GitHub Models ಅನ್ನು ಬಳಸುತ್ತಿತ್ತು; ಆ ಸೇವೆಯನ್ನು ಜುಲೈ 2026ರಲ್ಲಿ ನಿವೃತ್ತಿಗೊಳಿಸಲಾಯಿತು.

## ಕ್ಲೌಡ್ ಇನ್ಫರೆನ್ಸ್ ಸೆಟಪ್ ಮಾಡಿ

1. Azure ಚಂದಾದಾರಿಕೆ ಬಳಸಿ ಮತ್ತು [Microsoft Foundry](https://ai.azure.com) ನಲ್ಲಿ ಸಂಪನ್ಮೂಲ ಹಾಗೂ ಯೋಜನೆಯನ್ನು ರಚಿಸಿ. ಚಾಟ್ ಮಾದರಿಯನ್ನು ನಿಯೋಜಿಸಲು [Foundry Models ನಿಯೋಜನೆ](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) ಮಾರ್ಗದರ್ಶಿ ಅನುಸರಿಸಿ. ದೃಶ್ಯ ಉದಾಹರಣೆಗಳಿಗಾಗಿ ಚಿತ್ರವನ್ನು ನಿರ್ವಹಿಸಬಲ್ಲ ಮಾದರಿಯನ್ನೂ ನಿಯೋಜಿಸಿ.
2. [v1 ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳಲ್ಲಿ](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) ವಿವರಿಸಿದಂತೆ, OpenAI v1 ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಾಗಿ ಸಂಪನ್ಮೂಲದಲ್ಲಿ ನಿಮ್ಮ ಗುರುತಿಗೆ **Cognitive Services OpenAI User** ನೀಡುವಂತೆ ಸಂಪನ್ಮೂಲ ನಿರ್ವಾಹಕರನ್ನು ಕೇಳಿ. ಸಂಪನ್ಮೂಲ ಮಟ್ಟದ ಇನ್ಫರೆನ್ಸ್‌ಗೆ ಯೋಜನೆಯ ಪ್ರವೇಶ ಮಾತ್ರ ಸಾಕಾಗುವುದಿಲ್ಲ.
3. [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) ಸ್ಥಾಪಿಸಿ ಮತ್ತು `az login` ಬಳಸಿ ಸೈನ್ ಇನ್ ಮಾಡಿ. `az account set --subscription <subscription-id>` ಬಳಸಿ ನಿಮ್ಮ ಸಂಪನ್ಮೂಲವಿರುವ ಚಂದಾದಾರಿಕೆಯನ್ನು ಆಯ್ಕೆ ಮಾಡಿ.
4. ಸಂಪನ್ಮೂಲದ ನಿಯೋಜನೆ ವಿವರಗಳಿಂದ ಅದರ OpenAI-ಹೊಂದಾಣಿಕೆಯ ಎಂಡ್‌ಪಾಯಿಂಟ್ ನಕಲಿಸಿ. `https://<resource>.openai.azure.com/openai/v1/` ಅಥವಾ `https://<resource>.services.ai.azure.com/openai/v1/` ಬಳಸಿ; ಯೋಜನೆಯ URL ಅಥವಾ ಹಳೆಯ ಇನ್ಫರೆನ್ಸ್ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಬಳಸಬೇಡಿ.
5. ನಿಮ್ಮ ನೋಟ್‌ಬುಕ್ ಸರ್ವರ್ ಅಥವಾ VS Code ಅನ್ನು ಪ್ರಾರಂಭಿಸುವ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ಈ ವೇರಿಯಬಲ್‌ಗಳನ್ನು ಹೊಂದಿಸಿ. ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್‌ಗಳನ್ನು ನಿಮ್ಮ ಸಂಪನ್ಮೂಲ ಮತ್ತು ನಿಯೋಜನೆ ಹೆಸರುಗಳಿಂದ ಬದಲಿಸಿ.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

bash ನಲ್ಲಿ, ಅದೇ ವೇರಿಯಬಲ್‌ಗಳಿಗೆ `export NAME="value"` ಬಳಸಿ. ಸಹಾಯಕಗಳು `DefaultAzureCredential` ಮತ್ತು `https://ai.azure.com/.default` ಜೊತೆಗೆ ಟೋಕನ್ ನವೀಕರಿಸುವ ಪೂರೈಕೆದಾರರನ್ನು ಬಳಸುತ್ತವೆ. [v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) ತನ್ನ ಆವೃತ್ತಿಯನ್ನು URL ನಲ್ಲಿ ಅಳವಡಿಸುತ್ತದೆ: ದಿನಾಂಕವಿರುವ `api-version` ಕ್ವೆರಿ ಪ್ಯಾರಾಮೀಟರ್ ಅಗತ್ಯವಿಲ್ಲ.

ನಿಮ್ಮ ಪರಿಸರಕ್ಕೆ ಕೀ ಅಗತ್ಯವಿದ್ದರೆ, `FOUNDRY_AUTH=api-key` ಅನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಹೊಂದಿಸಿ ಮತ್ತು ಪ್ರಕ್ರಿಯೆಯ ಪರಿಸರ ಅಥವಾ ರಹಸ್ಯ ಸಂಗ್ರಹದ ಮೂಲಕ `FOUNDRY_API_KEY` ಒದಗಿಸಿ. ಕೀ ಇದ್ದರೂ ಅದು Entra ID ಅನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಅತಿಕ್ರಮಿಸುವುದಿಲ್ಲ. ಕೀಗಳನ್ನು VS Code ಸೆಟ್ಟಿಂಗ್‌ಗಳು, ನೋಟ್‌ಬುಕ್‌ಗಳು, ಔಟ್‌ಪುಟ್ ಸೆಲ್‌ಗಳು ಅಥವಾ ಮೂಲ ಕೋಡ್ ನಿಯಂತ್ರಣದಲ್ಲಿ ಇರಿಸಬೇಡಿ. [ಪರಿಸರ ಟೆಂಪ್ಲೇಟ್](../../../code/.env.sample) ಪ್ಲೇಸ್‌ಹೋಲ್ಡರ್‌ಗಳನ್ನು ಮಾತ್ರ ಒಳಗೊಂಡಿದೆ; Python ಪ್ರಕ್ರಿಯೆಯ ವೇರಿಯಬಲ್‌ಗಳನ್ನು ಓದುತ್ತದೆ, `.env` ಫೈಲ್‌ಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಓದುವುದಿಲ್ಲ.

## ಸಮಾನವಾದ ಮಾದರಿಯನ್ನು ಆಯ್ಕೆ ಮಾಡಿ

ನಿಯೋಜನೆ ಹೆಸರುಗಳು ನೀವು ಆಯ್ಕೆ ಮಾಡುವ ಹೆಸರುಗಳಾಗಿವೆ, ಕ್ಯಾಟಲಾಗ್ IDಗಳಲ್ಲ. ಲಭ್ಯತೆ ಮತ್ತು ನಿಯೋಜನೆಯ ಪ್ರಕಾರಗಳು ಪ್ರದೇಶಕ್ಕೆ ಅನುಗುಣವಾಗಿ ಬದಲಾಗುತ್ತವೆ; ಮಾದರಿಯನ್ನು ರನ್ ಮಾಡುವ ಮೊದಲು ನೀವು ಆಯ್ಕೆ ಮಾಡಿದ ನಿಯೋಜನೆಯು v1 Chat Completions API ಅನ್ನು ಒದಗಿಸುತ್ತದೆ ಎಂದು ಪರಿಶೀಲಿಸಿ.

| ಹಿಂದಿನ ಮಾದರಿ | ಸಂರಚಿಸಬೇಕಾದ ಕ್ಲೌಡ್ ನಿಯೋಜನೆ | ಸ್ಥಳೀಯ ಆಯ್ಕೆ |
|---|---|---|
| `Phi-3.5-mini-instruct` | `Phi-4-mini-instruct` ನ ನಿಯೋಜನೆ ಅಥವಾ ಬೆಂಬಲಿತ ಸಮಾನ ಪಠ್ಯ ಚಾಟ್ ಮಾದರಿ | `phi-4-mini` ಅಲಿಯಾಸ್ |
| `Phi-3.5-vision-instruct` | `Phi-4-multimodal-instruct` ನ ನಿಯೋಜನೆ ಅಥವಾ ಬೆಂಬಲಿತ ಸಮಾನ ಚಿತ್ರ ಇನ್‌ಪುಟ್ ಮಾದರಿ | ದೃಶ್ಯ ಬೆಂಬಲದೊಂದಿಗೆ ಪಟ್ಟಿಯಲ್ಲಿದ್ದರೆ `qwen3.5-9b` ನಂತಹ ಸ್ಪಷ್ಟವಾಗಿ ಸಂರಚಿಸಲಾದ ದೃಶ್ಯ ಮಾದರಿ |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | ಅನುಗುಣವಾದ ತಾರ್ಕಿಕ ಮಾದರಿಯ ನಿಯೋಜನೆ | ಕ್ಯಾಟಲಾಗ್‌ನ ತಾರ್ಕಿಕ ಮಾದರಿ; `phi-4-mini` ಸೂಚನೆ ಪಾಲನೆಗಾಗಿ ಇರುವ ಮೂಲ ಮಾದರಿ ಮಾತ್ರ, ತಾರ್ಕಿಕತೆಗೆ ಸಮಾನವಾದ ಪರ್ಯಾಯವಲ್ಲ |

[Microsoft ಮಾದರಿ ಕ್ಯಾಟಲಾಗ್](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) Phi ಇನ್‌ಪುಟ್ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ದಾಖಲಿಸುತ್ತದೆ. ಪಠ್ಯಕ್ಕೆ ಮಾತ್ರ ಸೀಮಿತವಾದ ಮಾದರಿಗಳು ದೃಶ್ಯ ಮಾದರಿಗಳಿಗೆ ಪರ್ಯಾಯವಾಗಲಾರವು. Copilot ಮಾದರಿಯಲ್ಲಿ ಫಂಕ್ಷನ್ ಕರೆಯುವ ಪರಿಕರಗಳಿಲ್ಲ: `/gen` ಮತ್ತು `/image` ಚಾಟ್ ವಿನಂತಿಗಳನ್ನು ಕಳುಹಿಸುತ್ತವೆ, ಆದರೆ `/help` VS Code Copilot ಭಾಷಾ ಮಾದರಿ API ಅನ್ನು ಬಳಸುವುದನ್ನು ಮುಂದುವರಿಸುತ್ತದೆ.

> [!IMPORTANT]
> ಕಾರ್ಯಾಗಾರಕ್ಕೆ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಒದಗಿಸುವ ಮೊದಲು [ಮಾದರಿ ನಿವೃತ್ತಿ ವೇಳಾಪಟ್ಟಿ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) ಪರಿಶೀಲಿಸಿ. 4 ಡಿಸೆಂಬರ್ 2026ರಂದು ಪರಿಶೀಲಿಸಿದಂತೆ, ಪಟ್ಟಿಯಲ್ಲಿರುವ Phi-4 ಕ್ಲೌಡ್ ಕೊಡುಗೆಗಳು 17 ಜನವರಿ 2027ರಂದು ನಿವೃತ್ತಿಯಾಗಲು ನಿಗದಿಯಾಗಿದೆ. ಈ ಮ್ಯಾಪಿಂಗ್‌ಗಳು ಪ್ರಸ್ತುತ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ವಿವರಿಸುತ್ತವೆ, ಅನಿರ್ದಿಷ್ಟಾವಧಿಯ ಲಭ್ಯತೆಯನ್ನಲ್ಲ. ಸೂಚಿಸಲಾದ Managed Compute ಪರ್ಯಾಯವು ಈ ಫ್ಯಾಕ್ಟರಿಗೆ ನೇರವಾಗಿ ಬಳಸಬಹುದಾದ resource-v1 ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅಲ್ಲ. ಲಭ್ಯವಿರುವ ಹೊಂದಾಣಿಕೆಯ ಕ್ಲೌಡ್ ನಿಯೋಜನೆಯನ್ನು ಆಯ್ಕೆ ಮಾಡಿ ಅಥವಾ Foundry Local ಬಳಸಿ, ಮತ್ತು ಕಾರ್ಯಾಗಾರದ ಮೊದಲು ಮಾದರಿ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಮರುಪರಿಶೀಲಿಸಿ.

<a id="set-up-local-inference"></a>

## ಸ್ಥಳೀಯ ಇನ್ಫರೆನ್ಸ್ ಸೆಟಪ್ ಮಾಡಿ

[Foundry Local CLI ಉಲ್ಲೇಖ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) ಅನುಸರಿಸಿ. Windows ನಲ್ಲಿ `winget install Microsoft.FoundryLocal` ಬಳಸಿ ಸ್ಥಾಪಿಸಿ, ನಂತರ ಟರ್ಮಿನಲ್ ಅನ್ನು ಮತ್ತೆ ತೆರೆಯಿರಿ. macOS Apple Silicon ನಲ್ಲಿ `brew tap microsoft/foundrylocal` ನಂತರ `brew install foundrylocal` ಬಳಸಿ.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

ಪರ್ಯಾಯವಾಗಿ, `foundry run phi-4-mini` ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ ಸಂವಾದಾತ್ಮಕ ಚಾಟ್ ಪ್ರಾರಂಭಿಸುತ್ತದೆ. ಪ್ರಸ್ತುತ CLI ಸರ್ವರ್ ಇನ್ಫರೆನ್ಸ್‌ಗಾಗಿ `foundry model load` ಬಳಸುತ್ತದೆ; `foundry model run` ಆಜ್ಞೆಯಿಲ್ಲ. OpenAI SDK ಗೆ ಅಲಿಯಾಸ್ ನೀಡುವ ಬದಲು ಸಾರ್ವಜನಿಕ API URL ಮತ್ತು ಯಾವುದೇ ಆವೃತ್ತಿ ಪ್ರತ್ಯಯವನ್ನು ಒಳಗೊಂಡಂತೆ ಪೂರ್ಣ ಲೋಡ್ ಮಾಡಲಾದ ಮಾದರಿ ID ನಕಲಿಸಿ.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

ಎಂಡ್‌ಪಾಯಿಂಟ್ ಲೂಪ್‌ಬ್ಯಾಕ್ HTTP ಆಗಿರಬೇಕು. ಸ್ಥಳೀಯ ವಿನಂತಿಗಳು ನಕಲಿ SDK ಕೀಯನ್ನು ಬಳಸುತ್ತವೆ ಮತ್ತು ಕ್ಲೌಡ್ ರುಜುವಾತುಗಳನ್ನು ಎಂದಿಗೂ ಕಳುಹಿಸುವುದಿಲ್ಲ ಅಥವಾ ಸೂಚನೆಯಿಲ್ಲದೆ ಕ್ಲೌಡ್‌ಗೆ ಬದಲಾಯಿಸುವುದಿಲ್ಲ. ಸ್ಥಳೀಯ ಮಾದರಿ ಇನ್ಫರೆನ್ಸ್‌ಗೆ Azure ಚಂದಾದಾರಿಕೆ ಅಗತ್ಯವಿಲ್ಲ.

`/image` ಅಥವಾ ದೃಶ್ಯ ನೋಟ್‌ಬುಕ್‌ಗಾಗಿ, ಮೊದಲು `foundry model info qwen3.5-9b` ಪರಿಶೀಲಿಸಿ. ಕ್ಯಾಟಲಾಗ್ ದೃಶ್ಯ ಬೆಂಬಲವನ್ನು ವರದಿ ಮಾಡಿದರೆ ಮತ್ತು ನಿಮ್ಮ ಹಾರ್ಡ್‌ವೇರ್ ಅದನ್ನು ಲೋಡ್ ಮಾಡಲು ಸಮರ್ಥವಾಗಿದ್ದರೆ, `foundry model load qwen3.5-9b` ರನ್ ಮಾಡಿ ಮತ್ತು `FOUNDRY_LOCAL_VISION_MODEL` ಅನ್ನು ಅದರ ಪೂರ್ಣ ಲೋಡ್ ಮಾಡಲಾದ ID ಗೆ ಹೊಂದಿಸಿ. ಈ ವೇರಿಯಬಲ್ ಇಲ್ಲದೆ ಚಿತ್ರ ವಿನಂತಿಗಳು ಸಂರಚನೆ ದೋಷದೊಂದಿಗೆ ವಿಫಲವಾಗುತ್ತವೆ. ಪಠ್ಯಕ್ಕೆ ಮಾತ್ರ ಸೀಮಿತವಾದ Phi ಮಾದರಿ ಚಿತ್ರ ಅರ್ಥೈಸುವಿಕೆಗೆ ಪರ್ಯಾಯವಲ್ಲ.

### ಹಾರ್ಡ್‌ವೇರ್

ಬೆಂಬಲಿತ Windows x64/Arm64 ಅಥವಾ macOS Apple Silicon ಸಾಧನ ಬಳಸಿ. ಹೊಂದಾಣಿಕೆಯ CPU ಆವೃತ್ತಿಗೆ ಪ್ರತ್ಯೇಕ GPU ಅಥವಾ NPU ಅಗತ್ಯವಿಲ್ಲ; [Foundry Local ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites) ನೋಡಿ.

ಈ ಕಾರ್ಯಾಗಾರಕ್ಕಾಗಿ **16 GB ಸಿಸ್ಟಮ್ RAM** ಮತ್ತು ಆಯ್ದ ಮಾದರಿ ಹಾಗೂ ರನ್‌ಟೈಮ್‌ಗೆ ಸಾಕಷ್ಟು ಖಾಲಿ ಡಿಸ್ಕ್ ಜಾಗವನ್ನು ಯೋಜಿಸಿ. ಇದು ಮಾದರಿಗಾಗಿ ನೀಡಲಾದ ಶಿಫಾರಸು, ತಯಾರಕರು ಪ್ರಮಾಣೀಕರಿಸಿದ ಕನಿಷ್ಠ ಅಗತ್ಯವಲ್ಲ. ಪರಿಶೀಲಿಸಲಾದ ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿ Phi-4-mini CPU ಡೌನ್‌ಲೋಡ್ ಸುಮಾರು 4.8 GB ಮತ್ತು Qwen3.5-9B CUDA ಡೌನ್‌ಲೋಡ್ ಸುಮಾರು 7 GB ಎಂದು ಪಟ್ಟಿಮಾಡಲಾಗಿದೆ. ಚಿಕ್ಕದಾದ, ಪಠ್ಯಕ್ಕೆ ಮಾತ್ರ ಸೀಮಿತವಾದ ಪ್ರಾಥಮಿಕ ಪರೀಕ್ಷೆಗೆ `qwen2.5-0.5b-instruct-generic-cpu:4` ಆವೃತ್ತಿ ಸುಮಾರು 822 MB ಆಗಿದ್ದು GPU ಡ್ರೈವರ್ ಅವಲಂಬನೆಗಳನ್ನು ತಪ್ಪಿಸುತ್ತದೆ; ಅದು Phi ಅಥವಾ ತಾರ್ಕಿಕ ಗುಣಮಟ್ಟಕ್ಕೆ ಸಮನಲ್ಲ. ಡೌನ್‌ಲೋಡ್ ಗಾತ್ರವು ಗರಿಷ್ಠ RAM ಅಥವಾ VRAM ಬಳಕೆಯಲ್ಲ: ಸಂದರ್ಭದ ಉದ್ದ, ಚಿತ್ರ ಇನ್‌ಪುಟ್‌ಗಳು ಮತ್ತು ಕಾರ್ಯಗತಗೊಳಿಸುವ ಪೂರೈಕೆದಾರ ಹೆಚ್ಚುವರಿ ಬಳಕೆಯನ್ನು ಸೇರಿಸುತ್ತವೆ. ಅಧಿಕೃತ ಪುಟಗಳು ಪ್ರತಿ ಮಾದರಿಗೆ ಅನ್ವಯಿಸುವ ಸಾರ್ವತ್ರಿಕ ಕನಿಷ್ಠ ಅಗತ್ಯವನ್ನು ಸೂಚಿಸುವುದಿಲ್ಲ; `foundry model info <alias>` ಪರಿಶೀಲಿಸಿ ಮತ್ತು ಗುರಿ ಹಾರ್ಡ್‌ವೇರ್‌ನಲ್ಲಿ ಲೋಡ್ ಆಗುವುದನ್ನು ಖಚಿತಪಡಿಸಿ.

Qwen3.5-9B CUDA ಆವೃತ್ತಿ ಪರಿಶೀಲನಾ ಯಂತ್ರದಲ್ಲಿ ಲೋಡ್ ಆಯಿತು, ಆದರೆ cuDNN Flash Attention ದೋಷದಿಂದ ಇನ್ಫರೆನ್ಸ್ ವಿಫಲವಾಯಿತು. ಸುಮಾರು 1 GB ಗಾತ್ರದ ಚಿಕ್ಕ `qwen3.5-0.8b-generic-cpu:3` ಪರ್ಯಾಯವು ಪಠ್ಯವನ್ನು ಹಿಂತಿರುಗಿಸಿತು, ಆದರೆ ಇನ್‌ಲೈನ್ ಚಿತ್ರ ಡೇಟಾ ಮತ್ತು ವಿಸ್ತರಣೆಯ ಚಿತ್ರ URL ವಿನಂತಿ ಎರಡರಲ್ಲೂ ಯಾವುದೇ ಚಿತ್ರವನ್ನು ಒದಗಿಸಲಾಗಿಲ್ಲ ಎಂದು ತಿಳಿಸಿತು. ಸ್ಥಾಪಿತ Foundry Local ರನ್‌ಟೈಮ್‌ನಲ್ಲಿ ಎರಡೂ ದೃಶ್ಯ ವಿಧಾನಗಳು ಪರೀಕ್ಷೆಯಲ್ಲಿ ತೇರ್ಗಡೆಯಾಗಲಿಲ್ಲ. ನಿಮ್ಮ ಗುರಿ ರನ್‌ಟೈಮ್‌ನಲ್ಲಿ ಸ್ಥಳೀಯ ಚಿತ್ರ ಅರ್ಥೈಸುವಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸುವವರೆಗೆ ದೃಶ್ಯ ಮಾರ್ಗದರ್ಶನಕ್ಕಾಗಿ ಪರಿಶೀಲಿತ ಚಿತ್ರ ಸಾಮರ್ಥ್ಯವಿರುವ ಕ್ಲೌಡ್ ನಿಯೋಜನೆಯನ್ನು ಬಳಸಿ. ಮಾದರಿ ಯಶಸ್ವಿಯಾಗಿ ಲೋಡ್ ಆಗುವುದು ಅಥವಾ HTTP 200 ಪ್ರತಿಕ್ರಿಯೆ ದೊರೆಯುವುದು ಚಿತ್ರ ಅರ್ಥೈಸುವಿಕೆಗೆ ಸಾಕ್ಷಿಯಲ್ಲ.

## Python ನೋಟ್‌ಬುಕ್‌ಗಳನ್ನು ರನ್ ಮಾಡಿ

ರೆಪೊಸಿಟರಿಯ ಮೂಲ ಡೈರೆಕ್ಟರಿಯಿಂದ Python 3.12 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿಯ ವರ್ಚುವಲ್ ಪರಿಸರವನ್ನು ರಚಿಸಿ, ನಂತರ ನಿಗದಿತ ಆವೃತ್ತಿಗಳ ಇನ್ಫರೆನ್ಸ್ ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿ:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

macOS ಅಥವಾ Linux ನಲ್ಲಿ `source .venv/bin/activate` ಬಳಸಿ ಸಕ್ರಿಯಗೊಳಿಸಿ. ನೋಟ್‌ಬುಕ್ ಸರ್ವರ್ ಪ್ರಾರಂಭಿಸುವ ಮೊದಲು ಪೂರೈಕೆದಾರರ ವೇರಿಯಬಲ್‌ಗಳನ್ನು ಹೊಂದಿಸಿ. ಈ ಚೆಕ್‌ಔಟ್‌ನಿಂದ ನೋಟ್‌ಬುಕ್ ತೆರೆಯಿರಿ ಮತ್ತು ಈ ಪರಿಸರದ ಕರ್ನಲ್ ಆಯ್ಕೆ ಮಾಡಿ. ವಲಸೆ ಮಾಡಲಾದ ಪ್ರತಿಯೊಂದು ನೋಟ್‌ಬುಕ್ ತನ್ನ ಪ್ರಸ್ತುತ ಕಾರ್ಯ ಡೈರೆಕ್ಟರಿಯಿಂದ [foundry_client.py](../../../code/foundry_client.py) ಅನ್ನು ಪತ್ತೆ ಮಾಡುತ್ತದೆ; ಆ ಡೈರೆಕ್ಟರಿ ಚೆಕ್‌ಔಟ್‌ನೊಳಗೆ ಇರಬೇಕು. ಸೆಲ್‌ಗಳನ್ನು ಕ್ರಮವಾಗಿ ರನ್ ಮಾಡಿ. ಅಗತ್ಯವಿರುವಲ್ಲಿ ನೋಟ್‌ಬುಕ್‌ನ ಸೆಟಪ್ ಸೆಲ್ ಹೆಚ್ಚುವರಿ ನಿಗದಿತ ಆವೃತ್ತಿಗಳ ಪ್ಯಾಕೇಜ್‌ಗಳನ್ನು ಸ್ಥಾಪಿಸುತ್ತದೆ.

ರಚಿಸಲಾದ ಕೋಡ್ ಅನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸುವ ಮೊದಲು ಪರಿಶೀಲಿಸಿ, ವಿಶೇಷವಾಗಿ ದೃಶ್ಯ ಪ್ರದರ್ಶನದ `exec` ಸೆಲ್ ಅನ್ನು. ಅದು ಸ್ಯಾಂಡ್‌ಬಾಕ್ಸ್‌ನಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುವುದಿಲ್ಲ.

ರೆಪೊಸಿಟರಿಯ ಮೂಲ ಡೈರೆಕ್ಟರಿಯಿಂದ ಆಫ್‌ಲೈನ್ ಫ್ಯಾಕ್ಟರಿ ಮತ್ತು RAG ರಿಗ್ರೆಷನ್ ಪರಿಶೀಲನೆಗಳನ್ನು ರನ್ ಮಾಡಲು:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

ಈ ಪರಿಶೀಲನೆಗಳು ಕ್ಲೌಡ್ ಇನ್ಫರೆನ್ಸ್ ಮತ್ತು ಹುಡುಕಾಟಕ್ಕಾಗಿ ಅಣಕುಗಳನ್ನು ಬಳಸುತ್ತವೆ. ಅವು ನೈಜ ನಿಯೋಜನೆ ಅಥವಾ ಇಂಡೆಕ್ಸ್ ಮಾರ್ಗದರ್ಶನಕ್ಕೆ ಪರ್ಯಾಯವಲ್ಲ.

## Codespaces ಮತ್ತು ನಿರಂತರ ಏಕೀಕರಣ

ರೆಪೊಸಿಟರಿಯ devcontainer Python ಅನ್ನು ಒದಗಿಸುತ್ತದೆ, ಎಲ್ಲ ವಿಸ್ತರಣೆ ಅಭಿವೃದ್ಧಿ ಪರಿಕರಗಳನ್ನಲ್ಲ. TypeScript ಮಾದರಿಗಾಗಿ, ಮೊದಲು ಅಭಿವೃದ್ಧಿ ಪರಿಸರದಲ್ಲಿ Node.js 22 LTS ಮತ್ತು Azure CLI ಸ್ಥಾಪಿಸಿ. Codespaces ಒಳಗೆ `az login` ಬಳಸಿ ಸೈನ್ ಇನ್ ಮಾಡಿ ಮತ್ತು ಅದೇ ರಹಸ್ಯವಲ್ಲದ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಹಾಗೂ ನಿಯೋಜನೆ ವೇರಿಯಬಲ್‌ಗಳನ್ನು ಸಂರಚಿಸಿ. ಕ್ಲೌಡ್ ಇನ್ಫರೆನ್ಸ್‌ಗೆ Azure ಶುಲ್ಕಗಳು ಅನ್ವಯಿಸುತ್ತವೆ; Codespaces ಉಚಿತ ಮಾದರಿ ಇನ್ಫರೆನ್ಸ್ ಒದಗಿಸುವುದಿಲ್ಲ.

Foundry Local ನಿಮ್ಮ ಬ್ರೌಸರ್‌ನ ಕಂಪ್ಯೂಟರ್‌ನಲ್ಲಿ ಅಲ್ಲ, ವಿಸ್ತರಣೆ ಅಥವಾ ನೋಟ್‌ಬುಕ್ ಕರ್ನಲ್ ಅನ್ನು ಹೋಸ್ಟ್ ಮಾಡುವ ಯಂತ್ರದಲ್ಲಿ ರನ್ ಆಗುತ್ತದೆ. Codespace‌ನ `localhost` ಅನ್ನು ನಿಮ್ಮ ಲ್ಯಾಪ್‌ಟಾಪ್‌ನಲ್ಲಿ ರನ್ ಆಗುತ್ತಿರುವ ಮಾದರಿಗೆ ಸೂಚಿಸಬೇಡಿ. ಸಾಧನದಲ್ಲಿನ ವಿಧಾನಕ್ಕಾಗಿ ಬೆಂಬಲಿತ ಸ್ಥಳೀಯ OS ಬಳಸಿ.

ಯಾವುದೇ ಮಾದರಿ ವರ್ಕ್‌ಫ್ಲೋಗೆ ಮಾದರಿಯ ರಹಸ್ಯ ಅಗತ್ಯವಿಲ್ಲ. ಮೇಲ್ವಿಚಾರಣೆಯಿಲ್ಲದ ಕ್ಲೌಡ್ ಪರೀಕ್ಷೆಗಳಿಗೆ ಸೂಕ್ತ RBAC ಮತ್ತು ಪರಿಸರ ಸಂರಚನೆಯೊಂದಿಗೆ ಫೆಡರೇಟೆಡ್ ವರ್ಕ್‌ಲೋಡ್ ಗುರುತನ್ನು ಬಳಸಿ; ವೈಯಕ್ತಿಕ ಪ್ರವೇಶ ಟೋಕನ್ ಬಳಸಬೇಡಿ. ಆಫ್‌ಲೈನ್ ಪರೀಕ್ಷೆಗಳನ್ನು ಆಯ್ಕೆ ಮಾಡಿಕೊಂಡು ನಡೆಸುವ ಶುಲ್ಕ ವಿಧಿಸಬಹುದಾದ ನೈಜ ಪರೀಕ್ಷೆಗಳಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿರಿಸಿ.

## ಅಧಿಕೃತ API ಉಲ್ಲೇಖಗಳು

| ವಿಷಯ | ಪರಿಶೀಲಿಸಿದ ಉಲ್ಲೇಖ |
|---|---|
| OpenAI SDK ವಲಸೆ, Python ಮತ್ತು JavaScript ಪ್ಯಾಕೇಜ್‌ಗಳು | [ವಲಸೆ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| ಎಂಡ್‌ಪಾಯಿಂಟ್, ಆವೃತ್ತಿ ನಿರ್ವಹಣೆ, ಟೋಕನ್ ವ್ಯಾಪ್ತಿ ಮತ್ತು RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi ನಿಯೋಜನೆ ಹೆಸರುಗಳು ಮತ್ತು resource-v1 ಬಳಕೆ | [Azure CLI ಅಥವಾ Bicep ಬಳಸಿ ಮಾದರಿಗಳನ್ನು ನಿಯೋಜಿಸಿ](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| ಪ್ರಸ್ತುತ ಕ್ಲೌಡ್ ಕೊಡುಗೆಯ ಜೀವನಚಕ್ರ | [ಮಾದರಿ ನಿವೃತ್ತಿ ವೇಳಾಪಟ್ಟಿ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` ಮತ್ತು JavaScript ಕ್ಲೈಂಟ್ | [ಬೆಂಬಲಿತ ಭಾಷೆಗಳು](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` ಸ್ಥಾಪನೆ, ಮಾದರಿ ಲೋಡಿಂಗ್, IDಗಳು ಮತ್ತು ಸ್ಥಳೀಯ API | [CLI ಉಲ್ಲೇಖ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python ಕ್ಲೈಂಟ್ ಫ್ಯಾಕ್ಟರಿ ಮತ್ತು ನಿರ್ದಿಷ್ಟ ಪರಿಶೀಲನೆಗಳು | [ಅನುಷ್ಠಾನ](../../../code/foundry_client.py), [ಪರೀಕ್ಷೆಗಳು](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**: ಈ ಅನುವಾದವನ್ನು ಕೃತಕ ಬುದ್ಧಿಮತ್ತೆಯ ಸಹಾಯದಿಂದ ಸಿದ್ಧಪಡಿಸಲಾಗಿದೆ. ವ್ಯತ್ಯಾಸಗಳಿದ್ದರೆ ಇಂಗ್ಲಿಷ್ ಮೂಲವನ್ನು ನೋಡಿ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->