# 使用 Microsoft Foundry 執行遷移後的 Phi 範例

這些範例預設使用 OpenAI SDK 與 Microsoft Foundry 模型，或在您的裝置上使用 Microsoft Foundry Local。這個範例集合之前使用的是 GitHub 模型，該模型於 2026 年 7 月退休。

## 設定雲端推論

1. 使用 Azure 訂閱並在 [Microsoft Foundry](https://ai.azure.com) 中建立資源及專案。依照 [部署 Foundry 模型](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) 部署聊天模型。也請部署具影像功能的模型以供視覺範例使用。
2. 請您的資源管理員授予您對 OpenAI v1 端點資源的 **Cognitive Services OpenAI User** 權限，如 [v1 先決條件](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) 中所述。僅有專案存取權不足以進行資源層級推論。
3. 安裝 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) 並使用 `az login` 登入。使用 `az account set --subscription <subscription-id>` 選擇含有您資源的訂閱。
4. 從部署細節中複製資源的 OpenAI 相容端點。請使用 `https://<resource>.openai.azure.com/openai/v1/` 或 `https://<resource>.services.ai.azure.com/openai/v1/`，不要使用專案 URL 或舊版推論端點。
5. 在將啟動您的 notebook 伺服器或 VS Code 的終端機中，設定以下變數。將佔位符替換成您的資源及部署名稱。

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

在 bash 中，對相同變數使用 `export NAME="value"`。輔助工具使用 `DefaultAzureCredential` 及配合 `https://ai.azure.com/.default` 的更新令牌提供者。[v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) 將版本嵌入 URL 中：不需使用日期相關的 `api-version` 查詢參數。

若您的環境需要金鑰，請明確設定 `FOUNDRY_AUTH=api-key` 並透過程序環境或安全庫提供 `FOUNDRY_API_KEY`。已存在的金鑰不會自動覆寫 Entra ID。請勿將金鑰放在 VS Code 設定、notebook、輸出儲存格或原始碼控制。[環境範本](../../../code/.env.sample) 僅包含佔位符；Python 會讀取程序變數，不會自動讀取 `.env` 檔案。

## 選擇等效模型

部署名稱是您自行選擇的名稱，而非目錄 ID。可用性與部署類型依地區而異；在執行範例前，請確認您選擇的部署已公開 v1 聊天完成 API。

| 先前模型 | 要配置的雲端部署 | 本地選擇 |
|---|---|---|
| `Phi-3.5-mini-instruct` | 一個 `Phi-4-mini-instruct` 的部署，或支援的文字聊天等效模型 | `phi-4-mini` 別名 |
| `Phi-3.5-vision-instruct` | 一個 `Phi-4-multimodal-instruct` 的部署，或支援影像輸入的等效模型 | 明確配置的視覺模型，例如清單中註有視覺支援的 `qwen3.5-9b` |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | 相應推理模型的部署 | 目錄推理模型；`phi-4-mini` 只是指令基線，非推理等效替代品 |

[Microsoft 模型目錄](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft)記錄了 Phi 的輸入能力。純文字模型無法取代視覺模型。Copilot 範例沒有函式呼叫工具：`/gen` 和 `/image` 傳送聊天請求，而 `/help` 繼續使用 VS Code Copilot 語言模型 API。

> [!IMPORTANT]
> 在配置工作坊前，請查看 [模型退役時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community)。於 2026 年 12 月 4 日檢查時，列出的 Phi-4 雲端服務預定於 2027 年 1 月 17 日退役。這些對應描述目前功能，而非無限期可用性。建議的 Managed Compute 替代方案並非此工廠的即插即用資源-v1 端點。請選擇可用、相容的雲端部署或使用 Foundry Local，並在工作坊前重新確認模型功能。

## 設定本地推論

請參考 [Foundry Local CLI 參考](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)。在 Windows 上，使用 `winget install Microsoft.FoundryLocal` 安裝，然後重新開啟終端機。在 macOS Apple Silicon，先用 `brew tap microsoft/foundrylocal` 再接著用 `brew install foundrylocal`。

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

或者，`foundry run phi-4-mini` 會下載並啟動互動聊天。目前的 CLI 使用 `foundry model load` 進行伺服器推論；沒有 `foundry model run` 指令。請複製公共 API URL 及完整載入模型 ID（包含任何版本後綴），而非傳遞別名給 OpenAI SDK。

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

端點必須是迴路 HTTP。本地請求使用虛擬 SDK 金鑰，決不傳送雲端認證或暗中回退至雲端。執行本地模型推論不需要 Azure 訂閱。

