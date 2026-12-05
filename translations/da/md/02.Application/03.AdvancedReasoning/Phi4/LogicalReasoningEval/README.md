# Evaluering af deduktiv og abduktiv ræsonnering med Phi-4-mini-reasoning

Denne prøve måler, hvor godt Phi-4-mini-reasoning håndterer **logisk** ræsonnering, i modsætning til matematik, og viser, hvordan man finder ud af *hvor* den fejler. Den bruger to små, åbne benchmarks opbygget af syntetiske fakta og regler:

| Opgave | Spørgsmål | Datasæt |
|---|---|---|
| **Deduktiv** | Givet fakta og regler, er et udsagn sandt eller falsk? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), dybde 2-5 (MIT) |
| **Abduktiv** | Givet fakta, regler og en observation, som ikke følger, hvilket enkelt manglende faktum forklarer det? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), *Simple* split (MIT) |

Evalueringskoden taler med ethvert **OpenAI-kompatibelt endpoint**, så den kører uændret mod [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM eller en Microsoft Foundry-udrulning.

## Filer

| Fil | Hvad den gør |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Trin-for-trin gennemgang: vælg et endpoint, indlæs data, kør, læs nøjagtighedsopdelingen og fejl (80 elementer, få minutter på en GPU) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Dataindlæsning, prompts, svarparsing, scorings- og fejlkategorisering. Også et kommandolinjeværktøj til større kørsler |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Hurtig start

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

For Foundry Local eller Ollama, se den første celle i notebogen. Testfiler downloades én gang fra kilderne ovenfor og caches i `./data`. Prøver trækkes med en fast seed, så hver model ser de samme elementer.

## Resultater

Fuld kørsel: 200 deduktive elementer (50 per dybde, balanceret sandt/falsk) og 200 abduktive elementer (100 Dyr, 100 Person), serveret med vLLM på én A100.

* **Phi-4-mini-reasoning**: sample-indstillinger fra modelkortet (temperatur 0,8, top-p 0,95), `max_tokens` 12288, gennemsnit ± std over 3 kørsel.
* **Phi-4-mini-instruct**: samme prompts, grådig afkodning, `max_tokens` 4096, 1 kørsel, inkluderet som baseline uden ræsonnering.

| Udvalg | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abduktiv (alle)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abduktiv / Dyr | 100 | 87.3 ± 7.2 | 66.0 |
| Abduktiv / Person | 100 | 89.0 ± 1.7 | 62.0 |
| **Deduktiv (alle)** | 200 | 74.0 ± 2.8 | **78.5** |
| Deduktiv / dybde 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Deduktiv / dybde 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Deduktiv / dybde 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Deduktiv / dybde 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Deduktiv / regler **med negation** | 93 | **56.3 ± 3.8** | 64.5 |
| Deduktiv / regler uden negation | 107 | 89.4 ± 1.9 | 90.7 |

Dette er små prøver (n = 50 per dybde), så behandl forskelle på få point som støj.

### Hvad tallene viser

1. **Abduktion er hvor ræsonneringsmodellen klart hjælper** (+24 point). Instruktionsmodellens hovedfejl er ikke et forkert gæt. I 52 ud af 200 tilfælde svarer den `None`, insisterer på, at observationen allerede følger, og nægter opgavens præmisser. Phi-4-mini-reasoning gør næsten aldrig dette.
2. **Negation er svage punkt for deduktion.** Uden negation er begge modeller tæt på 90%. Med regler som `If someone is not big then they are poor`, som skal læses under closed-world-antagelsen (*ikke afledeligt* betyder *falsk*), falder Phi-4-mini-reasoning til 56%, tæt på tilfældighed. Sporene viser, at den blander closed- og open-world-læsning ("katten må ikke være stærk") inden for én kæde.
3. **Mere tankevirksomhed er et advarselsignal.** På tværs af de tre kørsel er medianlængden af *forkerte* svar 2,6× så lang som korrekte på deduktive elementer (3.912 vs 1.516 tokens) og 4,2× på abduktive elementer (7.076 vs 1.667). Et token-budget er et billigt tillidssignal: lange spor er værd at kigge på igen eller prøve igen.
4. **Afkortning er sjælden ved 12k tokens** (4-8 ud af 400 per kørsel). Med et mindre `max_tokens` budget bliver det en reel fejlårsag, så tjek `finish_reason` før du bebrejder modellen. Et svar afbrudt ved `max_tokens` tæller kun, hvis det allerede havde skrevet sin endelige svarkommentar.
5. **Parse defensivt.** I 2-5% af svarene afslutter Phi-4-mini-reasoning sin ræsonnering med en forkert tag (for eksempel `</roll`) og giver derefter en normal `Final answer:` linje. Parserne læser den sidste svarlinje i stedet for at stole på en velformet `</think>`, og de virker, uanset om serveren returnerer den åbne `<think>` tag.

## Fejltyper

`reasoning_eval.py` mærker hvert forkert svar, så du kan tælle fejlagtige tilstande i stedet for at læse 400 spor:

| Opgave | Fejltype | Betydning |
|---|---|---|
| deduktiv | `false_positive` / `false_negative` | svarede Sandt for et Falsk udsagn / Falsk for et Sandt |
| abduktiv | `wrong_attribute` | rigtig enhed, forkert egenskab |
| abduktiv | `wrong_entity` | et faktum om en anden enhed |
| abduktiv | `restated_known_fact` | "forklarede" observationen med et faktum allerede i konteksten |
| abduktiv | `denied_missing_fact` | svarede "Ingen", påstod observationen allerede følger |
| begge | `truncated` / `no_answer` | stoppede ved `max_tokens`, eller ingen parsebar slutlinje |

## Tilpasning af prøven

* **En anden model**: ændr `MODEL` (eller `--model`). Phi-4-reasoning, Phi-4-reasoning-plus og finjusterede checkpoints virker, så længe de serveres bag en OpenAI-kompatibel API.
* **Dine egne data**: skriv en loader, der returnerer `Example` objekter (`context`, `question`, `answer`). Prompts, parser og rapporter forbliver de samme.
* **Større kørsel**: hæv `per_depth` / `per_domain`. Hver PARARULE-Plus-dybde har omkring 2.700 testelementer og hvert AbductionRules-domæne cirka 600 kontekster.

## Begrænsninger

* Syntetiske regelbaserede data tjekker regeloverholdelse, ikke verdensviden. Læs ikke resultaterne som generel ræsonneringsevne.
* Abduktiv scoring er præcist match efter normalisering. *Simple*-splittet har én gyldig forklaring per observation, hvilket holder det retfærdigt, men de forvirrede splittelser ville kræve en tjekker, der verificerer, om et forudsagt faktum faktisk medfører observationen.
* Resultaterne ovenfor kommer fra én promptskabelon. Promptformulering påvirker begge modeller, især hvordan antagelsen om lukket verdenssyn forklares.

## Referencer

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock og Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann og Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Phi-4-mini-reasoning modelkort](https://huggingface.co/microsoft/Phi-4-mini-reasoning) og [teknisk rapport](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->