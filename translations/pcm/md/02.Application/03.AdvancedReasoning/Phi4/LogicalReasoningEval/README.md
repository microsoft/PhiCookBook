# Evaluetin deductive and abductive reasoning wit Phi-4-mini-reasoning

Dis sample dey measure how Phi-4-mini-reasoning dey handle **logical** reasoning, instead of math, and e show how to sabi *wey* e dey fail. E use two small, open benchmarks wey dem build from synthetic facts and rules:

| Task | Question | Dataset |
|---|---|---|
| **Deductive** | Given facts and rules, statement dey True or False? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), depth 2-5 (MIT) |
| **Abductive** | Given facts, rules and observation wey no follow, which one single missing fact fit explain am? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), *Simple* split (MIT) |

Di evaluation code dey communicate wit any **endpoint wey compatible wit OpenAI**, so e fit run without change against [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM or Microsoft Foundry deployment.

## Files

| File | Wetin e dey do |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Step-by-step walkthrough: pick endpoint, load data, run, read accuracy breakdown and errors (80 items, small time for one GPU) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Data loading, prompts, answer parsing, scoring and error classification. Also command-line tool for larger runs |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Quick start

Run di quick start from di repository canonical source folder `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval`. E contain `reasoning_eval.py` and `requirements.txt`. Use dat folder as di working directory for di localized notebook kernel.

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

For Foundry Local or Ollama, check di first cell of di notebook. Test files dey download once from di sources wey mention before and dem cache am for `./data`. Samples dey come out wit fixed seed, so every model go see di same items.

## Results

Full run: 200 deductive items (50 per depth, balanced True/False) and 200 abductive items (100 Animal, 100 Person), served wit vLLM on one A100.

* **Phi-4-mini-reasoning**: sampling settings from di model card (temperature 0.8, top-p 0.95), `max_tokens` 12288, mean ± std over 3 runs.
* **Phi-4-mini-instruct**: same prompts, greedy decoding, `max_tokens` 4096, 1 run, included as non-reasoning baseline.

| Slice | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abductive (all)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abductive / Animal | 100 | 87.3 ± 7.2 | 66.0 |
| Abductive / Person | 100 | 89.0 ± 1.7 | 62.0 |
| **Deductive (all)** | 200 | 74.0 ± 2.8 | **78.5** |
| Deductive / depth 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Deductive / depth 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Deductive / depth 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Deductive / depth 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Deductive / rules **with negation** | 93 | **56.3 ± 3.8** | 64.5 |
| Deductive / rules without negation | 107 | 89.4 ± 1.9 | 90.7 |

Dem be small samples (n = 50 per depth), so treat difference of few points as noise.

### Wetin di numbers show

1. **Abduction na where di reasoning model really help** (+24 points). Di instruct model main failure no be wrong guess. For 52 of 200 cases e dey answer `None`, dey insist say di observation don already follow and e no want accept di premise of di task. Phi-4-mini-reasoning almost no dey do dis kain thing.
2. **Negation na im weak spot for deduction be dat.** Without negation, both models dey near 90%. Wit rules like `If someone is not big then they are poor`, wey you gats read under closed-world assumption (*not derivable* mean *false*), Phi-4-mini-reasoning drop to 56%, near chance. Di traces dey show say e dey mix closed- and open-world read ("di cat fit be not powerful") inside one chain.
3. **More thinking be warning sign.** For di three runs, median completion length for *wrong* answers be 2.6× di correct answers for deductive items (3,912 vs 1,516 tokens) and 4.2× for abductive items (7,076 vs 1,667). Token budget na cheap confidence signal: long traces dem worth second look or retry.
4. **Truncation no common for 12k tokens** (4-8 of 400 per run). With smaller `max_tokens` budget, e become real source of error, so check `finish_reason` before you blame di model. Response wey cut at `max_tokens` count only if e don already write final answer line.
5. **Parse defensively.** For 2-5% of responses, Phi-4-mini-reasoning dey close e reasoning wit malformed tag (for example `</roll`) then e still give normal `Final answer:` line. Parsers dey read last answer line instead of rely on well-formed `</think>`, and dem work no matter if server return opening `<think>` tag or not.

## Error types

`reasoning_eval.py` label every wrong answer, so you fit count failure modes instead of read 400 traces:

| Task | Error type | Meaning |
|---|---|---|
| deductive | `false_positive` / `false_negative` | answer True for False statement / False for True statement |
| abductive | `wrong_attribute` | right entity, wrong property |
| abductive | `wrong_entity` | fact about different entity |
| abductive | `restated_known_fact` | "explain" observation wit fact wey dey already for context |
| abductive | `denied_missing_fact` | answer "None", talk say observation don already follow |
| both | `truncated` / `no_answer` | stop at `max_tokens`, or no parsable final line |

## How to adapt di sample

* **Another model**: change `MODEL` (or `--model`). Phi-4-reasoning, Phi-4-reasoning-plus and fine-tuned checkpoints go work as long as dem serve am behind OpenAI-compatible API.
* **Your own data**: write loader wey go return `Example` objects (`context`, `question`, `answer`). Prompts, parsers and reports go remain di same.
* **Bigger runs**: increase `per_depth` / `per_domain`. Each PARARULE-Plus depth get about 2,700 test items and each AbductionRules domain get about 600 contexts.

## Limitations

* Synthetic rule-based data dey check rule following, no be world knowledge. No read di scores as general reasoning skill.
* Abductive scoring na exact match after normalisation. *Simple* split get only one valid explanation per observation, wey make am fair, but di confounded splits need checker wey go verify if predicted fact really mean observation.
* Di results dem come from one prompt template. How prompt talk affect both models, especially how dem explain closed-world assumption.

## References

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Phi-4-mini-reasoning model card](https://huggingface.co/microsoft/Phi-4-mini-reasoning) and [technical report](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->