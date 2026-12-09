# Microsoft Foundry ਨਾਲ ਮਾਈਗ੍ਰੇਟ ਕੀਤੇ ਗਏ Phi ਨਮੂਨਿਆਂ ਨੂੰ ਚਲਾਓ

ਇਹ ਨਮੂਨੇ ਮੂਲ ਤੌਰ 'ਤੇ Microsoft Foundry ਮਾਡਲਾਂ ਨਾਲ OpenAI SDK ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹਨ, ਜਾਂ ਤੁਹਾਡੇ ਡਿਵਾਈਸ 'ਤੇ Microsoft Foundry Local। ਇਸ ਨਮੂਨਾ ਸੰਗ੍ਰਹਿ ਪਹਿਲਾਂ GitHub ਮਾਡਲਾਂ ਵਰਤਦਾ ਸੀ, ਜਿਸਨੂੰ ਜੁਲਾਈ 2026 ਵਿੱਚ ਬੰਦ ਕਰ ਦਿੱਤਾ ਗਿਆ।

## ਕਲਾਉਡ ਇਨਫਰੰਸ ਸੈਟਅਪ ਕਰੋ

1. Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਵਰਤ ਕੇ [Microsoft Foundry](https://ai.azure.com) ਵਿੱਚ ਇੱਕ ਰਿਸੋਰਸ ਅਤੇ ਪ੍ਰਾਜੈਕਟ ਬਣਾਓ। ਚੈਟ ਮਾਡਲ ਤੈਨਾਤ ਕਰਨ ਲਈ [Foundry ਮਾਡਲ ਤੈਨਾਤ ਕਰਨ ਦੀ ਗਾਈਡ](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) ਵੇਖੋ। ਚਿੱਤਰਾਂ ਵਾਲੀਆਂ ਉਦਾਹਰਣਾਂ ਲਈ ਚਿੱਤਰ ਇਨਪੁੱਟ ਲੈ ਸਕਣ ਵਾਲਾ ਮਾਡਲ ਵੀ ਤੈਨਾਤ ਕਰੋ।
2. ਆਪਣੇ ਰਿਸੋਰਸ ਪ੍ਰਬੰਧਕ ਨੂੰ ਕਹੋ ਕਿ ਉਹ OpenAI v1 ਐਂਡਪੌਇੰਟ ਲਈ ਰਿਸੋਰਸ ਉੱਤੇ ਤੁਹਾਡੀ ਪਛਾਣ ਨੂੰ **Cognitive Services OpenAI User** ਭੂਮਿਕਾ ਦੇਵੇ। ਇਸ ਬਾਰੇ [v1 ਦੀਆਂ ਪੂਰਵ-ਲੋੜਾਂ](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) ਵਿੱਚ ਵੇਰਵਾ ਹੈ। ਰਿਸੋਰਸ ਪੱਧਰ ਉੱਤੇ ਇਨਫਰੰਸ ਲਈ ਸਿਰਫ਼ ਪ੍ਰਾਜੈਕਟ ਤੱਕ ਪਹੁੰਚ ਕਾਫ਼ੀ ਨਹੀਂ ਹੈ।
3. [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ `az login` ਨਾਲ ਸਾਈਨ ਇਨ ਕਰੋ। ਆਪਣੀ ਰਿਸੋਰਸ ਵਾਲੀ ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਚੁਣਨ ਲਈ `az account set --subscription <subscription-id>` ਦੀ ਵਰਤੋਂ ਕਰੋ।
4. ਰਿਸੋਰਸ ਦੇ ਡਿਪਲੋਇਮੈਂਟ ਵੇਰਵੇ ਤੋਂ OpenAI-ਅਨੁਕੂਲ ਐਂਡਪੌਇੰਟ ਕਾਪੀ ਕਰੋ। `https://<resource>.openai.azure.com/openai/v1/` ਜਾਂ `https://<resource>.services.ai.azure.com/openai/v1/` ਦੀ ਵਰਤੋਂ ਕਰੋ, ਪ੍ਰਾਜੈਕਟ URL ਜਾਂ ਪੁਰਾਣਾ ਇਨਫਰੰਸ ਐਂਡਪੌਇੰਟ ਨਹੀਂ।
5. ਟੇਰਮਿਨਲ ਵਿੱਚ ਜੋ ਤੁਹਾਡਾ ਨੋਟਬੁੱਕ ਸਰਵਰ ਜਾਂ VS ਕੋਡ ਸ਼ੁਰੂ ਕਰੇਗਾ, ਹੇਠਾਂ ਦਿੱਤੇ ਵੇਰੀਏਬਲ ਸੈਟ ਕਰੋ। ਆਪਣੇ ਰਿਸੋਰਸ ਅਤੇ ਡਿਪਲੋਇਮੈਂਟ ਨਾਮਾਂ ਨਾਲ ਪਲੇਸਹੋਲਡਰ ਬਦਲੋ।

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

ਬੈਸ਼ ਵਿੱਚ ਇੱਕੋ ਵੇਰੀਏਬਲਾਂ ਲਈ `export NAME="value"` ਦੀ ਵਰਤੋਂ ਕਰੋ। ਮਦਦਗਾਰ `DefaultAzureCredential` ਅਤੇ `https://ai.azure.com/.default` ਨਾਲ ਇੱਕ ਤਾਜ਼ਾ ਟੋਕਨ ਪ੍ਰਦਾਤਾ ਵਰਤਦੇ ਹਨ। [v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) ਆਪਣੀ ਵਰਜਨ ਨੂੰ URL ਵਿੱਚ ਸ਼ਾਮਲ ਕਰਦਾ ਹੈ: ਉਹ ਸਰਲ ਤਰੀਕੇ ਨਾਲ `api-version` ਕਵੇਰੀ ਪੈਰਾਮੀਟਰ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

ਜੇ ਤੁਹਾਡੇ ਵਾਤਾਵਰਣ ਲਈ ਕੀ ਦੀ ਲੋੜ ਹੈ, ਤਾਂ ਖਾਸ ਕਰਕੇ `FOUNDRY_AUTH=api-key` ਸੈਟ ਕਰੋ ਅਤੇ `FOUNDRY_API_KEY` ਪ੍ਰੋਸੈਸ ਵਾਤਾਵਰਣ ਜਾਂ ਸਿੱਖਰ ਸਟੋਰ ਰਾਹੀਂ ਦਿਓ। ਮੌਜੂਦ ਕੀ ਆਪਣੇ ਆਪ Entra ID ਨੂੰ ਓਵਰਰਾਈਡ ਨਹੀਂ ਕਰਦੀ। VS ਕੋਡ ਸੈਟਿੰਗਜ਼, ਨੋਟਬੁੱਕ, ਆਉਟਪੁੱਟ ਸੈੱਲ ਜਾਂ ਸਰੋਤ ਨਿਯੰਤਰਣ ਵਿੱਚ ਕੀਂਆਂ ਨਾ ਰੱਖੋ। [ਵਾਤਾਵਰਣ ਟੈਮਪਲੇਟ](../../../code/.env.sample) ਵਿੱਚ ਸਿਰਫ ਪਲੇਸਹੋਲਡਰ ਹੁੰਦੇ ਹਨ; Python ਪ੍ਰਕਿਰਿਆ ਵੇਰੀਏਬਲਾਂ ਨੂੰ ਪੜ੍ਹਦਾ ਹੈ, ਸਵਿੱਚ `.env` ਫਾਈਲਾਂ ਨੂੰ ਆਪਣੇ ਆਪ ਨਹੀਂ।

## ਬਰਾਬਰ ਦਾ ਮਾਡਲ ਚੁਣੋ

ਡਿਪਲੋਇਮੈਂਟ ਨਾਮ ਉਹ ਨਾਮ ਹੁੰਦੇ ਹਨ ਜੋ ਤੁਸੀਂ ਦੀਤੇ ਹੋ, ਕੈਟਾਲਾਗ ID ਨਹੀਂ। ਲੋੜੀਂਦਾ ਮਾਡਲ ਭੂ-ਖੇਤਰ ਅਨੁਸਾਰ ਉਪਲਬਧਤਾ ਅਤੇ ਡਿਪਲੋਇਮੈਂਟ ਕਿਸਮਾਂ ਵਿੱਚ ਵੱਖ-ਵੱਖ ਹੋ ਸਕਦੀਆਂ ਹਨ; ਨਮੂਨਾ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਇਹ ਜਾਂਚੋ ਕਿ ਤੁਸੀਂ ਚੁਣਿਆ ਡਿਪਲੋਇਮੈਂਟ v1 ਚੈਟ ਕਾਮਪਲੀਸ਼ਨ API ਦੇਸਕੇ ਲਭਾਉਂਦਾ ਹੈ।

| ਪੁਰਾਣਾ ਮਾਡਲ | ਸੰਰਚਿਤ ਕਰਨ ਲਈ ਕਲਾਉਡ ਡਿਪਲੋਇਮੈਂਟ | ਸਥਾਨਕ ਚੋਣ |
|---|---|---|
| `Phi-3.5-mini-instruct` | `Phi-4-mini-instruct` ਦਾ ਇੱਕ ਡਿਪਲੋਇਮੈਂਟ ਜਾਂ ਸਹਾਇਤਾ ਪ੍ਰਾਪਤ ਟੈਕਸਟ ਚੈਟ ਸਮਾਨ | `phi-4-mini` ਦਾ ਉਪਨਾਮ |
| `Phi-3.5-vision-instruct` | `Phi-4-multimodal-instruct` ਦਾ ਡਿਪਲੋਇਮੈਂਟ ਜਾਂ ਚਿੱਤਰ ਇਨਪੁੱਟ ਲੈ ਸਕਣ ਵਾਲਾ ਕੋਈ ਹੋਰ ਸਮਰਥਿਤ ਮਾਡਲ | ਇੱਕ ਖ਼ਾਸ ਤੌਰ ਤੇ ਕਨਫਿਗਰ ਕੀਤਾ ਗਿਆ ਵਿਜ਼ਨ ਮਾਡਲ, ਜਿਵੇਂ ਕਿ `qwen3.5-9b` ਜੇ ਵਿਜ਼ਨ ਸਮਰਥਨ ਨਾਲ ਸੂਚੀਬੱਧ ਹੋਵੇ |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | ਸਬੰਧਿਤ reasoning ਮਾਡਲ ਦਾ ਇੱਕ ਡਿਪਲੋਇਮੈਂਟ | ਇੱਕ ਕੈਟਾਲਾਗ reasoning ਮਾਡਲ; `phi-4-mini` ਸਿਰਫ ਇੱਕ ਇਨਸਟਰੱਕ ਬੇਸਲਾਈਨ ਹੈ, reasoning-ਸਮਾਨ ਬਦਲ ਨਹੀਂ |

[Microsoft ਮਾਡਲ ਕੈਟਾਲਾਗ](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) Phi ਇਨਪੁੱਟ ਸਮਰੱਥਾਵਾਂ ਦੱਸਦਾ ਹੈ। ਸਿਰਫ ਟੈਕਸਟ ਮਾਡਲ ਵਿਜ਼ਨ ਮਾਡਲ ਦੀ ਜਗ੍ਹਾ ਨਹੀਂ ਲੈ ਸਕਦੇ। Copilot ਦਾ ਨਮੂਨਾ ਕਿਸੇ ਵੀ ਫੰਕਸ਼ਨ-ਕਾਲਿੰਗ ਟੂਲ ਨਾਲ ਨਹੀਂ ਹੈ: `/gen` ਅਤੇ `/image` ਚੈਟ ਬੇਨਤੀ ਭੇਜਦੇ ਹਨ, ਜਦਕਿ `/help` VS ਕੋਡ Copilot ਭਾਸ਼ਾ-ਮਾਡਲ API ਦੀ ਵਰਤੋਂ ਜਾਰੀ ਰੱਖਦਾ ਹੈ।

> [!IMPORTANT]
> ਵਰਕਸ਼ਾਪ ਸੈਟਅਪ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ [ਮਾਡਲ ਰਿਟਾਇਰਮੈਂਟ ਸ਼ਡਿਊਲ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) ਦੀ ਜਾਂਚ ਕਰੋ। 4 ਦਸੰਬਰ 2026 ਨੂੰ ਜਾਂਚੇ ਗਏ, ਦਰਜ Phi-4 ਕਲਾਉਡ ਆਫਰ 17 ਜਨਵਰੀ 2027 ਨੂੰ ਰਿਟਾਇਰ ਹੋਣ ਵਾਲੇ ਹਨ। ਇਹ ਮੈਪਿੰਗ ਮੌਜੂਦਾ ਸਮਰੱਥਾਵਾਂ ਨੂੰ ਦਰਸਾਉਂਦਾ ਹੈ, ਸਦਾ ਲਈ ਉਪਲਬਧਤਾ ਨਹੀਂ। ਸੁਝਾਈ ਗਈ Managed Compute ਰਿਪਲੇਸਮੈਂਟ ਇਹ ਫੈਕਟਰੀ ਲਈ ਇੱਕ ਡ੍ਰੌਪ-ਇਨ ਰਿਸੋਰਸ-v1 ਐਂਡਪੌਇੰਟ ਨਹੀਂ ਹੈ। ਕੋਈ ਉਪਲਬਧ, ਅਨੁਕੂਲ ਕਲਾਉਡ ਡਿਪਲੋਇਮੈਂਟ ਚੁਣੋ ਜਾਂ Foundry Local ਦੀ ਵਰਤੋਂ ਕਰੋ, ਅਤੇ ਵਰਕਸ਼ਾਪ ਤੋਂ ਪਹਿਲਾਂ ਮਾਡਲ ਸਮਰੱਥਾਵਾਂ ਦੁਬਾਰਾ ਜਾਂਚੋ।

## ਸਥਾਨਕ ਇਨਫਰੰਸ ਸੈੱਟਅਪ ਕਰੋ

[Foundry Local CLI ਦਾ ਹਵਾਲਾ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) ਵੇਖੋ। Windows ਉੱਤੇ `winget install Microsoft.FoundryLocal` ਨਾਲ ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ ਟਰਮੀਨਲ ਦੁਬਾਰਾ ਖੋਲ੍ਹੋ। macOS Apple Silicon ਉੱਤੇ ਪਹਿਲਾਂ `brew tap microsoft/foundrylocal` ਅਤੇ ਫਿਰ `brew install foundrylocal` ਵਰਤੋ।

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

ਇੱਕ ਹੋਰ ਵਿਕਲਪ ਵਜੋਂ `foundry run phi-4-mini` ਮਾਡਲ ਡਾਊਨਲੋਡ ਕਰਦਾ ਹੈ ਅਤੇ ਇੰਟਰਐਕਟਿਵ ਚੈਟ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ। ਮੌਜੂਦਾ CLI ਸਰਵਰ ਇਨਫਰੰਸ ਲਈ `foundry model load` ਵਰਤਦਾ ਹੈ ਅਤੇ ਇਸ ਵਿੱਚ `foundry model run` ਕਮਾਂਡ ਨਹੀਂ ਹੈ। ਜਨਤਕ API URL ਅਤੇ ਲੋਡ ਕੀਤੇ ਮਾਡਲ ਦੀ ਪੂਰੀ ID ਕਾਪੀ ਕਰੋ, ਜਿਸ ਵਿੱਚ ਵਰਜਨ ਦਾ ਪਿਛੇਤਰ ਵੀ ਸ਼ਾਮਲ ਹੋਵੇ। OpenAI SDK ਨੂੰ ਉਪਨਾਮ ਦੇਣ ਦੀ ਬਜਾਏ ਇਹ ਪੂਰੀ ID ਦਿਓ।

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

ਐਂਡਪੌਇੰਟ ਲੂਪਬੈਕ HTTP ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ। ਸਥਾਨਕ ਬੇਨਤੀਆਂ ਇੱਕ ਡੰਮੀ SDK ਕੁੰਜੀ ਵਰਤਦੀਆਂ ਹਨ। ਉਹ ਕਦੇ ਕਲਾਉਡ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਨਹੀਂ ਭੇਜਦੀਆਂ ਅਤੇ ਆਪਣੇ ਆਪ ਕਲਾਉਡ ਉੱਤੇ ਵਾਪਸ ਨਹੀਂ ਜਾਂਦੀਆਂ। ਸਥਾਨਕ ਮਾਡਲ ਇਨਫਰੰਸ ਲਈ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

`/image` ਜਾਂ ਚਿੱਤਰਾਂ ਵਾਲੀ ਨੋਟਬੁੱਕ ਲਈ ਪਹਿਲਾਂ `foundry model info qwen3.5-9b` ਦੀ ਜਾਂਚ ਕਰੋ। ਜੇ ਕੈਟਾਲਾਗ ਚਿੱਤਰਾਂ ਲਈ ਸਮਰਥਨ ਦਿਖਾਉਂਦਾ ਹੈ ਅਤੇ ਤੁਹਾਡਾ ਹਾਰਡਵੇਅਰ ਮਾਡਲ ਲੋਡ ਕਰ ਸਕਦਾ ਹੈ, ਤਾਂ `foundry model load qwen3.5-9b` ਚਲਾਓ ਅਤੇ `FOUNDRY_LOCAL_VISION_MODEL` ਵਿੱਚ ਲੋਡ ਕੀਤੇ ਮਾਡਲ ਦੀ ਪੂਰੀ ID ਸੈੱਟ ਕਰੋ। ਇਸ ਵੇਰੀਏਬਲ ਤੋਂ ਬਿਨਾਂ ਚਿੱਤਰਾਂ ਦੀਆਂ ਬੇਨਤੀਆਂ ਸੰਰਚਨਾ ਦੀ ਗਲਤੀ ਨਾਲ ਅਸਫਲ ਹੁੰਦੀਆਂ ਹਨ। ਸਿਰਫ਼ ਟੈਕਸਟ ਲਈ ਬਣਿਆ Phi ਮਾਡਲ ਚਿੱਤਰ ਸਮਝਣ ਵਾਲੇ ਮਾਡਲ ਦੀ ਥਾਂ ਨਹੀਂ ਲੈ ਸਕਦਾ।

### ਹਾਰਡਵੇਅਰ

ਇੱਕ ਸਹਾਇਤਾ ਪ੍ਰਾਪਤ Windows x64/Arm64 ਜਾਂ macOS Apple Silicon ਡਿਵਾਈਸ ਵਰਤੋਂ। ਇੱਕ ਅਨੁਕੂਲ CPU ਕਿਸਮ ਲਈ ਇੱਕ ਸਮਰਪਿਤ GPU ਜਾਂ NPU ਲੋੜੀਂਦਾ ਨਹੀਂ; ਵੇਖੋ [Foundry Local prerequisites](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites)।

ਇਸ ਵਰਕਸ਼ਾਪ ਲਈ **16 GB ਸਿਸਟਮ RAM** ਅਤੇ ਚੁਣੇ ਮਾਡਲ ਤੇ ਰਨਟਾਈਮ ਲਈ ਲੋੜੀਂਦੀ ਖਾਲੀ ਡਿਸਕ ਥਾਂ ਰੱਖੋ। ਇਹ ਉਦਾਹਰਣ ਲਈ ਸਿਫ਼ਾਰਸ਼ ਹੈ। ਨਿਰਮਾਤਾ ਨੇ ਇਸ ਨੂੰ ਘੱਟੋ-ਘੱਟ ਲੋੜ ਵਜੋਂ ਪ੍ਰਮਾਣਿਤ ਨਹੀਂ ਕੀਤਾ। ਜਾਂਚੇ ਕੈਟਾਲਾਗ ਵਿੱਚ Phi-4-mini CPU ਦਾ ਡਾਊਨਲੋਡ ਲਗਭਗ 4.8 GB ਅਤੇ Qwen3.5-9B CUDA ਦਾ ਲਗਭਗ 7 GB ਹੈ। ਸਿਰਫ਼ ਟੈਕਸਟ ਦੀ ਛੋਟੀ ਮੁੱਢਲੀ ਜਾਂਚ ਲਈ `qwen2.5-0.5b-instruct-generic-cpu:4` ਵਰਜਨ ਲਗਭਗ 822 MB ਹੈ ਅਤੇ GPU ਡਰਾਈਵਰ ਉੱਤੇ ਨਿਰਭਰ ਨਹੀਂ ਕਰਦਾ। ਇਹ Phi ਮਾਡਲ ਨਹੀਂ ਹੈ ਅਤੇ ਇਸ ਦੀ ਤਰਕ ਕਰਨ ਦੀ ਗੁਣਵੱਤਾ ਵੀ ਉਸ ਦੇ ਬਰਾਬਰ ਨਹੀਂ ਹੈ। ਡਾਊਨਲੋਡ ਦਾ ਆਕਾਰ ਵੱਧ ਤੋਂ ਵੱਧ RAM ਜਾਂ VRAM ਦੀ ਵਰਤੋਂ ਨਹੀਂ ਦੱਸਦਾ। ਸੰਦਰਭ ਦੀ ਲੰਬਾਈ, ਚਿੱਤਰ ਇਨਪੁੱਟ ਅਤੇ ਐਗਜ਼ੀਕਿਊਸ਼ਨ ਪ੍ਰਦਾਤਾ ਵਾਧੂ ਮੈਮੋਰੀ ਵਰਤਦੇ ਹਨ। ਅਧਿਕਾਰਤ ਸਫ਼ੇ ਹਰ ਮਾਡਲ ਉੱਤੇ ਲਾਗੂ ਹੋਣ ਵਾਲੀ ਕੋਈ ਇੱਕ ਘੱਟੋ-ਘੱਟ ਲੋੜ ਨਹੀਂ ਦੱਸਦੇ। `foundry model info <alias>` ਦੀ ਜਾਂਚ ਕਰੋ ਅਤੇ ਆਪਣੇ ਹਾਰਡਵੇਅਰ ਉੱਤੇ ਮਾਡਲ ਲੋਡ ਕਰ ਕੇ ਤਸਦੀਕ ਕਰੋ।

Qwen3.5-9B CUDA ਵਰਜਨ ਜਾਂਚ ਵਾਲੀ ਮਸ਼ੀਨ ਉੱਤੇ ਲੋਡ ਹੋਇਆ, ਪਰ cuDNN Flash Attention ਦੀ ਗਲਤੀ ਕਾਰਨ ਇਨਫਰੰਸ ਅਸਫਲ ਰਿਹਾ। ਲਗਭਗ 1 GB ਦੇ ਛੋਟੇ `qwen3.5-0.8b-generic-cpu:3` ਵਿਕਲਪ ਨੇ ਟੈਕਸਟ ਵਾਪਸ ਕੀਤਾ, ਪਰ ਦੱਸਿਆ ਕਿ ਕੋਈ ਚਿੱਤਰ ਨਹੀਂ ਦਿੱਤਾ ਗਿਆ। ਇਨਲਾਈਨ ਚਿੱਤਰ ਡਾਟਾ ਅਤੇ ਐਕਸਟੈਂਸ਼ਨ ਦੀ ਚਿੱਤਰ URL ਵਾਲੀ ਬੇਨਤੀ ਦੋਵਾਂ ਨਾਲ ਇਹੋ ਨਤੀਜਾ ਆਇਆ। ਸਥਾਪਿਤ Foundry Local ਰਨਟਾਈਮ ਉੱਤੇ ਚਿੱਤਰਾਂ ਵਾਲੇ ਦੋਵੇਂ ਤਰੀਕੇ ਜਾਂਚ ਵਿੱਚ ਅਸਫਲ ਰਹੇ। ਜਦੋਂ ਤੱਕ ਤੁਸੀਂ ਆਪਣੇ ਰਨਟਾਈਮ ਉੱਤੇ ਸਥਾਨਕ ਚਿੱਤਰ ਸਮਝ ਦੀ ਤਸਦੀਕ ਨਹੀਂ ਕਰਦੇ, ਉਦਾਹਰਣ ਲਈ ਤਸਦੀਕ ਕੀਤਾ ਚਿੱਤਰ-ਸਮਰਥ ਕਲਾਉਡ ਡਿਪਲੋਇਮੈਂਟ ਵਰਤੋ। ਮਾਡਲ ਦਾ ਲੋਡ ਹੋਣਾ ਜਾਂ HTTP 200 ਜਵਾਬ ਚਿੱਤਰ ਨੂੰ ਸਮਝਣ ਦਾ ਸਬੂਤ ਨਹੀਂ ਹੈ।

## Python ਨੋਟਬੁੱਕ ਚਲਾਓ

ਰੈਪੋ ਰੂਟ ਤੋਂ, Python 3.12 ਜਾਂ ਵੱਧ ਦਾ ਵਰਚੁਅਲ ਵਾਤਾਵਰਨ ਬਣਾਓ, ਫਿਰ ਸਥਿਰ ਇਨਫਰੰਸ ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

macOS ਜਾਂ Linux ਉੱਤੇ `source .venv/bin/activate` ਨਾਲ ਵਾਤਾਵਰਨ ਸਰਗਰਮ ਕਰੋ। ਨੋਟਬੁੱਕ ਸਰਵਰ ਚਾਲੂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਪ੍ਰਦਾਤਾ ਦੇ ਵੇਰੀਏਬਲ ਸੈੱਟ ਕਰੋ। ਇਸ ਚੈੱਕਆਉਟ ਵਿੱਚੋਂ ਨੋਟਬੁੱਕ ਖੋਲ੍ਹੋ ਅਤੇ ਇਸ ਵਾਤਾਵਰਨ ਦਾ ਕਰਨਲ ਚੁਣੋ। ਹਰ ਮਾਈਗ੍ਰੇਟ ਕੀਤੀ ਨੋਟਬੁੱਕ ਆਪਣੀ ਮੌਜੂਦਾ ਵਰਕਿੰਗ ਡਾਇਰੈਕਟਰੀ ਤੋਂ [foundry_client.py](../../../code/foundry_client.py) ਲੱਭਦੀ ਹੈ। ਇਹ ਡਾਇਰੈਕਟਰੀ ਚੈੱਕਆਉਟ ਦੇ ਅੰਦਰ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ। ਸੈੱਲ ਕ੍ਰਮਵਾਰ ਚਲਾਓ। ਲੋੜ ਪੈਣ ਉੱਤੇ ਸੈਟਅੱਪ ਸੈੱਲ ਨਿਰਧਾਰਿਤ ਵਰਜਨਾਂ ਵਾਲੇ ਵਾਧੂ ਪੈਕੇਜ ਇੰਸਟਾਲ ਕਰਦਾ ਹੈ।

ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਬਣਾਈ ਕੋਡ ਦੀ ਸਮੀਖਿਆ ਕਰੋ, ਖ਼ਾਸ ਕਰਕੇ ਵਿਜ਼ਨ ਡੈਮੋ ਸੈੱਲ `exec`। ਇਹ ਸੈਂਡਬਾਕਸਡ ਨਹੀਂ ਹੈ।

ਰੈਪੋ ਰੂਟ ਤੋਂ ਆਫਲਾਈਨ ਫੈਕਟਰੀ ਅਤੇ RAG ਰਿਗ੍ਰੈਸ਼ਨ ਚੈਕਸ ਚਲਾਉਣ ਲਈ:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

ਇਹ ਜਾਂਚਾਂ ਕਲਾਉਡ ਇਨਫਰੰਸ ਅਤੇ ਖੋਜ ਲਈ ਨਕਲੀ ਸੇਵਾਵਾਂ ਵਰਤਦੀਆਂ ਹਨ। ਅਸਲ ਡਿਪਲੋਇਮੈਂਟ ਅਤੇ ਇੰਡੈਕਸ ਦੀ ਜਾਂਚ ਦੀ ਲੋੜ ਫਿਰ ਵੀ ਰਹਿੰਦੀ ਹੈ।

## Codespaces ਅਤੇ ਲਗਾਤਾਰ ਇਨਟੀਗ੍ਰੇਸ਼ਨ

ਰੈਪੋ Devcontainer ਸਿਰਫ Python ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ, ਸਾਰੇ ਐਕਸਟੈਂਸ਼ਨ ਵਿਕਾਸ ਟੂਲ ਨਹੀਂ। TypeScript ਨਮੂਨਾ ਲਈ, ਡਿਵੈਲਪਮੈਂਟ ਵਾਤਾਵਰਣ ਵਿੱਚ ਪਹਿਲਾਂ Node.js 22 LTS ਅਤੇ Azure CLI ਇੰਸਟਾਲ ਕਰੋ। Codespaces ਵਿੱਚ `az login` ਨਾਲ ਸਾਈਨ ਇਨ ਕਰੋ, ਅਤੇ ਏਕੋ ਜਿਹਾ ਗੈਰ-ਗੁਪਤ ਐਂਡਪੌਇੰਟ ਅਤੇ ਡਿਪਲੋਇਮੈਂਟ ਵੇਰੀਏਬਲ ਸੈਟ ਕਰੋ। ਕਲਾਉਡ ਇਨਫਰੰਸ ਤੇ Azure ਖਰਚ ਹੁੰਦੇ ਹਨ; Codespaces ਮੁਫ਼ਤ ਮਾਡਲ ਇਨਫਰੰਸ ਨਹੀਂ ਦਿੰਦਾ।

Foundry Local ਉਸ ਮਸ਼ੀਨ ਉੱਤੇ ਚੱਲਦਾ ਹੈ ਜੋ ਐਕਸਟੈਂਸ਼ਨ ਜਾਂ ਨੋਟਬੁੱਕ ਕਰਨਲ ਨੂੰ ਹੋਸਟ ਕਰਦੀ ਹੈ। ਇਹ ਬਰਾਊਜ਼ਰ ਦੇ ਕੰਪਿਊਟਰ ਉੱਤੇ ਨਹੀਂ ਚੱਲਦਾ। ਕਿਸੇ Codespace ਦਾ `localhost` ਆਪਣੇ ਲੈਪਟਾਪ ਉੱਤੇ ਚੱਲਦੇ ਮਾਡਲ ਵੱਲ ਨਾ ਭੇਜੋ। ਡਿਵਾਈਸ ਉੱਤੇ ਚਲਾਉਣ ਲਈ ਸਮਰਥਿਤ ਸਥਾਨਕ OS ਵਰਤੋ।

ਕਿਸੇ ਵੀ ਨਮੂਨਾ ਵਰਕਫਲੋ ਨੂੰ ਮਾਡਲ ਦੇ ਸੀਕ੍ਰੇਟ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ। ਆਪਣੇ ਆਪ ਚੱਲਣ ਵਾਲੀਆਂ ਕਲਾਉਡ ਜਾਂਚਾਂ ਲਈ ਸਹੀ RBAC ਅਤੇ ਵਾਤਾਵਰਨ ਸੰਰਚਨਾ ਨਾਲ ਫੈਡਰੇਟਿਡ ਵਰਕਲੋਡ ਪਛਾਣ ਵਰਤੋ। ਨਿੱਜੀ ਪਹੁੰਚ ਟੋਕਨ ਸ਼ਾਮਲ ਨਾ ਕਰੋ। ਆਫਲਾਈਨ ਜਾਂਚਾਂ ਨੂੰ ਉਹਨਾਂ ਲਾਈਵ ਜਾਂਚਾਂ ਤੋਂ ਵੱਖ ਰੱਖੋ ਜੋ ਸਪੱਸ਼ਟ ਚੋਣ ਨਾਲ ਚੱਲਦੀਆਂ ਹਨ ਅਤੇ ਜਿਨ੍ਹਾਂ ਦਾ ਖਰਚਾ ਲੱਗਦਾ ਹੈ।

## API ਦੇ ਅਧਿਕਾਰਤ ਹਵਾਲੇ

| ਆਈਟਮ | ਜਾਂਚਿਆ ਗਿਆ ਹਵਾਲਾ |
|---|---|
| OpenAI SDK ਮਾਈਗ੍ਰੇਸ਼ਨ, Python ਅਤੇ JavaScript ਪੈਕੇਜ | [ਮਾਈਗ੍ਰੇਸ਼ਨ ਗਾਈਡ](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| ਐਂਡਪੌਇੰਟ, ਵਰਜ਼ਨਿੰਗ, ਟੋਕਨ ਸਕੋਪ ਅਤੇ RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi ਡਿਪਲੋਇਮੈਂਟ ਨਾਮ ਅਤੇ ਰਿਸੋਰਸ-v1 ਖਪਤ | [Azure CLI ਜਾਂ Bicep ਨਾਲ ਮਾਡਲ ਤੈਨਾਤ ਕਰੋ](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| ਮੌਜੂਦਾ ਕਲਾਉਡ ਆਫਰ ਜੀਵਨ ਚੱਕਰ | [ਮਾਡਲ ਰਿਟਾਇਰਮੈਂਟ ਸ਼ਡਿਊਲ](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` ਅਤੇ JavaScript ਕਲਾਇੰਟ | [ਸਹਾਇਤਾ ਪ੍ਰਾਪਤ ਭਾਸ਼ਾਵਾਂ](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` ਇੰਸਟਾਲੇਸ਼ਨ, ਮਾਡਲ ਲੋਡਿੰਗ, ID's ਅਤੇ ਸਥਾਨਕ API | [CLI ਦਾ ਹਵਾਲਾ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python ਕਲਾਇੰਟ ਫੈਕਟਰੀ ਅਤੇ ਲਕੜ-ਚੁੱਕੀ ਜਾਂਚਾਂ | [ਕਾਰਜਾਨਵਾਏ](../../../code/foundry_client.py), [ਟੈਸਟ](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->