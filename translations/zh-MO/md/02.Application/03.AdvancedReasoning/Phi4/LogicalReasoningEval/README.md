# 用 Phi-4-mini-reasoning 評估演繹推理和溯因推理

執行設定命令前，請下載 [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) 和 [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt)，並將兩個檔案儲存在筆記本所在的同一個資料夾中。 請將該資料夾用作筆記本核心的工作目錄。

此範例評估 Phi-4-mini-reasoning 處理 **邏輯** 推理（而非數學）的能力，並示範如何找出它失敗的 *位置*。範例使用兩個由合成事實和規則組成的小型開放基準：

| 任務 | 問題 | 資料集 |
|---|---|---|
| **演繹式** | 給定事實與規則，某陳述是真還是假？ | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus)，深度 2-5 (MIT) |
| **溯因式** | 給定事實、規則與一個不成立的觀察，哪個缺失的單一事實可解釋它？ | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules)，*簡單*分割 (MIT) |

評估程式碼可連接任何 **OpenAI 相容端點**，因此可不變更程序分別針對 [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)、Ollama、vLLM 或 Microsoft Foundry 部署執行。

## 檔案

| 檔案 | 功能 |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 逐步解說：選端點，載入資料，執行，查看正確率明細和錯誤 (80 項目，單 GPU 數分鐘) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | 資料載入、提示語、答案解析、評分及錯誤分類。也有命令列工具供大型執行用。 |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## 快速入門

請在原始程式碼目錄 `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval` 執行快速入門的步驟，該目錄包含 `reasoning_eval.py` 和 `requirements.txt`。若使用翻譯版 Notebook，請先將核心（kernel）的工作目錄設為同一個目錄，再執行匯入共用輔助模組的儲存格。

請從原始課程目錄 [LogicalReasoningEval](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/) 執行獨立的 CLI 命令。

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

關於 Foundry Local 或 Ollama，請見筆記本首格。測試檔案自以上來源下載並快取於 `./data`。抽樣以固定種子，確保各模型均見同一項目。

## 結果

完整執行：200 演繹項目（每深度 50，真偽平衡）與 200 溯因項目（100 動物，100 人物），由 vLLM 於單 A100 提供服務。

* **Phi-4-mini-reasoning**：取樣設定見模型卡（溫度 0.8，top-p 0.95），`max_tokens` 12288，平均 ± 標準差於 3 執行。
* **Phi-4-mini-instruct**：相同提示語，貪婪解碼，`max_tokens` 4096，1 執行，作為非推理基線。

| 分片 | 數量 | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **溯因（全）** | 200 | **88.2 ± 3.3** | 64.0 |
| 溯因 / 動物 | 100 | 87.3 ± 7.2 | 66.0 |
| 溯因 / 人物 | 100 | 89.0 ± 1.7 | 62.0 |
| **演繹（全）** | 200 | 74.0 ± 2.8 | **78.5** |
| 演繹 / 深度 2 | 50 | 82.0 ± 2.0 | 80.0 |
| 演繹 / 深度 3 | 50 | 78.0 ± 6.0 | 74.0 |
| 演繹 / 深度 4 | 50 | 66.0 ± 4.0 | 84.0 |
| 演繹 / 深度 5 | 50 | 70.0 ± 4.0 | 76.0 |
| 演繹 / 含 **否定** 規則 | 93 | **56.3 ± 3.8** | 64.5 |
| 演繹 / 不含否定規則 | 107 | 89.4 ± 1.9 | 90.7 |

此為小型樣本（每深度 n = 50），差異數點內視為噪音。

### 數字說明

1. **溯因推理模型明顯有用**（進步 +24 點）。指令模型主要失敗非錯誤猜測。它會在 52 分之 200 情況答以 `None`，堅稱觀察已成立而拒絕任務前提。Phi-4-mini-reasoning 幾乎不會這樣。
2. **否定是演繹弱點。**無否定時雙模型約近 90%。應用如 `If someone is not big then they are poor` 規則，須根據封閉世界假設解讀（*不可導出*即 *假*），Phi-4-mini-reasoning 正確率降至 56%，接近機率。追蹤紀錄顯示其在單鏈中混用封閉與開放世界解讀（例如「貓可能不強大」）。
3. **思考越多是警訊。**三次執行中，推演項目中 *錯答*中位完成長度為正確答案的 2.6×（3,912 對 1,516 代幣），溯因為 4.2×（7,076 對 1,667）。代幣預算是簡易信心訊號：長追蹤值得二次檢查或重試。
4. **截斷在 12k 代幣時罕見**（每執行 4-8 之 400）。縮小預算 `max_tokens` 後成主要錯誤源，執行前務必檢查 `finish_reason`。截斷在 `max_tokens` 僅計入先寫完最終答案行者。
5. **防禦式解析。**約 2-5% 答案中，Phi-4-mini-reasoning 用格式錯誤標籤關閉推理（如 `</roll`），後續給出正常 `Final answer:` 行。解析器讀最後答行，不依賴格式正確的 `</think>`，無論伺服器是否回傳起始 `<think>` 標籤均有效。

## 錯誤類型

`reasoning_eval.py` 用以標記每錯答，可統計失敗型態而不必讀 400 追蹤：

| 任務 | 錯誤類型 | 意義 |
|---|---|---|
| 演繹式 | `false_positive` / `false_negative` | 錯誤將假語句答為真，或真語句答為假 |
| 溯因式 | `wrong_attribute` | 正確實體、錯誤屬性 |
| 溯因式 | `wrong_entity` | 關於不同實體的事實 |
| 溯因式 | `restated_known_fact` | 用上下文已有事實「解釋」該觀察 |
| 溯因式 | `denied_missing_fact` | 答「無」，稱觀察已成立 |
| 兩者皆有 | `truncated` / `no_answer` | 在 `max_tokens` 停止，或無可解析最終行 |

## 範例調整

* **其他模型**：變更 `MODEL`（或 `--model`）。只要在 OpenAI 相容 API 後端服務，Phi-4-reasoning、Phi-4-reasoning-plus 與微調檢查點均適用。
* **自訂資料**：撰寫回傳 `Example` 物件的載入器（`context`、`question`、`answer`）。提示語、解析器與報告維持不變。
* **更大規模執行**：提高 `per_depth` / `per_domain`。每 PARARULE-Plus 深度約有 2,700 測試項目，每 AbductionRules 領域約 600 個上下文。

## 限制

* 合成規則型資料檢驗規則遵守，不代表世界知識。分數非通用推理能力指標。
* 溯因計分以正規化後精確比對。*簡單*分割每觀察只有一正確解釋，公平；混淆分割需檢查器確認預測事實實際包含該觀察。
* 上述結果基於單一提示模板。提示文字影響兩模型，尤其是封閉世界假設說明方式。

## 參考

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Phi-4-mini-reasoning 模型卡](https://huggingface.co/microsoft/Phi-4-mini-reasoning) 與 [技術報告](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->