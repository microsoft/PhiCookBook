# 使用 Phi-4-mini-reasoning 評估演繹與溯因推理

執行設定命令之前，請下載 [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) 和 [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt)，並將這兩個檔案儲存在筆記本所在的同一個資料夾中。 請將該資料夾用作筆記本核心的工作目錄。

此範例測量 Phi-4-mini-reasoning 處理 **邏輯**推理（非數學）的能力，並展示如何找出 *錯誤的位置*。它使用兩個由合成事實與規則構成的小型公開基準：

| 任務 | 問題 | 資料集 |
|---|---|---|
| **演繹式** | 根據給定的事實與規則，陳述是真還是假？ | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus)，深度 2-5（MIT） |
| **溯因式** | 根據給定的事實、規則及不符的觀察，哪個單一缺失事實能解釋該現象？ | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules)，*簡單*分割（MIT） |

評估程式碼可與任何 **OpenAI 相容端點**通訊，因此可不變更地用於 [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)、Ollama、vLLM 或 Microsoft Foundry 部署環境。

## 檔案

| 檔案 | 功能說明 |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 逐步導覽：選擇端點、載入資料、執行、檢視準確度細節與錯誤（80 項目，單 GPU 執行幾分鐘） |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | 資料載入、提示生成、答案解析、評分及錯誤分類。亦提供命令列工具以執行大規模測試 |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## 快速開始

請在來源目錄 `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval` 依照快速入門步驟操作，該目錄包含 `reasoning_eval.py` 和 `requirements.txt`。如果使用翻譯版 Notebook，請先將核心（kernel）的工作目錄設為相同的來源目錄，再執行會匯入共用輔助模組的儲存格。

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

關於 Foundry Local 或 Ollama，請參見筆記本首格。測試檔案從上述來源下載一次並快取於 `./data`。採用固定隨機種子抽樣，因此每個模型看到的項目相同。

## 結果

完整測試：200 演繹題目（每層深度50題，真假均衡）及 200 逆推題目（100 動物，100 人物），使用 vLLM 在一個 A100 上呈現。

* **Phi-4-mini-reasoning**：模型卡中的採樣設定（溫度 0.8、top-p 0.95），`max_tokens` 12288，3 次運行的平均值 ± 標準差。
* **Phi-4-mini-instruct**：相同提示，貪婪解碼，`max_tokens` 4096，1 次執行，作為非推理基準。

| 分片 | 數量 | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **溯因式（全部）** | 200 | **88.2 ± 3.3** | 64.0 |
| 溯因式 / 動物 | 100 | 87.3 ± 7.2 | 66.0 |
| 溯因式 / 人物 | 100 | 89.0 ± 1.7 | 62.0 |
| **演繹式（全部）** | 200 | 74.0 ± 2.8 | **78.5** |
| 演繹式 / 深度 2 | 50 | 82.0 ± 2.0 | 80.0 |
| 演繹式 / 深度 3 | 50 | 78.0 ± 6.0 | 74.0 |
| 演繹式 / 深度 4 | 50 | 66.0 ± 4.0 | 84.0 |
| 演繹式 / 深度 5 | 50 | 70.0 ± 4.0 | 76.0 |
| 演繹式 / 帶有 **否定** 的規則 | 93 | **56.3 ± 3.8** | 64.5 |
| 演繹式 / 不帶否定的規則 | 107 | 89.4 ± 1.9 | 90.7 |

這些是小樣本（每個深度 n = 50），少量差異請視為雜訊。

### 數據所示解讀

1. **逆推是推理模型真正有所助益的地方**（+24 分）。指令模型的主要失誤並非猜錯。在 52 / 200 的案例中，它回答 `None`，堅稱觀察已經成立，拒絕任務前提。Phi-4-mini-reasoning 幾乎不會這樣做。
2. **否定是推理的弱點。**沒有否定，兩個模型的表現都接近 90%。在像 `If someone is not big then they are poor` 這樣的規則下，必須在封閉世界假設下閱讀（*不可推導*代表 *假*），Phi-4-mini-reasoning 下降到 56%，接近隨機。追蹤顯示它在同一推理鏈中混合了封閉世界和開放世界的解讀（「貓可能不強大」）。
3. **更多思考是警訊。**三次執行中，演繹題目中*錯誤*答案的中位完成長度是正確答案的 2.6×（3,912 對比 1,516 個標記），溯因推理題則是 4.2×（7,076 對比 1,667）。token 預算是低成本的信心指標：較長的追蹤值得再看一眼或重試。
4. **在 12k 標記時截斷罕見**（每次運行 4-8 / 400）。在較小的 `max_tokens` 預算下，它成為錯誤來源，所以在責怪模型前先檢查 `finish_reason`。在 `max_tokens` 截斷的回答只有在已寫出最終答案行時才算數。
5. **防禦式解析。**在 2-5% 的回答中，Phi-4-mini-reasoning 以格式錯誤的標籤結束推理（例如 `</roll`），然後給出正常的 `Final answer:` 行。解析器會讀取最後的答案行而非依賴格式正確的 `</think>`，且不論伺服器是否返回開啟的 `<think>` 標籤都能運作。

## 錯誤類型

`reasoning_eval.py` 標注所有錯誤答案，方便計算失敗模式，無須查看 400 軌跡：

| 任務 | 錯誤類型 | 意義 |
|---|---|---|
| 演繹式 | `false_positive` / `false_negative` | 對錯誤陳述回答為 True，或對正確陳述回答 False |
| 溯因式 | `wrong_attribute` | 正確實體，誤用屬性 |
| 溯因式 | `wrong_entity` | 關於其他實體的事實 |
| 溯因式 | `restated_known_fact` | 用已在上下文的事實「解釋」觀察 |
| 溯因式 | `denied_missing_fact` | 回答「None」，聲稱觀察已有推導 |
| 兩者皆是 | `truncated` / `no_answer` | 在 `max_tokens` 中止，或無法解析最終行 |

## 調整樣本

* **另一個模型**：更換 `MODEL`（或 `--model`）。Phi-4-reasoning、Phi-4-reasoning-plus 以及微調的檢查點，只要是在 OpenAI 相容的 API 後端提供服務，即可使用。
* **您自己的資料**：編寫一個載入器，返回 `Example` 物件（`context`、`question`、`answer`）。提示詞、解析器和報告保持不變。
* **更大規模的執行**：提高 `per_depth` / `per_domain`。每個 PARARULE-Plus 深度約有 2,700 個測試項目，每個 AbductionRules 領域約有 600 個上下文。

## 限制

* 合成規則資料檢查規則一致性，非一般世界知識。分數不代表一般推理能力。
* 溯因式評分為正規化後完全匹配。*簡單*切分每個觀察只有一個正確解釋，維持公平，但混淆切分需檢查器驗證預測事實是否蘊涵觀察。
* 以上結果來自單一提示模板。提示措辭影響兩模型，尤其對封閉世界假設的說明方式。

## 參考資料

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Phi-4-mini-reasoning 模型卡](https://huggingface.co/microsoft/Phi-4-mini-reasoning) 及 [技術報告](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->