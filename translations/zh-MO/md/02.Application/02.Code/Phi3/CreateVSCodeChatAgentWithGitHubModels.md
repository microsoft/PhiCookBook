# 使用 Phi 及 Microsoft Foundry 建立 Visual Studio Code Copilot Chat 代理

透過 `@phicoding` 擴充 Copilot Chat，此參與者能從自然語言提示或圖表影像生成程式碼。可使用 Microsoft Foundry Models 進行雲端推論，或 Microsoft Foundry Local 執行本機推論。

此範例先前使用 GitHub Models，該服務於 2026 年 7 月停止運作。

## 探索指令

| 指令 | 行為 |
|---|---|
| `@phicoding /help` | 透過 VS Code Copilot 語言模型 API 引入助理。需擁有 Copilot 使用權。 |
| `@phicoding /gen <prompt>` | 使用已設定之文字模型生成程式碼。 |
| `@phicoding /image <url>` | 使用具視覺功能的模型及 PNG 或 JPG URL 生成重建圖表的程式碼。 |

參與者註冊、提示與生成參數都保存在 [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) 中。這些指令會回傳生成文字，而非可執行的工具呼叫。執行前請務必檢視生成程式碼。

## 設定模型

請遵循 [Foundry 設定與模型對應](../../../../code/README-foundry.md)。雲端先決條件為 Azure 訂閱、Foundry 資源與專案、相容的文字與圖像模型部署，以及資源上的 **Cognitive Services OpenAI User** 存取權以支援 OpenAI v1 端點。使用 `az login` 登入。Entra ID 為預設，API 金鑰為明確備援。

先前的 `Phi-3.5-mini-instruct` 模型對應到例如 `Phi-4-mini-instruct` 的文字部署。先前的 `Phi-3.5-vision-instruct` 對應到支援圖像的部署，例如 `Phi-4-multimodal-instruct`。請確認所選部署的區域支援與 v1 端點功能；所設定的值是部署名稱，而非帶供應商前綴的模型 ID。

本機使用時，請安裝 Foundry Local 並檢視其目錄。文字部分由 `foundry model load phi-4-mini` 開始。圖像部分請選擇明確宣告具視覺支援功能的模型，例如有限提供的 `qwen3.5-9b`。硬體與下載需求請參考共用設定；不可用純文字模型取代 `/image`。

## 執行擴充功能

1. 將此儲存庫複製並在 Visual Studio Code 中開啟 [擴充功能資料夾](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/)。
2. 安裝 Node.js 22 LTS 和 npm。在擴充功能資料夾執行 `npm ci`。
3. 將 `.env.sample` 複製到 `.env`。設定 `FOUNDRY_ENDPOINT`、`FOUNDRY_MODEL_DEPLOYMENT` 與 `FOUNDRY_VISION_DEPLOYMENT`，或選擇 `MODEL_PROVIDER=foundry-local` 並配置本機端點與完整載入的模型 ID。
4. 執行 `npm run compile`，然後按 **F5**。在擴充開發主機中開啟 Copilot Chat 並嘗試上述三個指令。

[範例 README](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) 包含完整的配置及驗證步驟。除錯器會讀取被忽略的 `.env`；機密資訊不應再置於 VS Code 設定中。

## 了解用戶端

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) 是唯一的供應商工廠。它使用 OpenAI SDK 和帶有自動刷新令牌提供者的 `DefaultAzureCredential` 來進行雲端推論。本機推論則使用回環的 OpenAI 兼容端點，且不需要雲端認證。工廠會拒絕缺少設定，且不會偷偷改用不同供應商。

v1 雲端端點以 `/openai/v1/` 結尾；不再需要過時的 `api-version` 參數。詳情請參閱 [官方遷移指南](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) 及 [v1 認證參考](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)。

嘗試相關 Python 示範：

- [從提示生成程式碼](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb)。
- [從圖表影像生成程式碼](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb)。

## 截圖與參考

舊版提供者截圖已不再描述設定，因此未在此顯示。

[需要截圖：Foundry 部署端點與使用 Entra 驗證的擴充功能設定。]

[需要截圖：Extension Development Host 中 @phicoding 的 /help 與 /gen 指令。]

[需要截圖：使用支援視覺能力的 Foundry Local 模型的 @phicoding /image 指令。]

- [Foundry Local CLI 參考](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)。
- [建立 VS Code 擴充功能](https://code.visualstudio.com/api/get-started/your-first-extension)。
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat)。


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->