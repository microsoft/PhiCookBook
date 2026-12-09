# 使用 Microsoft Foundry 運行已遷移的 Phi 範例

這些範例預設使用帶有 Microsoft Foundry 模型的 OpenAI SDK，或您設備上的 Microsoft Foundry Local。本範例集之前使用 GitHub 模型，該模型於 2026 年 7 月退休。

## 設定雲端推論

1. 使用 Azure 訂閱並在 [Microsoft Foundry](https://ai.azure.com) 中建立資源和專案。請參閱 [部署 Foundry 模型](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) 部署聊天模型。也部署一個具備影像功能的模型，以供視覺範例使用。
2. 請您的資源管理員授予您的身分 **Cognitive Services OpenAI User** 對 OpenAI v1 端點資源的存取權，詳見 [v1 前置條件](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)。專案存取權本身不足以進行資源層級推論。
3. 安裝 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) 並使用 `az login` 登入。接著使用 `az account set --subscription <subscription-id>` 選擇包含您資源的訂閱。
4. 從部署細節中複製資源相容 OpenAI 的端點。請使用 `https://<resource>.openai.azure.com/openai/v1/` 或 `https://<resource>.services.ai.azure.com/openai/v1/`，而非專案 URL 或舊版推論端點。
5. 在將啟動您的筆記本伺服器或 VS Code 的終端機中，設定以下變數。請用您的資源與部署名稱替換佔位符。

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

在 bash 中，對相同變數使用 `export NAME="value"`。這些輔助指令使用 `DefaultAzureCredential` 與搭配 `https://ai.azure.com/.default` 的更新 token 提供者。[v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) 將版本嵌入 URL：不需要具日期的 `api-version` 查詢參數。

若環境需要金鑰，請明確設定 `FOUNDRY_AUTH=api-key`，並透過程序環境或秘密存放庫供應 `FOUNDRY_API_KEY`。存在的金鑰不會自動覆寫 Entra ID。請勿將金鑰置入 VS Code 設定、筆記本、輸出儲存格或原始碼控管。[環境範本](../../../code/.env.sample) 僅含佔位符；Python 自動從程序環境變數讀取，不會自動讀 `.env` 檔。

## 選擇等效模型

部署名稱由您自行決定，非目錄 ID。可用性與部署類型因區域而異；執行範例前，請確認所選部署是否支援 v1 聊天完成 API。

| 先前模型 | 欲配置的雲端部署 | 本機選擇 |
|---|---|---|
| `Phi-3.5-mini-instruct` | `Phi-4-mini-instruct` 部署，或受支援的文字聊天等效模型 | `phi-4-mini` 別名 |
| `Phi-3.5-vision-instruct` | `Phi-4-multimodal-instruct` 部署，或受支援的影像輸入等效模型 | 明確配置的視覺模型，例如倘若清單中標示視覺支援的 `qwen3.5-9b` |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | 相應推理模型的部署 | 目錄推理模型；`phi-4-mini` 僅為指令基準，非推理等效替代品 |

[Microsoft 模型目錄](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) 記錄 Phi 輸入能力。純文字模型無法替代視覺模型。Copilot 範例無函數呼叫工具：`/gen` 與 `/image` 傳送聊天請求，而 `/help` 繼續使用 VS Code Copilot 語言模型 API。

> [!IMPORTANT]
> 在配置工作坊前，請先檢查 [模型退役時程](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community)。截至 2026 年 12 月 4 日確認，列出的 Phi-4 雲端提供將於 2027 年 1 月 17 日退休。這些映射說明當前能力，非無限期提供。建議的 Managed Compute 替代品不是此工廠的即插即用資源-v1 端點。請選擇可用且相容的雲端部署或使用 Foundry Local，並於工作坊前再次驗證模型功能。

## 設置本地推論

請參閱 [Foundry Local CLI 參考](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)。Windows 上以 `winget install Microsoft.FoundryLocal` 安裝，然後重新開啟終端機。macOS Apple Silicon 上，先使用 `brew tap microsoft/foundrylocal`，接著 `brew install foundrylocal`。

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

或者，`foundry run phi-4-mini` 會下載並啟動互動聊天。當前 CLI 使用 `foundry model load` 進行伺服器推論；沒有 `foundry model run` 命令。請複製公共 API URL 以及完整載入的模型 ID（包括任何版本字尾），而非將別名傳給 OpenAI SDK。

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

