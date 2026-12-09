# Phi と Microsoft Foundry で Visual Studio Code Copilot Chat エージェントを作る

自然言語のプロンプトやグラフ画像からコードを生成するチャット参加機能 `@phicoding` で Copilot Chat を拡張します。クラウド推論には Microsoft Foundry Models を、デバイス上の推論には Microsoft Foundry Local を使います。

このサンプルは、2026 年 7 月に提供が終了した GitHub Models を以前使用していました。

## コマンドを確認する

| コマンド | 動作 |
|---|---|
| `@phicoding /help` | VS Code の Copilot 言語モデル API を介してアシスタントを紹介します。Copilot へのアクセスが必要です。 |
| `@phicoding /gen <prompt>` | 設定済みのテキストモデルでコードを生成します。 |
| `@phicoding /image <url>` | 画像対応モデルと PNG または JPG の URL から、グラフを再現するコードを生成します。 |

チャット参加機能の登録、プロンプト、生成パラメーターは引き続き [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) にあります。これらのコマンドは生成されたテキストを返します。ツールの呼び出しは実行しません。生成されたコードは実行前に確認してください。

## モデルのセットアップ

[Foundry のセットアップと対応モデル](../../../../code/README-foundry.md)を参照します。クラウドでは Azure サブスクリプション、Foundry のリソースとプロジェクト、互換性のあるテキストモデルと画像モデルのデプロイ、および OpenAI v1 エンドポイントを使うためのリソース上の **Cognitive Services OpenAI User** 権限が必要です。`az login` でサインインします。Entra ID が既定です。必要な場合は API キーを明示的に使えます。

旧 `Phi-3.5-mini-instruct` モデルには `Phi-4-mini-instruct` などのテキストモデルのデプロイを割り当てます。旧 `Phi-3.5-vision-instruct` には `Phi-4-multimodal-instruct` などの画像対応モデルのデプロイを割り当てます。選択したデプロイのリージョンでの可用性と v1 エンドポイントのサポートを確認してください。設定に指定するのはデプロイ名です。プロバイダープレフィックス付きのモデル ID は使いません。

ローカルでは Foundry Local をインストールし、カタログを確認してください。テキストにはまず `foundry model load phi-4-mini` を使います。画像には、利用できる場合は `qwen3.5-9b` など、画像への対応が明示されたモデルを選びます。ハードウェアとダウンロードの要件は共通セットアップを参照し、`/image` をテキスト専用モデルで代用しないでください。

## 拡張機能を実行する

1. このリポジトリをクローンし、Visual Studio Code で [拡張機能のフォルダー](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/)を開きます。
2. Node.js 22 LTS と npm をインストールします。拡張機能のフォルダーで `npm ci` を実行します。
3. `.env.sample` を `.env` にコピーします。`FOUNDRY_ENDPOINT`、`FOUNDRY_MODEL_DEPLOYMENT`、`FOUNDRY_VISION_DEPLOYMENT` を設定するか、`MODEL_PROVIDER=foundry-local` を選ぶ場合はローカルエンドポイントと読み込まれた各モデルの完全な ID を設定します。
4. `npm run compile` を実行してから **F5** キーを押します。拡張機能開発ホストで Copilot Chat を開き、上記の 3 つのコマンドを試します。

詳しい構成と検証手順は [サンプルの README](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md)を参照してください。デバッガーは Git の除外対象となっている `.env` を読み込みます。シークレットは VS Code の設定に保存しません。

## クライアントの仕組み

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) はプロバイダーを作成する共通ファクトリです。クラウド推論では OpenAI SDK と `DefaultAzureCredential` を使い、プロバイダーがトークンを更新します。ローカル推論ではループバック上の OpenAI 互換エンドポイントを使い、クラウドの認証情報は使用しません。ファクトリは必須設定がない場合にエラーを返し、プロバイダー間を自動で切り替えることはありません。

クラウドの v1 エンドポイントは `/openai/v1/` で終わるため、日付付きの `api-version` パラメーターは不要です。[公式の移行ガイド](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)と [v1 認証のリファレンス](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)を参照してください。

関連する Python のデモを試すこともできます。

- [プロンプトからコードを生成する](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb)。
- [グラフ画像からコードを生成する](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb)。

## スクリーンショットと参考資料

以前のプロバイダーのスクリーンショットは現在のセットアップと一致しないため、省略しています。

[スクリーンショットが必要: Foundry のデプロイエンドポイントと Entra 認証を使う拡張機能の設定。]

[スクリーンショットが必要: 拡張機能開発ホストでの @phicoding /help と /gen。]

[スクリーンショットが必要: 画像対応の Foundry Local モデルを使う @phicoding /image。]

- [Foundry Local CLI リファレンス](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)。
- [VS Code 拡張機能を作成する](https://code.visualstudio.com/api/get-started/your-first-extension)。
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat)。


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->