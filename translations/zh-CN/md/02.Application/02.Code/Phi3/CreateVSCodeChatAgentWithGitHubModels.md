# 使用 Phi 和 Microsoft Foundry 创建 Visual Studio Code Copilot Chat 代理

通过 `@phicoding` 扩展 Copilot Chat，该参与者可以根据自然语言提示或图表图像生成代码。使用 Microsoft Foundry Models 进行云端推理，或使用 Microsoft Foundry Local 进行设备本地推理。

此示例先前使用 GitHub Models，该模型已于 2026 年 7 月退役。

## 探索命令

| 命令 | 行为 |
|---|---|
| `@phicoding /help` | 通过 VS Code Copilot 语言模型 API 引入助手。需要 Copilot 访问权限。 |
| `@phicoding /gen <prompt>` | 使用已配置的文本模型生成代码。 |
| `@phicoding /image <url>` | 使用具备视觉能力的模型和 PNG 或 JPG 链接生成图表重现代码。 |

参与者注册、提示和生成参数保存在 [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) 中。这些命令返回生成的文本，而不是可执行的工具调用。运行前请检查生成的代码。

## 设置模型

请遵循 [Foundry 设置和模型映射](../../../../code/README-foundry.md)。云端前置条件包括 Azure 订阅、Foundry 资源和项目、兼容的文本及图像模型部署，以及 OpenAI v1 端点的 **Cognitive Services OpenAI User** 资源访问权限。使用 `az login` 登录。Entra ID 为默认方式；API 密钥为明确的备用方式。

之前的 `Phi-3.5-mini-instruct` 模型映射到文本部署，如 `Phi-4-mini-instruct`。之前的 `Phi-3.5-vision-instruct` 模型映射到具备视觉能力的部署，如 `Phi-4-multimodal-instruct`。请检查所选部署的区域可用性及 v1 端点支持；配置的值为部署名称，而非带提供者前缀的模型 ID。

本地使用时，安装 Foundry Local 并检查其目录。文本可从 `foundry model load phi-4-mini` 入手。图像请选择明确支持视觉的模型，如可用时的 `qwen3.5-9b`。硬件和下载要求详见共用设置；不要用文本模型替代 `/image`。

## 运行扩展

1. 克隆此存储库并在 Visual Studio Code 中打开 [扩展文件夹](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/)。
2. 安装 Node.js 22 LTS 和 npm。在扩展文件夹中，运行 `npm ci`。
3. 复制 `.env.sample` 到 `.env`。设置 `FOUNDRY_ENDPOINT`、`FOUNDRY_MODEL_DEPLOYMENT` 和 `FOUNDRY_VISION_DEPLOYMENT`，或选择 `MODEL_PROVIDER=foundry-local` 并配置本地端点及完整加载模型 ID。
4. 运行 `npm run compile`，然后按 **F5**。在扩展开发主机中打开 Copilot Chat 并尝试上述三个命令。

[示例自述文件](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) 包含完整配置和验证步骤。调试器读取被忽略的 `.env`；机密不再存放于 VS Code 设置中。

## 了解客户端

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) 是单一提供者工厂。它使用 OpenAI SDK 及带刷新令牌提供者的 `DefaultAzureCredential` 进行云推理。本地推理使用环回兼容 OpenAI 的端点且无云凭据。工厂会拒绝缺少设置且不会在提供者间静默回退。

v1 云端端点以 `/openai/v1/` 结尾；不再需要过时的 `api-version` 参数。详见 [官方迁移指南](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) 和 [v1 身份验证参考](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)。

尝试相关的 Python 演示：

- [从提示生成代码](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb)。
- [从图表图像生成代码](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb)。

## 屏幕截图和参考资料

旧提供者的屏幕截图不再描述设置，故未显示。

[需要屏幕截图：Foundry 部署端点及通过 Entra 认证的扩展配置。]

[需要屏幕截图：扩展开发主机内 @phicoding 的 /help 和 /gen 命令。]

[需要屏幕截图：使用具备视觉能力的 Foundry Local 模型的 @phicoding /image 命令。]

- [Foundry Local CLI 参考](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)。
- [创建 VS Code 扩展](https://code.visualstudio.com/api/get-started/your-first-extension)。
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat)。


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->