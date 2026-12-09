# Visual Studio Code 用の Phi コーディングアシスタント

テキストやグラフ画像からコードを生成する Copilot Chat のチャット参加機能を作成します。既定のプロバイダーは Microsoft Foundry Models です。デバイス上で実行する場合は Microsoft Foundry Local を選べます。

このサンプルでは、2026 年 7 月に提供を終了した GitHub Models を以前使用していました。

## 前提条件

Node.js 22 LTS、npm、Visual Studio Code 1.102 以降をインストールし、GitHub Copilot Chat へのアクセスを用意します。バージョンを固定した SDK は、拡張機能ホストを含めて Node.js 22 を必要とします。`/help` コマンドは Copilot モデルを使い、`/gen` と `/image` は選択した Foundry プロバイダーを使います。

クラウドで推論するには、Azure サブスクリプション、Foundry のリソースとプロジェクト、互換性のあるテキストモデルと画像モデルのデプロイ、Azure CLI、リソース上の **Cognitive Services OpenAI User** 権限が必要です。デプロイ、RBAC、Entra ID 認証、対応モデル、ローカルへのインストール、ハードウェア、Codespaces の手順は [共通の Foundry セットアップ](../../../../README-foundry.md)を参照します。

## 設定と実行

1. ターミナルでチェックアウトしたリポジトリ内のこのフォルダーを開きます。

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. `.env` にリソースのエンドポイントとデプロイ名を設定します。`MODEL_PROVIDER=foundry` と `FOUNDRY_AUTH=entra` はそのままにします。この環境で `az login` を使ってサインインします。デバッガーは `.env` を読み込みます。キーを VS Code の設定に保存しません。v1 エンドポイントに日付付きの API バージョン設定は不要です。
3. VS Code でこのフォルダーを開きます。`npm run compile` を実行してから **F5** を押すと、Extension Development Host が起動します。
4. 新しいウィンドウで Copilot Chat を開き、`@phicoding /help`、`@phicoding /gen Write a Python sorting function`、`@phicoding /image https://YOUR-HOST/chart.png` を試します。機密情報を含まないサンプルデータの PNG または JPG にアクセスできる URL を使ってください。

キーでの認証が必要な場合に限り、Git の除外対象となっている `.env` に `FOUNDRY_AUTH=api-key` と `FOUNDRY_API_KEY` を明示的に設定します。このファイルをコミットしないでください。

## Foundry Local を使う

[ローカルセットアップ](../../../../README-foundry.md#ローカル推論を設定する)の説明に従って CLI をインストールし、カタログを確認します。`foundry server start`、`foundry model load phi-4-mini`、`foundry server status`、`foundry model list --loaded --verbose` を実行します。`.env` を更新します。

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

CLI の出力を使って `PORT` とモデル ID を置き換え、Extension Development Host を再起動します。Phi-4-mini はテキスト専用です。`/image` を使うには、利用できる場合は `qwen3.5-9b` など、`foundry model info` の出力で画像対応を確認できるモデルを読み込み、`FOUNDRY_LOCAL_VISION_MODEL` にその完全な ID を設定します。これを設定しないと、画像をテキストモデルやクラウドに送ることなく、コマンドが設定不足のエラーを返します。

## サンプルを確認する

```powershell
npm run test:unit
npm run lint
npm run package
```

単体テストでは、モックのローカル HTTP エンドポイントとモックの VS Code API を使ってファクトリと 3 つのコマンドハンドラーを検証します。実際のモデル推論や Copilot セッションはテストの対象外です。構成したデプロイとローカルモデルで上記の 3 つのコマンドを手動で試し、生成された出力を確認してください。`/gen` と `/image` はコードを返します。生成された関数は実行しません。

[スクリーンショットが必要: Entra 認証を使った Foundry 設定と /gen の出力。]

[スクリーンショットが必要: Foundry Local の画像対応モデル設定と /image の出力。]

## 実装と参考資料

コマンドとプロンプトは [extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) にあります。[modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) はプロバイダーの選択、認証情報、モデル名を一元管理します。旧トークン設定は削除されました。

[OpenAI SDK 移行ガイド](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)、[v1 認証リファレンス](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)、[Foundry Local CLI リファレンス](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)、[VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat)を参照してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->