# AGENTS.md

## 專案概覽

PhiCookBook 是一個內容全面的食譜程式碼庫，包含使用 Microsoft Phi 系列小型語言模型 (SLM) 的實作範例、教學課程和文件。此程式碼庫展示了各種應用情境，包括在不同平台和架構上進行推論、微調、量化、RAG 實作及多模態應用程式。

**主要技術：**
- **語言：** Python、C#/.NET、JavaScript/Node.js
- **架構：** ONNX Runtime、PyTorch、Transformers、MLX、OpenVINO、Semantic Kernel
- **平台：** Microsoft Foundry、Foundry Local、Hugging Face、Ollama
- **模型類型：** Phi-3、Phi-3.5、Phi-4（文字、視覺、多模態、推理版本）

**程式碼庫結構：**
- `/code/` - 可運作的程式碼範例和範例實作
- `/md/` - 詳細文件、教學課程和操作指南  
- `/translations/` - 多語言翻譯（透過自動化工作流程支援 50 多種語言）
- `/.devcontainer/` - 開發容器設定（Python 3.12 搭配 Ollama）

## 開發環境設定

### 使用 GitHub Codespaces 或 Dev Containers（建議）

1. 在 GitHub Codespaces 中開啟（最快）：
   - 按一下 README 中的「在 GitHub Codespaces 中開啟」徽章
   - 容器會自動設定 Python 3.12 和搭配 Phi-3 的 Ollama

2. 在 VS Code Dev Containers 中開啟：
   - 使用 README 中的「在 Dev Containers 中開啟」徽章
   - 容器至少需要 16GB 主機記憶體

### 本機設定

**先決條件：**
- Python 3.12 或更新版本
- .NET 8.0 SDK（適用於 C# 範例）
- Node.js 18+ 和 npm（適用於 JavaScript 範例）
- 建議至少配備 16GB RAM

**安裝：**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Python 範例：**
前往特定範例目錄並安裝相依項目：
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**.NET 範例：**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**JavaScript/Web 範例：**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## 程式碼庫組織

### 程式碼範例 (`/code/`)

