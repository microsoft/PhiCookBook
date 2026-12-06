# Phi-4-mini-reasoningによる演繹推論とアブダクション推論の評価

セットアップコマンドを実行する前に、[reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) と [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) をダウンロードし、両方をノートブックと同じフォルダーに保存してください。 このフォルダーをノートブックのカーネルの作業ディレクトリとして使用してください。

このサンプルは、Phi-4-mini-reasoningが数学ではなく**論理**推論をどの程度うまく処理できるかを測定し、*どこで*失敗するかを調べる方法を示します。合成された事実とルールから構築された小規模なオープンベンチマークを2つ使用します。

| タスク | 質問 | データセット |
|---|---|---|
| **演繹** | 事実とルールが与えられたとき、命題は真か偽か？ | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus)、深さ 2-5（MIT） |
| **アブダクション** | 事実とルール、そこから導かれない観察が与えられたとき、それを説明する欠けた事実は何か？ | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules)、*Simple* 分割（MIT） |

評価コードは任意の**OpenAI互換エンドポイント**と通信するため、[Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)、Ollama、vLLM、または Microsoft Foundry デプロイメントで変更せずに実行できます。

## ファイル

| ファイル | 役割 |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 手順に沿った説明: エンドポイントの選択、データの読み込み、実行、精度の内訳とエラーの確認（80項目、GPU 1基で数分） |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | データの読み込み、プロンプト、回答の解析、採点、エラー分類。大規模な実行用のコマンドラインツールも提供 |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## クイックスタート

クイックスタートは、`reasoning_eval.py` と `requirements.txt` が含まれる正規のソースフォルダー `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval` から実行してください。翻訳されたノートブックを開く場合は、共有ヘルパーをインポートするセルを実行する前に、カーネルの作業ディレクトリを同じ正規フォルダーに設定してください。

独立した CLI コマンドは、元のレッスンディレクトリ [LogicalReasoningEval](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/) から実行してください。

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Foundry Local または Ollama についてはノートブックの最初のセルを参照してください。テストファイルは上記のソースから一度ダウンロードされ、`./data` にキャッシュされます。固定シードでサンプルを抽出するため、すべてのモデルが同じ項目を評価します。

## 結果

完全な実行: 演繹項目 200件（深さごとに 50件、真偽を均等に配分）とアブダクション項目 200件（Animal 100件、Person 100件）を、A100 1基上で vLLM を使って提供しました。

* **Phi-4-mini-reasoning**: モデルカードのサンプリング設定（temperature 0.8、top-p 0.95）、`max_tokens` 12288、3回の実行における平均 ± 標準偏差。
* **Phi-4-mini-instruct**: 同じプロンプト、貪欲デコーディング、`max_tokens` 4096、1回の実行。非推論ベースラインとして含めています。

| 区分 | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **アブダクション（全体）** | 200 | **88.2 ± 3.3** | 64.0 |
| アブダクション / Animal | 100 | 87.3 ± 7.2 | 66.0 |
| アブダクション / Person | 100 | 89.0 ± 1.7 | 62.0 |
| **演繹（全体）** | 200 | 74.0 ± 2.8 | **78.5** |
| 演繹 / 深さ 2 | 50 | 82.0 ± 2.0 | 80.0 |
| 演繹 / 深さ 3 | 50 | 78.0 ± 6.0 | 74.0 |
| 演繹 / 深さ 4 | 50 | 66.0 ± 4.0 | 84.0 |
| 演繹 / 深さ 5 | 50 | 70.0 ± 4.0 | 76.0 |
| 演繹 / **否定を含む**ルール | 93 | **56.3 ± 3.8** | 64.5 |
| 演繹 / 否定を含まないルール | 107 | 89.4 ± 1.9 | 90.7 |

サンプルは小規模なため（深さごとに n = 50）、数ポイントの差はノイズと考えてください。

### 数値が示すこと

