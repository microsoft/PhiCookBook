# AGENTS.md

## 项目概述

PhiCookBook 是一个综合性食谱仓库，包含使用 Microsoft Phi 系列小型语言模型（SLM）的实践示例、教程和文档。该仓库展示了各种用例，包括不同平台和框架上的推理、微调、量化、RAG 实现和多模态应用。

**主要技术：**
- **语言：** Python、C#/.NET、JavaScript/Node.js
- **框架：** ONNX Runtime、PyTorch、Transformers、MLX、OpenVINO、Semantic Kernel
- **平台：** Microsoft Foundry、Foundry Local、Hugging Face、Ollama
- **模型类型：** Phi-3、Phi-3.5、Phi-4（文本、视觉、多模态、推理变体）

**仓库结构：**
- `/code/` - 可运行的代码示例和示例实现
- `/md/` - 详细文档、教程和操作指南  
- `/translations/` - 多语言翻译（通过自动化工作流支持 50 多种语言）
- `/.devcontainer/` - 开发容器配置（Python 3.12 和 Ollama）

## 开发环境设置

### 使用 GitHub Codespaces 或 Dev Containers（推荐）

1. 在 GitHub Codespaces 中打开（最快）：
   - 点击 README 中的“Open in GitHub Codespaces”徽章
   - 容器会自动配置 Python 3.12 和包含 Phi-3 的 Ollama

2. 在 VS Code Dev Containers 中打开：
   - 使用 README 中的“Open in Dev Containers”徽章
   - 容器要求主机内存至少为 16GB

### 本地设置

**先决条件：**
- Python 3.12 或更高版本
- .NET 8.0 SDK（用于 C# 示例）
- Node.js 18+ 和 npm（用于 JavaScript 示例）
- 建议至少配备 16GB RAM

**安装：**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**对于 Python 示例：**
导航到特定示例目录并安装依赖项：
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**对于 .NET 示例：**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**对于 JavaScript/Web 示例：**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## 仓库组织结构

### 代码示例（`/code/`）

