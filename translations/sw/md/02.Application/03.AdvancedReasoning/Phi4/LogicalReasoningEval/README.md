# Kutathmini hoja za kiamali na akili ya kusuluhisha matatizo na Phi-4-mini-reasoning

Kabla ya kuendesha amri za usanidi, pakua [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) na [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) na uhifadhi zote mbili kwenye folda ileile iliyo na daftari. Tumia folda hiyo kama saraka ya kazi ya kerneli ya daftari.

Mfano huu hupima jinsi Phi-4-mini-reasoning inavyoshughulikia mantiki ya **hojaji**, badala ya hisabati, na unaonyesha jinsi ya kugundua *wapi* inashindwa. Inatumia viwango viwili vidogo, vya wazi vinavyojengwa kutoka kwa ukweli na kanuni za synthétique:

| Kazi | Swali | Seti ya Data |
|---|---|---|
| **Kiamali** | Kwa kuzingatia ukweli na kanuni, je, taarifa ni ya Kweli au Si Kweli? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), kina 2-5 (MIT) |
| **Akili ya kusuluhisha matatizo** | Kwa kuzingatia ukweli, kanuni na uchunguzi ambao haufuati, ni ukweli upi mmoja unaokosekana unaoelezea? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), mgawanyiko *Rahisi* (MIT) |