1. **アブダクションでは推論モデルが明確に役立ちます**（+24ポイント）。指示モデルの主な失敗は間違った推測ではありません。200件中 52件で `None` と回答し、観察はすでに導かれると主張してタスクの前提を拒否します。Phi-4-mini-reasoning はこのような回答をほとんどしません。
2. **否定は演繹の弱点です。** 否定がなければ、両モデルとも 90% 近くになります。閉世界仮定（*導出できない*は*偽*を意味する）で読む必要のある `If someone is not big then they are poor` のようなルールでは、Phi-4-mini-reasoning は偶然に近い 56% まで低下します。推論の記録には、1つの連鎖の中で閉世界と開世界の読み方を混同する様子（「猫は強くないかもしれない」）が見られます。
3. **より長く考えることは警告の兆候です。** 3回の実行において、演繹項目の*誤答*の生成長の中央値は正答の 2.6×（3,912 対 1,516 トークン）、アブダクション項目では 4.2×（7,076 対 1,667）です。トークン予算は低コストの信頼度指標です。長い推論記録は再確認や再試行に値します。
4. **12k トークンでは途中切れはまれです**（実行ごとに 400件中 4-8件）。より小さな `max_tokens` の予算では実際のエラー原因になるため、モデルを疑う前に `finish_reason` を確認してください。`max_tokens` で切れた応答は、最終回答行がすでに書かれている場合にのみ集計されます。
5. **防御的に解析してください。** 応答の 2-5% では、Phi-4-mini-reasoning が不正な形式のタグ（例: `</roll`）で推論を閉じた後、通常の `Final answer:` 行を出力します。パーサーは正しい形式の `</think>` に依存せず最後の回答行を読み取り、サーバーが開始 `<think>` タグを返すかどうかにかかわらず動作します。

## エラーの種類

`reasoning_eval.py` はすべての誤答にラベルを付けるため、400件の推論記録を読む代わりに失敗の種類を数えられます。

| タスク | エラーの種類 | 意味 |
|---|---|---|
| 演繹 | `false_positive` / `false_negative` | 偽の命題に真、または真の命題に偽と回答した |
| アブダクション | `wrong_attribute` | 対象は正しいが属性が誤っている |
| アブダクション | `wrong_entity` | 別の対象に関する事実 |
| アブダクション | `restated_known_fact` | コンテキストにすでにある事実で観察を「説明」した |
| アブダクション | `denied_missing_fact` | 観察はすでに導かれると主張し、「None」と回答した |
| 両方 | `truncated` / `no_answer` | `max_tokens` で停止した、または解析可能な最終行がない |

## サンプルの応用

* **別のモデル**: `MODEL`（または `--model`）を変更します。Phi-4-reasoning、Phi-4-reasoning-plus、ファインチューニング済みチェックポイントは、OpenAI互換 API で提供されていれば動作します。
* **独自のデータ**: `Example` オブジェクト（`context`、`question`、`answer`）を返すローダーを作成します。プロンプト、パーサー、レポートはそのまま使用できます。
* **大規模な実行**: `per_depth` / `per_domain` を増やします。各 PARARULE-Plus の深さには約 2,700件のテスト項目、各 AbductionRules ドメインには約 600件のコンテキストがあります。

## 制限事項

* 合成されたルールベースのデータで確認できるのはルールへの追従であり、世界知識ではありません。スコアを一般的な推論能力と解釈しないでください。
* アブダクションの採点は正規化後の完全一致です。*Simple* 分割では観察ごとに有効な説明が1つなので公平に評価できますが、交絡のある分割では予測された事実が実際に観察を含意するかを検証するチェッカーが必要です。
* 上記の結果は1つのプロンプトテンプレートによるものです。プロンプトの表現、特に閉世界仮定の説明方法は両モデルに影響します。

## 参考資料

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Phi-4-mini-reasoning モデルカード](https://huggingface.co/microsoft/Phi-4-mini-reasoning)と[技術レポート](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->