端點必須是迴路 HTTP。 本地請求使用虛擬 SDK 金鑰，且絕不傳送雲端認證或靜默回退到雲端。 本地模型推論不需 Azure 訂閱。

對於 `/image` 或視覺筆記本，請首先檢查 `foundry model info qwen3.5-9b`。若目錄報告支援視覺功能且您的硬體可載入，執行 `foundry model load qwen3.5-9b` 並將 `FOUNDRY_LOCAL_VISION_MODEL` 設為完整載入 ID。若無此變數，影像請求將因配置錯誤而失敗。純文字 Phi 模型不能取代影像理解。

### 硬體

使用支援的 Windows x64/Arm64 或 macOS Apple Silicon 裝置。相容的 CPU 版本無需專用 GPU 或 NPU；詳見 [Foundry Local 前置條件](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites)。

本工作坊建議預備 **16 GB 系統 RAM** 和足夠磁碟空間，容納所選模型與執行期。此為範例建議，非製造商認証最低需求。檢查的目錄列出 Phi-4-mini CPU 下載約 4.8 GB 與 Qwen3.5-9B CUDA 下載約 7 GB。小型純文字測試的 `qwen2.5-0.5b-instruct-generic-cpu:4` 版本約 822 MB，避免 GPU 驅動依賴；並非 Phi 或推理品質等效。下載大小非最大 RAM 或 VRAM：上下文長度、影像輸入與執行提供者會增加額外負載。官方頁面無指定通用的每模型最低值；請檢視 `foundry model info <alias>`，於目標硬體上驗證可載入。

Qwen3.5-9B CUDA 版本在驗證機器上能載入，但推論因 cuDNN Flash Attention 錯誤失敗。較小約 1 GB 的 `qwen3.5-0.8b-generic-cpu:3` 替代品有回應文字，但指稱未提供影像，儘管包括內嵌影像數據及擴充功能影像 URL 請求。兩條視覺途徑皆未通過已安裝的 Foundry Local 執行期。視覺演練請使用經驗證的具影像功能雲端部署，直到您能在目標執行期驗證本地影像理解。成功載入模型或 HTTP 200 響應，並非影像理解的證明。

## 執行 Python 筆記本

從程式庫根目錄建立 Python 3.12 或更高版本的虛擬環境，然後安裝固定版本的推論相依套件：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

macOS 或 Linux 上，使用 `source .venv/bin/activate` 啟用。啟動筆記本伺服器前先設定提供者變數。從此檢出目錄打開筆記本並選擇此環境的核心。每個已遷移筆記本會從其當前工作目錄尋找 [foundry_client.py](../../../code/foundry_client.py)，該目錄必須在檢出範圍內。請依序執行儲存格。必要時，筆記本的設定儲存格會安裝額外固定套件。

執行生成的程式碼前請審核，尤其是視覺示範的 `exec` 儲存格。它未受沙盒保護。

要從程式庫根目錄執行離線工廠和 RAG 回歸檢查：

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

這些檢查使用雲端推論與搜尋的模擬器。它們無法替代實際部署或索引演練。

## Codespaces 與持續整合

此程式庫的 devcontainer 提供 Python，並非所有擴充功能開發工具。TypeScript 範例需先在開發環境安裝 Node.js 22 LTS 與 Azure CLI。Codespaces 中使用 `az login` 登入，並設定相同非機密端點與部署變數。雲端推論會產生 Azure 費用；Codespaces 不含免費模型推論。

Foundry Local 執行於承載擴充功能或筆記本核心的機器，不是您瀏覽器電腦。請勿將 Codespace 的 `localhost` 指向筆記型電腦上的模型。應使用受支援的本地作業系統執行本機路徑。

沒有範例工作流程需要模型秘密。對於無人值守的雲端測試，請使用具適當 RBAC 和環境配置的聯合工作負載身份；勿使用個人訪問權杖。請將離線測試與選擇性付費實況測試分開。

## 官方 API 參考

| 項目 | 參考檢視 |
|---|---|
| OpenAI SDK 遷移，Python 與 JavaScript 套件 | [遷移指南](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| 端點、版本控制、權杖範圍與 RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi 部署名稱與資源-v1 使用 | [使用 Azure CLI 或 Bicep 部署模型](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| 目前雲端供應生命週期 | [模型退役時程](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`、`getBearerTokenProvider` 與 JavaScript 用戶端 | [支援語言](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` 安裝、模型載入、ID 與本地 API | [CLI 參考](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python 用戶端工廠與專注檢查 | [實作](../../../code/foundry_client.py)、[測試](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->