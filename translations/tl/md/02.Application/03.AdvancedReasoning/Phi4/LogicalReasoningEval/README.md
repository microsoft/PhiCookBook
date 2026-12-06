# Pagsusuri ng deduktibo at abductive na pangangatwiran gamit ang Phi-4-mini-reasoning

Sinusukat ng sample na ito kung gaano kahusay ang Phi-4-mini-reasoning sa paghawak ng **lohikal** na pangangatwiran, na taliwas sa matematika, at ipinapakita kung paano malaman *kung saan* ito nabibigo. Gumagamit ito ng dalawang maliliit, bukas na benchmark na binuo mula sa mga sintetiko na katotohanan at mga alituntunin:

| Task | Tanong | Dataset |
|---|---|---|
| **Deduktibo** | Ibinigay ang mga katotohanan at mga alituntunin, Totoo ba o Mali ang isang pahayag? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), lalim 2-5 (MIT) |
| **Abductive** | Ibinigay ang mga katotohanan, alituntunin at isang obserbasyon na hindi sumusunod, aling nag-iisang nawawalang katotohanan ang nagpapaliwanag nito? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), *Simple* na hati (MIT) |

Nakikipag-ugnayan ang evaluation code sa anumang **endpoint na compatible sa OpenAI**, kaya tumatakbo ito nang walang pagbabago laban sa [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM o isang Microsoft Foundry deployment.

## Mga File

| File | Gagawin nito |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Hakbang-hakbang na paglalahad: pumili ng endpoint, i-load ang data, patakbuhin, basahin ang breakdown ng katumpakan at mga error (80 item, ilang minuto sa isang GPU) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Paglo-load ng data, prompts, pag-parse ng sagot, pag-score at klasipikasyon ng error. Pati na rin isang command-line na tool para sa mas malalaking takbo |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Mabilis na pagsisimula

Patakbuhin ang quick start mula sa canonical source folder ng repository na `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval`. Naglalaman ito ng `reasoning_eval.py` at `requirements.txt`. Gamitin ang folder na iyon bilang working directory ng localized na notebook kernel.

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Para sa Foundry Local o Ollama, tingnan ang unang cell ng notebook. Ang mga test file ay na-download ng isang beses mula sa mga pinanggalingan sa itaas at naka-cache sa `./data`. Ang mga sample ay kinukuha gamit ang isang fixed seed, kaya bawat modelo ay nakakakita ng parehong mga item.

## Resulta

Buong takbo: 200 deductive na item (50 bawat lalim, balanseng Totoo/Mali) at 200 abductive na item (100 Animal, 100 Person), pinagsilbihan gamit ang vLLM sa isang A100.

* **Phi-4-mini-reasoning**: mga setting ng sampling mula sa model card (temperature 0.8, top-p 0.95), `max_tokens` 12288, mean ± std sa 3 takbo.
* **Phi-4-mini-instruct**: parehas na prompts, greedy decoding, `max_tokens` 4096, 1 takbo, kasama bilang isang non-reasoning baseline.

| Hati | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abductive (lahat)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abductive / Hayop | 100 | 87.3 ± 7.2 | 66.0 |
| Abductive / Tao | 100 | 89.0 ± 1.7 | 62.0 |
| **Deductive (lahat)** | 200 | 74.0 ± 2.8 | **78.5** |
| Deductive / lalim 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Deductive / lalim 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Deductive / lalim 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Deductive / lalim 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Deductive / mga alituntunin **na may negasyon** | 93 | **56.3 ± 3.8** | 64.5 |
| Deductive / mga alituntunin na walang negasyon | 107 | 89.4 ± 1.9 | 90.7 |

Maliit ang mga sample na ito (n = 50 bawat lalim), kaya ituring ang mga pagkakaiba ng ilang puntos bilang ingay.

### Ipinapakita ng mga numero

1. **Dito malinaw na nakakatulong ang abductive na modelo ng pangangatwiran** (+24 puntos). Ang pangunahing pagkakamali ng instruct model ay hindi maling hula. Sa 52 sa 200 kaso, sumagot ito ng `None`, iginiit na ang obserbasyon ay sumusunod na at tinatanggihan ang premise ng gawain. Halos hindi ito ginagawa ng Phi-4-mini-reasoning.
2. **Maiging puntos ang negasyon para sa deduksyon.** Kung walang negasyon, parehas ang mga modelo na malapit sa 90%. Sa mga alituntuning gaya ng `If someone is not big then they are poor`, na kailangang basahin sa ilalim ng closed-world assumption (*hindi masasabi* ay *mali*), bumabagsak ang Phi-4-mini-reasoning sa 56%, malapit sa pagkakataon. Ipinapakita ng mga bakas na hinahaluan nito ang closed- at open-world reading ("maaaring hindi malakas ang pusa") sa loob ng isang chain.
3. **Mas maraming pag-iisip ay babala.** Sa tatlong takbo, ang median na haba ng kumpletong sagot ng *maling* sagot ay 2.6× kaysa sa tamang sagot sa mga deductive na item (3,912 vs 1,516 tokens) at 4.2× sa abductive na mga item (7,076 vs 1,667). Isang murang signal ng kumpiyansa ang token budget: karapat-dapat balikan o subukang muli ang mga mahabang trace.
4. **Bihira ang truncation sa 12k tokens** (4-8 sa 400 bawat takbo). Sa mas maliit na `max_tokens` budget, nagiging totoong sanhi ito ng mga error, kaya suriin muna ang `finish_reason` bago sisihin ang modelo. Ang sagot na naputol sa `max_tokens` ay binibilang lang kung naisulat na nito ang huling linya ng sagot.
5. **Mag-parse nang maingat.** Sa 2-5% ng mga sagot, sinasara ng Phi-4-mini-reasoning ang pangangatwiran nito gamit ang malformed tag (halimbawa `</roll`) at pagkatapos ay nagbibigay ng normal na linya ng `Final answer:`. Binabasa ng mga parser ang huling linya ng sagot sa halip na umasa sa maayos na `</think>`, at gumagana ito kahit hindi ibinalik ng server ang opening `<think>` tag.

## Mga uri ng error

`reasoning_eval.py` naglalagay ng label sa bawat maling sagot, kaya makakabilang ka ng mga failure mode sa halip na basahin ang 400 mga trace:

| Task | Uri ng error | Kahulugan |
|---|---|---|
| deductive | `false_positive` / `false_negative` | sumagot ng Totoo para sa Mali na pahayag / Mali para sa Totoo na isa |
| abductive | `wrong_attribute` | tamang entidad, maling katangian |
| abductive | `wrong_entity` | isang katotohanan tungkol sa ibang entidad |
| abductive | `restated_known_fact` | "ipinaliwanag" ang obserbasyon gamit ang katotohanang nasa konteksto na |
| abductive | `denied_missing_fact` | sumagot ng "Wala", na nagsasabing sumusunod na ang obserbasyon |
| pareho | `truncated` / `no_answer` | huminto sa `max_tokens`, o walang parsable na huling linya |

## Pagsasaayos ng sample

* **Ibang modelo**: palitan ang `MODEL` (o `--model`). Gumagana ang Phi-4-reasoning, Phi-4-reasoning-plus at mga fine-tuned checkpoint hangga't pinagsisilbihan ang mga ito sa likod ng isang OpenAI-compatible na API.
* **Sariling data**: sumulat ng loader na nagbabalik ng mga `Example` object (`context`, `question`, `answer`). Mananatili ang prompts, parsers at ulat na pareho.
* **Mas malalaking takbo**: taasan ang `per_depth` / `per_domain`. Bawat lalim ng PARARULE-Plus ay may humigit-kumulang 2,700 test item at bawat domain ng AbductionRules ay may mga 600 na konteksto.

## Mga limitasyon

* Sinusuri ng synthetic rule-based data ang pagsunod sa alituntunin, hindi ang kaalaman sa mundo. Huwag basahin ang mga score bilang pangkalahatang kakayahan sa pangangatwiran.
* Exact match ang abductive scoring pagkatapos ng normalisation. Ang *Simple* na hati ay may isang wastong paliwanag bawat obserbasyon, na nagpapanatili ng pagiging patas nito, ngunit ang mga confounded na hati ay mangangailangan ng tagasuri na nagsusuri kung talagang nagpapaliwanag ang isang hinulaang katotohanan sa obserbasyon.
* Ang mga resulta sa itaas ay nagmula sa isang prompt template. Nakaaapekto sa parehong modelo ang pagbuo ng prompt, lalo na kung paano ipinaliwanag ang closed-world assumption.

## Mga sanggunian

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock at Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann at Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Phi-4-mini-reasoning model card](https://huggingface.co/microsoft/Phi-4-mini-reasoning) at [technical report](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->