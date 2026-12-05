# Evaluering av deduktiv og abduktiv resonnement med Phi-4-mini-reasoning

Dette eksempelet måler hvor godt Phi-4-mini-reasoning håndterer **logisk** resonnement, i motsetning til matematikk, og viser hvordan man finner ut *hvor* det feiler. Det bruker to små, åpne benchmarks bygget fra syntetiske fakta og regler:

| Oppgave | Spørsmål | Datasett |
|---|---|---|
| **Deduktiv** | Gitt fakta og regler, er et utsagn sant eller falskt? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), dybde 2–5 (MIT) |
| **Abduktiv** | Gitt fakta, regler og en observasjon som ikke følger, hvilket enkelt manglende faktum forklarer det? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), *Simple*-split (MIT) |

Evalueringskoden snakker med hvilken som helst **OpenAI-kompatibel endepunkt**, så den kjører uendret mot [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM eller en Microsoft Foundry-distribusjon.

## Filer

| Fil | Hva den gjør |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Trinnvis gjennomgang: velg et endepunkt, last inn data, kjør, les nøyaktighetsfordeling og feil (80 elementer, noen få minutter på én GPU) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Data lasting, prompts, svar parsing, scoring og feilgeklassifisering. Også et kommandolinjeverktøy for større kjøringer |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Rask start

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

For Foundry Local eller Ollama, se den første cellen i notebooken. Testfiler lastes ned én gang fra kildene over og caches i `./data`. Prøver trekkes med en fast seed, så alle modeller ser de samme elementene.

## Resultater

Full kjøring: 200 deduktive elementer (50 per dybde, balansert sant/falskt) og 200 abduktive elementer (100 Dyr, 100 Person), levert med vLLM på én A100.

* **Phi-4-mini-reasoning**: prøveinnstillinger fra modellkortet (temperatur 0.8, top-p 0.95), `max_tokens` 12288, gjennomsnitt ± std over 3 kjøringer.
* **Phi-4-mini-instruct**: samme prompts, grådig dekoding, `max_tokens` 4096, 1 kjøring, inkludert som en ikke-resonnerings-baseline.

| Utsnitt | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abduktiv (alle)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abduktiv / Dyr | 100 | 87.3 ± 7.2 | 66.0 |
| Abduktiv / Person | 100 | 89.0 ± 1.7 | 62.0 |
| **Deduktiv (alle)** | 200 | 74.0 ± 2.8 | **78.5** |
| Deduktiv / dybde 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Deduktiv / dybde 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Deduktiv / dybde 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Deduktiv / dybde 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Deduktiv / regler **med negasjon** | 93 | **56.3 ± 3.8** | 64.5 |
| Deduktiv / regler uten negasjon | 107 | 89.4 ± 1.9 | 90.7 |

Dette er små prøver (n = 50 per dybde), så behandle forskjeller på noen få poeng som støy.

### Hva tallene viser

1. **Abduksjon er der resonnementmodellen tydelig hjelper** (+24 poeng). Instruct-modellens hovedfeil er ikke en feil gjetning. I 52 av 200 tilfeller svarer den `None`, insisterer på at observasjonen allerede følger og nekter premisset i oppgaven. Phi-4-mini-reasoning gjør nesten aldri dette.
2. **Negasjon er svakheten for deduksjon.** Uten negasjon er begge modeller nær 90 %. Med regler som `If someone is not big then they are poor`, som må leses under antakelsen om lukket verden (*ikke utledbar* betyr *falsk*), faller Phi-4-mini-reasoning til 56 %, nær sjansenivå. Sporene viser at den blander lukket- og åpen-verdenslesning ("katten kan være ikke mektig") i én kjede.
3. **Mer tenkning er et faresignal.** Over tre kjøringer er median fullføringslengde på *feil* svar 2,6× lengre enn korrekte på deduktive elementer (3,912 vs 1,516 tokens) og 4,2× på abduktive elementer (7,076 vs 1,667). Et token-budsjett er et billig tillitssignal: lange spor er verdt en ekstra sjekk eller et nytt forsøk.
4. **Trunkering er sjelden ved 12k tokens** (4–8 av 400 per kjøring). Med et mindre `max_tokens` budsjett blir det en reell feil-kilde, så sjekk `finish_reason` før du klandrer modellen. Et svar kuttet ved `max_tokens` teller kun dersom det allerede hadde skrevet sin siste svarlinje.
5. **Parse forsiktig.** I 2–5 % av responser lukker Phi-4-mini-reasoning resonnementet med en feilformet tag (for eksempel `</roll`) og gir deretter en normal `Final answer:`-linje. Parserne leser siste svarlinje i stedet for å stole på en velformet `</think>`, og de fungerer uavhengig av om serveren returnerer åpningstagen `<think>`.

## Feiltyper

`reasoning_eval.py` merker hvert feil svar, så du kan telle feilmodi i stedet for å lese 400 spor:

| Oppgave | Feiltype | Betydning |
|---|---|---|
| deduktiv | `false_positive` / `false_negative` | svarte Sant for et Falskt utsagn / Falskt for et Sant utsagn |
| abduktiv | `wrong_attribute` | riktig entitet, feil egenskap |
| abduktiv | `wrong_entity` | et faktum om en annen entitet |
| abduktiv | `restated_known_fact` | "forklarte" observasjonen med et faktum som allerede er i konteksten |
| abduktiv | `denied_missing_fact` | svarte "Ingen", med påstand om at observasjonen allerede følger |
| begge | `truncated` / `no_answer` | stoppet ved `max_tokens`, eller ingen tolkbar siste linje |

## Tilpasse eksemplet

* **En annen modell**: endre `MODEL` (eller `--model`). Phi-4-reasoning, Phi-4-reasoning-plus og finjusterte sjekkpunkter fungerer så lenge de serveres bak en OpenAI-kompatibel API.
* **Egne data**: skriv en loader som returnerer `Example` objekter (`context`, `question`, `answer`). Promptene, parserne og rapportene forblir de samme.
* **Større kjøringer**: øk `per_depth` / `per_domain`. Hver PARARULE-Plus dybde har omtrent 2,700 testelementer og hver AbductionRules-domene omtrent 600 kontekster.

## Begrensninger

* Syntetiske regelbaserte data sjekker regeloppfølging, ikke verdens- kunnskap. Ikke les resultatene som generell resonneringsevne.
* Abduktiv scoring er nøyaktig samsvar etter normalisering. *Simple*-split har én gyldig forklaring per observasjon, noe som holder det rettferdig, men de konfundere splittelsene krever en sjekker som verifiserer om et predikert faktum faktisk innebærer observasjonen.
* Resultatene ovenfor kommer fra én promptmal. Formuleringen av prompt påvirker begge modeller, spesielt hvordan antakelsen om lukket verden forklares.

## Referanser

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock og Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann og Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Phi-4-mini-reasoning model card](https://huggingface.co/microsoft/Phi-4-mini-reasoning) og [teknisk rapport](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->