- **01.Introduce/** - 基础介绍和入门示例
- **03.Finetuning/** 和 **04.Finetuning/** - 使用各种方法的微调示例
- **03.Inference/** - 不同硬件（AIPC、MLX）上的推理示例
- **06.E2E/** - 端到端应用示例
- **07.Lab/** - 实验室/实验性实现
- **08.RAG/** - 检索增强生成示例
- **09.UpdateSamples/** - 最新更新的示例

### 文档（`/md/`）

- **01.Introduction/** - 入门指南、环境设置、平台指南
- **02.Application/** - 按类型组织的应用示例（文本、代码、视觉、音频等）
- **02.QuickStart/** - Microsoft Foundry 和 OpenAI SDK 的快速入门指南（GitHub Models 停用后，`GitHubModel_QuickStart.md` 已迁移）
- **03.FineTuning/** - 微调文档和教程
- **04.HOL/** - 实践实验（包含 .NET 示例）

### 文件格式

- **Jupyter Notebooks（`.ipynb`）** - README 中以 📓 标记的交互式 Python 教程
- **Python 脚本（`.py`）** - 独立的 Python 示例
- **C# 项目（`.csproj`、`.sln`）** - .NET 应用程序和示例
- **JavaScript（`.js`、`package.json`）** - 基于 Web 和 Node.js 的示例
- **Markdown（`.md`）** - 文档和指南

## 使用示例

### 运行 Jupyter Notebooks

大多数示例以 Jupyter notebook 的形式提供：
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### 运行 Python 脚本

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### 运行 .NET 示例

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

或构建整个解决方案：
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### 运行 JavaScript/Web 示例

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## 测试

此仓库包含代码示例和教程，而非带有单元测试的传统软件项目。通常通过以下方式进行验证：

1. <strong>运行示例</strong> - 每个示例都应能够无错误地运行
2. <strong>验证输出</strong> - 检查模型响应是否恰当
3. <strong>按照教程操作</strong> - 分步指南应能按文档所述正常运行

**常见验证方法：**
- 在目标环境中测试示例运行情况
- 验证依赖项能否正确安装
- 检查模型是否能成功下载/加载
- 确认实际行为与文档描述一致

## 代码风格和约定

### 通用指南

- 示例应清晰、注释充分且具有教育意义
- 遵循特定语言的约定（Python 使用 PEP 8，.NET 使用 C# 标准）
- 示例应专注于展示 Phi 模型的特定功能
- 添加注释，解释关键概念和特定于模型的参数

### 文档标准

**URL 格式：**
- 使用 `[text](../../url)` 格式，不要添加额外空格
- 相对链接：当前目录使用 `./`，父目录使用 `../`
- URL 中不要包含特定国家/地区的区域标记（避免使用 `/en-us/`、`/en/`）

**图像：**
- 将所有图像存储在 `/imgs/` 目录中
- 使用由英文字符、数字和连字符组成的描述性名称
- 示例：`phi-3-architecture.png`

**Markdown 文件：**
- 在 `/code/` 目录中引用实际可运行的示例
- 确保文档与代码变更保持同步
- 在 README 中使用 📓 表情符号标记 Jupyter notebook 链接

### 文件组织

- `/code/` 中的代码示例按主题/功能组织
- 在适用情况下，`/md/` 中的文档与代码结构保持一致
- 将相关文件（notebook、脚本、配置）放在子目录中

## 拉取请求指南

### 提交前

1. <strong>Fork 仓库</strong>到你的帐户
2. **按类型拆分 PR：**
   - 在一个 PR 中提交错误修复
   - 在另一个 PR 中提交文档更新
   - 在单独的 PR 中提交新示例
   - 可以合并提交拼写错误修复

3. **处理合并冲突：**
   - 进行更改前，更新本地 `main` 分支
   - 经常与上游同步

4. **翻译 PR：**
   - 必须包含该文件夹中的所有文件的翻译
   - 保持与原始语言一致的结构

### 必需的检查

PR 会自动运行 GitHub 工作流进行验证：

1. <strong>相对路径验证</strong> - 所有内部链接都必须有效
   - 在本地测试链接：在 VS Code 中按住 Ctrl 并单击
   - 使用 VS Code 提供的路径建议（`./` 或 `../`）

2. **URL 区域标记检查** - Web URL 不得包含国家/地区区域标记
   - 删除 `/en-us/`、`/en/` 或其他语言代码
   - 使用通用的国际 URL

3. **失效 URL 检查** - 所有 URL 都必须返回 200 状态码
   - 提交前验证链接是否可访问
   - 注意：某些失败可能由网络限制导致

### PR 标题格式

```
[component] Brief description
```

示例：
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## 常见开发模式

### 使用 Phi 模型

**模型加载：**
- 示例使用多种框架：Transformers、ONNX Runtime、MLX、OpenVINO
- 模型通常从 Hugging Face 或 Azure 下载，或者通过 Foundry Local 在本地运行
- 检查模型与硬件（CPU、GPU、NPU）的兼容性

**推理模式：**
- 文本生成：大多数示例使用聊天/指令变体
- 视觉：Phi-3-vision 和 Phi-4-multimodal 用于图像理解
- 音频：Phi-4-multimodal 支持音频输入
- 推理：Phi-4-reasoning 变体用于高级推理任务

### 平台特定说明

**Microsoft Foundry：**
- 需要 Azure 订阅和 API 密钥
- 请参阅 `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models（已停用）：**
- GitHub Models 已于 2026 年 7 月 30 日停用，`azure-ai-inference` beta SDK 已于 2026 年 8 月 26 日停用；请勿添加使用它们的新示例
- 请改用 `openai` SDK，并连接到 Microsoft Foundry（`https://<resource>.openai.azure.com/openai/v1/`）或 Foundry Local 终结点
- 请参阅 `/md/02.QuickStart/GitHubModel_QuickStart.md`

**本地推理：**
- ONNX Runtime：跨平台的优化推理
- Ollama：轻松管理本地模型（已在开发容器中预配置）
- Apple MLX：针对 Apple Silicon 进行了优化

## 故障排除

### 常见问题

**内存问题：**
- Phi 模型需要大量 RAM（尤其是视觉/多模态变体）
- 在资源受限的环境中使用量化模型
- 请参阅 `/md/01.Introduction/04/QuantifyingPhi.md`

**依赖项冲突：**
- Python 示例可能有特定的版本要求
- 为每个示例使用虚拟环境
- 检查各个 `requirements.txt` 文件

**模型下载失败：**
- 网络连接缓慢时，大型模型的下载可能会超时
- 考虑使用云环境（Codespaces、Azure）
- 检查 Hugging Face 缓存：`~/.cache/huggingface/`

**.NET 项目问题：**
- 确保已安装 .NET 8.0 SDK
- 构建前使用 `dotnet restore`
- 某些项目具有特定于 CUDA 的配置（Debug_Cuda）

**JavaScript/Web 示例：**
- 使用 Node.js 18+ 以确保兼容性
- 如果问题仍然存在，请清除 `node_modules` 并重新安装
- 检查浏览器控制台中的 WebGPU 兼容性问题

### 获取帮助

- **Discord：** 加入 Microsoft Foundry Community Discord
- **GitHub Issues：** 在仓库中报告错误和问题
- **GitHub Discussions：** 提问并分享知识

## 其他背景信息

### 负责任的 AI

所有 Phi 模型的使用都应遵循 Microsoft 的负责任 AI 原则：
- 公平性、可靠性、安全性
- 隐私和安全  
- 包容性、透明度、问责制
- 在生产应用程序中使用 Azure AI Content Safety
- 请参阅 `/md/01.Introduction/01/01.AISafety.md`

### 翻译

- 通过自动化 GitHub Action 支持 50 多种语言
- 翻译位于 `/translations/` 目录中
- 由 co-op-translator 工作流维护
- 请勿手动编辑已翻译的文件（自动生成）

### 贡献

- 遵循 `CONTRIBUTING.md` 中的指南
- 同意贡献者许可协议（CLA）
- 遵守 Microsoft 开源行为准则
- 不要在提交中包含安全信息和凭据

### 多语言支持

这是一个多语言仓库，包含以下语言的示例：
- **Python** - ML/AI 工作流、Jupyter notebooks、微调
- **C#/.NET** - 企业应用程序、ONNX Runtime 集成
- **JavaScript** - 基于 Web 的 AI、使用 WebGPU 在浏览器中进行推理

请选择最适合你的用例和部署目标的语言。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->