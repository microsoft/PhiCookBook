# AGENTS.md

## 專案概覽

PhiCookBook 是一個內容豐富的食譜資源庫，包含使用 Microsoft Phi 系列小型語言模型（SLM）的實作範例、教學課程和文件。此資源庫展示了各種使用案例，包括在不同平台和架構上的推論、微調、量化、RAG 實作和多模態應用程式。

**主要技術：**
- **語言：** Python、C#/.NET、JavaScript/Node.js
- **架構：** ONNX Runtime、PyTorch、Transformers、MLX、OpenVINO、Semantic Kernel
- **平台：** Microsoft Foundry、Foundry Local、Hugging Face、Ollama
- **模型類型：** Phi-3、Phi-3.5、Phi-4（文字、視覺、多模態、推理版本）

**資源庫結構：**
- `/code/` - 可運作的程式碼範例和範例實作
- `/md/` - 詳細文件、教學課程和操作指南  
- `/translations/` - 多語言翻譯（透過自動化工作流程支援 50 多種語言）
- `/.devcontainer/` - 開發容器設定（Python 3.12 搭配 Ollama）

## 開發環境設定

### 使用 GitHub Codespaces 或 Dev Containers（建議）

1. 在 GitHub Codespaces 中開啟（最快）：
   - 按一下 README 中的「Open in GitHub Codespaces」徽章
   - 容器會自動設定 Python 3.12 和搭載 Phi-3 的 Ollama

2. 在 VS Code Dev Containers 中開啟：
   - 使用 README 中的「Open in Dev Containers」徽章
   - 容器至少需要 16GB 主機記憶體

### 本機設定

**必要條件：**
- Python 3.12 或更新版本
- .NET 8.0 SDK（適用於 C# 範例）
- Node.js 18+ 和 npm（適用於 JavaScript 範例）
- 建議至少具備 16GB RAM

**安裝：**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Python 範例：**
前往特定範例目錄並安裝相依性：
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

## 資源庫組織

### 程式碼範例 (`/code/`)

