# AGENTS.md

## プロジェクト概要

PhiCookBookは、MicrosoftのPhiファミリーの小規模言語モデルを扱うための実践例、チュートリアル、ドキュメントを含む包括的なクックブックリポジトリです (SLM)。このリポジトリでは、さまざまなプラットフォームやフレームワークにおける推論、ファインチューニング、量子化、RAGの実装、マルチモーダルアプリケーションなど、さまざまなユースケースを紹介しています。

**主な技術:**
- **言語:** Python、C#/.NET、JavaScript/Node.js
- **フレームワーク:** ONNX Runtime、PyTorch、Transformers、MLX、OpenVINO、Semantic Kernel
- **プラットフォーム:** Microsoft Foundry、Foundry Local、Hugging Face、Ollama
- **モデルの種類:** Phi-3、Phi-3.5、Phi-4 (テキスト、ビジョン、マルチモーダル、推論の各バリアント)

**リポジトリの構成:**
- `/code/` - 動作するコード例とサンプル実装
- `/md/` - 詳細なドキュメント、チュートリアル、手順ガイド  
- `/translations/` - 多言語翻訳 (自動化されたワークフローにより50以上の言語に対応)
- `/.devcontainer/` - 開発コンテナーの構成 (Ollamaを含むPython 3.12)

## 開発環境のセットアップ

### GitHub CodespacesまたはDev Containersの利用 (推奨)

1. GitHub Codespacesで開く (最速):
   - READMEの「GitHub Codespacesで開く」バッジをクリックします
   - コンテナーはPython 3.12とPhi-3を含むOllamaで自動構成されます

2. VS Code Dev Containersで開く：
   - READMEの「Dev Containersで開く」バッジを使用します
   - コンテナーの実行にはホストメモリが最低16GB必要です

### ローカル環境のセットアップ

