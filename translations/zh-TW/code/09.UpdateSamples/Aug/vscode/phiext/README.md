# Phi 代碼助理適用於 Visual Studio Code

建立一個 Copilot Chat 參與者，從文字或圖表圖片生成程式碼。Microsoft Foundry Models 是預設提供者；Microsoft Foundry Local 是可選的裝置端提供者。

此示範先前使用過 GitHub Models，已於 2026 年 7 月退役。

## 先決條件

安裝 Node.js 22 LTS、npm 和 Visual Studio Code 1.102 或更新版本，並擁有 GitHub Copilot Chat 存取權。固定的 SDK 需求包含 Node.js 22，亦包含於擴充主機中。`/help` 指令使用 Copilot 模型；`/gen` 和 `/image` 指令使用您選擇的 Foundry 提供者。

若要使用雲端推論，您需要 Azure 訂閱、Foundry 資源及專案、相容的文字和視覺模型部署、Azure CLI 以及資源上的 **Cognitive Services OpenAI User** 存取權。請遵循 [共用 Foundry 設定](../../../../README-foundry.md)，內容涵蓋部署、RBAC、Entra ID 驗證、模型映射、本地安裝、硬體與 Codespaces 指示。

## 設定並執行

1. 在終端機中，從您簽出的位置開啟此資料夾：

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. 編輯 `.env`，輸入您的資源端點和部署名稱。保持 `MODEL_PROVIDER=foundry` 與 `FOUNDRY_AUTH=entra` 不變。於此環境中以 `az login` 登入。偵錯器讀取 `.env`；密鑰不會儲存在 VS Code 設定中。v1 端點不需要指定日期的 API 版本設定。
3. 在 VS Code 開啟此資料夾。執行 `npm run compile`，然後按 **F5** 以啟動 Extension Development Host。
4. 在新視窗中，開啟 Copilot Chat 並嘗試 `@phicoding /help`、`@phicoding /gen Write a Python sorting function` 與 `@phicoding /image https://YOUR-HOST/chart.png`。使用可取得且包含非敏感範例資料的 PNG 或 JPG 網址。

僅在需要密鑰驗證時，請在忽略的 `.env` 中明確設定 `FOUNDRY_AUTH=api-key` 和 `FOUNDRY_API_KEY`。切勿提交該檔案。

## 使用 Foundry Local

依 [本機設定](../../../../README-foundry.md#設定本地推論) 安裝 CLI 並檢視目錄。執行 `foundry server start`、`foundry model load phi-4-mini`、`foundry server status` 以及 `foundry model list --loaded --verbose`。更新 `.env`：

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

以 CLI 輸出取代 `PORT` 和模型 ID，然後重新啟動 Extension Development Host。Phi-4-mini 僅支援文字。對於 `/image`，載入一個其 `foundry model info` 輸出確認支援視覺的模型，例如可用時的 `qwen3.5-9b`，並將 `FOUNDRY_LOCAL_VISION_MODEL` 設定為其完整載入 ID。若無，該指令會報告缺少設定，而非將圖片發送給文字模型或雲端。

## 檢查範例

```powershell
npm run test:unit
npm run lint
npm run package
```

單元測試會使用模擬本地 HTTP 端點及模擬 VS Code API 驗證工廠及三個命令處理程式。它們並不代表真實模型推論或真實 Copilot 會話。請手動對您的部署與本地模型執行上述三個指令，檢視產生結果。`/gen` 與 `/image` 回傳程式碼，但不會執行產生的函式。

[螢幕截圖需求：Entra 驗證的 Foundry 設定和 /gen 輸出。]

[螢幕截圖需求：Foundry Local 視覺模型設定與 /image 輸出。]

## 實作與參考

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) 保留命令與提示。[modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) 集中提供者選擇、憑證和模型名稱。舊有的權杖設定已移除。

請參閱 [OpenAI SDK 遷移指南](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)、[v1 驗證參考](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)、[Foundry 本地 CLI 參考](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) 以及 [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat)。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->