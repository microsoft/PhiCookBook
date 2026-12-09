# Evaluarea raționamentului deductiv și abductiv cu Phi-4-mini-reasoning

Înainte de a rula comenzile de configurare, descărcați [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) și [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) și salvați ambele fișiere în același folder cu notebookul. Folosiți acest folder ca director de lucru al nucleului notebookului.

Acest exemplu măsoară cât de bine gestionează Phi-4-mini-reasoning raționamentul **logic**, spre deosebire de cel matematic, și arată cum să identifici *unde* eșuează. Folosește două benchmark-uri mici și deschise, construite din fapte și reguli sintetice:

| Sarcină | Întrebare | Set de date |
|---|---|---|
| **Deductiv** | Având fapte și reguli, o afirmație este Adevărată sau Falsă? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), adâncime 2-5 (MIT) |
| **Abductiv** | Având fapte, reguli și o observație care nu rezultă, care singurul fapt lipsă o explică? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), divizare *Simplă* (MIT) |

Codul de evaluare comunică cu orice **punct final compatibil cu OpenAI**, deci rulează neschimbat cu [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM sau o implementare Microsoft Foundry.

## Fișiere

| Fișier | Funcție |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Parcurgere pas cu pas: alege un punct final, încarcă date, rulează, citește detalierea acurateței și erorile (elemente 80, câteva minute pe un GPU) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Încărcare date, prompteri, parsare răspuns, scoring și clasificare erori. De asemenea, un instrument de linie de comandă pentru rulări mai mari |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Pornire rapidă

Urmați pașii de pornire rapidă din directorul sursă original `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval`, care conține `reasoning_eval.py` și `requirements.txt`. În notebookul tradus, setați directorul de lucru al kernelului la același director înainte să rulați celulele care importă modulul auxiliar comun.

Rulați comenzile CLI independente din directorul original al lecției [LogicalReasoningEval](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/).

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Pentru Foundry Local sau Ollama, vezi prima celulă a notebook-ului. Fișierele de test sunt descărcate o singură dată din sursele de mai sus și stocate în cache în `./data`. Exemplele sunt extrase cu o sămânță fixă, astfel încât fiecare model să vadă aceleași elemente.

## Rezultate

Rulare completă: elemente deductive 200 (50 pe adâncime, True/Fals echilibrat) și elemente abductive 200 (100 Animal, 100 Persoană), servite cu vLLM pe un singur A100.

* **Phi-4-mini-reasoning**: setări de eșantionare din cardul modelului (temperatură 0.8, top-p 0.95), `max_tokens` 12288, media ± deviația standard peste 3 rulări.
* **Phi-4-mini-instruct**: aceiași prompteri, decodare greedy, `max_tokens` 4096, rulare 1, inclusă ca bază fără raționament.

| Segment | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abductiv (total)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abductiv / Animal | 100 | 87.3 ± 7.2 | 66.0 |
| Abductiv / Persoană | 100 | 89.0 ± 1.7 | 62.0 |
| **Deductiv (total)** | 200 | 74.0 ± 2.8 | **78.5** |
| Deductiv / adâncime 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Deductiv / adâncime 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Deductiv / adâncime 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Deductiv / adâncime 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Deductiv / reguli **cu negație** | 93 | **56.3 ± 3.8** | 64.5 |
| Deductiv / reguli fără negație | 107 | 89.4 ± 1.9 | 90.7 |

Acestea sunt eșantioane mici (n = 50 pe adâncime), deci tratați diferențele de câteva puncte ca zgomot.

### Ce arată cifrele

1. **Abducția este domeniul unde modelul de raționament ajută clar** (+24 puncte). Principalul eșec al modelului instruct nu este o greșeală de estimare. În 52 din 200 cazuri răspunde `None`, insistând că observația deja rezultă și refuzând premisa sarcinii. Phi-4-mini-reasoning aproape niciodată nu face asta.
2. **Negația este punctul slab al deducției.** Fără negație, ambele modele sunt aproape de 90%. Cu reguli ca `If someone is not big then they are poor`, care trebuie citite sub ipoteza lumii închise (*ne-derivabil* înseamnă *fals*), Phi-4-mini-reasoning scade la 56%, aproape de șansă. Urmele arată că amestecă citirea lumii închise și deschise ("pisica ar putea să nu fie puternică") într-un singur lanț.
3. **Mai multă gândire este un semnal de avertizare.** În cele trei rulări, lungimea medie a răspunsurilor *greșite* este 2.6× comparativ cu cele corecte la elementele deductive (3,912 vs 1,516 tokeni) și 4.2× la cele abductive (7,076 vs 1,667). Un buget de tokeni este un semnal ieftin de încredere: tracțiunile lungi merită a doua verificare sau reluare.
4. **Trunchierea este rară la 12k tokeni** (4-8 din 400 pe rulare). Cu un buget mai mic de `max_tokens`, devine o sursă reală de erori, așa că verificați `finish_reason` înainte de a învinui modelul. Un răspuns întrerupt la `max_tokens` contează doar dacă deja a scris linia finală a răspunsului.
5. **Parsați defensiv.** În 2-5% din răspunsuri, Phi-4-mini-reasoning închide raționamentul cu o etichetă defectuoasă (de exemplu `</roll`) și apoi oferă o linie `Final answer:` normală. Parserele citesc ultima linie a răspunsului în loc să se bazeze pe un `</think>` bine format, și funcționează indiferent dacă serverul returnează tag-ul de deschidere `<think>`.

## Tipuri de erori

`reasoning_eval.py` etichetează fiecare răspuns greșit, astfel poți număra modurile de eșec în loc să citești 400 urmăririle:

| Sarcină | Tip eroare | Semnificație |
|---|---|---|
| deductiv | `false_positive` / `false_negative` | a răspuns Adevărat pentru o afirmație Falsă / Fals pentru una Adevărată |
| abductiv | `wrong_attribute` | entitate corectă, proprietate greșită |
| abductiv | `wrong_entity` | un fapt despre o entitate diferită |
| abductiv | `restated_known_fact` | a „explicat” observația cu un fapt deja din context |
| abductiv | `denied_missing_fact` | a răspuns „Niciunul”, susținând că observația rezultă deja |
| ambele | `truncated` / `no_answer` | s-a oprit la `max_tokens` sau fără o linie finală parsabilă |

## Adaptarea exemplului

* **Alt model**: schimbă `MODEL` (sau `--model`). Phi-4-reasoning, Phi-4-reasoning-plus și punctele de control fine-tunate funcționează atâta timp cât sunt servite printr-o API compatibilă cu OpenAI.
* **Datele tale**: scrie un loader care returnează obiecte `Example` (`context`, `question`, `answer`). Prompturile, parser-ele și rapoartele rămân aceleași.
* **Rulări mai mari**: crește `per_depth` / `per_domain`. Fiecare adâncime PARARULE-Plus are aproximativ 2,700 elemente de test și fiecare domeniu AbductionRules are circa 600 contexte.

## Limitări

* Datele sintetice bazate pe reguli verifică urmarea regulilor, nu cunoștințele despre lume. Nu interpreta scorurile ca abilitate generală de raționament.
* Scoringul abductiv este o potrivire exactă după normalizare. Divizarea *Simplă* are o singură explicație validă per observație, păstrând corectitudinea, dar diviziunile confuzionate ar avea nevoie de un verificator care să confirme dacă un fapt prezis chiar implică observația.
* Rezultatele de mai sus provin dintr-un singur șablon de prompt. Formularea promptului afectează ambele modele, mai ales modul în care este explicată ipoteza lumii închise.

## Referințe

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [cardul modelului Phi-4-mini-reasoning](https://huggingface.co/microsoft/Phi-4-mini-reasoning) și [raport tehnic](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->