# 使用 Microsoft Foundry 與 OpenAI SDK 的 Phi 快速入門

使用 Microsoft Foundry 模型進行基本、多輪及串流聊天請求，或在您的設備上使用 Microsoft Foundry Local。

這些範例過去使用 GitHub 模型，該模型已於 2026 年 7 月退役。

## 設定提供者

請先完成 [共用 Foundry 設定](../../code/README-foundry.md)。內容涵蓋 Azure 訂閱與專案先決條件、部署、**Cognitive Services OpenAI User** RBAC、`az login`、本地安裝及硬體。於開始範例前，請在程序環境中設定 `MODEL_PROVIDER`、`FOUNDRY_ENDPOINT` 及部署變數。

針對雲端推論，請使用 `/openai/v1/` 資源端點。該 API 版本包含於 URL，請勿加上日期形式的 `api-version` 查詢參數。針對本地推論，從 CLI 複製公開的 `/v1/` 端點與完整載入模型 ID。

## Python

從儲存庫根目錄安裝固定版本的相依套件，並讓共用輔助工具可被引入：

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

在 bash 中使用 `export PYTHONPATH="$PWD/code"`。將每個片段保存為 `sample.py`，並在此終端機執行 `python sample.py`。

### 執行基本請求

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

### 繼續對話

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

### 串流回應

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

## JavaScript 與 TypeScript

使用測試過的 [TypeScript 用戶端工廠](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts)，以同樣的提供者選擇和驗證方式。在 [擴充套件資料夾](../../../../code/09.UpdateSamples/Aug/vscode/phiext/)中執行：

```powershell
npm ci
npm run compile-tests
```

把此 JavaScript 範例存為該資料夾中的 `sample.cjs`，並在您設定環境變數的終端機執行 `node sample.cjs`：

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

工廠使用了固定版本的 `openai` 與 `@azure/identity` 套件。在 VS Code 除錯器以外，不會自動載入 `.env`。請參閱 [擴充套件 README](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) 以執行完整的 Copilot Chat 參與者。

## REST

針對雲端推論，預設會使用短期有效的 Entra 令牌。在安裝並登入 Azure CLI 的 bash 中：

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

對於多輪聊天，請如 Python 範例所示送出對話的使用者與助理訊息。串流時，請在 JSON 主體中加入 `"stream": true`，並使用 `curl --no-buffer`。

若採用明確的 API 金鑰備援，請以 `-H "api-key: $FOUNDRY_API_KEY"` 取代 bearer 標頭。請勿列印令牌或啟用 shell 追蹤。針對本地推論，請使用 `FOUNDRY_LOCAL_ENDPOINT` 與 `FOUNDRY_LOCAL_MODEL`，並完全省略驗證標頭。

## 負責任的使用與參考資料

模型輸出可能不正確。請審查產生內容，並依您的需求配置雲端部署的內容過濾器。

- [目前的 OpenAI SDK 遷移模式](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)。
- [端點、版本控制、令牌範圍與 RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)。
- [Azure CLI 令牌指令](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token)。
- [Foundry Local 指令](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)。


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->