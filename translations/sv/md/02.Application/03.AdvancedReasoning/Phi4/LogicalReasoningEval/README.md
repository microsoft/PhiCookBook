# Utvärdering av deduktivt och abduktivt resonerande med Phi-4-mini-resonerande

Detta exempel mäter hur väl Phi-4-mini-resonerande hanterar **logiskt** resonemang, till skillnad från matematik, och visar hur man tar reda på *var* det brister. Det använder två små, öppna benchmarks byggda av syntetiska fakta och regler:

| Uppgift | Fråga | Dataset |
|---|---|---|
| **Deduktivt** | Givna fakta och regler, är ett påstående Sant eller Falskt? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), djup 2-5 (MIT) |
| **Abduktivt** | Givna fakta, regler och en observation som inte följer, vilket ensamt saknat faktum förklarar det? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), *Simple* split (MIT) |

Utvärderingskoden kommunicerar med valfri **slutpunkt som är kompatibel med OpenAI** och kan därför köras utan ändringar mot [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM eller en Microsoft Foundry-distribution.

## Filer

| Fil | Vad den gör |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Steg-för-steg-genomgång: välj en endpunkt, ladda data, kör, läs noggrannhetsuppdelning och fel (80 objekt, några minuter på en GPU) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Data laddning, prompts, svarstolkning, poängsättning och felklassificering. Även ett kommandoradsverktyg för större körningar |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Snabbstart

Kör snabbstarten från lagringsplatsens ordinarie källmapp `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval`. Den innehåller `reasoning_eval.py` och `requirements.txt`. Använd den mappen som arbetskatalog för den lokaliserade notebook-kärnan.

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

För Foundry Local eller Ollama, se den första cellen i notebooken. Testfiler laddas ner en gång från källorna ovan och cachas i `./data`. Exempel tas ut med ett fast frö, så varje modell ser samma objekt.

## Resultat

Full körning: 200 deduktiva objekt (50 per djup, balanserat Sant/Falskt) och 200 abduktiva objekt (100 Djur, 100 Person), serverade med vLLM på en A100.

* **Phi-4-mini-resonerande**: sampling-inställningar från modelkortet (temperatur 0.8, topp-p 0.95), `max_tokens` 12288, medel ± std över 3 körningar.
* **Phi-4-mini-instruct**: samma prompts, girig avkodning, `max_tokens` 4096, 1 körning, inkluderad som en icke-resonerande baseline.

| Skiva | n | Phi-4-mini-resonerande | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abduktivt (alla)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abduktivt / Djur | 100 | 87.3 ± 7.2 | 66.0 |
| Abduktivt / Person | 100 | 89.0 ± 1.7 | 62.0 |
| **Deduktivt (alla)** | 200 | 74.0 ± 2.8 | **78.5** |
| Deduktivt / djup 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Deduktivt / djup 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Deduktivt / djup 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Deduktivt / djup 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Deduktivt / regler **med negation** | 93 | **56.3 ± 3.8** | 64.5 |
| Deduktivt / regler utan negation | 107 | 89.4 ± 1.9 | 90.7 |

Detta är små prover (n = 50 per djup), så behandla skillnader på några få poäng som brus.

### Vad siffrorna visar

1. **Abduktion är där resonemangsmodellen tydligt hjälper** (+24 poäng). Instruktionsmodellens största fel är inte en felaktig gissning. I 52 av 200 fall svarar den `None`, insisterar på att observationen redan följer och vägrar uppgiften premiss. Phi-4-mini-resonerande gör nästan aldrig detta.
2. **Negation är svaga punkten för deduktion.** Utan negation är båda modellerna nära 90%. Med regler som `If someone is not big then they are poor`, som måste läsas under antagandet om stängd värld (*inte härledd* betyder *falsk*), faller Phi-4-mini-resonerande till 56%, nära slumpen. Spåren visar att den blandar stängd- och öppenvärdsläsning ("katten kanske inte är kraftfull") inom en kedja.
3. **Mer tänkande är en varningssignal.** Över tre körningar är medianlängden för *felaktiga* svar 2,6× så lång som korrekta på deduktiva objekt (3 912 vs 1 516 tokens) och 4,2× på abduktiva objekt (7 076 vs 1 667). En token-budget är en billig förtroendesignal: långa spår är värda en andra titt eller ett omförsök.
4. **Förkortning är sällsynt vid 12k tokens** (4-8 av 400 per körning). Med en mindre `max_tokens` budget blir det en verklig felkälla, så kontrollera `finish_reason` innan du skyller på modellen. Ett svar avklippt vid `max_tokens` räknas endast om det redan hade skrivit sin slutgiltiga svarrad.
5. **Tolka defensivt.** I 2-5 % av svaren avslutar Phi-4-mini-resonerande sitt resonemang med en felaktig tagg (t.ex. `</roll`) och ger sedan en normal `Final answer:` rad. Parserna läser sista svarsraden istället för att förlita sig på en välformad `</think>`, och de fungerar oavsett om servern returnerar öppnande `<think>` tagg eller inte.

## Feltyper

`reasoning_eval.py` etiketterar varje felaktigt svar, så du kan räkna feltyper istället för att läsa 400 spår:

| Uppgift | Feltyp | Betydelse |
|---|---|---|
| deduktivt | `false_positive` / `false_negative` | svarade Sant för ett Falskt påstående / Falskt för ett Sant |
| abduktivt | `wrong_attribute` | rätt entitet, fel egenskap |
| abduktivt | `wrong_entity` | ett faktum om en annan entitet |
| abduktivt | `restated_known_fact` | "förklarade" observationen med ett faktum som redan fanns i kontexten |
| abduktivt | `denied_missing_fact` | svarade "Ingen", och hävdade att observationen redan följer |
| båda | `truncated` / `no_answer` | stoppade vid `max_tokens`, eller ingen tolkbar slutrad |

## Anpassa exemplet

* **En annan modell**: ändra `MODEL` (eller `--model`). Phi-4-resonerande, Phi-4-resonerande-plus och finjusterade checkpoints fungerar så länge de serveras bakom en OpenAI-kompatibel API.
* **Egna data**: skriv en loader som returnerar `Example` objekt (`context`, `question`, `answer`). Prompts, parser och rapporter förblir desamma.
* **Större körningar**: höj `per_depth` / `per_domain`. Varje PARARULE-Plus-djup har cirka 2 700 testobjekt och varje AbductionRules-domän cirka 600 kontexter.

## Begränsningar

* Syntetiska regelbaserade data testar regeluppföljning, inte världskunskap. Tolka inte resultaten som generell resonemangsförmåga.
* Abduktiv poängsättning är exakt matchning efter normalisering. *Simple* split har en enda giltig förklaring per observation, vilket gör detta rättvist, men de förväxlade splits skulle behöva en kontrollant som verifierar om ett förutspått faktum verkligen medför observationen.
* Resultaten ovan kommer från en promptmall. Formuleringen av prompten påverkar båda modellerna, särskilt hur antagandet om stängd värld förklaras.

## Referenser

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock och Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann och Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Phi-4-mini-reasoning modelkort](https://huggingface.co/microsoft/Phi-4-mini-reasoning) och [teknisk rapport](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->