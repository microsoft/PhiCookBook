# Phi 代碼助理用於 Visual Studio Code

建立一個 Copilot Chat 參與者，從文字或圖表影像產生代碼。Microsoft Foundry Models 是預設提供者；Microsoft Foundry Local 是可選的裝置端提供者。

此範例先前使用過 GitHub Models，該服務已於 2026 年 7 月退役。

## 先決條件

安裝 Node.js 22 LTS、npm 以及 Visual Studio Code 1.102 或更新版本並具備 GitHub Copilot Chat 存取權。固定的 SDK 需要 Node.js 22，包括在擴充主機中。`/help` 指令使用 Copilot 模型；`/gen` 和 `/image` 指令使用您所選的 Foundry 提供者。

針對雲端推理，需要 Azure 訂閱、Foundry 資源與專案、相容的文字與視覺模型部署、Azure CLI，以及資源上的 **Cognitive Services OpenAI User** 存取權。請遵循 [共用 Foundry 設定](../../../../README-foundry.md)，包括部署、RBAC、Entra ID 身份驗證、模型對應、本機安裝、硬體與 Codespaces 指示。

## 設定與執行

1. 在終端機中，從您的檢出資料夾開啟此資料夾：

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. 編輯 `.env`，填入您的資源端點與部署名稱。保留 `MODEL_PROVIDER=foundry` 與 `FOUNDRY_AUTH=entra`。在此環境中使用 `az login` 登入。偵錯器會讀取 `.env`；金鑰不會存放於 VS Code 設定中。v1 端點不需要指定帶日期的 API 版本參數。
3. 在 VS Code 中開啟此資料夾。執行 `npm run compile`，然後按 **F5** 啟動 Extension Development Host。
4. 在新視窗中，開啟 Copilot Chat 並嘗試 `@phicoding /help`、`@phicoding /gen Write a Python sorting function` 與 `@phicoding /image https://YOUR-HOST/chart.png`。使用含有非敏感範例資料的可存取 PNG 或 JPG URL。

只有在需要使用金鑰驗證時，明確在忽略的 `.env` 中設定 `FOUNDRY_AUTH=api-key` 與 `FOUNDRY_API_KEY`。切勿提交該檔案。

## 使用 Foundry Local

依照 [本機設定](../../../../README-foundry.md#設置本地推論) 安裝 CLI 並檢查目錄。執行 `foundry server start`、`foundry model load phi-4-mini`、`foundry server status` 和 `foundry model list --loaded --verbose`。更新 `.env`：

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

用 CLI 輸出取代 `PORT` 與模型 ID，然後重新啟動 Extension Development Host。Phi-4-mini 只支援文字。針對 `/image`，載入其 `foundry model info` 輸出確認支援視覺的模型，例如可用時的 `qwen3.5-9b`，並將 `FOUNDRY_LOCAL_VISION_MODEL` 設成其完整載入 ID。缺少此設定時，指令會報告缺少配置，而非將影像傳送至文字模型或雲端。

## 檢查範例

```powershell
npm run test:unit
npm run lint
npm run package
```

單元測試會針對工廠和三個命令處理程式使用模擬本機 HTTP 端點與模擬 VS Code API 進行測試。它們並非真實模型推理或真正的 Copilot 會話證明。請手動執行上述三個命令對您的部署和本機模型進行測試，以查看產生的輸出。`/gen` 和 `/image` 回傳代碼，不會執行產生的函式。

[需要截圖：Entra 驗證的 Foundry 配置與 /gen 輸出。]

[需要截圖：Foundry Local 視覺模型配置與 /image 輸出。]

## 實作與參考

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) 保留命令和提示。[modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) 集中管理提供者選擇、認證和模型名稱。舊的令牌設定已被移除。

請參閱 [OpenAI SDK 遷移指南](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)、[v1 身份驗證參考](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)、[Foundry Local CLI 參考](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) 及 [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat)。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->