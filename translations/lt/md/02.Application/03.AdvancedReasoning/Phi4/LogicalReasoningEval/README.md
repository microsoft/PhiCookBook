# Dedukcinio ir abdukcinio samprotavimo vertinimas naudojant Phi-4-mini-reasoning

Prieš vykdydami sąrankos komandas, atsisiųskite [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) ir [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) ir išsaugokite abu failus tame pačiame aplanke kaip bloknotą. Naudokite šį aplanką kaip bloknoto branduolio darbinį katalogą.

Šis pavyzdys matuoja, kaip Phi-4-mini-reasoning atlieka **loginio**, o ne matematinio samprotavimo užduotis, ir parodo, kaip nustatyti, *kur* jis klysta. Naudojami du nedideli atviri vertinimo rinkiniai, sudaryti iš sintetinių faktų ir taisyklių:

| Užduotis | Klausimas | Duomenų rinkinys |
|---|---|---|
| **Dedukcija** | Ar teiginys teisingas, ar klaidingas, kai pateikti faktai ir taisyklės? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), gylis 2-5 (MIT) |
| **Abdukcija** | Kuris vienas trūkstamas faktas paaiškina stebėjimą, neišplaukiantį iš pateiktų faktų ir taisyklių? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), *Simple* dalis (MIT) |

