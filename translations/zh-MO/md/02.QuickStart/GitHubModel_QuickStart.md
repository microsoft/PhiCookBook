# 使用 Microsoft Foundry 和 OpenAI SDK 的 Phi 快速入門

使用 Microsoft Foundry 模型進行基本、多輪和串流聊天請求，或在您的設備上使用 Microsoft Foundry Local。

這些範例先前使用 GitHub 模型，該模型已於 2026 年 7 月停用。

## 設定提供者

請先完成 [共用 Foundry 設定](../../code/README-foundry.md)。其中涵蓋 Azure 訂閱與專案前置作業、部署、**Cognitive Services OpenAI User** RBAC、`az login`、本地安裝及硬體。請在啟動範例前於程序環境中設定 `MODEL_PROVIDER`、`FOUNDRY_ENDPOINT` 及部署變數。

雲端推論請使用 `/openai/v1/` 資源端點。此 API 版本是 URL 的一部分，請勿加入日期版 `api-version` 查詢參數。若為本地推論，請從 CLI 複製公開的 `/v1/` 端點及完整加載模型 ID。

## Python

從程式庫根目錄安裝固定版本的相依套件，並使共用輔助套件可被匯入：

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

在 bash 中，使用 `export PYTHONPATH="$PWD/code"`。將每段程式碼儲存為 `sample.py`，並從此終端機執行 `python sample.py`。

### 提出基本請求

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

### 延續對話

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

使用已測試過的 [TypeScript 用戶端工廠](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts)，以選擇相同的提供者並進行驗證。在 [延伸資料夾](../../../../code/09.UpdateSamples/Aug/vscode/phiext/)執行：

```powershell
npm ci
npm run compile-tests
```

將此 JavaScript 範例儲存為該資料夾內的 `sample.cjs`，並於配置環境變數的終端機中執行 `node sample.cjs`：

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

此工廠使用固定版本的 `openai` 及 `@azure/identity` 套件。它不會在 VS Code 除錯器外自動載入 `.env`。請參閱 [延伸套件 README](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) 以執行完整的 Copilot Chat 參與者。

## REST

預設情況下，雲端推論使用短期有效的 Entra 令牌。若於安裝並登入 Azure CLI 的 bash 中：

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

對於多輪聊天，請如 Python 範例所示傳送對話的用戶與助理訊息。欲串流，請在 JSON 主體中加入 `"stream": true` 並使用 `curl --no-buffer`。

對於明確使用 API 金鑰的備援，將承載標頭替換為 `-H "api-key: $FOUNDRY_API_KEY"`。請勿列印令牌或啟用 shell 跟蹤。若為本地推論，請使用 `FOUNDRY_LOCAL_ENDPOINT` 與 `FOUNDRY_LOCAL_MODEL`，並完全省略驗證標頭。

## 負責任的使用與參考資料

模型輸出可能不正確。請審查產生的內容，並依您的需求設定雲端部署的內容過濾。

- [目前 OpenAI SDK 的遷移模式](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)。
- [端點、版本控制、令牌範圍與 RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)。
- [Azure CLI 令牌指令](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token)。
- [Foundry Local 指令](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)。


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->