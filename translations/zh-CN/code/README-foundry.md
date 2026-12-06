# 使用 Microsoft Foundry 运行迁移后的 Phi 示例

这些示例默认使用 OpenAI SDK 和 Microsoft Foundry 模型，或设备上的 Microsoft Foundry Local。该示例集先前使用 GitHub 模型，该模型于 2026 年 7 月退役。

## 设置云端推断

1. 使用 Azure 订阅并在 [Microsoft Foundry](https://ai.azure.com) 中创建资源和项目。按照 [部署 Foundry 模型](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) 部署聊天模型。对视觉示例，也部署支持图像的模型。
2. 请资源管理员按照 [v1 前置条件](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)中描述，授予你的身份资源上的 **Cognitive Services OpenAI User** 权限。仅有项目访问权限不足以进行资源级推断。
3. 安装 [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) 并使用 `az login` 登录。使用 `az account set --subscription <subscription-id>` 选择包含你资源的订阅。
4. 从部署详情中复制该资源的兼容 OpenAI 端点。使用 `https://<resource>.openai.azure.com/openai/v1/` 或 `https://<resource>.services.ai.azure.com/openai/v1/`，不要使用项目 URL 或旧版推断端点。
5. 在启动笔记本服务器或 VS Code 的终端中，设置以下变量。将占位符替换为你的资源和部署名称。

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

在 bash 中，对相同变量使用 `export NAME="value"`。帮助程序使用 `DefaultAzureCredential` 和具有 `https://ai.azure.com/.default` 的刷新令牌提供者。[v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) 在 URL 中内嵌其版本：无需指定日期的 `api-version` 查询参数。

如果环境需要密钥，请显式设置 `FOUNDRY_AUTH=api-key` 并通过进程环境或密钥库提供 `FOUNDRY_API_KEY`。现有密钥不会自动覆盖 Entra ID。不要将密钥放入 VS Code 设置、笔记本、输出单元或源代码控制。[环境模板](../../../code/.env.sample) 仅包含占位符；Python 自动读取进程变量，而非 `.env` 文件。

## 选择等效模型

部署名称是你选择的名称，而非目录 ID。根据地区不同，提供的部署类型和可用性也不同；运行示例前请确认所选部署支持 v1 聊天补全 API。

| 先前模型 | 需配置的云端部署 | 本地选项 |
|---|---|---|
| `Phi-3.5-mini-instruct` | `Phi-4-mini-instruct` 部署，或支持的文本聊天等效模型 | `phi-4-mini` 别名 |
| `Phi-3.5-vision-instruct` | `Phi-4-multimodal-instruct` 部署，或支持图像输入的等效模型 | 显式配置的视觉模型，例如列出支持视觉的 `qwen3.5-9b` |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | 对应推理模型的部署 | 目录推理模型；`phi-4-mini` 仅是指导基线，不是推理等效替代 |

[Microsoft 模型目录](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) 记录了 Phi 的输入能力。仅文本模型不能替代视觉模型。Copilot 示例无函数调用工具：`/gen` 和 `/image` 发送聊天请求，而 `/help` 继续使用 VS Code Copilot 语言模型 API。

> [!IMPORTANT]
> 在配置研讨会前请检查 [模型退役计划](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community)。截至 2026 年 12 月 4 日查询，列出的 Phi-4 云端服务计划于 2027 年 1 月 17 日退役。这些映射描述当前能力，不代表无限期可用。建议的托管计算替代品不是该工厂的即插即用资源-v1 端点。请选用可用兼容的云端部署或使用 Foundry Local，并在研讨会前重新验证模型能力。

## 配置本地推理

遵循 [Foundry Local CLI 参考](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)。Windows 上，使用 `winget install Microsoft.FoundryLocal` 安装后重新打开终端。macOS Apple Silicon 上，先用 `brew tap microsoft/foundrylocal`，再用 `brew install foundrylocal`。

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

或者，`foundry run phi-4-mini` 下载并启动交互式聊天。当前 CLI 使用 `foundry model load` 做服务器推断；无 `foundry model run` 命令。复制公共 API URL 和完整加载模型 ID（含版本后缀），而非将别名传给 OpenAI SDK。

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

端点必须是回环 HTTP。本地请求使用虚拟 SDK 密钥，绝不发送云凭据或默默回落云服务。本地模型推断无需 Azure 订阅。

对于 `/image` 或视觉笔记本，先检查 `foundry model info qwen3.5-9b`。如果目录报告支持视觉且你的硬件能加载，运行 `foundry model load qwen3.5-9b` 并将 `FOUNDRY_LOCAL_VISION_MODEL` 设置为其完整加载 ID。未设置该变量，图像请求会因配置错误失败。仅文本 Phi 模型不能替代图像理解。

### 硬件

使用支持的 Windows x64/Arm64 或 macOS Apple Silicon 设备。兼容 CPU 变体不需专用 GPU 或 NPU；请参见 [Foundry Local 前置条件](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites)。

本次研讨会建议配置 **16 GB 系统内存** 及足够磁盘空间以存放所选模型和运行时。此为示例推荐，而非制造商认证的最低要求。检查的目录显示 Phi-4-mini CPU 下载约 4.8 GB，Qwen3.5-9B CUDA 约 7 GB。较小的文本烟雾测试版本 `qwen2.5-0.5b-instruct-generic-cpu:4` 大约 822 MB，避免依赖 GPU 驱动；它非 Phi 或推理质量等效。下载大小非峰值内存或显存：上下文长度、图像输入和执行提供者会增加开销。官方页面未指定统一的最小模型需求；请检查 `foundry model info <alias>` 并验证目标硬件上的加载情况。

Qwen3.5-9B CUDA 变体在验证机上能加载，但推断因 cuDNN Flash Attention 错误失败。约 1 GB 的较小 `qwen3.5-0.8b-generic-cpu:3` 替代品返回文本，但提示未提供图像，即使有内联图像数据和扩展的图像 URL 请求。两个视觉路径都未能通过已安装的 Foundry Local 运行时。完成验证本地图像理解前，视觉演练请用已确认的支持图像的云端部署。仅加载模型成功或 HTTP 200 响应，不代表具备图像理解能力。

## 运行 Python 笔记本

从代码库根目录创建 Python 3.12 或更高版本的虚拟环境，然后安装固定版本的推断依赖包：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

在 macOS 或 Linux 上，使用 `source .venv/bin/activate` 激活。启动笔记本服务器前设置提供者变量。从该签出目录打开笔记本并选择该环境的内核。每个迁移笔记本都从当前工作目录定位 [foundry_client.py](../../../code/foundry_client.py)，且该目录必须在签出目录内。按顺序运行单元。额外的固定包在笔记本的设置单元中在需要时安装。

执行生成代码前请审查，尤其是视觉演示的 `exec` 单元。其不受沙箱保护。

从代码库根目录运行离线工厂和 RAG 回归检查：

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

这些检查使用云端推断和搜索的模拟，不可替代实时部署或索引演练。

## Codespaces 和持续集成

仓库的 devcontainer 提供 Python，不包含所有扩展开发工具。TypeScript 示例请先在开发环境安装 Node.js 22 LTS 和 Azure CLI。在 Codespaces 内用 `az login` 登录，并配置相同的非密钥端点和部署变量。云端推断会产生 Azure 费用；Codespaces 不提供免费模型推断。

Foundry Local 在托管扩展或笔记本内核的机器上运行，而非你的浏览器电脑。不要将 Codespace 的 `localhost` 指向运行在你笔记本上的模型。请在受支持的本地操作系统中使用设备端路径。

没有示例工作流需要模型密钥。对于无人值守的云端测试，请使用具适当 RBAC 和环境配置的联合工作负载身份；不要引入个人访问令牌。将离线测试和自愿付费直播测试分开。

## 官方 API 参考

| 项目 | 参考状态 |
|---|---|
| OpenAI SDK 迁移，Python 和 JavaScript 包 | [迁移指南](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| 端点、版本控制、令牌范围和 RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi 部署名称与资源-v1 消耗 | [使用 Azure CLI 或 Bicep 部署模型](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| 当前云端产品生命周期 | [模型退役计划](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`、`getBearerTokenProvider` 和 JavaScript 客户端 | [支持语言](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` 安装、模型加载、ID 和本地 API | [CLI 参考](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python 客户端工厂和聚焦测试 | [实现](../../../code/foundry_client.py)，[测试](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->