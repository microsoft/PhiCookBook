# Visual Studio Code ਲਈ ਫਾਈ ਕੋਡਿੰਗ ਸਹਾਇਕ

ਇੱਕ Copilot Chat ਭਾਗੀਦਾਰ ਬਣਾਓ ਜੋ ਟੈਕਸਟ ਜਾਂ ਡਾਇਗ੍ਰਾਮ ਚਿੱਤਰ ਤੋਂ ਕੋਡ ਬਣਾਉਂਦਾ ਹੈ। Microsoft Foundry Models ਮੂਲ ਪ੍ਰਦਾਤਾ ਹੈ; Microsoft Foundry Local ਵਿਕਲਪਿਕ ਓਨ-ਡਿਵਾਈਸ ਪ੍ਰਦਾਤਾ ਹੈ।

ਇਹ ਨਮੂਨਾ ਪਹਿਲਾਂ GitHub Models ਵਰਤਦਾ ਸੀ, ਜੋ ਜੁਲਾਈ 2026 ਵਿੱਚ ਬੰਦ ਕਰ ਦਿੱਤਾ ਗਿਆ ਸੀ।

## ਆਵਸ਼੍ਯਕਤਾਵਾਂ

Node.js 22 LTS ਨੂੰ ਇੰਸਟਾਲ ਕਰੋ, npm ਅਤੇ Visual Studio Code 1.102 ਜਾਂ ਇਸ ਤੋਂ ਅੱਗੇ ਵਰਜਨ GitHub Copilot Chat ਸਥਾਪਤੀ ਨਾਲ। ਪਿਨ ਕੀਤੇ SDKs ਨੂੰ Node.js 22 ਦੀ ਲੋੜ ਹੈ, ਜਿਸ ਵਿੱਚ ਐਕਸਟੈਂਸ਼ਨ ਹੋਸਟ ਵੀ ਸ਼ਾਮਲ ਹੈ। `/help` ਕਮਾਂਡ Copilot ਮਾਡਲ ਵਰਤੀ ਹੈ; `/gen` ਅਤੇ `/image` ਕਮਾਂਡ ਤੁਹਾਡੇ ਚੁਣੇ ਹੋਏ Foundry ਪ੍ਰਦਾਤਾ ਨੂੰ ਵਰਤਦੇ ਹਨ।

ਕਲਾਉਡ ਇੰਫਰਨਸ ਲਈ, ਤੁਹਾਨੂੰ ਇੱਕ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ, ਇੱਕ Foundry ਸਰੋਤ ਅਤੇ ਪ੍ਰਾਜੈਕਟ, ਸੁਮੇਲਦਾਰ ਟੈਕਸਟ ਅਤੇ ਵਿਜ਼ਨ ਮਾਡਲ ਡਿਪਲੋਇਮੈਂਟ, Azure CLI ਅਤੇ ਸਰੋਤ 'ਤੇ **Cognitive Services OpenAI User** ਐਕਸੈਸ ਦੀ ਲੋੜ ਹੈ। ਡਿਪਲੋਇਮੈਂਟ, RBAC, Entra ID ਪ੍ਰਮਾਣਿਕਰਨ, ਮਾਡਲ ਨਕਸ਼ੇ, ਸਥਾਨਕ ਇੰਸਟਾਲੇਸ਼ਨ, ਹਾਰਡਵੇਅਰ ਅਤੇ Codespaces ਹਦਾਇਤਾਂ ਲਈ [ਸਾਂਝੇ Foundry ਸੈਟਅੱਪ](../../../../README-foundry.md) ਦੀ ਪਾਲਣਾ ਕਰੋ।

## ਸੰਰਚਨਾ ਅਤੇ ਚਲਾਓ

