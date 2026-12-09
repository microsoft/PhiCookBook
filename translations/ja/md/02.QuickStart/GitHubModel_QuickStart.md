# Microsoft Foundry と OpenAI SDK で Phi を使うクイックスタート

Microsoft Foundry Models を使った基本的なチャットリクエスト、複数ターンの会話、ストリーミングの方法を示します。デバイス上で Microsoft Foundry Local を使うこともできます。

これらのサンプルは、2026 年 7 月に提供が終了した GitHub Models を以前使用していました。

## プロバイダーのセットアップ

まず [共通の Foundry セットアップ](../../code/README-foundry.md)を完了してください。Azure のサブスクリプションとプロジェクトの前提条件、デプロイ、**Cognitive Services OpenAI User** の RBAC、`az login`、ローカルへのインストールとハードウェアについて説明しています。例を実行する前に、プロセス環境に `MODEL_PROVIDER`、`FOUNDRY_ENDPOINT`、デプロイ用の変数を設定してください。

クラウド推論では、`/openai/v1/` リソースのエンドポイントを使います。API バージョンは URL の一部なので、日付付きの `api-version` クエリパラメーターは追加しないでください。ローカルで推論する場合は、CLI が示す公開 `/v1/` エンドポイントと読み込まれたモデルの完全な ID をコピーします。

## Python

リポジトリのルートから、バージョンを固定した依存関係をインストールし、共通ヘルパーをインポートできるようにします。

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

bash では `export PYTHONPATH="$PWD/code"` を使います。各コード例を `sample.py` として保存し、このターミナルから `python sample.py` を実行します。

### 基本的なリクエストを送る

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

### 会話を続ける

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

### 応答をストリーミングする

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

## JavaScript と TypeScript

同じプロバイダーの選択と認証には、動作確認済みの [TypeScript クライアントファクトリ](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts)を使います。[拡張機能のフォルダー](../../../../code/09.UpdateSamples/Aug/vscode/phiext/)で次を実行します。

```powershell
npm ci
npm run compile-tests
```

この JavaScript の例をそのフォルダーに `sample.cjs` として保存し、環境変数を設定したターミナルから `node sample.cjs` を実行します。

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

ファクトリはバージョンを固定した `openai` と `@azure/identity` を使います。VS Code デバッガーの外では `.env` は自動で読み込まれません。Copilot Chat のチャット参加機能を動かす手順は [拡張機能の README](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md)を参照してください。

## REST

クラウド推論では、既定で有効期間の短い Entra トークンを使います。Azure CLI をインストールしてサインイン済みの bash で次を実行します。

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

複数ターンのチャットでは、Python の例のように会話のユーザーとアシスタントのメッセージを送信します。ストリーミングするには JSON 本文に `"stream": true` を追加し、`curl --no-buffer` を使います。

API キーを明示的に使う場合は、Bearer ヘッダーを `-H "api-key: $FOUNDRY_API_KEY"` に置き換えます。トークンを表示したり、シェルのトレースを有効にしたりしないでください。ローカル推論では `FOUNDRY_LOCAL_ENDPOINT` と `FOUNDRY_LOCAL_MODEL` を使い、認証ヘッダーは送信しません。

## 責任ある利用と参考資料

モデルの出力は誤っている可能性があります。生成された内容を確認し、用途に応じてクラウドのデプロイのコンテンツフィルターを設定してください。

- [最新の OpenAI SDK 移行パターン](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)。
- [エンドポイント、バージョン管理、トークンスコープ、RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)。
- [Azure CLI のトークンコマンド](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token)。
- [Foundry Local のコマンド](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)。


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->