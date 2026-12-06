# Visual Studio Code ಗಾಗಿ Phi ಕೋಡಿಂಗ್ ಸಹಾಯಕ

ಪಠ್ಯ ಅಥವಾ ಚಾರ್ಟ್ ಚಿತ್ರದಿಂದ ಕೋಡ್ ರಚಿಸುವ Copilot Chat ಭಾಗವಹಿಸುವಿಕೆಯನ್ನು ರಚಿಸಿ. Microsoft Foundry Models ಡೀಫಾಲ್ಟ್ ಪೂರೈಕೆದಾರ; Microsoft Foundry Local ಐಚ್ಛಿಕ ಸಾಧನದಲ್ಲಿನ ಪೂರೈಕೆದಾರ.

ಈ ಮಾದರಿಯು ಹಿಂದೆ GitHub Models ಅನ್ನು ಬಳಸುತ್ತಿತ್ತು; ಅದನ್ನು ಜುಲೈ 2026ರಲ್ಲಿ ನಿವೃತ್ತಿಗೊಳಿಸಲಾಯಿತು.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

GitHub Copilot Chat ಪ್ರವೇಶದೊಂದಿಗೆ Node.js 22 LTS, npm ಮತ್ತು Visual Studio Code 1.102 ಅಥವಾ ನಂತರದ ಆವೃತ್ತಿಯನ್ನು ಸ್ಥಾಪಿಸಿ. ನಿಗದಿತ ಆವೃತ್ತಿಗಳ SDKಗಳಿಗೆ ವಿಸ್ತರಣೆ ಹೋಸ್ಟ್‌ನಲ್ಲಿಯೂ Node.js 22 ಅಗತ್ಯವಿದೆ. `/help` ಆಜ್ಞೆಯು Copilot ಮಾದರಿಯನ್ನು ಬಳಸುತ್ತದೆ; `/gen` ಮತ್ತು `/image` ಆಜ್ಞೆಗಳು ನೀವು ಆಯ್ಕೆ ಮಾಡಿದ Foundry ಪೂರೈಕೆದಾರರನ್ನು ಬಳಸುತ್ತವೆ.

ಕ್ಲೌಡ್ ಇನ್ಫರೆನ್ಸ್‌ಗಾಗಿ Azure ಚಂದಾದಾರಿಕೆ, Foundry ಸಂಪನ್ಮೂಲ ಮತ್ತು ಯೋಜನೆ, ಹೊಂದಾಣಿಕೆಯ ಪಠ್ಯ ಮತ್ತು ದೃಶ್ಯ ಮಾದರಿ ನಿಯೋಜನೆಗಳು, Azure CLI ಮತ್ತು ಸಂಪನ್ಮೂಲದಲ್ಲಿ **Cognitive Services OpenAI User** ಪ್ರವೇಶ ಅಗತ್ಯ. ನಿಯೋಜನೆ, RBAC, Entra ID ದೃಢೀಕರಣ, ಮಾದರಿ ಮ್ಯಾಪಿಂಗ್‌ಗಳು, ಸ್ಥಳೀಯ ಸ್ಥಾಪನೆ, ಹಾರ್ಡ್‌ವೇರ್ ಮತ್ತು Codespaces ಸೂಚನೆಗಳಿಗಾಗಿ [ಹಂಚಿಕೆಯ Foundry ಸೆಟಪ್](../../../../README-foundry.md) ಅನುಸರಿಸಿ.

## ಸಂರಚಿಸಿ ಮತ್ತು ರನ್ ಮಾಡಿ

1. ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ, ನಿಮ್ಮ ಚೆಕ್‌ಔಟ್‌ನಿಂದ ಈ ಫೋಲ್ಡರ್ ತೆರೆಯಿರಿ:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. ನಿಮ್ಮ ಸಂಪನ್ಮೂಲದ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು ನಿಯೋಜನೆ ಹೆಸರುಗಳನ್ನು ಬಳಸಿ `.env` ಸಂಪಾದಿಸಿ. `MODEL_PROVIDER=foundry` ಮತ್ತು `FOUNDRY_AUTH=entra` ಉಳಿಸಿಕೊಳ್ಳಿ. ಈ ಪರಿಸರದಲ್ಲಿ `az login` ಬಳಸಿ ಸೈನ್ ಇನ್ ಮಾಡಿ. ಡೀಬಗರ್ `.env` ಅನ್ನು ಓದುತ್ತದೆ; ಕೀಗಳನ್ನು VS Code ಸೆಟ್ಟಿಂಗ್‌ಗಳಲ್ಲಿ ಸಂಗ್ರಹಿಸಲಾಗುವುದಿಲ್ಲ. v1 ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗೆ ದಿನಾಂಕವಿರುವ API ಆವೃತ್ತಿ ಸೆಟ್ಟಿಂಗ್ ಅಗತ್ಯವಿಲ್ಲ.
3. ಈ ಫೋಲ್ಡರ್ ಅನ್ನು VS Code ನಲ್ಲಿ ತೆರೆಯಿರಿ. `npm run compile` ರನ್ ಮಾಡಿ, ನಂತರ Extension Development Host ಪ್ರಾರಂಭಿಸಲು **F5** ಒತ್ತಿರಿ.
4. ಹೊಸ ವಿಂಡೋದಲ್ಲಿ Copilot Chat ತೆರೆಯಿರಿ ಮತ್ತು `@phicoding /help`, `@phicoding /gen Write a Python sorting function` ಹಾಗೂ `@phicoding /image https://YOUR-HOST/chart.png` ಪ್ರಯತ್ನಿಸಿ. ಸೂಕ್ಷ್ಮವಲ್ಲದ ಮಾದರಿ ಡೇಟಾ ಹೊಂದಿರುವ, ತಲುಪಬಹುದಾದ PNG ಅಥವಾ JPG URL ಬಳಸಿ.

ಕೀ ದೃಢೀಕರಣ ಅಗತ್ಯವಿದ್ದಾಗ ಮಾತ್ರ, ನಿರ್ಲಕ್ಷಿಸಲಾದ ನಿಮ್ಮ `.env` ನಲ್ಲಿ `FOUNDRY_AUTH=api-key` ಮತ್ತು `FOUNDRY_API_KEY` ಅನ್ನು ಸ್ಪಷ್ಟವಾಗಿ ಹೊಂದಿಸಿ. ಆ ಫೈಲ್ ಅನ್ನು ಎಂದಿಗೂ ಕಮಿಟ್ ಮಾಡಬೇಡಿ.

## Foundry Local ಬಳಸಿ

