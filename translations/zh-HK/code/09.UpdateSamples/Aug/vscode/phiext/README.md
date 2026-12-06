# Phi 編碼助手適用於 Visual Studio Code

建立一個 Copilot Chat 參與者，從文字或圖表影像產生程式碼。Microsoft Foundry Models 是預設提供者；Microsoft Foundry Local 是可選的本機裝置提供者。

此範例先前使用了 GitHub Models，該服務已於 2026 年 7 月停止運作。

## 先決條件

安裝 Node.js 22 LTS、npm 以及具備 GitHub Copilot Chat 存取權限的 Visual Studio Code 1.102 版本或更新。所固定的 SDK 需要 Node.js 22，包含在擴充主機中。`/help` 指令使用 Copilot 模型；`/gen` 和 `/image` 指令則使用你選擇的 Foundry 提供者。

若使用雲端推理，需具備 Azure 訂閱、Foundry 資源與專案、相容的文字與視覺模型部署、Azure CLI 及資源的 **Cognitive Services OpenAI User** 存取權限。請遵循 [共用 Foundry 設定指南](../../../../README-foundry.md)，涵蓋部署、RBAC、Entra ID 認證、模型映射、本機安裝、硬體與 Codespaces 指示。

## 設定並執行

1. 在終端機中，從你的檢出位置開啟此資料夾：

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. 以你的資源端點及部署名稱編輯 `.env`。保留 `MODEL_PROVIDER=foundry` 與 `FOUNDRY_AUTH=entra`。於此環境用 `az login` 登入。偵錯器會讀取 `.env`；金鑰不會儲存在 VS Code 設定內。v1 端點不需指定帶日期的 API 版本設定。
3. 在 VS Code 中開啟此資料夾。執行 `npm run compile`，接著按 **F5** 以啟動 Extension Development Host。
4. 於新視窗開啟 Copilot Chat，嘗試 `@phicoding /help`、`@phicoding /gen Write a Python sorting function` 及 `@phicoding /image https://YOUR-HOST/chart.png`。使用可存取的 PNG 或 JPG 網址，且包含非敏感範例資料。

對於僅在需要時才使用的金鑰認證，請在你的忽略檔案 `.env` 中明確設定 `FOUNDRY_AUTH=api-key` 和 `FOUNDRY_API_KEY`。切勿提交此檔案。

## 使用 Foundry Local

安裝 CLI 並按照 [本機設定](../../../../README-foundry.md#設定本地推論)檢視目錄。執行 `foundry server start`、`foundry model load phi-4-mini`、`foundry server status` 和 `foundry model list --loaded --verbose`。更新 `.env`：

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

以 CLI 輸出替換 `PORT` 與模型 ID，然後重新啟動 Extension Development Host。Phi-4-mini 僅支援文字。對於 `/image`，請載入其 `foundry model info` 輸出確認視覺支援的模型，例如可用時的 `qwen3.5-9b`，並將 `FOUNDRY_LOCAL_VISION_MODEL` 設為完整載入的模型 ID。若無此設定，指令將會報告缺少設定，而不會將圖像傳送到文字模型或雲端。

## 檢查範例

```powershell
npm run test:unit
npm run lint
npm run package
```

單元測試會以模擬本機 HTTP 端點及模擬 VS Code API 來執行工廠及三個命令處理器。這些測試不代表真實模型推理或實際 Copilot 會話。請手動針對你的部署與本機模型運行上述三個指令，檢查產生的輸出。`/gen` 及 `/image` 回傳程式碼，但不會執行所產生的函式。

[需要截圖：Entra 驗證的 Foundry 設定與 /gen 輸出。]

[需要截圖：Foundry Local 視覺模型設定與 /image 輸出。]

## 實作與參考資料

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) 保留命令及提示。[modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) 集中管理提供者選擇、認證及模型名稱。舊有的權杖設定已被移除。

請參閱 [OpenAI SDK 遷移指南](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)、[v1 認證參考](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)、[Foundry Local CLI 參考](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) 及 [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat)。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->