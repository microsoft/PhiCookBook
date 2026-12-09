# 使用 Phi 和 Microsoft Foundry 建立 Visual Studio Code Copilot Chat 代理人

使用 `@phicoding` 擴展 Copilot Chat，該參與者可根據自然語言提示或圖表圖像生成程式碼。使用 Microsoft Foundry 模型進行雲端推理，或使用 Microsoft Foundry Local 進行裝置端推理。

此範例先前使用 GitHub 模型，但已於 2026 年 7 月退役。

## 探索指令

| 指令 | 功能行為 |
|---|---|
| `@phicoding /help` | 透過 VS Code Copilot 語言模型 API 引入助理。需要 Copilot 存取權。 |
| `@phicoding /gen <prompt>` | 使用已配置的文字模型生成程式碼。 |
| `@phicoding /image <url>` | 使用具有視覺功能的模型與 PNG 或 JPG 網址生成圖表重現程式碼。 |

參與者註冊、提示和生成參數保存在 [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) 中。這些指令會返回生成的文字，而非可執行的工具呼叫。請在執行前檢視生成的程式碼。

## 設定模型

遵循 [Foundry 設定與模型映射](../../../../code/README-foundry.md)。雲端前置需求包含 Azure 訂閱、Foundry 資源和專案、相容的文字與影像模型部署，以及資源上 OpenAI v1 端點的 **Cognitive Services OpenAI User** 存取權。使用 `az login` 登入。Entra ID 為預設，API 金鑰為顯式備用選項。

先前的 `Phi-3.5-mini-instruct` 模型對應至文字部署，例如 `Phi-4-mini-instruct`。先前的 `Phi-3.5-vision-instruct` 對應至具影像功能的部署，例如 `Phi-4-multimodal-instruct`。請檢查所選部署的區域可用性及 v1 端點支援；所配置的值為您的部署名稱，而非附加提供者前綴的模型 ID。

如要本機使用，請安裝 Foundry Local 並檢視其目錄。文字先從 `foundry model load phi-4-mini` 開始。影像請選擇明確支援視覺的模型，如適用的 `qwen3.5-9b`。硬體與下載需求載於共用設定中；請勿用僅支援文字的模型取代 `/image`。

## 執行擴展

1. 複製此儲存庫並用 Visual Studio Code 開啟 [擴展資料夾](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/)。
2. 安裝 Node.js 22 LTS 及 npm。於擴展資料夾中執行 `npm ci`。
3. 複製 `.env.sample` 至 `.env`。設定 `FOUNDRY_ENDPOINT`、`FOUNDRY_MODEL_DEPLOYMENT` 和 `FOUNDRY_VISION_DEPLOYMENT`，或選擇 `MODEL_PROVIDER=foundry-local` 並配置本機端點與完整載入的模型 ID。
4. 執行 `npm run compile`，然後按 **F5**。在擴充功能開發主機中，開啟 Copilot Chat 並嘗試上述三個指令。

完整的配置和驗證步驟載於 [範例說明文件](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md)。除錯程式會讀取被忽略的 `.env`；機密資訊已不再存放於 VS Code 設定中。

## 了解客戶端

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) 是唯一的提供者工廠。它使用 OpenAI SDK 和具刷新憑證提供者的 `DefaultAzureCredential` 來進行雲端推理。本機推理使用迴送的 OpenAI 相容端點且不需雲端認證。工廠會拒絕缺失設定，且不會在提供者間無聲回退。

v1 雲端端點以 `/openai/v1/` 結尾；不需要過時的 `api-version` 參數。詳見 [官方遷移指南](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) 及 [v1 認證參考](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)。

試試相關的 Python 示範：

- [根據提示生成程式碼](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb)。
- [根據圖表影像生成程式碼](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb)。

## 螢幕截圖與參考

舊提供者的截圖已不再描述設定，故此未顯示。

[需要截圖：Foundry 部署端點和經 Entra 認證的擴充功能設定。]

[需要截圖：@phicoding /help 和 /gen 在擴充功能開發主機中。]

[需要截圖：@phicoding /image 使用支持視覺的 Foundry Local 模型。]

- [Foundry Local CLI 參考](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)。
- [建立 VS Code 擴充功能](https://code.visualstudio.com/api/get-started/your-first-extension)。
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat)。


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->