1. ਇੱਕ ਟਰਮੀਨਲ ਵਿੱਚ, ਤੁਹਾਡੇ ਚੈੱਕਆਊਟ ਤੋਂ ਇਹ ਫੋਲਡਰ ਖੋਲ੍ਹੋ:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. `.env` ਨੂੰ ਆਪਣੇ ਸਰੋਤ ਐਂਡਪੋਇੰਟ ਅਤੇ ਡਿਪਲੋਇਮੈਂਟ ਨਾਮਾਂ ਨਾਲ ਸੋਧੋ। `MODEL_PROVIDER=foundry` ਅਤੇ `FOUNDRY_AUTH=entra` ਨੂੰ ਬਰਕਰਾਰ ਰੱਖੋ। ਇਸ ਮਾਹੌਲ ਵਿੱਚ `az login` ਨਾਲ ਸਾਈਨ ਇਨ ਕਰੋ। ਡੀਬੱਗਰ `.env` ਨੂੰ ਪੜ੍ਹਦਾ ਹੈ; ਚਾਵੀਆਂ VS Code ਸੈਟਿੰਗ ਵਿੱਚ ਸੰਭਾਲੀਆਂ ਨਹੀਂ ਜਾਂਦੀਆਂ। v1 ਐਂਡਪੋਇੰਟ ਨੂੰ ਤਾਰੀਖ ਵਾਲੀ API-ਵਰਜਨ ਸੈਟਿੰਗ ਦੀ ਲੋੜ ਨਹੀਂ।
3. ਇਹ ਫੋਲਡਰ VS Code ਵਿੱਚ ਖੋਲ੍ਹੋ। `npm run compile` ਚਲਾਓ, ਫਿਰ **F5** ਦਬਾ ਕੇ Extension Development Host ਸ਼ੁਰੂ ਕਰੋ।
4. ਨਵੇਂ ਵਿੰਡੋ ਵਿੱਚ Copilot Chat ਖੋਲ੍ਹੋ ਅਤੇ `@phicoding /help`, `@phicoding /gen Write a Python sorting function` ਅਤੇ `@phicoding /image https://YOUR-HOST/chart.png` ਨੂੰ ਕੋਸ਼ਿਸ਼ ਕਰੋ। ਗੈਰ-ਸੰਵੇਦਨਸ਼ੀਲ ਨਮੂਨਾ ਡਾਟਾ ਵਾਲੀ ਪਹੁੰਚਯੋਗ PNG ਜਾਂ JPG URL ਵਰਤੋਂ।

ਜੇ ਮਾਤਰ ਚਾਵੀ ਪ੍ਰਮਾਣਿਕਰਨ ਦੀ ਲੋੜ ਹੋਵੇ, ਤਾਂ ਇਹ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਆਪਣੇ ਅਣਦੇਖੇ `.env` ਵਿਚ `FOUNDRY_AUTH=api-key` ਅਤੇ `FOUNDRY_API_KEY` ਸੈੱਟ ਕਰੋ। ਫਾਈਲ ਕਦੇ ਭੀ ਕਮਿਟ ਨਾ ਕਰੋ।

## Foundry Local ਵਰਤੋਂ

