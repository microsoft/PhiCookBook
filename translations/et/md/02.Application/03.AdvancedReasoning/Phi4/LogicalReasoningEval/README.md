# Deduktiivse ja abduktiivse järeldamise hindamine Phi-4-mini-reasoninguga

See proovimaterjal mõõdab, kui hästi Phi-4-mini-reasoning käsitleb **loogilist** järeldamist, erinevalt matemaatikast, ja näitab, kuidas leida, *kus* see ebaõnnestub. See kasutab kahte väikest, avatud võrdlusmõõdikut, mis on ehitatud sünteetilistest faktidest ja reeglitest:

| Ülesanne | Küsimus | Andmekogum |
|---|---|---|
| **Deduktiivne** | Antud faktid ja reeglid, kas väide on tõene või väär? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), sügavus 2-5 (MIT) |
| **Abduktiivne** | Antud faktid, reeglid ja vaatlus, mis ei järgne, milline üksik puuduolev fakt seda selgitab? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), *Simple* jaotus (MIT) |

Hindamiskood suhtleb mis tahes **OpenAI-ga ühilduva lõpp-punktiga**, nii et see töötab muutmata kujul teenusega [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM või Microsoft Foundry juurutusega.

## Failid

| Fail | Mida ta teeb |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Samm-sammuline juhend: vali lõpp-punkt, laadi andmed, käivita, loe täpsuse jaotust ja vigu (80 eset, paar minutit ühe GPU peal) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Andmete laadimine, kordused, vastuste parsimine, skoorimine ja vigade klassifikatsioon. Samuti käsurea tööriist suuremate jooksutuste jaoks |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Kiire algus

Käivita kiirjuhendi näide hoidla ametlikust lähtekaustast `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval`. See sisaldab faile `reasoning_eval.py` ja `requirements.txt`. Kasuta seda kausta lokaliseeritud märkmiku kerneli töökataloogina.

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Foundry Locali või Ollama jaoks vt märkmiku esimest lahtrit. Testfailid laaditakse allikatega üles üks kord ja vahemällu `./data`. Proovivalimid tehakse fikseeritud seemnega, nii et iga mudel näeb samu esemeid.

## Tulemused

Täisjooks: 200 deduktiivset eset (50 sügavuse kohta, tasakaalustatud tõene/vale) ja 200 abduktiivset eset (100 Loom, 100 Inimene), serveeritud vLLM-ga ühe A100 peal.

* **Phi-4-mini-reasoning**: proovi sätted mudelikaardilt (temperatuur 0.8, top-p 0.95), `max_tokens` 12288, keskmine ± standardhälve 3 jooksu üle.
* **Phi-4-mini-instruct**: samad kordused, ahne dekodeerimine, `max_tokens` 4096, 1 jooks, kaasatud mitte-järeldava baasjoone jaoks.

| Lõik | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abduktiivne (kõik)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abduktiivne / Loom | 100 | 87.3 ± 7.2 | 66.0 |
| Abduktiivne / Inimene | 100 | 89.0 ± 1.7 | 62.0 |
| **Deduktiivne (kõik)** | 200 | 74.0 ± 2.8 | **78.5** |
| Deduktiivne / sügavus 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Deduktiivne / sügavus 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Deduktiivne / sügavus 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Deduktiivne / sügavus 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Deduktiivne / reeglid **negaatsiooniga** | 93 | **56.3 ± 3.8** | 64.5 |
| Deduktiivne / reeglid ilma negaatsioonita | 107 | 89.4 ± 1.9 | 90.7 |

Need on väikesed valimid (n = 50 sügavuse kohta), nii et mõtle erinevusi mõne punkti piires müra hulka.

### Mida numbrid näitavad

1. **Abduktsioon on koht, kus järeldusmudel selgelt abistab** (+24 punkti). Instruct-mudeli peamine ebaõnnestumine ei ole vale oletus. 52-st 200 juhtumist vastab ta `None`, väites, et vaatlus juba järgneb ja keeldudes ülesande eeldusest. Phi-4-mini-reasoning teeb seda peaaegu mitte kunagi.
2. **Negaatsioon on deduktsiooni nõrk koht.** Ilma negaatsioonita on mõlemad mudelid ligi 90%. Reeglitega nagu `If someone is not big then they are poor`, mida tuleb lugeda suletud maailma asumptsi all (*mitte tuletatav* tähendab *vale*), langeb Phi-4-mini-reasoning 56%-ni, juhuslikule tasemele. Trassid näitavad, et ta segab suletud ja avatud maailma lugemist ("kass võib olla mitte võimas") ühes järeldusahelas.
3. **Rohkem mõtlemist on hoiatussignaal.** Kolmel korral täites on *valede* vastuste mediaankõne pikkus deduktiivsetel esemetel 2.6× suurem kui õigete vastustel (3 912 vs 1 516 tokenit) ja abduktiivsetel 4.2× (7 076 vs 1 667). Tokenite eelarve on odav enesekindluse signaal: pikad trassid väärivad teist pilku või korduskatset.
4. **Trunkatsioon on 12k tokeni juures haruldane** (4-8 juhtumit 400-st jooksu kohta). Väiksema `max_tokens` eelarvega muutub see tõeliseks veavallaks, nii et kontrolli `finish_reason` enne, kui mudelit süüdistad. Vastuse katkemine `max_tokens` tähistab ainult siis viga, kui ta oli juba kirjutanud oma lõpliku vastuserea.
5. **Parseeri kaitsvamalt.** 2-5% vastustest lõpetab Phi-4-mini-reasoning oma järeldamise vigase märgendiga (näiteks `</roll`) jajärel annab tavalise `Final answer:` rea. Parserid loevad viimast vastuserida, mitte ei tugine korrektselt vormistatud `</think>`-le, ja töötavad sõltumata sellest, kas server tagastab avamismärgendit `<think>`.

## Veatüübid

`reasoning_eval.py` märgib iga valesti vastuse, nii et saad lugeda ebaõnnestumise mustreid ilma 400 trassi läbi lugemata:

| Ülesanne | Veatüüp | Tähendus |
|---|---|---|
| deduktiivne | `false_positive` / `false_negative` | vastas Tõene Väärale / Väär Tõesele väitele |
| abduktiivne | `wrong_attribute` | õige üksus, vale omadus |
| abduktiivne | `wrong_entity` | fakt teise üksuse kohta |
| abduktiivne | `restated_known_fact` | "selgitas" vaatlust faktiga, mis oli juba kontekstis |
| abduktiivne | `denied_missing_fact` | vastas "Puudub", väites, et vaatlus juba järgneb |
| mõlemad | `truncated` / `no_answer` | lõpetas `max_tokens` juures või polnud parsitavat lõppu |

## Proovi kohandamine

* **Teine mudel**: muuda `MODEL` (või `--model`). Phi-4-reasoning, Phi-4-reasoning-plus ja korratavad mudelid töötavad, kui neid serveeritakse OpenAI-ühilduva API taha.
* **Oma andmed**: kirjuta laadija, mis tagastab `Example` objekte (`context`, `question`, `answer`). Kordused, parserid ja raportid jäävad samaks.
* **Suuremad jooksud**: tõsta `per_depth` / `per_domain`. Iga PARARULE-Plus sügavus sisaldab umbes 2700 test eset ja iga AbductionRules domeen umbes 600 konteksti.

## Piirangud

* Sünteetiline reeglitel põhinev andmekogu kontrollib reeglite järgimist, mitte maailmateadmisi. Ära tõlgenda skooride täpsust üldise järeldamisvõime näitajana.
* Abduktiivse hindamise puhul on täpne vaste pärast normaliseerimist. *Simple* jaotuses on igale vaatlusele ainult üks kehtiv selgitus, mis hoiab selle õiglasena, kuid segamini läinud jaotused vajaksid kontrollijat, mis kinnitab, kas prognoositud fakt tegelikult sisaldab vaatlust.
* Ülaltoodud tulemused pärinevad ühest korduse mallist. Korduse sõnastus mõjutab mõlemaid mudeleid, eriti seda, kuidas suletud maailma oletust selgitatakse.

## Viited

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock ja Jiamou Liu. 2022. *Mitmeastmeline deduktiivne järeldamine loomuliku keele põhjal: empiiriline uuring väljaspool jaotusala üldistamise kohta.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann ja Michael Witbrock. 2022. *AbductionRules: treenides transformereid ootamatute sisendite seletamiseks.* ACL 2022 leiud.
* [Phi-4-mini-reasoning mudelikaart](https://huggingface.co/microsoft/Phi-4-mini-reasoning) ja [tehniline aruanne](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->