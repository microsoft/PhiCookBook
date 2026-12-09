# AGENTS.md

## 專案概覽

PhiCookBook 是一個全面的食譜儲存庫，包含使用 Microsoft Phi 系列小型語言模型（SLM）的實作範例、教學課程和文件。此儲存庫展示了各種使用案例，包括在不同平台和架構上進行推論、微調、量化、RAG 實作及多模態應用程式。

**主要技術：**
- **語言：** Python、C#/.NET、JavaScript/Node.js
- **架構：** ONNX Runtime、PyTorch、Transformers、MLX、OpenVINO、Semantic Kernel
- **平台：** Microsoft Foundry、Foundry Local、Hugging Face、Ollama
- **模型類型：** Phi-3、Phi-3.5、Phi-4（文字、視覺、多模態、推理版本）

**儲存庫結構：**
- `/code/` - 可執行的程式碼範例和示範實作
- `/md/` - 詳細文件、教學課程和操作指南  
- `/translations/` - 多語言翻譯（透過自動化工作流程支援 50 多種語言）
- `/.devcontainer/` - 開發容器設定（Python 3.12 和 Ollama）

## 開發環境設定

### 使用 GitHub Codespaces 或 Dev Containers（建議）

1. 在 GitHub Codespaces 中開啟（最快）：
   - 在 README 中按一下「在 GitHub Codespaces 中開啟」徽章
   - 容器會自動設定 Python 3.12 和搭載 Phi-3 的 Ollama

2. 在 VS Code Dev Containers 中開啟：
   - 使用 README 中的「在 Dev Containers 中開啟」徽章
   - 容器的主機記憶體至少需要 16GB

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
前往個別範例目錄並安裝相依項目：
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

## 儲存庫組織

### 程式碼範例（`/code/`）

