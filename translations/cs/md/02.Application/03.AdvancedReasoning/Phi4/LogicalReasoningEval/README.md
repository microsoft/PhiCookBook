# Hodnocení deduktivního a abduktivního uvažování pomocí Phi-4-mini-reasoning

Před spuštěním příkazů pro nastavení stáhněte [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) a [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) a uložte oba soubory do stejné složky jako notebook. Tuto složku použijte jako pracovní adresář jádra notebooku.

Tento příklad měří, jak dobře Phi-4-mini-reasoning zvládá **logické** uvažování na rozdíl od matematiky, a ukazuje, jak zjistit, *kde* selhává. Používá dva malé otevřené benchmarky vytvořené ze syntetických faktů a pravidel:

| Úkol | Otázka | Datová sada |
|---|---|---|
| **Deduktivní** | Jsou daná fakta a pravidla, je tvrzení Pravdivé nebo Nepravdivé? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), hloubka 2-5 (MIT) |
| **Abduktivní** | Jsou-li dána fakta, pravidla a pozorování, které z nich z nich nevyplývá, které jediné chybějící faktum jej vysvětluje? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), *Jednoduché* rozdělení (MIT) |

Evaluační kód komunikuje s jakýmkoli **koncovým bodem kompatibilním s OpenAI**, takže běží beze změn proti [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM nebo nasazení Microsoft Foundry.

## Soubory

| Soubor | Co dělá |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Podrobný průchod: vyberte endpoint, načtěte data, spusťte, přečtěte rozpis přesnosti a chyby (80 položky, pár minut na jednom GPU) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Načítání dat, promptů, parsování odpovědí, skórování a klasifikace chyb. Také nástroj příkazové řádky pro větší běhy |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Rychlý start

Postup rychlého spuštění proveďte ze zdrojové složky `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval`, ve které jsou soubory `reasoning_eval.py` a `requirements.txt`. Používáte-li přeložený notebook, nastavte před spuštěním buněk importujících sdílený pomocný modul pracovní adresář jádra na tutéž složku.

Samostatné příkazy CLI spouštějte z původní složky lekce [LogicalReasoningEval](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/).

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Pro Foundry Local nebo Ollama viz první buňka v notebooku. Testovací soubory jsou staženy jednou ze zdrojů výše a uložené v mezipaměti `./data`. Vzorky jsou vybírány s fixním seedem, takže každý model vidí stejné položky.

## Výsledky

Plný běh: 200 deduktivních položek (50 na hloubku, vyvážené Pravda/Nepravda) a 200 abduktivních položek (100 Zvíře, 100 Osoba), podáváno s vLLM na jednom A100.

* **Phi-4-mini-reasoning**: nastavení vzorkování z modelové karty (teplota 0.8, top-p 0.95), `max_tokens` 12288, průměr ± sm. odchylka z 3 běhů.
* **Phi-4-mini-instruct**: stejné podněty, greedy dekódování, `max_tokens` 4096, 1 běh, zahrnuto jako baseline bez uvažování.

| Řez | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abduktivní (všechny)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abduktivní / Zvíře | 100 | 87.3 ± 7.2 | 66.0 |
| Abduktivní / Osoba | 100 | 89.0 ± 1.7 | 62.0 |
| **Deduktivní (všechny)** | 200 | 74.0 ± 2.8 | **78.5** |
| Deduktivní / hloubka 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Deduktivní / hloubka 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Deduktivní / hloubka 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Deduktivní / hloubka 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Deduktivní / pravidla **s negací** | 93 | **56.3 ± 3.8** | 64.5 |
| Deduktivní / pravidla bez negace | 107 | 89.4 ± 1.9 | 90.7 |

Jedná se o malé vzorky (n = 50 na hloubku), takže rozdíly o pár bodech považujte za šum.

### Co čísla ukazují

1. **Abdukce je tam, kde model uvažování jasně pomáhá** (+24 bodů). Hlavním selháním instruct modelu není chybný odhad. Ve 52 z 200 případů odpovídá `None`, trvá na tom, že pozorování už plyne, a odmítá premisu úkolu. Phi-4-mini-reasoning to téměř nedělá.
2. **Negace je slabé místo dedukce.** Bez negace jsou oba modely na úrovni téměř 90%. Při použití pravidel jako `If someone is not big then they are poor`, která musí být čtena za předpokladu uzavřeného světa (*nelze odvodit* znamená *nepravda*), klesá Phi-4-mini-reasoning na 56%, blízko náhodě. Stopování ukazuje, že model kombinuje uzavřené i otevřené pojetí světa („kočka nemusí být silná“) v rámci jednoho řetězce.
3. **Více přemýšlení je varovný signál.** Ve třech pokusech byla mediánová délka dokončení *špatných* odpovědí 2.6× oproti správným u deduktivních úloh (3,912 vs 1,516 tokenů) a 4.2× u abduktivních (7,076 vs 1,667). Tokenový limit je levný signál jistoty: dlouhé stopy si zaslouží další pozornost nebo opakování.
4. **Ořezávání na 12k tokenech je vzácné** (4-8 z 400 na běh). Při menším rozpočtu `max_tokens` se stává zdrojem chyb, proto před obviněním modelu vždy zkontrolujte `finish_reason`. Odpověď přerušená na `max_tokens` se počítá pouze, když již obsahovala konečný řádek odpovědi.
5. **Parsujte obezřetně.** V 2-5% odpovědích Phi-4-mini-reasoning uzavírá své uvažování špatně formátovaným tagem (například `</roll`) a poté dává normální řádek `Final answer:`. Parsovací nástroje čtou poslední řádek odpovědi místo spoléhání se na dobře formátovaný `</think>` a fungují bez ohledu na to, zda server vrátí otevírací tag `<think>`.

## Typy chyb

`reasoning_eval.py` označuje každou špatnou odpověď, takže můžete počítat způsoby selhání místo čtení 400 stop:

| Úkol | Typ chyby | Význam |
|---|---|---|
| deduktivní | `false_positive` / `false_negative` | odpověděl Pravda u nepravdivého tvrzení / Nepravda u pravdivého |
| abduktivní | `wrong_attribute` | správná entita, špatný atribut |
| abduktivní | `wrong_entity` | fakt o jiné entitě |
| abduktivní | `restated_known_fact` | "vysvětlil" pozorování faktem, který už je v kontextu |
| abduktivní | `denied_missing_fact` | odpověděl "None", tvrdě že pozorování už vyplývá |
| oba | `truncated` / `no_answer` | zastavil se na `max_tokens` nebo není parsovatelný konečný řádek |

## Úprava vzorku

* **Jiný model**: změňte `MODEL` (nebo `--model`). Phi-4-reasoning, Phi-4-reasoning-plus a jemně doladěné kontrolní body fungují, pokud jsou zpřístupněny za API kompatibilním s OpenAI.
* **Vlastní data**: napište načítací modul, který vrací objekty `Example` (`context`, `question`, `answer`). Výzvy, parséry a zprávy zůstávají stejné.
* **Větší běhy**: zvyšte `per_depth` / `per_domain`. Každá hloubka PARARULE-Plus obsahuje přibližně 2,700 testovacích položek a každá doména AbductionRules asi 600 kontextů.

## Omezení

* Syntetická pravidly řízená data kontrolují dodržování pravidel, ne znalosti světa. Neberte skóre jako obecnou schopnost uvažování.
* Abduktivní skórování je přesná shoda po normalizaci. *Jednoduchý* rozdělení má jediné platné vysvětlení na pozorování, což je fér, ale zmatená rozdělení by potřebovala ověřovač, zda predikované fakty skutečně implikují pozorování.
* Výsledky výše pocházejí z jednoho prompt šablony. Formulace promptu ovlivňuje oba modely, zejména jak je vysvětlena předpoklad uzavřeného světa.

## Reference

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Karta modelu Phi-4-mini-reasoning](https://huggingface.co/microsoft/Phi-4-mini-reasoning) a [technická zpráva](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->