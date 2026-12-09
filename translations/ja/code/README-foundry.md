# Microsoft Foundry に移行した Phi サンプルを実行する

これらのサンプルは、既定で OpenAI SDK と Microsoft Foundry Models を使用します。デバイス上の Microsoft Foundry Local も使用できます。このサンプル集で以前使用していた GitHub Models は、2026 年 7 月に廃止されました。

## クラウド推論を設定する

1. Azure サブスクリプションを使用して、[Microsoft Foundry](https://ai.azure.com) にリソースとプロジェクトを作成します。[Foundry モデルのデプロイ](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models)の手順に従ってチャットモデルをデプロイします。画像認識のサンプル用には、画像入力に対応するモデルもデプロイします。
2. [v1 の前提条件](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)に従い、OpenAI v1 エンドポイントのリソースに対する **Cognitive Services OpenAI User** を自分の ID に付与するよう、リソース管理者に依頼します。リソースレベルの推論には、プロジェクトへのアクセス権だけでは足りません。
3. [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) をインストールし、`az login` でサインインします。`az account set --subscription <subscription-id>` で、リソースを含むサブスクリプションを選択します。
4. デプロイの詳細から、リソースの OpenAI 互換エンドポイントをコピーします。`https://<resource>.openai.azure.com/openai/v1/` または `https://<resource>.services.ai.azure.com/openai/v1/` を使用します。プロジェクト URL や従来の推論エンドポイントは使用しません。
5. ノートブックサーバーまたは VS Code を起動するターミナルで、以下の変数を設定します。プレースホルダーをリソース名とデプロイ名に置き換えます。

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

bash で同じ変数を設定するには `export NAME="value"` を使用します。ヘルパーは `DefaultAzureCredential` と、`https://ai.azure.com/.default` を使用する更新可能なトークンプロバイダーを使います。[v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) では URL にバージョンが含まれるため、日付付きの `api-version` クエリパラメーターは不要です。

環境でキーが必要な場合は、`FOUNDRY_AUTH=api-key` を明示的に設定し、プロセス環境またはシークレットストアを通じて `FOUNDRY_API_KEY` を指定します。キーが存在しても、自動的に Entra ID より優先されることはありません。VS Code の設定、ノートブック、出力セル、ソース管理にキーを含めないでください。[環境テンプレート](../../../code/.env.sample)にはプレースホルダーだけが含まれます。Python が読み取るのはプロセスの環境変数です。`.env` ファイルは自動では読み込まれません。

## 同等のモデルを選択する

デプロイ名はユーザーが指定する名前です。カタログ ID とは異なります。提供状況とデプロイの種類はリージョンによって異なります。サンプルを実行する前に、選択したデプロイで v1 Chat Completions API が利用できることを確認してください。

| 以前のモデル | 設定するクラウドデプロイ | ローカルでの選択肢 |
|---|---|---|
| `Phi-3.5-mini-instruct` | `Phi-4-mini-instruct` のデプロイ、またはサポートされる同等のテキストチャットモデル | `phi-4-mini` エイリアス |
| `Phi-3.5-vision-instruct` | `Phi-4-multimodal-instruct` のデプロイ、またはサポートされる同等の画像入力対応モデル | 明示的に設定した画像認識モデル。たとえば、画像入力対応として掲載されている場合は `qwen3.5-9b` |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | 対応する推論モデルのデプロイ | カタログ掲載の推論モデル。`phi-4-mini` は指示に従うモデルのベースラインであり、同等の推論モデルの代替にはなりません。 |

[Microsoft モデルカタログ](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft)で Phi が対応する入力を確認できます。テキスト専用モデルは画像認識モデルの代わりにはなりません。Copilot サンプルに関数呼び出しツールはありません。`/gen` と `/image` はチャットリクエストを送信し、`/help` は引き続き VS Code Copilot の言語モデル API を使用します。

> [!IMPORTANT]
> ワークショップの環境を準備する前に、[モデル廃止スケジュール](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community)を確認してください。2026 年 12 月 4 日に確認した時点では、掲載されている Phi-4 のクラウド提供は 2027 年 1 月 17 日に終了予定です。ここで示す対応関係は現時点の機能に基づいており、継続提供を保証するものではありません。代替として案内されている Managed Compute は、このファクトリーのリソースレベルの v1 エンドポイントとそのまま置き換えることはできません。利用可能で互換性のあるクラウドデプロイまたは Foundry Local を選択し、ワークショップ前にモデルの機能を再確認してください。

## ローカル推論を設定する

[Foundry Local CLI リファレンス](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)に従います。Windows では `winget install Microsoft.FoundryLocal` でインストールした後、ターミナルを開き直します。Apple Silicon 搭載の macOS では、`brew tap microsoft/foundrylocal` に続けて `brew install foundrylocal` を実行します。

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

別の方法として、`foundry run phi-4-mini` でモデルをダウンロードし、対話型チャットを起動できます。現行の CLI ではサーバー推論に `foundry model load` を使用します。`foundry model run` コマンドはありません。OpenAI SDK にエイリアスを渡す代わりに、公開 API URL と、バージョンの接尾辞を含む読み込み済みモデルの完全な ID をコピーします。

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

エンドポイントにはループバックの HTTP を使用する必要があります。ローカルリクエストにはダミーの SDK キーを使用します。クラウドの資格情報を送信したり、通知せずクラウドへ切り替えたりすることはありません。ローカルモデルの推論には Azure サブスクリプションは不要です。

`/image` や画像認識ノートブックを使用する場合は、まず `foundry model info qwen3.5-9b` を確認します。カタログで画像入力に対応しており、使用するハードウェアがモデルを読み込める場合は、`foundry model load qwen3.5-9b` を実行して `FOUNDRY_LOCAL_VISION_MODEL` に読み込み済みモデルの完全な ID を設定します。この変数を設定しないと、画像リクエストは構成エラーになります。テキスト専用の Phi モデルは画像認識の代わりにはなりません。

### ハードウェア

サポート対象の Windows x64 または Arm64 デバイス、もしくは Apple Silicon 搭載の macOS デバイスを使用します。互換性のある CPU 向けバリアントには専用の GPU や NPU は不要です。詳細は [Foundry Local の前提条件](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites)を参照してください。

このワークショップでは、**16 GB のシステム RAM** と、選択したモデルとランタイムに十分なディスク空き容量を確保してください。これはサンプル向けの推奨値であり、メーカーが認定した最小要件ではありません。確認したカタログでは、Phi-4-mini の CPU 向けダウンロードが約 4.8 GB、Qwen3.5-9B の CUDA 向けダウンロードが約 7 GB です。テキストのみの小規模な動作確認には、GPU ドライバーに依存しない約 822 MB の `qwen2.5-0.5b-instruct-generic-cpu:4` バリアントを使用できます。これは Phi の代替モデルでも、同等の推論品質を持つモデルでもありません。ダウンロードサイズは RAM や VRAM の最大使用量とは異なります。コンテキスト長、画像入力、実行プロバイダーによって追加のメモリが必要です。公式ページには、どのモデルにも一律に適用できる最小要件は示されていません。`foundry model info <alias>` を確認し、対象ハードウェアで読み込みを検証してください。

検証機では Qwen3.5-9B の CUDA バリアントを読み込めましたが、推論は cuDNN Flash Attention エラーで失敗しました。約 1 GB の小型代替モデル `qwen3.5-0.8b-generic-cpu:3` はテキストを返しましたが、インライン画像データを渡した場合も、拡張機能から画像 URL を渡した場合も、画像が指定されていないと応答しました。インストール済みの Foundry Local ランタイムでは、どちらの画像認識方法も検証を通過しませんでした。対象ランタイムでローカルの画像認識を検証するまでは、画像認識の手順に動作確認済みの画像入力対応クラウドデプロイを使用してください。モデルを正常に読み込めたり HTTP 200 の応答が得られたりしても、画像を認識できた証拠にはなりません。

## Python ノートブックを実行する

リポジトリのルートで Python 3.12 以降の仮想環境を作成し、バージョンが固定された推論用の依存関係をインストールします。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

macOS または Linux では `source .venv/bin/activate` で仮想環境を有効にします。ノートブックサーバーを起動する前にプロバイダー用の変数を設定します。このチェックアウト内のノートブックを開き、この環境のカーネルを選択します。移行済みの各ノートブックは、現在の作業ディレクトリを起点に [foundry_client.py](../../../code/foundry_client.py) を探します。作業ディレクトリはチェックアウト内に置く必要があります。セルは順番に実行します。必要に応じて、ノートブックのセットアップセルが追加のバージョン固定パッケージをインストールします。

生成されたコードは実行前に確認してください。特に、画像認識デモの `exec` セルはサンドボックスで隔離されていません。

リポジトリのルートからファクトリーと RAG のオフライン回帰チェックを実行するには、次のコマンドを使います。

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

これらのチェックでは、クラウド推論と検索にモックを使用します。実際のデプロイやインデックスを使った手順の確認は別途必要です。

## Codespaces と継続的インテグレーション

リポジトリの devcontainer には Python が含まれますが、拡張機能開発に必要なツールがすべて揃っているわけではありません。TypeScript サンプルでは、まず開発環境に Node.js 22 LTS と Azure CLI をインストールします。Codespaces 内で `az login` を使ってサインインし、同じ機密情報を含まないエンドポイント変数とデプロイ変数を設定します。クラウド推論には Azure の料金がかかります。Codespaces ではモデル推論が無料になるわけではありません。

Foundry Local は、ブラウザーを開いているコンピューターではなく、拡張機能またはノートブックカーネルをホストしているマシンで動作します。Codespace の `localhost` に、手元のノート PC で動くモデルを指定しないでください。デバイス上で実行する場合は、サポート対象のローカル OS を使用します。

サンプルのワークフローにモデルのシークレットは不要です。クラウドテストを無人で実行する場合は、適切な RBAC と環境構成を設定したフェデレーション済みワークロード ID を使用してください。個人用アクセストークンは追加しないでください。オフラインテストは、明示的に有効にする課金対象のライブテストと分けてください。

## 公式 API リファレンス

| 項目 | 確認したリファレンス |
|---|---|
| OpenAI SDK の移行、Python と JavaScript のパッケージ | [移行ガイド](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| エンドポイント、バージョン管理、トークンのスコープ、RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi のデプロイ名とリソースレベルの v1 API の利用 | [Azure CLI または Bicep でモデルをデプロイする](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| 現在のクラウドサービスのライフサイクル | [モデル廃止スケジュール](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`、`getBearerTokenProvider`、JavaScript クライアント | [サポートされている言語](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` のインストール、モデルの読み込み、ID、ローカル API | [CLI リファレンス](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python クライアントファクトリーと関連するチェック | [実装](../../../code/foundry_client.py)、[テスト](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->