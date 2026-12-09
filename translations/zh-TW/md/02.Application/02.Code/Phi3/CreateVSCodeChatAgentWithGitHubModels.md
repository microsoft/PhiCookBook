# 使用 Phi 和 Microsoft Foundry 創建 Visual Studio Code Copilot Chat 代理

使用 `@phicoding` 擴展 Copilot Chat，該參與者可從自然語言提示或圖表圖像生成代碼。使用 Microsoft Foundry 模型進行雲端推理，或使用 Microsoft Foundry Local 進行設備端推理。

此範例先前使用 GitHub 模型，該模型於 2026 年 7 月退休。

## 探索指令

| 指令 | 行為 |
|---|---|
| `@phicoding /help` | 透過 VS Code Copilot 語言模型 API 介紹助理。需要 Copilot 存取權限。 |
| `@phicoding /gen <prompt>` | 使用設定的文字模型生成代碼。 |
| `@phicoding /image <url>` | 使用具視覺能力的模型和 PNG 或 JPG 網址生成圖表重現代碼。 |

參與者註冊、提示和生成參數保留在 [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts)。這些指令回傳生成的文字，而非可執行工具呼叫。請在執行前檢查生成的代碼。

## 設定模型

請遵循 [Foundry 設定與模型對應](../../../../code/README-foundry.md)。雲端先決條件包含 Azure 訂閱、Foundry 資源和專案、相容的文字與影像模型部署，以及資源上的 **Cognitive Services OpenAI User** 存取權限以使用 OpenAI v1 端點。使用 `az login` 登入。Entra ID 為預設；API 金鑰為明確備援。

先前的 `Phi-3.5-mini-instruct` 模型映射至像是 `Phi-4-mini-instruct` 的文字部署。先前的 `Phi-3.5-vision-instruct` 映射至支援影像的部署，如 `Phi-4-multimodal-instruct`。請檢查您選擇部署的區域可用性及 v1 端點支援；配置的值是您的部署名稱，而非帶提供者前綴的模型 ID。

若要本地使用，請安裝 Foundry Local 並檢視其目錄。文字起點為 `foundry model load phi-4-mini`。影像則選擇明確標示支援視覺的模型，例如可用時的 `qwen3.5-9b`。硬體與下載需求說明於共用設定中；請勿用只有文字的模型替代 `/image`。

## 執行擴充功能

1. 複製此倉儲並在 Visual Studio Code 中開啟 [擴充資料夾](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/)。
2. 安裝 Node.js 22 LTS 和 npm。在擴充資料夾中，執行 `npm ci`。
3. 將 `.env.sample` 複製到 `.env`。設定 `FOUNDRY_ENDPOINT`、`FOUNDRY_MODEL_DEPLOYMENT` 和 `FOUNDRY_VISION_DEPLOYMENT`，或選擇 `MODEL_PROVIDER=foundry-local` 並配置本地端點及完全載入的模型 ID。
4. 執行 `npm run compile`，接著按 **F5**。在擴充開發主機中開啟 Copilot Chat，試用上述三個指令。

[範例 README](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md)包含完整配置與驗證步驟。除錯器會讀取被忽略的 `.env`；機密不再存放於 VS Code 設定中。

## 了解客戶端

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) 是唯一的提供者工廠。它使用 OpenAI SDK 和帶有快速更新權杖提供者的 `DefaultAzureCredential` 進行雲端推理。當地推理使用迴路式 OpenAI 相容端點，且無需雲端憑證。工廠拒絕缺少設定，且絕不在提供者間無聲回退。

v1 雲端端點以 `/openai/v1/` 結尾；舊版的 `api-version` 參數非必需。請參閱 [官方遷移指南](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) 和 [v1 認證參考](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)。

試試相關的 Python 範例：

- [從提示生成代碼](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb)。
- [從圖表圖像生成代碼](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb)。

## 截圖與參考

舊提供者的截圖不再描述設定，故此處不顯示。

[需要截圖：Foundry 部署端點與 Entra 驗證的擴充配置。]

[需要截圖：在擴充開發主機中的 @phicoding /help 與 /gen。]

[需要截圖：使用具視覺能力的 Foundry Local 模型的 @phicoding /image。]

- [Foundry Local CLI 參考](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)。
- [建立 VS Code 擴充功能](https://code.visualstudio.com/api/get-started/your-first-extension)。
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat)。


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->