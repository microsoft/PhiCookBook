# Deduktív és abduktív következtetés értékelése Phi-4-mini-reasoning segítségével

A beállítási parancsok futtatása előtt töltse le a [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) és a [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) fájlt, és mentse mindkettőt a jegyzetfüzettel azonos mappába. Ezt a mappát használja a jegyzetfüzet kernelének munkakönyvtáraként.

Ez a minta azt méri, hogy a Phi-4-mini-reasoning mennyire kezeli jól a **logikai** érvelést, a matematikával ellentétben, és megmutatja, hogyan deríthetjük ki, *hol* hibázik. Két kis, nyílt benchmarkot használ, amelyek szintetikus tényekből és szabályokból állnak:

| Feladat | Kérdés | Adathalmaz |
|---|---|---|
| **Deduktív** | Adott tények és szabályok alapján az állítás igaz vagy hamis? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), mélység 2-5 (MIT) |
| **Abduktív** | Adott tények, szabályok és egy megfigyelés, ami nem következik belőlük; melyik hiányzó tény magyarázza azt? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), *Egyszerű* megosztás (MIT) |

Az értékelő kód bármely **OpenAI-kompatibilis végponttal** kommunikál, így változtatás nélkül futtatható [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM vagy egy Microsoft Foundry telepítés ellen.

## Fájlok

| Fájl | Mit csinál |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Lépésről lépésre: választson végpontot, töltse be az adatokat, futtassa, olvassa el a pontosság részleteit és hibákat (80 elemek, néhány perc egy GPU-n) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Adatbetöltés, kérdések, válasz értelmezése, pontozás és hibák osztályozása. Parancssori eszköz nagyobb futtatásokhoz is |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Gyors indítás

A gyors kezdés lépéseit az eredeti `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval` forrásmappából futtasd, amelyben a `reasoning_eval.py` és a `requirements.txt` található. Ha a lefordított jegyzetfüzetet használod, a közös segédmodult importáló cellák futtatása előtt állítsd a kernel munkakönyvtárát ugyanerre a mappára.

Az önálló CLI-parancsokat a lecke eredeti [LogicalReasoningEval](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/) könyvtárából futtassa.

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Foundry Local vagy Ollama esetén lásd a jegyzetfüzet első celláját. A tesztfájlok egyszer töltődnek le a fenti forrásokból és gyorsítótárazva vannak `./data` helyen. A minták rögzített maggal húzottak, így minden modell ugyanazokat az elemeket látja.

## Eredmények

Teljes futtatás: 200 deduktív tételek (50 mélységenként, kiegyensúlyozott Igaz/Hamis) és 200 abduktív tételek (100 Állat, 100 Személy), vLLM-val kiszolgálva egy A100-n.

* **Phi-4-mini-reasoning**: mintavételezési beállítások a modellkártyáról (hőmérséklet 0.8, top-p 0.95), `max_tokens` 12288, átlag ± szórás 3 futás alatt.
* **Phi-4-mini-instruct**: ugyanolyan visszakérdezések, mohó dekódolás, `max_tokens` 4096, 1 futtatás, nem-érvelési referenciaalapként.

| Részhalmaz | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abduktív (összes)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abduktív / Állat | 100 | 87.3 ± 7.2 | 66.0 |
| Abduktív / Személy | 100 | 89.0 ± 1.7 | 62.0 |
| **Deduktív (összes)** | 200 | 74.0 ± 2.8 | **78.5** |
| Deduktív / 2 mélység | 50 | 82.0 ± 2.0 | 80.0 |
| Deduktív / 3 mélység | 50 | 78.0 ± 6.0 | 74.0 |
| Deduktív / 4 mélység | 50 | 66.0 ± 4.0 | 84.0 |
| Deduktív / 5 mélység | 50 | 70.0 ± 4.0 | 76.0 |
| Deduktív / szabályok **negációval** | 93 | **56.3 ± 3.8** | 64.5 |
| Deduktív / szabályok negáció nélkül | 107 | 89.4 ± 1.9 | 90.7 |

Ezek kis minták (n = 50 mélységenként), ezért néhány pontnyi különbséget zajnak tekintsen.

### Mit mutatnak a számok

1. **Az abdukciónál a következtető modell egyértelműen segít** (+24 pont). Az instrukciós modell fő hibája nem a rossz találgatás. 52 a 200 esetekben `None` választ ad, ragaszkodva ahhoz, hogy a megfigyelés már következik, és elutasítva a feladat premisszáját. Phi-4-mini-reasoning szinte soha nem teszi ezt.
2. **A tagadás a gyenge pont a levezetésben.** Tagadás nélkül mindkét modell közel 90%-on teljesít. Olyan szabályokkal, mint a `If someone is not big then they are poor`, amelyeket zárt világ feltételezés mellett kell olvasni (*nem vezethető le* jelentése *hamis*), a Phi-4-mini-reasoning 56%-re esik vissza, ami majdnem véletlenszerű. A nyomok azt mutatják, hogy egy láncon belül keveri a zárt és nyílt világ feltételezést ("a macska lehet, hogy nem erős").
3. **Több gondolkodás figyelmeztető jel.** A három futás során a *helytelen* válaszok medián válaszhossza a deduktív feladatoknál 2.6×-szorosa a helyes válaszokénak (3,912 vs 1,516 token), az abduktív feladatoknál pedig 4.2× (7,076 vs 1,667). A token költség olcsó bizalmi jelzés: a hosszú következtetések megérnek egy második nézést vagy egy újrapróbálkozást.
4. **A levágás ritka 12k token mellett** (4-8 az 400 futásonként). Kisebb `max_tokens` tokenkerettel ez valódi hibaforrássá válik, ezért ellenőrizd a `finish_reason`-t, mielőtt hibáztatnád a modellt. Egy `max_tokens`-nél megszakított válasz csak akkor számít, ha már megírta a végső válasz sorát.
5. **Elemzőként védekezve járj el.** A válaszok 2-5%-ában a Phi-4-mini-reasoning hibás címkével zárja az érvelését (például `</roll`) és utána normális `Final answer:` sort ad meg. Az elemzők az utolsó válaszsorra hagyatkoznak a jól formázott `</think>` helyett, és működnek akkor is, ha a szerver nem küldi vissza a nyitó `<think>` taget.

## Hibatípusok

`reasoning_eval.py` jelöli az összes helytelen választ, így megszámolhatja a hibamódokat ahelyett, hogy 400 nyomokat olvasna:

| Feladat | Hibatípus | Jelentés |
|---|---|---|
| deduktív | `false_positive` / `false_negative` | Igaz állításra Hamis, vagy Hamisra Igaz választ adott |
| abduktív | `wrong_attribute` | helyes entitás, rossz tulajdonság |
| abduktív | `wrong_entity` | tény egy másik entitásról |
| abduktív | `restated_known_fact` | a megfigyelést egy már a kontextusban lévő ténnyel "magyarázta" |
| abduktív | `denied_missing_fact` | "Nincs" választ adott, állítva, hogy a megfigyelés már következik |
| mindkettő | `truncated` / `no_answer` | megállt `max_tokens` pontnál, vagy nem volt értelmezhető záró sor |

## Minta átalakítása

* **Egy másik modell**: változtass `MODEL`-n (vagy `--model`-on). A Phi-4-reasoning-ek, Phi-4-reasoning-plus-ek és az utánfinomított ellenőrzőpontok addig működnek, amíg OpenAI kompatibilis API mögött szolgálják ki őket.
* **Saját adatok**: írj egy betöltőt, amely `Example` objektumokat ad vissza (`context`, `question`, `answer`). A parancsok, az elemzők és a jelentések ugyanazok maradnak.
* **Nagyobb futtatások**: növeld a `per_depth` / `per_domain` értéket. Minden PARARULE-Plus mélység körülbelül 2,700 tesztesetből áll, és minden AbductionRules domain kb. 600 kontextust tartalmaz.

## Korlátozások

* A szintetikus szabályalapú adatok a szabálykövetést tesztelik, nem a világismeretet. Ne értelmezze az eredményeket általános következtetési képességként.
* Az abduktív pontozás pontos egyezés normalizálás után. Az *Egyszerű* felosztás egyértelmű magyarázattal rendelkezik egy megfigyelésre, ami igazságos marad, de a kevert felosztásokhoz olyan ellenőrző kell, amely megerősíti, hogy a jósolt tény valóban magyarázza-e a megfigyelést.
* A fenti eredmény egy kérés sablonból ered. A kérdés megfogalmazása befolyásolja mindkét modellt, különösen, hogy hogyan magyarázzák a zárt világ feltételezést.

## Hivatkozások

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Phi-4-mini-reasoning modellkártya](https://huggingface.co/microsoft/Phi-4-mini-reasoning) és [műszaki jelentés](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->