- **01.Introduce/** - 基本介紹和入門範例
- **03.Finetuning/** 和 **04.Finetuning/** - 使用各種方法的微調範例
- **03.Inference/** - 不同硬體上的推論範例（AIPC、MLX）
- **06.E2E/** - 端對端應用程式範例
- **07.Lab/** - 實驗室／實驗性實作
- **08.RAG/** - 檢索增強生成範例
- **09.UpdateSamples/** - 最新更新的範例

### 文件 (`/md/`)

- **01.Introduction/** - 入門指南、環境設定、平台指南
- **02.Application/** - 依類型整理的應用程式範例（文字、程式碼、視覺、音訊等）
- **02.QuickStart/** - Microsoft Foundry 和 OpenAI SDK 的快速入門指南（GitHub Models 退役後，`GitHubModel_QuickStart.md` 已移轉）
- **03.FineTuning/** - 微調文件和教學課程
- **04.HOL/** - 實作實驗（包含 .NET 範例）

### 檔案格式

- **Jupyter 筆記本 (`.ipynb`)** - README 中以 📓 標示的互動式 Python 教學課程
- **Python 指令碼 (`.py`)** - 獨立的 Python 範例
- **C# 專案 (`.csproj`, `.sln`)** - .NET 應用程式和範例
- **JavaScript (`.js`, `package.json`)** - 網頁和 Node.js 範例
- **Markdown (`.md`)** - 文件和指南

## 使用範例

### 執行 Jupyter 筆記本

大多數範例都以 Jupyter 筆記本形式提供：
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

或建置整個方案：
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

此資源庫包含程式碼範例和教學課程，而非具有單元測試的傳統軟體專案。通常透過以下方式進行驗證：

1. <strong>執行範例</strong> - 每個範例都應能正常執行且不發生錯誤
2. <strong>驗證輸出</strong> - 檢查模型回應是否恰當
3. <strong>依照教學課程操作</strong> - 步驟指南應能依文件說明正常運作

**常見驗證方式：**
- 在目標環境中測試範例執行
- 確認相依性可正確安裝
- 檢查模型是否成功下載／載入
- 確認實際行為符合文件說明

## 程式碼風格和慣例

### 一般準則

- 範例應清楚易懂、附有完善註解，並具教育意義
- 遵循各語言的慣例（Python 使用 PEP 8，.NET 使用 C# 標準）
- 範例應聚焦於展示特定 Phi 模型功能
- 加入註解，說明關鍵概念和模型專屬參數

### 文件標準

**URL 格式：**
- 使用 `[text](../../url)` 格式，不要加入額外空格
- 相對連結：目前目錄使用 `./`，上層目錄使用 `../`
- URL 不得包含特定國家的地區代碼（避免使用 `/en-us/`、`/en/`）

**圖片：**
- 將所有圖片存放在 `/imgs/` 目錄
- 使用由英文字元、數字和連字號組成的描述性名稱
- 範例：`phi-3-architecture.png`

**Markdown 檔案：**
- 在 `/code/` 目錄中參照實際可運作的範例
- 讓文件與程式碼變更保持同步
- 在 README 中使用 📓 表情符號標示 Jupyter 筆記本連結

### 檔案組織

- `/code/` 中的程式碼範例依主題／功能整理
- 適用時，`/md/` 中的文件應與程式碼結構一致
- 將相關檔案（筆記本、指令碼、設定檔）集中放在子目錄中

## Pull Request 指南

### 提交前

1. **Fork 此資源庫** 到你的帳戶
2. **依類型拆分 PR：**
   - 將錯誤修正放在一個 PR 中
   - 將文件更新放在另一個 PR 中
   - 將新增範例分別放在不同的 PR 中
   - 可以合併處理錯字修正

3. **處理合併衝突：**
   - 進行變更前，先更新本機的 `main` 分支
   - 經常與上游同步

4. **翻譯 PR：**
   - 必須包含資料夾中所有檔案的翻譯
   - 維持與原始語言一致的結構

### 必要檢查

PR 會自動執行 GitHub 工作流程進行驗證：

1. <strong>相對路徑驗證</strong> - 所有內部連結都必須可正常運作
   - 在本機測試連結：在 VS Code 中按住 Ctrl 並按一下
   - 使用 VS Code 提供的路徑建議（`./` 或 `../`）

2. **URL 地區代碼檢查** - 網頁 URL 不得包含國家地區代碼
   - 移除 `/en-us/`、`/en/` 或其他語言代碼
   - 使用通用的國際 URL

3. **失效 URL 檢查** - 所有 URL 都必須回傳 200 狀態碼
   - 提交前確認連結可供存取
   - 注意：部分失敗可能是網路限制所致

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

**模型載入：**
- 範例使用各種架構：Transformers、ONNX Runtime、MLX、OpenVINO
- 模型通常從 Hugging Face 或 Azure 下載，或使用 Foundry Local 在本機執行
- 請確認模型與你的硬體（CPU、GPU、NPU）相容

**推論模式：**
- 文字生成：大多數範例使用 chat/instruct 版本
- 視覺：Phi-3-vision 和 Phi-4-multimodal 用於影像理解
- 音訊：Phi-4-multimodal 支援音訊輸入
- 推理：Phi-4-reasoning 版本適用於進階推理任務

### 平台專屬注意事項

**Microsoft Foundry：**
- 需要 Azure 訂用帳戶和 API 金鑰
- 請參閱 `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models（已退役）：**
- GitHub Models 已於 2026 年 7 月 30 日退役，`azure-ai-inference` Beta SDK 也已於 2026 年 8 月 26 日退役；請勿新增使用它們的範例
- 請改用 `openai` SDK，搭配 Microsoft Foundry（`https://<resource>.openai.azure.com/openai/v1/`）或 Foundry Local 端點
- 請參閱 `/md/02.QuickStart/GitHubModel_QuickStart.md`

**本機推論：**
- ONNX Runtime：跨平台的最佳化推論
- Ollama：簡便的本機模型管理（已在開發容器中預先設定）
- Apple MLX：針對 Apple Silicon 最佳化

## 疑難排解

### 常見問題

**記憶體問題：**
- Phi 模型需要大量 RAM（尤其是視覺／多模態版本）
- 在資源受限的環境中使用量化模型
- 請參閱 `/md/01.Introduction/04/QuantifyingPhi.md`

**相依性衝突：**
- Python 範例可能有特定的版本需求
- 每個範例都使用虛擬環境
- 查看個別的 `requirements.txt` 檔案

**模型下載失敗：**
- 網路速度較慢時，大型模型的下載可能會逾時
- 考慮使用雲端環境（Codespaces、Azure）
- 檢查 Hugging Face 快取：`~/.cache/huggingface/`

**.NET 專案問題：**
- 確認已安裝 .NET 8.0 SDK
- 建置前先使用 `dotnet restore`
- 某些專案有 CUDA 專屬設定（Debug_Cuda）

**JavaScript/Web 範例：**
- 使用 Node.js 18+ 以確保相容性
- 若問題持續發生，請清除 `node_modules` 並重新安裝
- 檢查瀏覽器主控台中的 WebGPU 相容性問題

### 尋求協助

- **Discord：** 加入 Microsoft Foundry Community Discord
- **GitHub Issues：** 在資源庫中回報錯誤和問題
- **GitHub Discussions：** 提出問題並分享知識

## 其他資訊

### 負責任的 AI

所有 Phi 模型的使用都應遵循 Microsoft 的負責任 AI 原則：
- 公平性、可靠性、安全性
- 隱私權與安全性  
- 包容性、透明度、問責制
- 在正式環境應用程式中使用 Azure AI Content Safety
- 請參閱 `/md/01.Introduction/01/01.AISafety.md`

### 翻譯

- 透過自動化 GitHub Action 支援 50 多種語言
- 翻譯位於 `/translations/` 目錄
- 由 co-op-translator 工作流程維護
- 請勿手動編輯翻譯檔案（由系統自動產生）

### 貢獻

- 遵循 `CONTRIBUTING.md` 中的指南
- 同意貢獻者授權合約（CLA）
- 遵守 Microsoft 開放原始碼行為準則
- 不要在提交中包含安全資訊和憑證

### 多語言支援

這是一個多語言資源庫，包含以下語言的範例：
- **Python** - ML/AI 工作流程、Jupyter 筆記本、微調
- **C#/.NET** - 企業應用程式、ONNX Runtime 整合
- **JavaScript** - 網頁 AI、使用 WebGPU 的瀏覽器推論

請選擇最符合你的使用案例和部署目標的語言。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->