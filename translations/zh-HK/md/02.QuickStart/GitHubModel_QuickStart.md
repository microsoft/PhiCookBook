# 使用 Microsoft Foundry 及 OpenAI SDK 的 Phi 快速入門

使用 Microsoft Foundry 模型進行基本、多回合及串流聊天請求，或在您的裝置上使用 Microsoft Foundry Local。

這些範例之前使用的 GitHub 模型已於 2026 年 7 月退休。

## 設定提供者

請先完成 [共用 Foundry 設定](../../code/README-foundry.md)。內容涵蓋 Azure 訂閱和專案先決條件、部署、**Cognitive Services OpenAI User** RBAC、`az login`、本地安裝及硬件。請在開始範例前於程序環境中設定 `MODEL_PROVIDER`、`FOUNDRY_ENDPOINT` 及部署變數。

請使用 `/openai/v1/` 資源端點作雲端推理。此 API 版本是 URL 的一部分，請勿加入日期形式的 `api-version` 查詢參數。若本地推理，請從 CLI 複製公開的 `/v1/` 端點及完整載入的模型 ID。

## Python

從倉庫根目錄安裝固定版本的相依套件，並使共用助手可被匯入：

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

在 bash 中，使用 `export PYTHONPATH="$PWD/code"`。請將每段程式碼儲存為 `sample.py`，並從此終端機執行 `python sample.py`。

### 進行基本請求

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

## JavaScript 和 TypeScript

使用經過測試的 [TypeScript 用戶端工廠](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts)以實現相同的提供者選擇和驗證。在 [擴充套件資料夾](../../../../code/09.UpdateSamples/Aug/vscode/phiext/)中執行：

```powershell
npm ci
npm run compile-tests
```

將此 JavaScript 範例儲存為該資料夾內的 `sample.cjs`，並於已設定環境變數的終端機執行 `node sample.cjs`：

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

此工廠使用固定版本的 `openai` 及 `@azure/identity` 套件。其在 VS Code 除錯器外不會自動載入 `.env`。詳見 [擴充套件說明文件](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md)以執行完整 Copilot Chat 參與者。

## REST

雲端推理時，預設使用短期有效的 Entra 令牌。在安裝 Azure CLI 且完成登錄的 bash 中：

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

對於多回合聊天，請依 Python 範例所示，傳送對話中的使用者和助理訊息。若要串流，請於 JSON 主體加入 `"stream": true` 並使用 `curl --no-buffer`。

如需明確的 API 金鑰備用方案，請將承載標頭改為 `-H "api-key: $FOUNDRY_API_KEY"`。請勿列印令牌或啟用命令列除錯。對於本地推理，使用 `FOUNDRY_LOCAL_ENDPOINT` 和 `FOUNDRY_LOCAL_MODEL`，且完全省略驗證標頭。

## 負責任的使用與參考資料

模型輸出可能不正確。請審查生成的內容，並依據需求配置雲端部署的內容過濾器。

- [目前的 OpenAI SDK 遷移模式](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)。
- [端點、版本控制、令牌範圍與 RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)。
- [Azure CLI 令牌指令](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token)。
- [Foundry Local 指令](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)。


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->