- **01.Introduce/** - 基本介紹和入門範例
- **03.Finetuning/** 和 **04.Finetuning/** - 使用各種方法進行微調的範例
- **03.Inference/** - 在不同硬件上進行推論的範例（AIPC、MLX）
- **06.E2E/** - 端對端應用程式範例
- **07.Lab/** - 實驗室／實驗性實作
- **08.RAG/** - 檢索增強生成範例
- **09.UpdateSamples/** - 最新更新的範例

### 文件 (`/md/`)

- **01.Introduction/** - 入門指南、環境設定、平台指南
- **02.Application/** - 按類型（文字、程式碼、視覺、音訊等）整理的應用程式範例
- **02.QuickStart/** - Microsoft Foundry 和 OpenAI SDK 的快速入門指南（GitHub Models 退役後，`GitHubModel_QuickStart.md` 已遷移）
- **03.FineTuning/** - 微調文件和教學課程
- **04.HOL/** - 實作實驗（包括 .NET 範例）

### 檔案格式

- **Jupyter Notebook (`.ipynb`)** - README 中以 📓 標示的互動式 Python 教學課程
- **Python 指令碼 (`.py`)** - 獨立的 Python 範例
- **C# 專案 (`.csproj`, `.sln`)** - .NET 應用程式和範例
- **JavaScript (`.js`, `package.json`)** - 網頁和 Node.js 範例
- **Markdown (`.md`)** - 文件和指南

## 使用範例

### 執行 Jupyter Notebook

大部分範例都以 Jupyter Notebook 形式提供：
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### 執行 Python 指令碼

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### 執行 .NET 範例

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

或建置整個解決方案：
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### 執行 JavaScript/Web 範例

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## 測試

此程式碼庫包含程式碼範例和教學課程，而非具有單元測試的傳統軟件專案。驗證通常透過以下方式進行：

1. <strong>執行範例</strong> - 每個範例都應該能夠順利執行
2. <strong>驗證輸出</strong> - 檢查模型回應是否恰當
3. <strong>按照教學課程操作</strong> - 按步驟進行的指南應能按文件所述正常運作

**常見驗證方法：**
- 在目標環境中測試範例執行
- 驗證相依項目能否正確安裝
- 檢查模型能否成功下載／載入
- 確認實際行為符合文件說明

## 程式碼風格和慣例

### 一般指引

- 範例應清晰、附有詳盡註解，並具教育意義
- 遵循各語言的慣例（Python 遵循 PEP 8，.NET 遵循 C# 標準）
- 範例應聚焦於展示特定的 Phi 模型功能
- 加入註解，解釋重要概念和模型專屬參數

### 文件標準

**URL 格式：**
- 使用 `[text](../../url)` 格式，不加額外空格
- 相對連結：目前目錄使用 `./`，上一層目錄使用 `../`
- URL 中不得使用特定國家的地區設定（避免使用 `/en-us/`、`/en/`）

**圖片：**
- 將所有圖片存放於 `/imgs/` 目錄
- 使用具描述性的名稱，並以英文字元、數字和連字號組成
- 範例：`phi-3-architecture.png`

**Markdown 檔案：**
- 參照 `/code/` 目錄中實際可運作的範例
- 保持文件與程式碼變更同步
- 使用 📓 emoji 標示 README 中的 Jupyter Notebook 連結

### 檔案組織

- `/code/` 中的程式碼範例按主題／功能整理
- 如適用，`/md/` 中的文件應與程式碼結構一致
- 將相關檔案（Notebook、指令碼、設定檔）一併存放於子目錄中

## Pull Request 指引

### 提交前

1. **Fork 程式碼庫** 至你的帳戶
2. **按類型分開提交 PR：**
   - 在一個 PR 中提交錯誤修正
   - 在另一個 PR 中提交文件更新
   - 新增範例時，分別提交 PR
   - 可以合併提交錯字修正

3. **處理合併衝突：**
   - 進行變更前，先更新本機 `main` 分支
   - 經常與上游同步

4. **翻譯 PR：**
   - 必須包含資料夾中所有檔案的翻譯
   - 保持與原語言一致的結構

### 必要檢查

PR 會自動執行 GitHub 工作流程以驗證：

1. <strong>相對路徑驗證</strong> - 所有內部連結都必須有效
   - 在本機測試連結：在 VS Code 中按住 Ctrl 並按一下
   - 使用 VS Code 提供的路徑建議（`./` 或 `../`）

2. **URL 地區設定檢查** - 網頁 URL 不得包含國家地區設定
   - 移除 `/en-us/`、`/en/` 或其他語言代碼
   - 使用通用國際 URL

3. **失效 URL 檢查** - 所有 URL 都必須回傳 200 狀態碼
   - 提交前確認連結可以存取
   - 注意：某些失敗可能是網絡限制所致

### PR 標題格式

```
[component] Brief description
```

範例：
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## 常見開發模式

### 使用 Phi 模型

**載入模型：**
- 範例會使用各種架構：Transformers、ONNX Runtime、MLX、OpenVINO
- 模型通常從 Hugging Face 或 Azure 下載，亦可使用 Foundry Local 在本機執行
- 檢查模型是否與你的硬件（CPU、GPU、NPU）相容

**推論模式：**
- 文字生成：大部分範例使用 chat/instruct 版本
- 視覺：Phi-3-vision 和 Phi-4-multimodal 用於圖像理解
- 音訊：Phi-4-multimodal 支援音訊輸入
- 推理：Phi-4-reasoning 版本適用於進階推理任務

### 平台專屬注意事項

**Microsoft Foundry：**
- 需要 Azure 訂閱和 API 金鑰
- 請參閱 `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models（已退役）：**
- GitHub Models 已於 2026 年 7 月 30 日退役，`azure-ai-inference` beta SDK 亦已於 2026 年 8 月 26 日退役；請勿新增使用這些服務的範例
- 請改用 `openai` SDK，並搭配 Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) 或 Foundry Local 端點
- 請參閱 `/md/02.QuickStart/GitHubModel_QuickStart.md`

**本機推論：**
- ONNX Runtime：跨平台的最佳化推論
- Ollama：輕鬆管理本機模型（已在開發容器中預先設定）
- Apple MLX：針對 Apple Silicon 進行最佳化

## 疑難排解

### 常見問題

**記憶體問題：**
- Phi 模型需要大量 RAM（尤其是視覺／多模態版本）
- 在資源有限的環境中使用量化模型
- 請參閱 `/md/01.Introduction/04/QuantifyingPhi.md`

**相依項目衝突：**
- Python 範例可能有特定版本要求
- 為每個範例使用虛擬環境
- 查看個別的 `requirements.txt` 檔案

**模型下載失敗：**
- 網絡速度較慢時，大型模型下載可能會逾時
- 考慮使用雲端環境（Codespaces、Azure）
- 檢查 Hugging Face 快取：`~/.cache/huggingface/`

**.NET 專案問題：**
- 確保已安裝 .NET 8.0 SDK
- 建置前先使用 `dotnet restore`
- 某些專案有 CUDA 專屬設定 (Debug_Cuda)

**JavaScript/Web 範例：**
- 使用 Node.js 18+ 以確保相容性
- 如果問題持續，請清除 `node_modules` 並重新安裝
- 檢查瀏覽器主控台中的 WebGPU 相容性問題

### 尋求協助

- **Discord：** 加入 Microsoft Foundry Community Discord
- **GitHub Issues：** 在程式碼庫中回報錯誤和問題
- **GitHub Discussions：** 提問並分享知識

## 其他資訊

### 負責任的 AI

使用任何 Phi 模型時，都應遵循 Microsoft 的負責任 AI 原則：
- 公平、可靠、安全
- 私隱和安全性  
- 共融、透明、問責
- 在正式環境應用程式中使用 Azure AI Content Safety
- 請參閱 `/md/01.Introduction/01/01.AISafety.md`

### 翻譯

- 透過自動化 GitHub Action 支援 50 多種語言
- 翻譯檔案位於 `/translations/` 目錄
- 由 co-op-translator 工作流程維護
- 請勿手動編輯已翻譯的檔案（自動產生）

### 貢獻

- 遵循 `CONTRIBUTING.md` 中的指引
- 同意貢獻者授權協議 (CLA)
- 遵守 Microsoft 開源行為守則
- 勿將安全資訊和認證資料納入提交內容

### 多語言支援

這是一個多語言程式碼庫，包含以下語言的範例：
- **Python** - ML/AI 工作流程、Jupyter Notebook、微調
- **C#/.NET** - 企業應用程式、ONNX Runtime 整合
- **JavaScript** - 網頁 AI、使用 WebGPU 進行瀏覽器推論

選擇最適合你的應用情境和部署目標的語言。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->