# Evaluatie van deductief en abductief redeneren met Phi-4-mini-reasoning

Download [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) en [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) voordat je de installatieopdrachten uitvoert en sla beide bestanden op in dezelfde map als het notebook. Gebruik die map als werkmap voor de notebookkernel.

Deze sample meet hoe goed Phi-4-mini-reasoning omgaat met **logisch** redeneren, in tegenstelling tot wiskunde, en laat zien hoe je kunt ontdekken *waar* het faalt. Het gebruikt twee kleine, open benchmarks die zijn opgebouwd uit synthetische feiten en regels:

| Taak | Vraag | Dataset |
|---|---|---|
| **Deductief** | Gegeven feiten en regels, is een bewering Waar of Onwaar? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), diepte 2-5 (MIT) |
| **Abductief** | Gegeven feiten, regels en een observatie die niet volgt, welk enkel ontbrekend feit verklaart dat? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), *Simple* split (MIT) |

De evaluatiecode communiceert met elke **OpenAI-compatibele endpoint**, zodat het ongewijzigd draait op [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM of een Microsoft Foundry-implementatie.

## Bestanden

| Bestand | Wat het doet |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Stapsgewijze walkthrough: kies een endpoint, laad data, voer uit, lees de nauwkeurigheidsverdeling en fouten (80 items, enkele minuten op één GPU) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Data laden, prompts, antwoordparsering, scoring en foutclassificatie. Ook een commandoregel-tool voor grotere runs |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Snelstart

Voer de snelstart uit vanuit de map `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval` in de repository. Daar staan `reasoning_eval.py` en `requirements.txt`. Open [de oorspronkelijke notebook](./phi4_logical_reasoning_eval.ipynb) om de evaluatie vanuit die map uit te voeren. Als je de vertaalde notebook opent, stel dan vóór het uitvoeren van de cellen dezelfde map in als werkmap van de kernel.

Voer de zelfstandige CLI-opdrachten uit vanuit de oorspronkelijke lesmap [LogicalReasoningEval](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/).

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Voor Foundry Local of Ollama, zie de eerste cel van het notebook. Testbestanden worden éénmaal gedownload van de bovengenoemde bronnen en gecachet in `./data`. Samples worden getrokken met een vaste seed, zodat elk model dezelfde items ziet.

## Resultaten

Volledige run: 200 deductieve items (50 per diepte, gebalanceerd Waar/Onwaar) en 200 abductieve items (100 Dier, 100 Persoon), bediend met vLLM op één A100.

* **Phi-4-mini-reasoning**: sampling instellingen van het modelkaartje (temperatuur 0.8, top-p 0.95), `max_tokens` 12288, gemiddelde ± std over 3 runs.
* **Phi-4-mini-instruct**: zelfde prompts, gretige decodering, `max_tokens` 4096, 1 run, opgenomen als niet-redeneer baseline.

| Deel | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abductief (alles)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abductief / Dier | 100 | 87.3 ± 7.2 | 66.0 |
| Abductief / Persoon | 100 | 89.0 ± 1.7 | 62.0 |
| **Deductief (alles)** | 200 | 74.0 ± 2.8 | **78.5** |
| Deductief / diepte 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Deductief / diepte 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Deductief / diepte 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Deductief / diepte 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Deductief / regels **met negatie** | 93 | **56.3 ± 3.8** | 64.5 |
| Deductief / regels zonder negatie | 107 | 89.4 ± 1.9 | 90.7 |

Dit zijn kleine samples (n = 50 per diepte), behandel verschillen van enkele punten dus als ruis.

### Wat de cijfers laten zien

1. **Abductie is waar het redeneermodel duidelijk helpt** (+24 punten). De instructie-model faalt vooral doordat het niet wijkt van het verkeerde antwoord. In 52 van 200 gevallen antwoordt het `None`, met de stelling dat de observatie al volgt en weigert de premisse van de opdracht. Phi-4-mini-reasoning doet dit vrijwel nooit.
2. **Negatie is de zwakke plek voor deductie.** Zonder negatie halen beide modellen bijna 90%. Met regels zoals `If someone is not big then they are poor`, die gelezen moeten worden onder de gesloten-wereld veronderstelling (*niet afleidbaar* betekent *onwaar*), daalt Phi-4-mini-reasoning tot 56%, bijna toeval. De sporen laten zien dat het gesloten- en open-wereld lezen mengt ("de kat is mogelijk niet krachtig") binnen één keten.
3. **Meer nadenken is een waarschuwingssignaal.** Over de drie runs is de mediaan van de lengte van *foute* antwoorden 2.6× die van correcte bij deductieve items (3.912 vs 1.516 tokens) en 4.2× bij abductieve items (7.076 vs 1.667). Een tokenbudget is een goedkope indicatie van vertrouwen: lange sporen verdienen een tweede blik of een herhaling.
4. **Afkappen komt zelden voor bij 12k tokens** (4-8 van 400 per run). Met een kleiner `max_tokens` budget wordt het een echte foutbron, controleer dus `finish_reason` voordat je het model de schuld geeft. Een afgebroken reactie bij `max_tokens` telt alleen als het al zijn laatste antwoordregel had geschreven.
5. **Parsen doe je defensief.** In 2-5% van antwoorden sluit Phi-4-mini-reasoning zijn redenering af met een foutief label (bijvoorbeeld `</roll`) en geeft dan een normale `Final answer:` regel. De parsers lezen de laatste antwoordregel in plaats van te vertrouwen op een goed gevormde `</think>`, en ze werken ongeacht of de server de openingstag `<think>` terugstuurt.

## Fouttypes

`reasoning_eval.py` labelt elk fout antwoord, zodat je faalwijzen kunt tellen zonder 400 sporen te lezen:

| Taak | Fouttype | Betekenis |
|---|---|---|
| deductief | `false_positive` / `false_negative` | beantwoorde Waar voor een Onwaar-stelling / Onwaar voor een Waar-stelling |
| abductief | `wrong_attribute` | juiste entiteit, verkeerde eigenschap |
| abductief | `wrong_entity` | een feit over een andere entiteit |
| abductief | `restated_known_fact` | "verklaarde" de observatie met een feit dat al in de context stond |
| abductief | `denied_missing_fact` | antwoordde "Geen", stellende dat de observatie al volgt |
| beide | `truncated` / `no_answer` | stopte bij `max_tokens`, of geen parsebare eindregel |

## Het aanpassen van de sample

* **Een ander model**: wijzig `MODEL` (of `--model`). Phi-4-reasoning, Phi-4-reasoning-plus en fine-tuned checkpoints werken zolang ze achter een OpenAI-compatibele API draaien.
* **Je eigen data**: schrijf een loader die `Example` objecten retourneert (`context`, `question`, `answer`). De prompts, parsers en rapporten blijven hetzelfde.
* **Grotere runs**: verhoog `per_depth` / `per_domain`. Elke PARARULE-Plus diepte heeft ongeveer 2.700 testitems en elke AbductionRules domein zo'n 600 contexten.

## Beperkingen

* Synthetische regel-gebaseerde data test volgt de regels, niet wereldkennis. Lees de scores niet als algemene redeneervermogen.
* Abductieve scoring is exacte match na normalisatie. De *Simple* split heeft één geldige verklaring per observatie, wat eerlijk is, maar de verwarde splits hebben een checker nodig die verifieert of een voorspeld feit echt de observatie impliceert.
* Resultaten hierboven komen uit één prompt template. De woordkeuze in prompts beïnvloedt beide modellen, vooral hoe de gesloten-wereld aanname wordt uitgelegd.

## Referenties

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock en Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann en Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Phi-4-mini-reasoning model card](https://huggingface.co/microsoft/Phi-4-mini-reasoning) en [technisch rapport](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->