Vertinimo kodas veikia su bet kuriuo **su OpenAI suderinamu galiniu tašku**, todėl jo nekeičiant galima naudoti [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM arba Microsoft Foundry diegimą.

## Failai

| Failas | Paskirtis |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Nuoseklus pavyzdys: pasirinkite galinį tašką, įkelkite duomenis, paleiskite ir peržiūrėkite tikslumo suskirstymą bei klaidas (80 elementų, kelios minutės naudojant vieną GPU) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Duomenų įkėlimas, užklausos, atsakymų analizė, vertinimas ir klaidų klasifikavimas. Taip pat komandų eilutės įrankis didesniems vykdymams |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Sparčioji pradžia

Sparčiosios pradžios veiksmus vykdykite kanoniniame šaltinio aplanke `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval`, kuriame yra `reasoning_eval.py` ir `requirements.txt`. Jei atveriate išverstą užrašinę, prieš vykdydami bendrą pagalbinį modulį importuojančius langelius nustatykite jos branduolio darbinį aplanką į tą patį kanoninį aplanką.

Atskirai paleidžiamas CLI komandas vykdykite iš pradinio pamokos katalogo [LogicalReasoningEval](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/).

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Apie Foundry Local arba Ollama žr. pirmąjį užrašinės langelį. Testų failai vieną kartą atsisiunčiami iš pirmiau nurodytų šaltinių ir saugomi podėlyje `./data`. Pavyzdžiai atrenkami naudojant fiksuotą pradžią, todėl visi modeliai gauna tuos pačius elementus.

## Rezultatai

Visas vykdymas: 200 dedukcijos elementų (po 50 kiekvienam gyliui, po lygiai teisingų ir klaidingų) ir 200 abdukcijos elementų (100 Animal, 100 Person), apdorotų naudojant vLLM su vienu A100.

* **Phi-4-mini-reasoning**: atrankos nustatymai iš modelio kortelės (temperatūra 0.8, top-p 0.95), `max_tokens` 12288, 3 vykdymų vidurkis ± standartinis nuokrypis.
* **Phi-4-mini-instruct**: tos pačios užklausos, godusis dekodavimas, `max_tokens` 4096, 1 vykdymas; įtrauktas kaip nesamprotaujantis atskaitos modelis.

| Pjūvis | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abdukcija (visi)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abdukcija / Animal | 100 | 87.3 ± 7.2 | 66.0 |
| Abdukcija / Person | 100 | 89.0 ± 1.7 | 62.0 |
| **Dedukcija (visi)** | 200 | 74.0 ± 2.8 | **78.5** |
| Dedukcija / gylis 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Dedukcija / gylis 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Dedukcija / gylis 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Dedukcija / gylis 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Dedukcija / taisyklės **su neigimu** | 93 | **56.3 ± 3.8** | 64.5 |
| Dedukcija / taisyklės be neigimo | 107 | 89.4 ± 1.9 | 90.7 |

Imtys nedidelės (n = 50 kiekvienam gyliui), todėl kelių punktų skirtumus laikykite atsitiktiniu svyravimu.

### Ką rodo skaičiai

1. **Samprotavimo modelis aiškiai padeda atliekant abdukciją** (+24 punktų). Pagrindinė instrukcijų modelio klaida nėra neteisingas spėjimas. 52 iš 200 atvejų jis atsako `None`, tvirtindamas, kad stebėjimas jau išplaukia iš pateiktų faktų, ir atmesdamas užduoties prielaidą. Phi-4-mini-reasoning taip daro beveik niekada.
2. **Neigimas yra silpnoji dedukcijos vieta.** Be neigimo abiejų modelių rezultatai artimi 90%. Esant tokioms taisyklėms kaip `If someone is not big then they are poor`, kurias reikia skaityti pagal uždaro pasaulio prielaidą (*neišvedama* reiškia *klaidinga*), Phi-4-mini-reasoning rezultatas sumažėja iki 56%, beveik atsitiktinio spėjimo lygio. Samprotavimo išklotinės rodo, kad vienoje grandinėje jis painioja uždaro ir atviro pasaulio interpretacijas („katė gali būti negalinga“).
3. **Ilgesnis svarstymas yra įspėjamasis ženklas.** Per tris vykdymus *klaidingų* atsakymų generavimo ilgio mediana dedukcijos užduotyse yra 2.6× teisingų atsakymų medianos (3,912 ir 1,516 žetonų), o abdukcijos užduotyse – 4.2× (7,076 ir 1,667). Žetonų biudžetas yra nebrangus pasitikėjimo požymis: ilgas išklotines verta patikrinti dar kartą arba bandyti iš naujo.
4. **Naudojant 12k žetonų, atsakymai retai nukerpami** (4-8 iš 400 per vykdymą). Esant mažesniam `max_tokens` biudžetui, tai tampa tikru klaidų šaltiniu, todėl prieš kaltindami modelį patikrinkite `finish_reason`. Ties `max_tokens` nutrauktas atsakymas įskaičiuojamas tik tada, jei galutinio atsakymo eilutė jau buvo parašyta.
5. **Atsakymus analizuokite atsargiai.** 2-5% atsakymų dalyje Phi-4-mini-reasoning užbaigia samprotavimą netaisyklinga žyme (pavyzdžiui, `</roll`), tada pateikia įprastą `Final answer:` eilutę. Analizatoriai nuskaito paskutinę atsakymo eilutę, nepasikliaudami taisyklinga `</think>`, ir veikia nepriklausomai nuo to, ar serveris grąžina pradžios žymę `<think>`.

## Klaidų tipai

`reasoning_eval.py` pažymi kiekvieną neteisingą atsakymą, todėl galima suskaičiuoti klaidų tipus, užuot skaičius 400 išklotinių:

| Užduotis | Klaidos tipas | Reikšmė |
|---|---|---|
| dedukcija | `false_positive` / `false_negative` | klaidingas teiginys įvertintas kaip teisingas arba teisingas kaip klaidingas |
| abdukcija | `wrong_attribute` | teisingas objektas, neteisinga savybė |
| abdukcija | `wrong_entity` | faktas apie kitą objektą |
| abdukcija | `restated_known_fact` | stebėjimas paaiškintas jau kontekste esančiu faktu |
| abdukcija | `denied_missing_fact` | atsakyta „None“, teigiant, kad stebėjimas jau išplaukia iš faktų |
| abi | `truncated` / `no_answer` | sustota ties `max_tokens` arba nėra išanalizuojamos galutinės eilutės |

## Pavyzdžio pritaikymas

* **Kitas modelis**: pakeiskite `MODEL` (arba `--model`). Phi-4-reasoning, Phi-4-reasoning-plus ir papildomai pritaikyti kontroliniai taškai veikia, jei jie teikiami per su OpenAI suderinamą API.
* **Savi duomenys**: parašykite įkėlimo funkciją, kuri grąžina `Example` objektus (`context`, `question`, `answer`). Užklausos, analizatoriai ir ataskaitos lieka tokie patys.
* **Didesni vykdymai**: padidinkite `per_depth` / `per_domain`. Kiekvienas PARARULE-Plus gylis turi apie 2,700 testo elementų, o kiekviena AbductionRules sritis – apie 600 kontekstų.

## Apribojimai

* Sintetiniai taisyklėmis pagrįsti duomenys tikrina taisyklių laikymąsi, o ne pasaulio žinias. Nelaikykite įverčių bendro samprotavimo gebėjimo matu.
* Abdukcijos vertinimas po normalizavimo reikalauja tikslaus atitikmens. *Simple* dalyje kiekvienas stebėjimas turi vieną tinkamą paaiškinimą, todėl vertinimas išlieka sąžiningas, tačiau dalims su painiojančiais veiksniais reikėtų tikrintuvo, nustatančio, ar prognozuotas faktas iš tiesų lemia stebėjimą.
* Pirmiau pateikti rezultatai gauti naudojant vieną užklausos šabloną. Užklausos formuluotė veikia abu modelius, ypač tai, kaip paaiškinama uždaro pasaulio prielaida.

## Nuorodos

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Phi-4-mini-reasoning modelio kortelė](https://huggingface.co/microsoft/Phi-4-mini-reasoning) ir [techninė ataskaita](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
