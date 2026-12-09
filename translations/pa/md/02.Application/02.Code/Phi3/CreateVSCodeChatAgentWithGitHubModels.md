# Phi ਅਤੇ Microsoft Foundry ਨਾਲ Visual Studio Code Copilot Chat ਏਜੰਟ ਬਣਾਓ

Copilot Chat ਨੂੰ `@phicoding` ਨਾਲ ਵਧਾਓ, ਜੋ ਕਿ ਇੱਕ ਭਾਗੀਦਾਰ ਹੈ ਜੋ ਕੁਦਰਤੀ-ਭਾਸ਼ਾ ਪ੍ਰਾਂਪਟ ਜਾਂ ਚਾਰਟ ਚਿੱਤਰ ਤੋਂ ਕੋਡ ਤਿਆਰ ਕਰਦਾ ਹੈ। ਕਲਾਉਡ ਅਨੁਮਾਨ ਲਈ Microsoft Foundry ਮਾਡਲਾਂ ਜਾਂ ਡਿਵਾਈਸ ਤੇ ਅਨੁਮਾਨ ਲਈ Microsoft Foundry Local ਵਰਤੋ।

ਇਹ ਨਮੂਨਾ ਪਹਿਲਾਂ GitHub ਮਾਡਲਾਂ ਵਰਤਦਾ ਸੀ, ਜੋ ਕਿ ਜੁਲਾਈ 2026 ਵਿੱਚ ਰਿਟਾਇਰ ਹੋ ਗਏ।

## ਕਮਾਂਡਾਂ ਦਾ ਅਧਿਐਨ ਕਰੋ

| ਕਮਾਂਡ | ਵਰਤੋਂ |
|---|---|
| `@phicoding /help` | VS Code Copilot ਭਾਸ਼ਾ ਮਾਡਲ API ਰਾਹੀਂ ਸਹਾਇਕ ਪੇਸ਼ ਕਰਦਾ ਹੈ। ਇਸ ਲਈ Copilot ਤੱਕ ਪਹੁੰਚ ਦੀ ਲੋੜ ਹੈ। |
| `@phicoding /gen <prompt>` | ਸੈਟ ਕੀਤੇ ਪਾਠ ਮਾਡਲ ਦੀ ਵਰਤੋਂ ਨਾਲ ਕੋਡ ਤਿਆਰ ਕਰਦਾ ਹੈ। |
| `@phicoding /image <url>` | ਦ੍ਰਿਸ਼ਟੀ-ਸਮਰਥਿਤ ਮਾਡਲ ਅਤੇ PNG ਜਾਂ JPG URL ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਚਾਰਟ-ਪੁਨਰ-ਨਿਰਮਾਣ ਕੋਡ ਤਿਆਰ ਕਰਦਾ ਹੈ। |

ਭਾਗੀਦਾਰ ਰਜਿਸਟ੍ਰੇਸ਼ਨ, ਪ੍ਰਾਂਪਟ ਅਤੇ ਜਨਰੇਸ਼ਨ ਪੈਰਾਮੀਟਰ [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) ਵਿੱਚ ਬਣੇ ਰਹਿੰਦੇ ਹਨ। ਇਹ ਕਮਾਂਡ ਬਣਾਈ ਗਈ ਲਿਖਤ ਦਿੰਦੇ ਹਨ, ਨਾ ਕਿ ਚਲਾਉਣਯੋਗ ਟੂਲ ਕਾਲਾਂ। ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਬਣਾਇਆ ਹੋਇਆ ਕੋਡ ਸਮੀਖਿਆ ਕਰੋ।

## ਮਾਡਲ ਸੈਟਅਪ ਕਰੋ

[Foundry ਸੈਟਅਪ ਅਤੇ ਮਾਡਲ ਮੇਪਿੰਗ](../../../../code/README-foundry.md) ਦੀ ਪਾਲਣਾ ਕਰੋ। ਕਲਾਉਡ ਲੋੜਾਂ ਵਿੱਚ ਇੱਕ Azure ਸਬਸਕ੍ਰਿਪਸ਼ਨ, Foundry ਸਰੋਤ ਅਤੇ ਪ੍ਰੋਜੈਕਟ, ਸੰਗਤ ਪਾਠ ਅਤੇ ਚਿੱਤਰ ਮਾਡਲ ਤਿਆਰਕ, ਅਤੇ OpenAI v1 ਅੰਤ ਬਿੰਦੂ ਲਈ ਸਰੋਤ ਤੇ **Cognitive Services OpenAI User** ਐਕਸੇਸ ਸ਼ਾਮਲ ਹੈ। `az login` ਨਾਲ ਸਾਈਨ ਇਨ ਕਰੋ। ਡੀਫਾਲਟ Entra ID ਹੈ; API ਕੁੰਜੀ ਇੱਕ ਖ਼ਾਸ ਬੈਕਅੱਪ ਹੈ।

