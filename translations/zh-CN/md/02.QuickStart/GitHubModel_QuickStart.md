# 使用 Microsoft Foundry 和 OpenAI SDK 快速入门 Phi

通过 Microsoft Foundry 模型执行基础、多轮和流式聊天请求，或在设备上使用 Microsoft Foundry Local。

这些示例之前使用 GitHub 模型，该模型已于 2026 年 7 月退役。

## 设置提供程序

首先完成[共享 Foundry 设置](../../code/README-foundry.md)。其涵盖 Azure 订阅和项目先决条件、部署、**Cognitive Services OpenAI User** RBAC、`az login`、本地安装及硬件。在启动示例前，请在进程环境中设置`MODEL_PROVIDER`、`FOUNDRY_ENDPOINT`及部署变量。

云推理请使用`/openai/v1/`资源端点。此 API 版本包含在 URL 中；不要添加日期形式的`api-version`查询参数。本地推理请复制 CLI 中的公共`/v1/`端点及完整加载模型 ID。

## Python

从仓库根目录安装固定依赖项并使共享助手模块可导入：

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

在 bash 下，使用`export PYTHONPATH="$PWD/code"`。将每个代码片段保存为`sample.py`，并在该终端运行`python sample.py`。

### 执行基础请求

```python
from foundry_client import create_model_client

client, model = create_model_client()
response = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the capital of France?"},
    ],
    temperature=1.0,
    max_tokens=1000,
    top_p=1.0,
)
print(response.choices[0].message.content)
client.close()
```

### 继续对话

```python
from foundry_client import create_model_client

client, model = create_model_client()
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is the capital of France?"},
    {"role": "assistant", "content": "The capital of France is Paris."},
    {"role": "user", "content": "What about Spain?"},
]
response = client.chat.completions.create(model=model, messages=messages)
print(response.choices[0].message.content)
client.close()
```

### 流式响应

```python
from foundry_client import create_model_client

client, model = create_model_client()
response = client.chat.completions.create(
    model=model,
    stream=True,
    messages=[{"role": "user", "content": "Give me 5 good reasons why I should exercise every day."}],
)
for update in response:
    if update.choices:
        print(update.choices[0].delta.content or "", end="")
client.close()
```

## JavaScript 与 TypeScript

使用经过测试的[TypeScript 客户端工厂](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts)实现相同的提供程序选择和身份验证。在[扩展文件夹](../../../../code/09.UpdateSamples/Aug/vscode/phiext/)中运行：

```powershell
npm ci
npm run compile-tests
```

将此 JavaScript 示例保存为该文件夹中的`sample.cjs`，并在配置好环境变量的终端运行`node sample.cjs`：

```javascript
const { createModelClient } = require("./out/modelClient.js");

async function main() {
    const { client, model } = createModelClient();
    const messages = [
        { role: "system", content: "You are a helpful assistant." },
        { role: "user", content: "What is the capital of France?" },
    ];
    const response = await client.chat.completions.create({ model, messages });
    const answer = response.choices[0]?.message.content;
    if (!answer) {
        throw new Error("The model returned no answer.");
    }
    console.log(answer);

    messages.push({ role: "assistant", content: answer });
    messages.push({ role: "user", content: "What about Spain?" });
    const stream = await client.chat.completions.create({ model, messages, stream: true });
    for await (const chunk of stream) {
        process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
    }
}

main().catch(error => {
    console.error(error);
    process.exitCode = 1;
});
```

工厂使用固定版本的`openai`和`@azure/identity`包。它不会在 VS Code 调试器外自动加载`.env`。详见[扩展自述文件](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md)以完整运行 Copilot Chat 参与者。

## REST

云推理默认使用短期有效的 Entra 令牌。在安装并登录 Azure CLI 的 bash 中执行：

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

对于多轮聊天，将对话中的用户和助手消息按 Python 示例方式发送。要实现流式响应，在 JSON 主体中添加`"stream": true`并使用`curl --no-buffer`。

针对显式 API 密钥备用方案，替换 bearer 头为`-H "api-key: $FOUNDRY_API_KEY"`。不要打印令牌或启用 shell 跟踪。本地推理请使用`FOUNDRY_LOCAL_ENDPOINT`和`FOUNDRY_LOCAL_MODEL`，并完全省略身份验证头。

## 负责任的使用和参考资料

模型输出可能不准确。请审核生成内容并根据需求配置云部署的内容过滤器。

- [当前 OpenAI SDK 迁移模式](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)。
- [端点、版本管理、令牌范围和 RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)。
- [Azure CLI 令牌命令](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token)。
- [Foundry Local 命令](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)。


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->