- **01.Introduce/** - 基本介紹和入門範例
- **03.Finetuning/** 和 **04.Finetuning/** - 使用各種方法進行微調的範例
- **03.Inference/** - 在不同硬件（AIPC、MLX）上進行推論的範例
- **06.E2E/** - 端對端應用程式範例
- **07.Lab/** - 實驗室／實驗性實作
- **08.RAG/** - 檢索增強生成範例
- **09.UpdateSamples/** - 最新更新的範例

### 文件（`/md/`）

- **01.Introduction/** - 入門指南、環境設定、平台指南
- **02.Application/** - 按類型整理的應用程式範例（文字、程式碼、視覺、音訊等）
- **02.QuickStart/** - Microsoft Foundry 和 OpenAI SDK 的快速入門指南（GitHub Models 停用後，`GitHubModel_QuickStart.md` 已遷移）
- **03.FineTuning/** - 微調文件和教學課程
- **04.HOL/** - 實作實驗室（包括 .NET 範例）

### 檔案格式

- **Jupyter Notebooks（`.ipynb`）** - README 中以 📓 標示的互動式 Python 教學課程
- **Python Scripts（`.py`）** - 獨立的 Python 範例
- **C# Projects（`.csproj`、`.sln`）** - .NET 應用程式和範例
- **JavaScript（`.js`、`package.json`）** - 網頁和 Node.js 範例
- **Markdown（`.md`）** - 文件和指南

## 使用範例

### 執行 Jupyter Notebooks

大部分範例都以 Jupyter notebook 形式提供：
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

此儲存庫包含程式碼範例和教學課程，而非採用單元測試的傳統軟件專案。一般透過以下方式進行驗證：

1. <strong>執行範例</strong> - 每個範例均應能順利執行，且不發生錯誤
2. <strong>驗證輸出</strong> - 檢查模型回應是否合適
3. <strong>依照教學課程操作</strong> - 按步驟指南操作時，應能如文件所述正常運作

**常見驗證方法：**
- 在目標環境中測試範例執行
- 確認相依項目已正確安裝
- 檢查模型是否成功下載／載入
- 確認實際行為符合預期且與文件相符

## 程式碼風格和慣例

### 一般指引

- 範例應清晰、附有詳盡註解，並具備教學作用
- 遵循各語言的慣例（Python 遵循 PEP 8，.NET 遵循 C# 標準）
- 範例應聚焦展示 Phi 模型的特定功能
- 加入註解，說明重要概念和模型專屬參數

### 文件標準

**URL 格式：**
- 使用 `[text](../../url)` 格式，不加額外空格
- 相對連結：目前目錄使用 `./`，上層目錄使用 `../`
- URL 中不得使用特定國家／地區的語系代碼（避免使用 `/en-us/`、`/en/`）

**圖片：**
- 將所有圖片存放在 `/imgs/` 目錄
- 使用由英文字元、數字和連字號組成的描述性名稱
- 範例：`phi-3-architecture.png`

**Markdown 檔案：**
- 在 `/code/` 目錄中參照實際可執行的範例
- 確保文件與程式碼變更同步
- 使用 📓 表情符號標示 README 中的 Jupyter notebook 連結

### 檔案組織

- `/code/` 中的程式碼範例按主題／功能整理
- 在適用情況下，`/md/` 中的文件與程式碼結構保持一致
- 將相關檔案（notebook、指令碼、設定檔）放在同一子目錄中

## Pull Request 指引

### 提交前

1. <strong>Fork 此儲存庫</strong>至你的帳戶
2. **按類型分開提交 PR：**
   - 在一個 PR 中提交錯誤修正
   - 在另一個 PR 中提交文件更新
   - 在不同 PR 中提交新範例
   - 可合併提交拼字錯誤修正

3. **處理合併衝突：**
   - 進行變更前，先更新本機的 `main` 分支
   - 經常與上游同步

4. **翻譯 PR：**
   - 必須包含該資料夾內所有檔案的翻譯
   - 與原始語言版本保持一致的結構

### 必要檢查

PR 會自動執行 GitHub 工作流程以驗證：

1. <strong>相對路徑驗證</strong> - 所有內部連結均須有效
   - 在本機測試連結：在 VS Code 中按住 Ctrl 並按一下
   - 使用 VS Code 提供的路徑建議（`./` 或 `../`）

2. **URL 語系檢查** - 網頁 URL 不得包含國家／地區語系代碼
   - 移除 `/en-us/`、`/en/` 或其他語言代碼
   - 使用通用的國際 URL

3. **失效 URL 檢查** - 所有 URL 均須回傳 200 狀態碼
   - 提交前確認連結可存取
   - 注意：部分失敗可能是由網絡限制所致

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
- 範例使用各種架構：Transformers、ONNX Runtime、MLX、OpenVINO
- 模型通常從 Hugging Face 或 Azure 下載，亦可透過 Foundry Local 在本機執行
- 檢查模型是否與你的硬件（CPU、GPU、NPU）相容

**推論模式：**
- 文字生成：大部分範例使用聊天／指令版本
- 視覺：Phi-3-vision 和 Phi-4-multimodal 用於影像理解
- 音訊：Phi-4-multimodal 支援音訊輸入
- 推理：Phi-4-reasoning 版本適用於進階推理任務

### 平台專屬注意事項

**Microsoft Foundry：**
- 需要 Azure 訂用帳戶和 API 金鑰
- 請參閱 `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models（已停用）：**
- GitHub Models 已於 2026 年 7 月 30 日停用，`azure-ai-inference` Beta SDK 亦已於 2026 年 8 月 26 日停用；請勿新增使用它們的範例
- 請改用 `openai` SDK，並連接至 Microsoft Foundry（`https://<resource>.openai.azure.com/openai/v1/`）或 Foundry Local 端點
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
- 每個範例使用獨立的虛擬環境
- 檢查個別的 `requirements.txt` 檔案

**模型下載失敗：**
- 網絡速度較慢時，大型模型的下載可能會逾時
- 考慮使用雲端環境（Codespaces、Azure）
- 檢查 Hugging Face 快取：`~/.cache/huggingface/`

**.NET 專案問題：**
- 確保已安裝 .NET 8.0 SDK
- 建置前使用 `dotnet restore`
- 部分專案有 CUDA 專屬設定（Debug_Cuda）

**JavaScript/Web 範例：**
- 使用 Node.js 18+ 以確保相容性
- 如問題持續，請清除 `node_modules` 並重新安裝
- 檢查瀏覽器主控台中是否有 WebGPU 相容性問題

### 取得協助

- <strong>Discord：</strong>加入 Microsoft Foundry Community Discord
- <strong>GitHub Issues：</strong>在儲存庫中回報錯誤和問題
- <strong>GitHub Discussions：</strong>提出問題和分享知識

## 其他資訊

### 負責任的 AI

所有 Phi 模型的使用均應遵循 Microsoft 的負責任 AI 原則：
- 公平性、可靠性、安全性
- 私隱和安全  
- 共融性、透明度、問責性
- 在正式環境應用程式中使用 Azure AI Content Safety
- 請參閱 `/md/01.Introduction/01/01.AISafety.md`

### 翻譯

- 透過自動化 GitHub Action 支援 50 多種語言
- 翻譯位於 `/translations/` 目錄
- 由 co-op-translator 工作流程維護
- 請勿手動編輯已翻譯檔案（自動產生）

### 參與貢獻

- 遵循 `CONTRIBUTING.md` 中的指引
- 同意貢獻者授權協議（CLA）
- 遵守 Microsoft 開放原始碼行為準則
- 勿將安全資料和認證資訊納入提交

### 多語言支援

這是一個多語言儲存庫，包含以下語言的範例：
- **Python** - 機器學習／AI 工作流程、Jupyter notebooks、微調
- **C#/.NET** - 企業應用程式、ONNX Runtime 整合
- **JavaScript** - 網頁 AI、使用 WebGPU 在瀏覽器中進行推論

選擇最適合你的使用案例和部署目標的語言。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->