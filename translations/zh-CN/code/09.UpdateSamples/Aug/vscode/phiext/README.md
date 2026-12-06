# 适用于Visual Studio Code的Phi编码助手

创建一个Copilot Chat参与者，从文本或图表图像生成代码。Microsoft Foundry Models是默认提供者；Microsoft Foundry Local是可选的本地设备提供者。

此示例之前使用了GitHub Models，该服务已于2026年7月退役。

## 先决条件

安装Node.js 22 LTS、npm和Visual Studio Code1.102或更高版本，并具备GitHub Copilot Chat访问权限。固定的SDK要求Node.js 22，包括扩展主机中。`/help`命令使用Copilot模型；`/gen`和`/image`命令使用您选择的Foundry提供者。

对于云端推断，您需要Azure订阅、Foundry资源和项目、兼容的文本及视觉模型部署、Azure CLI以及资源上的**Cognitive Services OpenAI User**访问权限。请按照[共享Foundry设置](../../../../README-foundry.md)进行部署、RBAC、Entra ID身份验证、模型映射、本地安装、硬件和Codespaces说明。

## 配置并运行

1. 打开此文件夹所在的终端：

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. 使用您的资源端点和部署名称编辑`.env`。保留`MODEL_PROVIDER=foundry`和`FOUNDRY_AUTH=entra`。在此环境中使用`az login`登录。调试器读取`.env`；密钥不会存储在VS Code设置中。v1端点不需要指定日期的API版本设置。
3. 在VS Code中打开此文件夹。运行`npm run compile`，然后按**F5**启动Extension Development Host。
4. 在新窗口中，打开Copilot Chat并尝试`@phicoding /help`、`@phicoding /gen Write a Python sorting function`和`@phicoding /image https://YOUR-HOST/chart.png`。使用包含非敏感示例数据的可访问PNG或JPG网址。

仅在需要时进行密钥认证，明确将`FOUNDRY_AUTH=api-key`和`FOUNDRY_API_KEY`设置在您的忽略`.env`中，切勿提交该文件。

## 使用Foundry Local

安装CLI并按照[本地设置](../../../../README-foundry.md#配置本地推理)查看目录。运行`foundry server start`、`foundry model load phi-4-mini`、`foundry server status`和`foundry model list --loaded --verbose`。更新`.env`：

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

用CLI输出替换`PORT`和模型ID，然后重启Extension Development Host。Phi-4-mini仅支持文本。对于`/image`，加载其`foundry model info`输出确认支持视觉的模型，例如在可用时的`qwen3.5-9b`，并将`FOUNDRY_LOCAL_VISION_MODEL`设置为其完整加载ID。否则，命令会报告缺少配置，而不是将图像发送到文本模型或云端。

## 检查示例

```powershell
npm run test:unit
npm run lint
npm run package
```

单元测试使用模拟的本地HTTP端点和模拟VS Code API，对工厂和所有三条命令处理程序进行测试。它们不代表真实模型推断或真实Copilot会话。请手动针对您的部署和本地模型运行上述所有三条命令，检查生成的输出。`/gen`和`/image`返回代码；它们不会执行生成的函数。

[需要截图：Entra认证的Foundry配置和/gen输出。]

[需要截图：Foundry Local视觉模型配置和/image输出。]

## 实现与引用

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts)保留了命令和提示。[modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts)集中管理提供者选择、凭证和模型名称。旧的令牌设置已移除。

参见[OpenAI SDK迁移指南](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)、[v1身份验证参考](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)、[Foundry本地CLI参考](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)及[VS Code聊天API](https://code.visualstudio.com/api/extension-guides/chat)。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->