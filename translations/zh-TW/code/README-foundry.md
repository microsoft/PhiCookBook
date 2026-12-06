# 使用 Microsoft Foundry 運行遷移後的 Phi 範例

這些範例預設使用 Microsoft Foundry 模型的 OpenAI SDK，或您裝置上的 Microsoft Foundry Local。此範例集合之前使用的是 GitHub 模型，該模型已於 2026 年 7 月退休。

## 設定雲端推論

1. 使用 Azure 訂閱，並在 [Microsoft Foundry](https://ai.azure.com) 中建立資源和專案。請依照 [部署 Foundry 模型](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) 部署聊天模型。同時部署具備圖像能力的模型，以用於視覺範例。
2. 請您的資源管理員授予您的身分在資源上的 **Cognitive Services OpenAI User** 權限，用於 OpenAI v1 端點，如 [v1 先決條件](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) 中所述。單靠專案存取權限不足以進行資源層級推論。
3. 安裝 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)，並使用 `az login` 登入。使用 `az account set --subscription <subscription-id>` 選取包含您資源的訂閱。
4. 從部署詳細資訊中複製資源的 OpenAI 相容終結點。請使用 `https://<resource>.openai.azure.com/openai/v1/` 或 `https://<resource>.services.ai.azure.com/openai/v1/`，不要使用專案 URL 或舊版推論終結點。
5. 在將啟動您的筆記本伺服器或 VS Code 的終端機中，設定以下變數。將替代字元替換成您的資源和部署名稱。

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

在 bash 中，對相同變數使用 `export NAME="value"`。輔助程式使用 `DefaultAzureCredential` 和搭配 `https://ai.azure.com/.default` 的更新令牌提供器。[v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) 會在 URL 中嵌入其版本：不需要日期化的 `api-version` 查詢參數。

若您的環境需要金鑰，請明確設定 `FOUNDRY_AUTH=api-key`，並透過流程環境或祕密存放區提供 `FOUNDRY_API_KEY`。現有金鑰不會自動覆蓋 Entra ID。請勿將金鑰放在 VS Code 設定、筆記本、輸出儲存格或原始碼控制中。[環境範本](../../../code/.env.sample) 僅包含替代標記；Python 會讀取流程變數，而非自動讀取 `.env` 檔案。

## 選擇相應模型

部署名稱由您選擇，而非分類目錄 ID。可用性和部署類型因區域而異；在執行範例前，請確認所選部署支援 v1 聊天完成 API。

| 先前模型 | 需設定的雲端部署 | 本地選擇 |
|---|---|---|
| `Phi-3.5-mini-instruct` | 部署了 `Phi-4-mini-instruct`，或相容的文字聊天模型等效 | `phi-4-mini` 別名 |
| `Phi-3.5-vision-instruct` | 部署了 `Phi-4-multimodal-instruct`，或相容的圖像輸入模型等效 | 明確配置的視覺模型，例如如果目錄中列有視覺支援的 `qwen3.5-9b` |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | 對應的推理模型部署 | 目錄中的推理模型；`phi-4-mini` 只是指令模型基準，非推理等效替代品 |

[Microsoft 模型目錄](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) 記錄了 Phi 的輸入能力。僅文字模型無法替代視覺模型。Copilot 範例沒有功能呼叫工具：`/gen` 和 `/image` 傳送聊天請求，而 `/help` 繼續使用 VS Code Copilot 語言模型 API。

> [!IMPORTANT]
> 在準備工作坊前，請查看 [模型退役時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community)。截至 2026 年 12 月 4 日檢查，列出的 Phi-4 雲端方案預計於 2027 年 1 月 17 日退役。這些對應描述目前能力，不保證永久提供。建議的 Managed Compute 替代方案非此工廠的即插即用資源-v1 端點。請選擇可用且相容的雲端部署，或使用 Foundry Local，並在工作坊前重新驗證模型能力。

## 設定本地推論

參考 [Foundry Local CLI 參考文件](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)。Windows 系統上，使用 `winget install Microsoft.FoundryLocal` 安裝，安裝後請重新開啟終端機。macOS Apple Silicon 上，依序使用 `brew tap microsoft/foundrylocal` 及 `brew install foundrylocal`。

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

或使用 `foundry run phi-4-mini` 下載並啟動互動式聊天。現在的 CLI 透過 `foundry model load` 執行伺服器推論；沒有 `foundry model run` 命令。請複製公開 API URL 與完整已載入模型 ID（包含任何版本後綴），而非傳遞別名給 OpenAI SDK。

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