ਪਹਿਲਾ `Phi-3.5-mini-instruct` ਮਾਡਲ ਪਾਠ ਤਿਆਰਕ ਨਾਲ ਜੁੜਦਾ ਹੈ ਜਿਵੇਂ `Phi-4-mini-instruct`। ਪਹਿਲਾ `Phi-3.5-vision-instruct` ਚਿੱਤਰ ਸਮਰਥਿਤ ਤਿਆਰਕ ਨਾਲ ਜੁੜਦਾ ਹੈ ਜਿਵੇਂ `Phi-4-multimodal-instruct`। ਜੇ ਤੁਸੀਂ ਚੁਣਿਆ ਤਿਆਰਕ ਖੇਤਰੀ ਉਪਲਬਧਤਾ ਅਤੇ v1 ਅੰਤ ਬਿੰਦੂ ਸਹਾਇਤਾ ਨੂੰ ਚੈੱਕ ਕਰੋ; ਕਨਫਿਗਰ ਕੀਤਾ ਗਿਆ ਮੁੱਲ ਤੁਹਾਡਾ ਤਿਆਰਕ ਨਾਮ ਹੈ, ਨਾ ਕਿ ਪ੍ਰਦਾਤਾ-ਪੂਰਕ ਮਾਡਲ ID।

ਸਥਾਨਕ ਵਰਤੋਂ ਲਈ Foundry Local ਇੰਸਟਾਲ ਕਰੋ ਅਤੇ ਇਸ ਦਾ ਕੈਟਾਲਾਗ ਵੇਖੋ। ਟੈਕਸਟ ਲਈ `foundry model load phi-4-mini` ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ। ਚਿੱਤਰਾਂ ਲਈ ਅਜਿਹਾ ਮਾਡਲ ਚੁਣੋ ਜੋ ਸਪੱਸ਼ਟ ਤੌਰ ਉੱਤੇ ਚਿੱਤਰਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੋਵੇ, ਜਿਵੇਂ ਉਪਲਬਧ ਹੋਣ ਉੱਤੇ `qwen3.5-9b`। ਹਾਰਡਵੇਅਰ ਅਤੇ ਡਾਊਨਲੋਡ ਦੀਆਂ ਲੋੜਾਂ ਸਾਂਝੀ ਸੈਟਅੱਪ ਗਾਈਡ ਵਿੱਚ ਦਿੱਤੀਆਂ ਹਨ। `/image` ਦੀ ਥਾਂ ਸਿਰਫ਼ ਟੈਕਸਟ ਵਾਲਾ ਮਾਡਲ ਨਾ ਵਰਤੋ।

## ਐਕਸਟੈਂਸ਼ਨ ਚਲਾਓ

1. ਇਸ ਰਿਪੋਜ਼ਿਟਰੀ ਨੂੰ ਕਲੋਨ ਕਰੋ ਅਤੇ Visual Studio Code ਵਿੱਚ [ਐਕਸਟੈਂਸ਼ਨ ਫੋਲਡਰ](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) ਖੋਲ੍ਹੋ।
2. Node.js 22 LTS ਅਤੇ npm ਇੰਸਟਾਲ ਕਰੋ। ਐਕਸਟੈਂਸ਼ਨ ਫੋਲਡਰ ਵਿੱਚ `npm ci` ਚਲਾਓ।
3. `.env.sample` ਨੂੰ `.env` ਵਿੱਚ ਕਾਪੀ ਕਰੋ। `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` ਅਤੇ `FOUNDRY_VISION_DEPLOYMENT` ਸੈਟ ਕਰੋ, ਜਾਂ `MODEL_PROVIDER=foundry-local` ਚੁਣੋ ਅਤੇ ਸਥਾਨਕ ਅੰਤ ਬਿੰਦੂ ਅਤੇ ਪੂਰੇ ਲੋਡ ਕੀਤੇ ਮਾਡਲ ID ਸੰਰਚਨਾ ਕਰੋ।
4. `npm run compile` ਚਲਾਓ, ਫਿਰ **F5** ਦਬਾਓ। ਐਕਸਟੈਂਸ਼ਨ ਡਿਵੈਲਪਮੈਂਟ ਹੋਸਟ ਵਿੱਚ, Copilot Chat ਖੋਲ੍ਹੋ ਅਤੇ ਉਪਰੀ ਤਿੰਨ ਕਮਾਂਡਾਂ ਅਜ਼ਮਾਓ।

[ਨਮੂਨਾ README](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) ਵਿੱਚ ਸੁਰਤਬੰਦ ਅਤੇ ਮਾਨਤਾ ਕਦਮ ਸਮੇਤ ਪੂਰੀ ਸੰਰਚਨਾ ਹੈ। ਡੀਬੱਗਰ ਅਣਡਿੱਠੇ `.env` ਨੂੰ ਪੜ੍ਹਦਾ ਹੈ; ਗੁਪਤ ਜਾਣਕਾਰੀਆਂ ਹੁਣ VS Code ਸੈਟਿੰਗ ਵਿੱਚ ਨਹੀਂ ਹੁੰਦੀਆਂ।