**前提条件:**
- Python 3.12以降
- .NET 8.0 SDK (Cの# サンプル用)
- Node.js 18以降とnpm (JavaScriptのサンプル用)
- 推奨最小RAM容量：16GB

**インストール:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Pythonのサンプル:**
該当するサンプルディレクトリに移動し、依存関係をインストールします：
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**.NETのサンプル:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**JavaScript/Webのサンプル:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## リポジトリの構成

### コード例 (`/code/`)

- **01.Introduce/** - 基本的な紹介と入門用サンプル
- **03.Finetuning/** および **04.Finetuning/** - さまざまな手法によるファインチューニングの例
- **03.Inference/** - さまざまなハードウェアでの推論例 (AIPC、MLX)
- **06.E2E/** - エンドツーエンドのアプリケーション例
- **07.Lab/** - 実験的な/実装
- **08.RAG/** - 検索拡張生成のサンプル
- **09.UpdateSamples/** - 最新の更新サンプル

### ドキュメント (`/md/`)

- **01.Introduction/** - 入門ガイド、環境のセットアップ、プラットフォームガイド
- **02.Application/** - 種類別に整理されたアプリケーションのサンプル (テキスト、コード、ビジョン、音声など)
- **02.QuickStart/** - Microsoft FoundryとOpenAI SDKのクイックスタートガイド (`GitHubModel_QuickStart.md` GitHub Modelsの提供終了後に移行されました)
- **03.FineTuning/** - ファインチューニングのドキュメントとチュートリアル
- **04.HOL/** - ハンズオンラボ (.NETのサンプルを含む)

### ファイル形式

- **Jupyter Notebook (`.ipynb`)** - READMEで📓が付いている対話型Pythonチュートリアル
- **Pythonスクリプト (`.py`)** - 単独で実行できるPythonのサンプル
- **C# プロジェクト (`.csproj`, `.sln`)** - .NETのアプリケーションとサンプル
- **JavaScript (`.js`, `package.json`)** - WebおよびNode.jsのサンプル
- **Markdown (`.md`)** - ドキュメントとガイド

## サンプルの利用

### Jupyter Notebookの実行

ほとんどのサンプルはJupyter Notebookとして提供されています：
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Pythonスクリプトの実行

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### .NETサンプルの実行

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

または、ソリューション全体をビルドします：
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### JavaScriptの実行/Webのサンプル

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## テスト

このリポジトリには、従来の単体テストを備えたソフトウェアプロジェクトではなく、サンプルコードとチュートリアルが含まれています。通常、次の方法で検証します：

1. <strong>サンプルを実行する</strong> - 各サンプルがエラーなく実行できること
2. <strong>出力を確認する</strong> - モデルの応答が適切であること
3. <strong>チュートリアルに従う</strong> - 手順ガイドが記載どおりに機能すること

**一般的な検証方法:**
- 対象環境でサンプルが実行できることをテストする
- 依存関係が正しくインストールされることを確認する
- モデルがダウンロードされ/正常に読み込まれることを確認する
- 期待される動作がドキュメントと一致することを確認する

## コードスタイルと規約

### 一般的なガイドライン

- サンプルは分かりやすく、十分なコメントを付け、学習に役立つものにしてください
- 各言語固有の規約に従ってください (PythonではPEP 8、C# .NETでは規約)
- サンプルはPhiモデルの特定の機能を実演することに焦点を絞ってください
- 重要な概念やモデル固有のパラメーターを説明するコメントを含めてください

### ドキュメントの基準

**URLの形式:**
- 次を使用してください： `[text](../../url)` 余分なスペースを含まない形式
- 相対リンク：次を使用します： `./` 現在のディレクトリには `../` 親ディレクトリには
- URLに国別ロケールを含めないでください (次を避けてください： `/en-us/`, `/en/`)

**画像:**
- 画像はすべて次に保存してください： `/imgs/` ディレクトリ
- 英字、数字、ハイフンを使った分かりやすい名前を付けてください
- 例： `phi-3-architecture.png`

**Markdownファイル:**
- 実際に動作するサンプルを次で参照してください： `/code/` ディレクトリ
- コードの変更に合わせてドキュメントを更新してください
- READMEではJupyter Notebookへのリンクに📓絵文字を付けてください

### ファイルの整理

- コード例は次に配置します： `/code/` トピック別に整理/機能
- ドキュメントは次に配置します： `/md/` 該当する場合、コードの構成に合わせます
- 関連ファイルは (ノートブック、スクリプト、構成ファイル) サブディレクトリにまとめてください

## プルリクエストのガイドライン

### 提出前の確認事項

1. <strong>リポジトリをフォークする</strong> 自分のアカウントに
2. **種類ごとにPRを分ける:**
   - バグ修正は1つのPRにまとめる
   - ドキュメントの更新は別のPRにする
   - 新しいサンプルは個別のPRにする
   - 誤字の修正はまとめてもかまいません

3. **マージの競合に対処する:**
   - 変更を加える前にローカルの `main` ブランチを更新する
   - 上流リポジトリとこまめに同期する

4. **翻訳PR:**
   - フォルダー内のすべてのファイルを翻訳に含める必要があります
   - 原文と一貫した構成を維持してください

### 必須チェック

PRでは、検証のためのGitHubワークフローが自動的に実行されます：

1. <strong>相対パスの検証</strong> - すべての内部リンクが機能すること
   - リンクをローカルでテストしてください：VS CodeでCtrlキーを押しながらクリック
   - VS Codeのパス候補を使用してください (`./` または `../`)

2. **URLのロケールチェック** - Web URLに国別ロケールを含めないこと
   - 次を削除してください： `/en-us/`, `/en/`、およびその他の言語コード
   - 汎用的な国際URLを使用してください

3. <strong>リンク切れのチェック</strong> - すべてのURLがステータスコード200を返すこと
   - 提出前にリンクにアクセスできることを確認してください
   - 注：一部の失敗はネットワーク制限が原因の場合があります

### PRタイトルの形式

```
[component] Brief description
```

例：
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## よくある開発パターン

### Phiモデルの利用

**モデルの読み込み:**
- サンプルでは、Transformers、ONNX Runtime、MLX、OpenVINOなど、さまざまなフレームワークを使用します
- モデルは通常、Hugging FaceまたはAzureからダウンロードするか、Foundry Localでローカル実行します
- モデルがお使いのハードウェアと互換性があることを確認してください (CPU、GPU、NPU)

**推論のパターン:**
- テキスト生成：ほとんどのサンプルでは、chat/instructバリアントを使用します
- ビジョン：画像理解にはPhi-3-visionとPhi-4-multimodalを使用します
- 音声：Phi-4-multimodalは音声入力に対応しています
- 推論：高度な推論タスクにはPhi-4-reasoningバリアントを使用します

### プラットフォーム固有の注意事項

**Microsoft Foundry:**
- AzureサブスクリプションとAPIキーが必要です
- こちらを参照してください： `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (提供終了):**
- GitHub Modelsは2026年7月30日に、 `azure-ai-inference` ベータSDKは2026年8月26日に提供終了しました。これらを使用する新しいサンプルは追加しないでください
- 代わりに次を使用してください： `openai` Microsoft FoundryのSDK (`https://<resource>.openai.azure.com/openai/v1/`) またはFoundry Localのエンドポイント
- こちらを参照してください： `/md/02.QuickStart/GitHubModel_QuickStart.md`

**ローカル推論:**
- ONNX Runtime：クロスプラットフォーム対応の最適化された推論
- Ollama：手軽なローカルモデル管理 (開発コンテナーで事前構成済み)
- Apple MLX：Apple Silicon向けに最適化

## トラブルシューティング

### よくある問題

**メモリの問題:**
- Phiモデルは大量のRAMを必要とします (特にビジョン/マルチモーダルのバリアントでは)
- リソースが限られた環境では量子化モデルを使用してください
- こちらを参照してください： `/md/01.Introduction/04/QuantifyingPhi.md`

**依存関係の競合:**
- Pythonのサンプルでは、特定のバージョン要件がある場合があります
- サンプルごとに仮想環境を使用してください
- 各サンプルの `requirements.txt` ファイルを確認してください

**モデルのダウンロード失敗:**
- 接続が遅いと、大きなモデルのダウンロードがタイムアウトすることがあります
- クラウド環境の利用を検討してください (Codespaces、Azure)
- Hugging Faceのキャッシュを確認してください： `~/.cache/huggingface/`

**..NETプロジェクトの問題:**
- .NET 8.0 SDKがインストールされていることを確認してください
- ビルドする前に次を使用してください： `dotnet restore` ビルド前に
- 一部のプロジェクトにはCUDA固有の構成があります (Debug_Cuda)

**JavaScript/Webのサンプル:**
- 互換性のためNode.js 18以降を使用してください
- 問題が解決しない場合は `node_modules` をクリアして再インストールしてください
- WebGPUの互換性に関する問題がないか、ブラウザーのコンソールを確認してください

### サポートを受ける

- **Discord:** Microsoft Foundry Community Discordに参加する
- **GitHub Issues:** リポジトリでバグや問題を報告する
- **GitHub Discussions:** 質問したり知識を共有したりする

## 補足情報

### 責任あるAI

Phiモデルを使用する際は、Microsoftの責任あるAIの原則に従ってください：
- 公平性、信頼性、安全性
- プライバシーとセキュリティ  
- 包括性、透明性、説明責任
- 本番アプリケーションではAzure AI Content Safetyを使用してください
- こちらを参照してください： `/md/01.Introduction/01/01.AISafety.md`

### 翻訳

- 自動化されたGitHub Actionにより50以上の言語に対応
- 翻訳は次にあります： `/translations/` ディレクトリ
- co-op-translatorワークフローで管理されています
- 翻訳済みファイルを手動で編集しないでください (自動生成)

### コントリビューション

- 次のガイドラインに従ってください： `CONTRIBUTING.md`
- Contributor License Agreementに同意する (CLA)
- Microsoft Open Source Code of Conductを遵守する
- セキュリティ情報や認証情報をコミットに含めないでください

### 多言語サポート

このリポジトリには、複数の言語による次のサンプルがあります：
- **Python** - ML/AIワークフロー、Jupyter Notebook、ファインチューニング
- **C#/.NET** - エンタープライズアプリケーション、ONNX Runtimeとの統合
- **JavaScript** - WebベースのAI、WebGPUを使用したブラウザー内推論

ユースケースとデプロイ先に最適な言語を選択してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->