# 使用 Phi-4-mini-reasoning 評估演繹與溯因推理

執行設定命令前，請下載 [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) 和 [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt)，並將兩個檔案儲存在筆記本所在的同一個資料夾中。 請將該資料夾用作筆記本核心的工作目錄。

此範例評估 Phi-4-mini-reasoning 對 **邏輯**推理的處理能力（非數學推理），並示範如何找出 *失敗的地方*。它使用由合成事實與規則組成的兩個小型、公開基準測試集：

| 任務 | 問題 | 資料集 |
|---|---|---|
| **演繹推理** | 給定事實與規則，此陳述是真是偽？ | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus)，深度 2-5 （MIT） |
| **溯因推理** | 給定事實、規則與不合推論的觀測，哪個遺漏單一事實可解釋該觀測？ | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules)，*簡單*分割（MIT） |

評估程式可連接任何 **OpenAI 相容端點**，因此可不經更動即用於 [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)、Ollama、vLLM 或 Microsoft Foundry 部署。

## 檔案

| 檔案 | 功能說明 |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 逐步導引：選端點、載入資料、執行、閱讀準確率細項與錯誤（80 項目，一張 GPU 幾分鐘） |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | 資料載入、提示、答案解析、評分與錯誤分類。亦可作為指令列工具進行大規模執行 |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## 快速上手

請在原始程式碼目錄 `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval` 執行快速入門的步驟，該目錄包含 `reasoning_eval.py` 及 `requirements.txt`。若開啟本地化的 Notebook，請先將核心（kernel）的工作目錄設定為同一個目錄，再執行匯入共用輔助模組的儲存格。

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

有關 Foundry Local 或 Ollama，請參見筆記本內首個儲存格。測試檔案會從上方來源下載一次並快取在 `./data`。樣本依固定種子抽取，令所有模型見到相同項目。

## 結果

完整執行：200 演繹項目（50 每深度，真偽均衡）與 200 溯因項目（100 動物，100 人物），透過 vLLM 於單台 A100 提供。

* **Phi-4-mini-reasoning**：來自模型說明卡的抽樣設定（溫度 0.8，top-p 0.95），`max_tokens` 12288，平均值 ± 標準差統計 3 次執行。
* **Phi-4-mini-instruct**：相同提示、貪婪解碼，`max_tokens` 4096，1 次執行，作為非推理基準。

| 細分 | 數量 | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **溯因推理（全部）** | 200 | **88.2 ± 3.3** | 64.0 |
| 溯因推理／動物類 | 100 | 87.3 ± 7.2 | 66.0 |
| 溯因推理／人物類 | 100 | 89.0 ± 1.7 | 62.0 |
| **演繹推理（全部）** | 200 | 74.0 ± 2.8 | **78.5** |
| 演繹推理／深度 2 | 50 | 82.0 ± 2.0 | 80.0 |
| 演繹推理／深度 3 | 50 | 78.0 ± 6.0 | 74.0 |
| 演繹推理／深度 4 | 50 | 66.0 ± 4.0 | 84.0 |
| 演繹推理／深度 5 | 50 | 70.0 ± 4.0 | 76.0 |
| 演繹推理／帶有**否定**的規則 | 93 | **56.3 ± 3.8** | 64.5 |
| 演繹推理／不帶否定規則 | 107 | 89.4 ± 1.9 | 90.7 |

這些是小樣本（每深度 n = 50），因此幾分差異視為雜訊。

### 數據顯示

1. **溯因推理是推理模型明顯幫助的地方**（+24 分）。指令模型主要失誤不是猜錯，在 52 的 200 案例中回答 `None`，堅稱觀測已推出且拒絕任務前提。 Phi-4-mini-reasoning 幾乎不會如此。
2. **否定是演繹的弱點。**無否定時兩模型約可達 90%。遇到規則如 `If someone is not big then they are poor`，須依閉世界假設閱讀（*不可推導* 即 *錯誤*）， Phi-4-mini-reasoning 掉落至 56%，接近隨機。痕跡顯示它在一條推論鏈中混用閉世界與開世界閱讀（"貓可能不強大"）。
3. **思考越多反是一個警示。**三次運行中，*錯誤*答案的中位完成長度是演繹項目正確答案的 2.6×（3,912 比 1,516 代幣長）與溯因項目的 4.2×（7,076 比 1,667 ）。代幣數是廉價信心指標：長推理跡值得複查或重試。
4. **截斷在 12k 代幣時很少見**（每次執行佔 4-8 的 400）。較小 `max_tokens` 預算會真成錯誤根源，故批評模型前請先檢查 `finish_reason`。應答若於 `max_tokens` 被截斷，只在其已寫完最終答案行時計算。
5. **解析需防禦式。**回應中有 2-5% 比例是 Phi-4-mini-reasoning 關閉推理時使用格式錯誤標籤（例如 `</roll`），之後正常給出 `Final answer:` 行。解析器讀最後答案行，而不仰賴格式良好 `</think>`，且無論伺服器是否回傳開啟 `<think>` 標籤均可解析。

## 錯誤類型

`reasoning_eval.py` 標記所有錯誤答案，故你可計算失敗模式，不必查看 400 推理痕跡：

| 任務 | 錯誤類型 | 意義 |
|---|---|---|
| 演繹 | `false_positive` / `false_negative` | 錯誤將 False 陳述判為 True，或將 True 判為 False |
| 溯因 | `wrong_attribute` | 實體正確，屬性錯誤 |
| 溯因 | `wrong_entity` | 有關另一實體的事實 |
| 溯因 | `restated_known_fact` | 用上下文已含事實「解釋」觀測 |
| 溯因 | `denied_missing_fact` | 回答「None」，聲稱觀測已推出 |
| 兩者皆有 | `truncated` / `no_answer` | 停止於 `max_tokens`，或無法解析最終行 |

## 調整範例

* **其他模型**：變更 `MODEL`（或 `--model`）。只要透過相容 OpenAI API 提供服務，Phi-4-reasoning、Phi-4-reasoning-plus 及微調檢查點皆可用。
* **您自己的資料**：撰寫回傳 `Example` 物件載入器（`context`、`question`、`answer`）。提示、解析器與報告保持不變。
* **大規模執行**：調高 `per_depth` / `per_domain`。每個 PARARULE-Plus 深度約有 2,700 測試項目，每個 AbductionRules 範疇約有 600 上下文。

## 限制

* 合成規則資料檢查遵守規則，不檢查世界知識。不可將分數視為一般推理能力。
* 溯因評分是正規化後的精確匹配。*簡單*分割每觀測有單一有效解釋，保持公平，但混淆分割需有檢查器驗證預測事實是否確實蘊涵觀測。
* 上述結果皆來自單一提示範本。提示措辭影響兩模型，尤其閉世界假設的說明方式。

## 參考資料

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Phi-4-mini-reasoning 模型說明卡](https://huggingface.co/microsoft/Phi-4-mini-reasoning) 與 [技術報告](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->