終結點必須是迴圈回路 HTTP。本地請求使用虛擬 SDK 金鑰，絕不會送出雲端憑證，也不會靜默回退到雲端。使用本地模型推論不需要 Azure 訂閱。

對於 `/image` 或視覺筆記本，請先檢查 `foundry model info qwen3.5-9b`。若目錄報告有視覺支援且您的硬體可載入，請執行 `foundry model load qwen3.5-9b` 並將 `FOUNDRY_LOCAL_VISION_MODEL` 設為其完整載入 ID。無此變數，圖像請求會因設定錯誤失敗。僅文字 Phi 模型不等同於圖像理解替代品。

### 硬體需求

請使用支援的 Windows x64/Arm64 或 macOS Apple Silicon 裝置。相容的 CPU 版本不必配備獨立 GPU 或 NPU；詳見 [Foundry Local 先決條件](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites)。

本工作坊建議配備 **16 GB 系統記憶體**，以及足夠的磁碟空間存放選定模型與執行環境。此建議為範例，非廠商核准的最低標準。檢查目錄可知，Phi-4-mini CPU 下載約 4.8 GB，Qwen3.5-9B CUDA 下載約 7 GB。若為較小的文字簡測，`qwen2.5-0.5b-instruct-generic-cpu:4` 版本約 822 MB，且不含 GPU 驅動依賴；非 Phi 或推理級等效。下載大小非最高 RAM 或 VRAM 用量；上下文長度、圖像輸入與執行供應商會額外占用資源。官方頁面未指定通用模型最低需求，請參考 `foundry model info <alias>` 並於目標上載入驗證。

Qwen3.5-9B CUDA 版本在驗證機器上成功載入，但推論時出現 cuDNN Flash Attention 錯誤。較小約 1 GB 的 `qwen3.5-0.8b-generic-cpu:3` 替代品能回傳文本，但無論使用內嵌圖像資料或擴充功能的圖像 URL 請求，都表示沒有提供圖像。兩條視覺路徑均未通過已安裝的 Foundry Local 執行環境。在驗證目標執行環境能進行本地圖像理解前，視覺範例請使用已驗證的具視覺功能雲端部署。模型正確載入或 HTTP 200 回應不代表具備圖像理解能力。

## 執行 Python 筆記本

在程式庫根目錄下，建立 Python 3.12 或更新版本的虛擬環境，接著安裝指定的推論相依套件：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

在 macOS 或 Linux 上使用 `source .venv/bin/activate` 啟用環境。啟動筆記本伺服器前，先設定供應者變數。從此簽出目錄開啟筆記本，並選擇該環境的內核。遷移後的每個筆記本會從其當前工作目錄尋找 [foundry_client.py](../../../code/foundry_client.py)，該目錄必須在簽出資料夾內。依序執行儲存格。若必要，筆記本的初始化儲存格會安裝額外指定套件。

執行前請審查產生的程式碼，尤其是視覺示範中的 `exec` 儲存格，該代碼未受沙箱保護。

若要從程式庫根目錄執行離線工廠和 RAG 回歸檢查：

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

這些檢查使用雲端推論和搜尋的模擬物，無法替代實際部署或索引的演練。

## Codespaces 與持續整合

此程式庫的 devcontainer 提供 Python，但不包含所有擴充開發工具。TypeScript 範例需先在開發環境中安裝 Node.js 22 LTS 和 Azure CLI。於 Codespaces 內使用 `az login` 登入，並設定相同非祕密的端點與部署變數。雲端推論會產生 Azure 費用；Codespaces 不提供免費模型推論服務。

Foundry Local 在承載擴充或筆記本內核的主機執行，而非您瀏覽器的電腦。切勿將 Codespace 的 `localhost` 指向在您筆電上執行的模型。本地路徑務必使用受支援的本機作業系統。

無範例工作流程需要模型祕密。若無人值守的雲端測試，請使用具備適當 RBAC 和環境配置的聯邦工作負載識別碼；勿引入個人存取權杖。離線與選擇參與的付費實時測試請分開保管。

## 官方 API 參考文件

| 項目 | 已驗證的參考文獻 |
|---|---|
| OpenAI SDK 遷移，Python 與 JavaScript 套件 | [遷移指南](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| 端點、版本控制、令牌範圍與 RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi 部署名稱與資源-v1 使用 | [使用 Azure CLI 或 Bicep 部署模型](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| 目前雲端方案生命週期 | [模型退役時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`、`getBearerTokenProvider` 與 JavaScript 用戶端 | [支援語言](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` 安裝、模型載入、ID 與本地 API | [CLI 參考文件](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python 用戶端工廠與專注性檢查 | [實作](../../../code/foundry_client.py)、[測試](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->