[ಸ್ಥಳೀಯ ಸೆಟಪ್](../../../../README-foundry.md#set-up-local-inference) ನಲ್ಲಿ ವಿವರಿಸಿದಂತೆ CLI ಸ್ಥಾಪಿಸಿ ಮತ್ತು ಕ್ಯಾಟಲಾಗ್ ಪರಿಶೀಲಿಸಿ. `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` ಮತ್ತು `foundry model list --loaded --verbose` ರನ್ ಮಾಡಿ. `.env` ನವೀಕರಿಸಿ:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

`PORT` ಮತ್ತು ಮಾದರಿ ID ಅನ್ನು CLI ಔಟ್‌ಪುಟ್‌ನಲ್ಲಿರುವ ಮೌಲ್ಯಗಳಿಂದ ಬದಲಿಸಿ, ನಂತರ Extension Development Host ಮರುಪ್ರಾರಂಭಿಸಿ. Phi-4-mini ಪಠ್ಯಕ್ಕೆ ಮಾತ್ರ ಸೀಮಿತವಾಗಿದೆ. `/image` ಗಾಗಿ, ಅದರ `foundry model info` ಔಟ್‌ಪುಟ್ ದೃಶ್ಯ ಬೆಂಬಲವನ್ನು ದೃಢೀಕರಿಸುವ ಮಾದರಿಯನ್ನು ಲೋಡ್ ಮಾಡಿ; ಉದಾಹರಣೆಗೆ ಲಭ್ಯವಿದ್ದಲ್ಲಿ `qwen3.5-9b` ಬಳಸಿ, ಮತ್ತು `FOUNDRY_LOCAL_VISION_MODEL` ಅನ್ನು ಅದರ ಪೂರ್ಣ ಲೋಡ್ ಮಾಡಲಾದ ID ಗೆ ಹೊಂದಿಸಿ. ಅದು ಇಲ್ಲದಿದ್ದರೆ, ಚಿತ್ರಗಳನ್ನು ಪಠ್ಯ ಮಾದರಿ ಅಥವಾ ಕ್ಲೌಡ್‌ಗೆ ಕಳುಹಿಸುವ ಬದಲು ಆಜ್ಞೆಯು ಸಂರಚನೆ ಕಾಣೆಯಾಗಿದೆ ಎಂದು ವರದಿ ಮಾಡುತ್ತದೆ.

## ಮಾದರಿಯನ್ನು ಪರಿಶೀಲಿಸಿ

```powershell
npm run test:unit
npm run lint
npm run package
```

ಯೂನಿಟ್ ಪರೀಕ್ಷೆಗಳು ಅಣಕು ಸ್ಥಳೀಯ HTTP ಎಂಡ್‌ಪಾಯಿಂಟ್ ಮತ್ತು ಅಣಕು VS Code API ಬಳಸಿ ಫ್ಯಾಕ್ಟರಿ ಹಾಗೂ ಮೂರೂ ಆಜ್ಞೆ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳನ್ನು ಪರೀಕ್ಷಿಸುತ್ತವೆ. ಅವು ನೈಜ ಮಾದರಿ ಇನ್ಫರೆನ್ಸ್ ಅಥವಾ ನೈಜ Copilot ಸೆಷನ್‌ಗೆ ಸಾಕ್ಷಿಯಲ್ಲ. ರಚಿಸಲಾದ ಔಟ್‌ಪುಟ್ ಪರಿಶೀಲಿಸಲು ಮೇಲಿನ ಮೂರೂ ಆಜ್ಞೆಗಳನ್ನು ನಿಮ್ಮ ನಿಯೋಜನೆಗಳು ಮತ್ತು ಸ್ಥಳೀಯ ಮಾದರಿಗಳ ವಿರುದ್ಧ ಹಸ್ತಚಾಲಿತವಾಗಿ ರನ್ ಮಾಡಿ. `/gen` ಮತ್ತು `/image` ಕೋಡ್ ಹಿಂತಿರುಗಿಸುತ್ತವೆ; ಅವು ರಚಿಸಲಾದ ಫಂಕ್ಷನ್‌ಗಳನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸುವುದಿಲ್ಲ.

[ಸ್ಕ್ರೀನ್‌ಶಾಟ್ ಅಗತ್ಯವಿದೆ: Entra ಮೂಲಕ ದೃಢೀಕರಿಸಲಾದ Foundry ಸಂರಚನೆ ಮತ್ತು /gen ಔಟ್‌ಪುಟ್.]

[ಸ್ಕ್ರೀನ್‌ಶಾಟ್ ಅಗತ್ಯವಿದೆ: Foundry Local ದೃಶ್ಯ ಮಾದರಿ ಸಂರಚನೆ ಮತ್ತು /image ಔಟ್‌ಪುಟ್.]

## ಅನುಷ್ಠಾನ ಮತ್ತು ಉಲ್ಲೇಖಗಳು

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) ಆಜ್ಞೆಗಳು ಮತ್ತು ಪ್ರಾಂಪ್ಟ್‌ಗಳನ್ನು ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) ಪೂರೈಕೆದಾರರ ಆಯ್ಕೆ, ರುಜುವಾತುಗಳು ಮತ್ತು ಮಾದರಿ ಹೆಸರುಗಳನ್ನು ಕೇಂದ್ರೀಕರಿಸುತ್ತದೆ. ಹಳೆಯ ಟೋಕನ್ ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ತೆಗೆದುಹಾಕಲಾಗಿದೆ.

[OpenAI SDK ವಲಸೆ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [v1 ದೃಢೀಕರಣ ಉಲ್ಲೇಖ](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [Foundry Local CLI ಉಲ್ಲೇಖ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) ಮತ್ತು [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat) ನೋಡಿ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
ನಿರಾಕರಣೆ:
ಈ ದಾಖಲೆ AI ಭಾಷಾಂತರ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಭಾಷಾಂತರಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸಿದರೂ ಸಹ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ ಸ್ವಯಂಚಾಲಿತ ಭಾಷಾಂತರಗಳಲ್ಲಿ ತಪ್ಪುಗಳು ಅಥವಾ ಅಸ್ಪಷ್ಟತೆಗಳು ಇದ್ದಿರಬಹುದೆಂದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿನ ಮೂಲ ದಾಖಲೆನ್ನು ಪ್ರಾಧಿಕಾರೀ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಳಿಗಾಗಿ ವೃತ್ತಿಪರ ಮಾನವ ಭಾಷಾಂತರವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಭಾಷಾಂತರವನ್ನು ಬಳಸುಿದರಿಂದ ಉದ್ಭವವಾಗುವ ಯಾವುದೇ ತಪ್ಪಾಗಿ ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವಿಕೆಗಳಿಗಾಗಿ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳಿಗಾಗಿ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->