針對 `/image` 或視覺 notebook，請先檢查 `foundry model info qwen3.5-9b`。若目錄顯示有視覺支援且您的硬體能載入，請執行 `foundry model load qwen3.5-9b` 並將 `FOUNDRY_LOCAL_VISION_MODEL` 設為其完整載入 ID。未設定此變數，影像請求會因設定錯誤而失敗。純文字 Phi 模型無法替代影像理解。

### 硬體

請使用受支援的 Windows x64/Arm64 或 macOS Apple Silicon 裝置。相容的 CPU 變體不需要專用 GPU 或 NPU；詳見 [Foundry Local 先決條件](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites)。

本工作坊建議配置 **16 GB 系統記憶體**，並保留足夠空間供選定模型與執行時使用。這是範例建議，非廠商認證的最低要求。目錄檢查顯示 Phi-4-mini CPU 下載約 4.8 GB，Qwen3.5-9B CUDA 下載約 7 GB。若只為較小純文字冒煙測試，`qwen2.5-0.5b-instruct-generic-cpu:4` 版本約 822 MB，且避免 GPU 驅動依賴；其非 Phi 或推理品質等效。下載大小非最大 RAM 或 VRAM 使用量：上下文長度、影像輸入及執行提供方會增加負載。官方頁面未指明普遍的模型最小需求；請檢查 `foundry model info <alias>`，並於目標硬體驗證載入。

Qwen3.5-9B CUDA 版本能在驗證機器上載入，但推論時出現 cuDNN Flash Attention 錯誤。較小約 1 GB 的 `qwen3.5-0.8b-generic-cpu:3` 替代品能回傳文字，但表示未提供影像（包含內嵌影像資料與擴充功能的影像 URL 請求）。兩個視覺路徑均未通過安裝的 Foundry Local 執行時。請使用經驗證的具影像功能雲端部署進行視覺演示，直到您於目標執行時核實本地影像理解。模型成功載入或 HTTP 200 回應不代表影像理解能力。

## 執行 Python notebooks

從儲存庫根目錄建立 Python 3.12（或更新版本）虛擬環境，然後安裝固定版本的推論相依套件：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

在 macOS 或 Linux 上，使用 `source .venv/bin/activate` 啟動環境。啟動 notebook 伺服器前，先設定提供者變數。從本次簽出目錄打開 notebook，選擇此環境的內核。每個遷移後的 notebook 都會從其目前工作目錄尋找 [foundry_client.py](../../../code/foundry_client.py)，該目錄必須位於簽出內。請按順序執行儲存格。額外固定版本的套件會由 notebook 的設定儲存格按需安裝。

執行程式碼前請審查自動生成的內容，特別是視覺示範的 `exec` 儲存格。執行環境沒有沙盒隔離。

要從儲存庫根目錄執行離線工廠及 RAG 回歸檢查：

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

這些檢查使用雲端推論及搜尋模擬測試。它們無法取代實際部署或索引流程。

## Codespaces 與持續整合

儲存庫 devcontainer 提供 Python，但不包含所有擴充開發工具。針對 TypeScript 範例，請先於開發環境安裝 Node.js 22 LTS 及 Azure CLI。在 Codespaces 內使用 `az login` 登入，並設定相同的非祕密端點及部署變數。雲端推論會產生 Azure 費用；Codespaces 不提供免費模型推論。

Foundry Local 在主機執行擴充或 notebook 內核，不在您瀏覽器使用的電腦上。請勿將 Codespace 的 `localhost` 指向您筆記型電腦上運行的模型。請為裝置端路徑使用受支援的本地作業系統。

沒有範例流程需要模型祕密。對於無人值守的雲端測試，請使用具 RBAC 與環境設定的聯合工作負載身分認證；請勿引入個人存取權杖。請將離線測試與用戶同意的可計費即時測試分開。

## 官方 API 參考

| 項目 | 參考檢查 |
|---|---|
| OpenAI SDK 遷移，Python 與 JavaScript 套件 | [遷移指南](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| 端點、版本控制、權杖範圍與 RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi 部署名稱與資源-v1 消耗 | [使用 Azure CLI 或 Bicep 部署模型](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| 目前雲端方案生命週期 | [模型退役時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`、`getBearerTokenProvider` 與 JavaScript 用戶端 | [支援的語言](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` 安裝、模型載入、ID 與本地 API | [CLI 參考](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python 用戶端工廠與專注檢查 | [實作](../../../code/foundry_client.py)、[測試](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->