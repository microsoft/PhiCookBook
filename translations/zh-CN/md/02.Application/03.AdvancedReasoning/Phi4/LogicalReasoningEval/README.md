# 使用 Phi-4-mini-reasoning 评估演绎推理和溯因推理

运行设置命令之前，请下载 [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) 和 [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt)，并将这两个文件保存在笔记本所在的同一文件夹中。 请将该文件夹用作笔记本内核的工作目录。

这个示例衡量Phi-4-mini-reasoning处理**逻辑**推理的能力，而非数学推理，并展示如何找出*它出错的地方*。它使用两个由合成事实和规则构建的小型公开基准：

| 任务 | 问题 | 数据集 |
|---|---|---|
| **演绎推理** | 给定事实和规则，某个陈述是真的还是假的？ | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus)，深度 2-5 (MIT) |
| **溯因推理** | 给定事实、规则和一个不成立的观察，哪一个缺失的事实能够解释它？ | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules)，*简单*拆分 (MIT) |

评估代码可与任何兼容**OpenAI的端点**交互，因此它可以在[Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)、Ollama、vLLM或Microsoft Foundry部署上不变运行。

## 文件

| 文件 | 功能描述 |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 逐步演示：选择一个端点，加载数据，运行，查看准确率细分和错误（80 项目，在一块 GPU 上运行几分钟） |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | 数据加载、提示语、答案解析、评分和错误分类。也是一个用于更大规模运行的命令行工具 |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## 快速开始

请从规范源文件夹`md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval`运行快速开始，该文件夹包含`reasoning_eval.py`和`requirements.txt`。如果打开本地化笔记本，请在运行导入共享助手的单元格前，将其内核工作目录设置为相同的规范文件夹。

请从原始课程目录 [LogicalReasoningEval](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/) 运行独立的 CLI 命令。

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

有关Foundry Local或Ollama，请参见笔记本的第一个单元格。测试文件从上面来源下载一次并缓存在`./data`。样本使用固定种子抽取，因此每个模型看到的项目相同。

## 结果

完整运行包含 200 道演绎推理题（每个深度 50 道，True/False 标签均衡）和 200 道溯因推理题（Animal 类 100 道，Person 类 100 道）。在单块 A100 上使用 vLLM 提供模型服务。

* **Phi-4-mini-reasoning**：采用模型卡片中的采样设置（温度 0.8，top-p 0.95），将 12288 设为 `max_tokens`，报告 3 次运行的均值 ± 标准差。
* **Phi-4-mini-instruct**：使用相同的提示词和贪心解码，将 4096 设为 `max_tokens`，运行 1 次，作为非推理模型基线。

| 分片 | 数量 | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **溯因推理（所有）** | 200 | **88.2 ± 3.3** | 64.0 |
| 溯因推理 / 动物 | 100 | 87.3 ± 7.2 | 66.0 |
| 溯因推理 / 人物 | 100 | 89.0 ± 1.7 | 62.0 |
| **演绎推理（所有）** | 200 | 74.0 ± 2.8 | **78.5** |
| 演绎推理 / 深度 2 | 50 | 82.0 ± 2.0 | 80.0 |
| 演绎推理 / 深度 3 | 50 | 78.0 ± 6.0 | 74.0 |
| 演绎推理 / 深度 4 | 50 | 66.0 ± 4.0 | 84.0 |
| 演绎推理 / 深度 5 | 50 | 70.0 ± 4.0 | 76.0 |
| 演绎推理 / 含否定规则 **的规则** | 93 | **56.3 ± 3.8** | 64.5 |
| 演绎推理 / 不含否定规则的规则 | 107 | 89.4 ± 1.9 | 90.7 |

这些是小样本（每个深度 n = 50），因此少量差异应视为噪声。

### 数字说明了什么

1. **推理模型在溯因任务上有明显优势**（相差 +24 个百分点）。指令模型的主要问题不是猜错。在 200 道题中，有 52 道回答 `None`，坚持认为给定条件已经足以推出观察结果，因此拒绝接受任务的前提。Phi-4-mini-reasoning 几乎从不这样做。
2. **否定是演绎推理的薄弱环节。** 没有否定时，两个模型的准确率都接近 90%。对于像 `If someone is not big then they are poor` 这样的规则，必须在封闭世界假设下阅读（*不可推导* 意味着 *假*），Phi-4-mini-reasoning 下降至 56%，接近随机。追踪显示它在同一推理链中混合了封闭世界和开放世界的解读（“猫可能不强大”）。
3. **思考越多是警告信号。** 三次运行中，演绎题目中*错误*答案的中位完成长度是正确答案的 2.6×（3,912 对比 1,516 个标记），而在溯因题目中是 4.2×（7,076 对比 1,667）。标记预算是一种廉价的置信信号：冗长的推理值得再次检查或重试。
4. **在 12k 个标记时截断很少见**（每次运行 400 中的 4-8）。当标记预算 `max_tokens` 较小时，它会成为真实的错误来源，所以在责怪模型之前先检查 `finish_reason`。在 `max_tokens` 截断的回答仅在已写出最终答案行时才计数。
5. **防御性解析。** 在 2-5% 的回答中，Phi-4-mini-reasoning 用格式错误的标签结束推理（例如 `</roll`），随后给出正常的 `Final answer:` 行。解析器读取最后的答案行，而不是依赖格式正确的 `</think>`，无论服务器是否返回起始的 `<think>` 标签，它们都能正常工作。

## 错误类型

`reasoning_eval.py` 标记了每个错误答案，因此您可以计算失败模式，而无需读取 400 跟踪：

| 任务 | 错误类型 | 含义 |
|---|---|---|
| 演绎推理 | `false_positive` / `false_negative` | 对错误陈述回答真 / 对正确陈述回答假 |
| 溯因推理 | `wrong_attribute` | 正确实体，错误属性 |
| 溯因推理 | `wrong_entity` | 关于另一个实体的事实 |
| 溯因推理 | `restated_known_fact` | 用上下文中已存在事实“解释”了观察 |
| 溯因推理 | `denied_missing_fact` | 回答“无”，声称观察已成立 |
| 两者皆是 | `truncated` / `no_answer` | 在 `max_tokens` 停止，或无可解析的最终行 |

## 样本调整

* **另一个模型**：更改 `MODEL`（或 `--model`）。Phi-4-reasoning、Phi-4-reasoning-plus 以及微调的检查点只要通过 OpenAI 兼容的 API 提供服务就可用。
* **您自己的数据**：编写返回 `Example` 对象（`context`、`question`、`answer`）的加载器。提示、解析器和报告保持不变。
* **更大规模运行**：提升 `per_depth` / `per_domain`。每个 PARARULE-Plus 深度约含 2,700 个测试项，每个 AbductionRules 域约含 600 个上下文。

## 限制

* 合成基于规则的数据检查规则遵循，而非世界知识。不要将分数解读为普遍的推理能力。
* 溯因评分是标准化后的精确匹配。*简单*分片每个观察仅有一个有效解释，这保持了公平性，但混淆分片需要检测器来验证预测事实是否确实蕴含观察。
* 上述结果来自单一提示模板。提示措辞影响两个模型，特别是如何解释封闭世界假设。

## 参考文献

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Phi-4-mini-reasoning 模型卡](https://huggingface.co/microsoft/Phi-4-mini-reasoning) 与 [技术报告](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->