# Vyhodnocovanie deduktívneho a abduktívneho uvažovania s Phi-4-mini-reasoning

Pred spustením príkazov na nastavenie stiahnite [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) a [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) a oba súbory uložte do rovnakého priečinka ako notebook. Tento priečinok použite ako pracovný adresár jadra notebooku.

Tento príklad meria, ako dobre Phi-4-mini-reasoning zvláda **logické** uvažovanie oproti matematike a ukazuje, ako zistiť *kde* zlyháva. Používa dva malé, otvorené benchmarky vytvorené zo syntetických faktov a pravidiel:

| Úloha | Otázka | Dátová sada |
|---|---|---|
| **Deduktívne** | Sú dané fakty a pravidlá, je výrok pravdivý alebo nepravdivý? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), hĺbka 2-5 (MIT) |
| **Abduktívne** | S danými faktami, pravidlami a pozorovaním, ktoré z nich nevyplýva, ktorý jeden chýbajúci fakt to vysvetľuje? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), *jednodielne* rozdelenie (MIT) |

Kód vyhodnotenia komunikuje s akýmkoľvek **koncovým bodom kompatibilným s OpenAI**, takže beží bez zmien voči [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM alebo nasadeniu Microsoft Foundry.

## Súbory

| Súbor | Čo robí |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Krok za krokom: vyberte koncový bod, načítajte dáta, spustite, prečítajte rozpis presnosti a chyby (80 položiek, pár minút na jednom GPU) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Načítanie dát, promptovanie, analýza odpovedí, hodnotenie a klasifikácia chýb. Tiež nástroj príkazového riadku pre väčšie spustenia |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Rýchly štart

Spustite kroky rýchleho štartu z pôvodného zdrojového priečinka `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval`, ktorý obsahuje `reasoning_eval.py` a `requirements.txt`. Ak otvoríte lokalizovaný notebook, nastavte pracovný priečinok jadra na ten istý priečinok ešte pred spustením buniek, ktoré importujú zdieľaný pomocný modul.

Samostatné príkazy CLI spúšťajte z pôvodného priečinka lekcie [LogicalReasoningEval](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/).

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Pre Foundry Local alebo Ollama pozrite prvú bunku notebooku. Testovacie súbory sa stiahnu raz zo zdrojov vyššie a uloží sa do vyrovnávacej pamäte v `./data`. Vzorky sú vyberané s pevnou náhodnosťou, takže každý model vidí rovnaké položky.

## Výsledky

Úplné spustenie: 200 deduktívnych položiek (50 na hĺbku, vyvážený pomer Pravda/Nepravda) a 200 abduktívnych položiek (100 Zviera, 100 Osoba), podávané vLLM na jednom A100.

* **Phi-4-mini-reasoning**: nastavenia vzorkovania z modelovej karty (teplota 0.8, top-p 0.95), `max_tokens` 12288, priemer ± štandardná odchýlka z 3 spustení.
* **Phi-4-mini-instruct**: rovnaké prompty, chamtivé dekódovanie, `max_tokens` 4096, 1 spustenie, zahrnuté ako základná línia bez uvažovania.

| Výrez | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abduktívne (všetky)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abduktívne / Zviera | 100 | 87.3 ± 7.2 | 66.0 |
| Abduktívne / Osoba | 100 | 89.0 ± 1.7 | 62.0 |
| **Deduktívne (všetky)** | 200 | 74.0 ± 2.8 | **78.5** |
| Deduktívne / hĺbka 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Deduktívne / hĺbka 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Deduktívne / hĺbka 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Deduktívne / hĺbka 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Deduktívne / pravidlá **s negáciou** | 93 | **56.3 ± 3.8** | 64.5 |
| Deduktívne / pravidlá bez negácie | 107 | 89.4 ± 1.9 | 90.7 |

Sú to malé vzorky (n = 50 na hĺbku), preto považujte rozdiely o niekoľko bodov za šum.

### Čo čísla ukazujú

1. **Abdukcia je tam, kde model uvažovania jasne pomáha** (+24 body). Hlavná chyba inštruktážneho modelu nie je nesprávny tip. V 52 z 200 prípadov odpovedá `None`, trvajúc na tom, že pozorovanie už vyplýva a odmieta premisu úlohy. Phi-4-mini-reasoning to takmer nikdy nerobí.
2. **Negácia je slabým miestom dedukcie.** Bez negácie sú oba modely blízko 90 %. Pri pravidlách ako `If someone is not big then they are poor`, ktoré sa čítajú za predpokladu uzavretého sveta (*nie je odvodené* znamená *nepravda*), klesá Phi-4-mini-reasoning na 56%, blízko k náhode. Záznamy ukazujú zmiešavanie uzavretého a otvoreného sveta čítania ("mačka možno nie je mocná") v jednom reťazci.
3. **Viac premýšľania je varovný signál.** Za tri spustenia je stredná dĺžka doplnenia *nesprávnych* odpovedí 2.6× oproti správnym pri deduktívnych položkách (3,912 vs 1,516 tokenov) a 4.2× pri abduktívnych položkách (7,076 vs 1,667). Limit tokenov je lacný signál dôvery: dlhé stopy stoja za druhý pohľad alebo opakované spustenie.
4. **Orezanie je vzácne pri 12k tokenoch** (4-8 z 400 na spustenie). Pri menšom limite `max_tokens` sa to stáva skutočným zdrojom chýb, preto skontrolujte `finish_reason` pred obviňovaním modelu. Odpoveď prerušená na `max_tokens` sa počíta iba ak už napísala záverečný riadok odpovede.
5. **Parsujte opatrne.** V 2-5% odpovedí Phi-4-mini-reasoning ukončuje uvažovanie nesprávnym označením (napr. `</roll`) a potom dáva normálny riadok `Final answer:`. Parsovacie nástroje čítajú posledný riadok odpovede namiesto spoliehania sa na dobre vytvorený `</think>` a fungujú, či už server vráti otvárací tag `<think>` alebo nie.

## Typy chýb

`reasoning_eval.py` označuje každú nesprávnu odpoveď, aby ste mohli počítať režimy zlyhania namiesto čítania 400 záznamov:

| Úloha | Typ chyby | Význam |
|---|---|---|
| deduktívna | `false_positive` / `false_negative` | odpovedal Pravda na Nepravdivý výrok / Neprávda na Pravdivý |
| abduktívna | `wrong_attribute` | správny subjekt, nesprávna vlastnosť |
| abduktívna | `wrong_entity` | fakt o inom subjekte |
| abduktívna | `restated_known_fact` | "vysvetlil" pozorovanie faktom už v kontexte |
| abduktívna | `denied_missing_fact` | odpovedal "Nič", tvrdíac, že pozorovanie už vyplýva |
| obidve | `truncated` / `no_answer` | zastavil sa na `max_tokens` alebo bez parsovateľného záverečného riadku |

## Prispôsobenie príkladu

* **Iný model**: zmeňte `MODEL` (alebo `--model`). Phi-4-reasoning, Phi-4-reasoning-plus a doladené kontrolné body fungujú, pokiaľ sú podávané cez API kompatibilné s OpenAI.
* **Vlastné dáta**: napíšte načítavač, ktorý vracia objekty `Example` (`context`, `question`, `answer`). Promptovanie, parsovanie a správy zostávajú rovnaké.
* **Väčšie spustenia**: zvýšte `per_depth` / `per_domain`. Každá hĺbka PARARULE-Plus má asi 2,700 testovacích položiek a každá doména AbductionRules asi 600 kontextov.

## Obmedzenia

* Syntetické dáta na základe pravidiel kontrolujú dodržiavanie pravidiel, nie znalosti sveta. Nepovažujte skóre za všeobecnú schopnosť uvažovania.
* Abduktívne hodnotenie je presná zhoda po normalizácii. *Jednodielne* rozdelenie má jediné platné vysvetlenie na pozorovanie, čo je férové, ale zmiešané rozdelenia by potrebovali overovač, či predpovedaný fakt skutočne implikuje pozorovanie.
* Vyššie výsledky pochádzajú z jednej šablóny promptu. Formulácia promptu ovplyvňuje oba modely, obzvlášť spôsob, akým je vysvetlený predpoklad uzavretého sveta.

## Referencie

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [modelová karta Phi-4-mini-reasoning](https://huggingface.co/microsoft/Phi-4-mini-reasoning) a [technická správa](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->