ਸੀਐਲਆਈ ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ [ਸਥਾਨਕ ਸੁਚਨਾ](../../../../README-foundry.md#ਸਥਾਨਕ-ਇਨਫਰੰਸ-ਸੈੱਟਅਪ-ਕਰੋ) ਅਨੁਸਾਰ ਕੈਟਲਾਗ ਦਾ ਨਿਰੀਖਣ ਕਰੋ। `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` ਅਤੇ `foundry model list --loaded --verbose` ਚਲਾਓ। `.env` ਨੂੰ ਅਪਡੇਟ ਕਰੋ:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

`PORT` ਅਤੇ ਮਾਡਲ ID ਨੂੰ CLI ਆਉਟਪੁੱਟ ਨਾਲ ਬਦਲੋ, ਫਿਰ Extension Development Host ਨੂੰ ਰੀਸਟਾਰਟ ਕਰੋ। Phi-4-mini ਸਿਰਫ ਟੈਕਸਟ ਲਈ ਹੈ। `/image` ਲਈ, ਇੱਕ ਐਸਾ ਮਾਡਲ ਲੋਡ ਕਰੋ ਜਿਹਦਾ `foundry model info` ਆਉਟਪੁੱਟ ਵਿਜ਼ਨ ਸਹਿਯੋਗ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ, ਉਦਾਹਰਨ ਲਈ `qwen3.5-9b` ਜਿੱਥੇ ਉਪਲਬਧ ਹੈ, ਅਤੇ `FOUNDRY_LOCAL_VISION_MODEL` ਨੂੰ ਉਸ ਦੇ ਪੂਰੇ ਲੋਡ ਹੋਏ ID 'ਤੇ ਸੈੱਟ ਕਰੋ। ਇਸ ਦੇ ਬਿਨਾਂ, ਕਮਾਂਡ ਇੱਕ ਗੁੰਮ ਹੋਈ ਸੰਰਚਨਾ ਦੀ ਰਿਪੋਰਟ ਕਰਦਾ ਹੈ ਨਾ ਕਿ ਤਸਵੀਰਾਂ ਨੂੰ ਟੈਕਸਟ ਮਾਡਲ ਜਾਂ ਕਲਾਉਡ ਨੂੰ ਭੇਜਦਾ ਹੈ।

## ਨਮੂਨਾ ਜਾਂਚੋ

```powershell
npm run test:unit
npm run lint
npm run package
```

ਇਕਾਈ ਟੈਸਟ ਫੈਕਟਰੀ ਅਤੇ ਸਾਰੇ ਤਿੰਨ ਕਮਾਂਡ ਹੇਂਡਲਰਾਂ ਨੂੰ ਇੱਕ ਮੌਕ ਸਥਾਨਕ HTTP ਐਂਡਪੋਇੰਟ ਅਤੇ ਮੌਕ VS Code ਏਪੀਐਈ ਨਾਲ ਪਰੀਖਿਆ ਕਰਦੇ ਹਨ। ਇਹ ਅਸਲੀ ਮਾਡਲ ਇੰਫਰਨਸ ਜਾਂ ਅਸਲੀ Copilot ਸੈਸ਼ਨ ਦਾ ਸਬੂਤ ਨਹੀਂ ਹਨ। ਆਪਣੇ ਡਿਪਲੋਇਮੈਂਟ ਅਤੇ ਸਥਾਨਕ ਮਾਡਲਾਂ ਦੇ ਖਿਲਾਫ ਉਪਰ ਦਿੱਤੀਆਂ ਸਾਰੀਆਂ ਤਿੰਨ ਕਮਾਂਡਾਂ ਮੈਨੂਅਲ ਚਲਾਕੇ ਬਣਾਈ ਗਈ ਆਉਟਪੁੱਟ ਦੀ ਜਾਂਚ ਕਰੋ। `/gen` ਅਤੇ `/image` ਕੋਡ ਵਾਪਸ ਕਰਦੇ ਹਨ; ਇਹ ਬਣਾਈ ਗਈ ਫੰਕਸ਼ਨਾਂ ਨੂੰ ਚਲਾਉਂਦੇ ਨਹੀਂ।

[ਸਕ੍ਰੀਨਸ਼ਾਟ ਲੋੜੀਂਦਾ: Entra-ਪ੍ਰਮਾਣਿਕਿਤ Foundry ਸੰਰਚਨਾ ਅਤੇ /gen ਆਉਟਪੁੱਟ।]

[ਸਕ੍ਰੀਨਸ਼ਾਟ ਲੋੜੀਂਦਾ: Foundry Local ਵਿਜ਼ਨ ਮਾਡਲ ਸੰਰਚਨਾ ਅਤੇ /image ਆਉਟਪੁੱਟ।]

## ਲਾਗੂ ਕਰਨ ਅਤੇ ਸੰਦਰਭ

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) ਕਮਾਂਡਾਂ ਅਤੇ ਪ੍ਰਾਰੰਭਿਕ ਸੰਕੇਤਕਾਂ ਨੂੰ ਕਾਇਮ ਰੱਖਦਾ ਹੈ। [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) ਪ੍ਰਦਾਤਾ ਚੋਣ, ਪ੍ਰਮਾਣਪੱਤਰ ਅਤੇ ਮਾਡਲ ਨਾਮ ਕੇਂਦਰੀਕ੍ਰਤ ਕਰਦਾ ਹੈ। ਪੁਰਾਣੀਆਂ ਟੋਕਨ ਸੈਟਿੰਗਾਂ ਹਟਾ ਦਿੱਤੀਆਂ ਗਈਆਂ ਹਨ।

[OpenAI SDK ਮਾਈਗ੍ਰੇਸ਼ਨ ਮਾਰਗਦਰਸ਼ਕ](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [v1 ਪ੍ਰਮਾਣਿਕਰਨ ਸੰਦਰਭ](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [Foundry ਸਥਾਨਕ CLI ਸੰਦਰਭ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) ਅਤੇ [VS ਕੋਡ ਚੈਟ API](https://code.visualstudio.com/api/extension-guides/chat) ਵੇਖੋ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->