Msimbo wa tathmini unazungumza na sehemu yoyote ya **OpenAI-inayoungwa mkono**, hivyo unafanya kazi bila kubadilika dhidi ya [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM au usambazaji wa Microsoft Foundry.

## Faili

| Faili | Kinachofanya |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Maelekezo kwa hatua: chagua sehemu ya mwisho, pakia data, endesha, soma muhtasari wa usahihi na makosa (80 vitu, dakika chache kwa GPU moja) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Kupakia data, maelekezo, uchambuzi wa majibu, alama na upangaji makosa. Pia ni zana ya amri kwa ukaguzi mkubwa |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Anza Haraka

Endesha hatua za kuanza haraka ukiwa katika folda asili ya msimbo `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval`, yenye `reasoning_eval.py` na `requirements.txt`. Ukitumia daftari lililotafsiriwa, weka saraka ya kazi ya kernel iwe folda hiyo hiyo kabla ya kuendesha seli zinazoingiza moduli msaidizi inayotumiwa kwa pamoja.

Endesha amri za CLI zinazojitegemea kutoka saraka ya somo asilia [LogicalReasoningEval](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/).

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Kwa Foundry Local au Ollama, tazama seli ya kwanza ya daftari. Faili za majaribio zinapakuliwa mara moja kutoka vyanzo hapo juu na kuhifadhiwa kasi katika `./data`. Sampuli zinachaguliwa kwa mbegu thabiti, hivyo kila mfano unaona vitu sawa.

## Matokeo

Rasimu kamili: vitu vya sababu ya msingi 200 (50 kwa kina, sawa Kawaida/Sio Kawaida) na vitu vya sababu ya kupingana 200 (100 Mnyama, 100 Mtu), vinahudumiwa na vLLM kwenye A100 moja.

* **Phi-4-mini-reasoning**: mipangilio ya sampuli kutoka kadi ya mfano (halijoto 0.8, top-p 0.95), `max_tokens` 12288, wastani ± std kwa 3 mara za kuendesha.
* **Phi-4-mini-instruct**: mialiko ileile, uchezaji wa kijani, `max_tokens` 4096, 1 kuendesha, imeshirikishwa kama msingi usio wa sababu.

| Sehemu | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Akili ya kusuluhisha matatizo (zote)** | 200 | **88.2 ± 3.3** | 64.0 |
| Akili ya kusuluhisha matatizo / Mnyama | 100 | 87.3 ± 7.2 | 66.0 |
| Akili ya kusuluhisha matatizo / Mtu | 100 | 89.0 ± 1.7 | 62.0 |
| **Kiamali (zote)** | 200 | 74.0 ± 2.8 | **78.5** |
| Kiamali / kina 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Kiamali / kina 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Kiamali / kina 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Kiamali / kina 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Kiamali / kanuni **zikiwa na kukanusha** | 93 | **56.3 ± 3.8** | 64.5 |
| Kiamali / kanuni bila kukanusha | 107 | 89.4 ± 1.9 | 90.7 |

Hizi ni sampuli ndogo (n = 50 kwa kina), hivyo toa tofauti za alama chache kama kelele.

### Kile ambacho nambari zinaonyesha

1. **Sababu ya kupingana ndio ambapo mfano wa kufikiri husaidia dhahiri** (+24 pointi). Kasoro kuu ya mfano wa maelekezo si makisio mabaya. Katika 52 kati ya 200 kesi hujibu `None`, akisisitiza kuona tayari kufuata na kukataa dhana ya kazi. Phi-4-mini-reasoning karibu kamwe hufanya hivi.
2. **Kukanusha ni udhaifu kwa hoja za chanya.** Bila kukanusha, mifano yote miwili iko karibu na 90%. Kwa sheria kama `If someone is not big then they are poor`, ambazo lazima zisomwe chini ya dhana ya ulimwengu uliofungwa (*haiwezi kupatikana* inamaanisha *uongo*), Phi-4-mini-reasoning hupungua hadi 56%, karibu na bahati. Rekodi zinaonyesha inachanganya usomaji wa ulimwengu uliofungwa na ulio wazi ("paka anaweza asiwe na nguvu") ndani ya mnyororo mmoja.
3. **Fikra zaidi ni ishara ya tahadhari.** Kwenye mbio tatu, urefu wa wastani wa jibu *lisilo sahihi* ni mara 2.6× ya ule wa majibu sahihi kwenye maswali ya kuhitimisha (3,912 dhidi ya 1,516 mistari) na 4.2× kwenye maswali ya kuaminisha (7,076 dhidi ya 1,667). Bajeti ya mistari ni ishara rahisi ya kujiamini: rekodi ndefu zinastahili kuangalia tena au jaribio jipya.
4. **Kukatizwa ni nadra kwa mistari 12k** (4-8 ya 400 kwa kila mbio). Ukiwa na bajeti ndogo ya `max_tokens`, katikizia hupata kuwa chanzo halisi cha makosa, basi angalia `finish_reason` kabla ya kumlaumu mfano. Jibu lililokatizwa kwa mistari `max_tokens` linahesabiwa tu ikiwa tayari liliandika mstari wake wa mwisho wa jibu.
5. **Tafsiri kwa tahadhari.** Kwenye 2-5% za majibu, Phi-4-mini-reasoning hufunga hoja zake kwa lebo iliyo na makosa (kwa mfano `</roll`) halafu hutoa mstari wa kawaida wa `Final answer:`. Watafsiri husoma mstari wa mwisho wa jibu badala ya kutegemea `</think>` iliyo sahihi, na hufanya kazi iwe seva irudishe lebo ya ufunguzi `<think>` au la.

## Aina za makosa

`reasoning_eval.py` inaeleza kila jibu lisilo sahihi, hivyo unaweza kuhesabu aina za makosa badala ya kusoma rekodi za 400:

| Kazi | Aina ya kosa | Maana |
|---|---|---|
| kiamali | `false_positive` / `false_negative` | alijibu Kweli kwa taarifa Feki / Feki kwa taarifa Kweli |
| akili ya kusuluhisha matatizo | `wrong_attribute` | kitu sahihi, sifa isiyo sahihi |
| akili ya kusuluhisha matatizo | `wrong_entity` | ukweli kuhusu kitu kingine |
| akili ya kusuluhisha matatizo | `restated_known_fact` | “Ilieleza” uchunguzi kwa kutumia ukweli ambao tayari upo kwenye muktadha |
| akili ya kusuluhisha matatizo | `denied_missing_fact` | alijibu "Hakuna", akidai uchunguzi tayari unafuata |
| zote mbili | `truncated` / `no_answer` | ilisimama kwenye `max_tokens`, au hakuna mstari wa mwisho unaoweza kuchambuliwa |

## Kubadilisha sampuli

* **Mfano mwingine**: badilisha `MODEL` (au `--model`). Phi-4-reasoning, Phi-4-reasoning-plus na alama zilizorekebishwa hufanya kazi mradi zinatumiwa nyuma ya API inayolingana na OpenAI.
* **Data yako mwenyewe**: andika mzigo unaorudisha vitu vya `Example` (`context`, `question`, `answer`). Visukuma, wachambuzi, na ripoti hubaki vile vile.
* **Orodha kubwa zaidi**: ongeza `per_depth` / `per_domain`. Kila kina cha PARARULE-Plus kina takriban vitu 2,700 vya mtihani na kila eneo la AbductionRules lina takriban muktadha 600.

## Vikwazo

* Data ya kanuni ya bandia huchunguza kufuata kanuni, sio maarifa ya ulimwengu. Usitafsiri alama kama uwezo wa jumla wa hoja.
* Alama za akili ya kusuluhisha matatizo ni mechi sahihi baada ya usawa. Mgawanyiko *Mwenye Urahisi* unaeleza sababu moja halali kwa uchunguzi, ambao hufanya iwe sawa, lakini mgawanyiko wa machafuko ungehitaji kipimaji kinacho thibitisha ikiwa ukweli uliotabiriwa unathibitisha uchunguzi.
* Matokeo hapo juu yanatokana na mfano mmoja wa maelekezo. Maneno ya maelekezo huathiri mifano yote miwili, hasa jinsi dhana ya ulimwengu uliofungwa inavyofafanuliwa.

## Marejeo

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Kadi ya mfano wa Phi-4-mini-reasoning](https://huggingface.co/microsoft/Phi-4-mini-reasoning) na [ripoti ya kiufundi](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->