## ਕਲਾਇੰਟ ਸਮਝੋ

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) ਇਕੋ ਪ੍ਰਦਾਤਾ ਫੈਕਟਰੀ ਹੈ। ਇਹ OpenAI SDK ਅਤੇ `DefaultAzureCredential` ਵਰਤਦਾ ਹੈ ਜਿਸ ਵਿੱਚ ਕਲਾਉਡ ਅਨੁਮਾਨ ਲਈ ਤਾਜ਼ਾ ਕਰਨ ਵਾਲਾ ਟੋਕਨ ਪ੍ਰਦਾਤਾ ਹੈ। ਸਥਾਨਕ ਅਨੁਮਾਨ ਇੱਕ ਲੂਪਬੈਕ OpenAI-ਸੰਗਠਿਤ ਅੰਤ ਬਿੰਦੂ ਅਤੇ ਕੋਈ ਕਲਾਉਡ ਪ੍ਰਮਾਣ ਪੱਤਰ ਨਹੀਂ ਵਰਤਦਾ। ਫੈਕਟਰੀ ਗੁੰਮ ਹੋਈਆਂ ਸੈਟਿੰਗਾਂ ਨੂੰ ਵਾਪਸ ਕਰਦੀ ਹੈ ਅਤੇ ਕਦੇ ਵੀ ਪ੍ਰਦਾਤਾ ਦਰਮਿਆਨ ਚੁਪਚਾਪ ਡੀਫਾਲਟ ਨਹੀਂ ਹੁੰਦੀ।

v1 ਕਲਾਉਡ ਅੰਤ ਬਿੰਦੂ `/openai/v1/` 'ਤੇ ਖਤਮ ਹੁੰਦਾ ਹੈ; ਇੱਕ ਦਿਨ ਬੁਜ਼ੁਰਗ `api-version` ਪੈਰਾਮੀਟਰ ਦੀ ਲੋੜ ਨਹੀਂ। [ਆਧਿਕਾਰਿਕ ਤਬਦੀਲੀ ਗਾਈਡ](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) ਅਤੇ [v1 ਪ੍ਰਮਾਣਿਕਤਾ ਸੰਦਰਭ](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) ਵੇਖੋ।

ਸੰਬੰਧਿਤ ਪਾਇਥਨ ਡੈਮੋਜ਼ ਨੂੰ ਅਜ਼ਮਾਓ:

- [ਇੱਕ ਪ੍ਰਾਂਪਟ ਤੋਂ ਕੋਡ ਬਣਾਉਣਾ](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [ਇੱਕ ਚਾਰਟ ਚਿੱਤਰ ਤੋਂ ਕੋਡ ਬਣਾਉਣਾ](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## ਸਕ੍ਰੀਨਸ਼ਾਟ ਅਤੇ ਸੰਦਰਭ

ਪੁਰਾਣੇ ਪ੍ਰਦਾਤਾ ਦੇ ਸਕ੍ਰੀਨਸ਼ਾਟ ਹੁਣ ਸੈਟਅਪ ਦਾ ਵਰਣਨ ਨਹੀਂ ਕਰਦੇ ਅਤੇ ਇੱਥੇ ਨਹੀਂ ਦਿਖਾਏ ਜਾਂਦੇ।

[ਸਕ੍ਰੀਨਸ਼ਾਟ ਲੋੜੀਂਦਾ: Foundry ਤਿਆਰਕ ਅੰਤ ਬਿੰਦੂ ਅਤੇ Entra ਪ੍ਰਮਾਣੀਤ ਐਕਸਟੈਂਸ਼ਨ ਸੰਰਚਨਾ.]

[ਸਕ੍ਰੀਨਸ਼ਾਟ ਲੋੜੀਂਦਾ: @phicoding /help ਅਤੇ /gen ਐਕਸਟੈਂਸ਼ਨ ਡਿਵੈਲਪਮੈਂਟ ਹੋਸਟ ਵਿੱਚ.]

[ਸਕ੍ਰੀਨਸ਼ਾਟ ਲੋੜੀਂਦਾ: @phicoding /image ਇੱਕ ਦ੍ਰਿਸ਼ਟੀ ਸਮਰਥਿਤ Foundry Local ਮਾਡਲ ਦੀ ਵਰਤੋਂ ਕਰਦਿਆਂ.]

- [Foundry Local CLI ਸੰਦਰਭ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [VS Code ਐਕਸਟੈਂਸ਼ਨ ਬਣਾਓ](https://code.visualstudio.com/api/get-started/your-first-extension).
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->