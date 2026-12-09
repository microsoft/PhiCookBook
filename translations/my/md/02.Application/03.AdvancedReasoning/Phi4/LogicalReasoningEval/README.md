# Phi-4-mini-reasoning ဖြင့် deductive နှင့် abductive reasoning ကို အကဲဖြတ်ခြင်း

ပြင်ဆင်မှု command များကို မ run မီ [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) နှင့် [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) ကို download လုပ်ပြီး notebook ရှိသည့် folder တစ်ခုတည်းတွင် သိမ်းပါ။ ထို folder ကို notebook kernel ၏ working directory အဖြစ် အသုံးပြုပါ။

ဤနမူနာသည် သင်္ချာနှင့် ခွဲခြား၍ Phi-4-mini-reasoning ၏ **ယုတ္တိဗေဒဆိုင်ရာ** reasoning စွမ်းရည်ကို တိုင်းတာပြီး မည်သည့်*နေရာတွင်* မအောင်မြင်သည်ကို ရှာဖွေပုံ ပြသသည်။ ဖန်တီးထားသော အချက်အလက်နှင့် စည်းမျဉ်းများမှ တည်ဆောက်ထားသည့် အသေးစား၊ ပွင့်လင်းသော benchmark နှစ်ခုကို အသုံးပြုသည်။

| တာဝန် | မေးခွန်း | ဒေတာအစု |
|---|---|---|
| **Deductive** | အချက်အလက်များနှင့် စည်းမျဉ်းများအရ ဖော်ပြချက်သည် မှန်သလား မှားသလား။ | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus)၊ depth 2-5 (MIT) |
| **Abductive** | အချက်အလက်များ၊ စည်းမျဉ်းများနှင့် ၎င်းတို့မှ မဆက်စပ်လာသော observation တစ်ခုအရ မည်သည့် ပျောက်နေသော အချက်တစ်ခုက ၎င်းကို ရှင်းပြသနည်း။ | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules)၊ *Simple* split (MIT) |

အကဲဖြတ်ကုဒ်သည် **OpenAI နှင့် သဟဇာတဖြစ်သော endpoint** မည်သည့်တစ်ခုနှင့်မဆို ဆက်သွယ်နိုင်သဖြင့် [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)၊ Ollama၊ vLLM သို့မဟုတ် Microsoft Foundry deployment တို့တွင် မပြင်ဆင်ဘဲ run နိုင်သည်။

## ဖိုင်များ

| ဖိုင် | လုပ်ဆောင်ချက် |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 အဆင့်လိုက်လမ်းညွှန်- endpoint ရွေး၊ ဒေတာ load၊ run ပြီး accuracy ခွဲခြမ်းမှုနှင့် error များကို ဖတ်ပါ (80 ခု၊ GPU တစ်ခုတွင် မိနစ်အနည်းငယ်) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | ဒေတာ load လုပ်ခြင်း၊ prompt များ၊ အဖြေခွဲခြမ်းခြင်း၊ အမှတ်ပေးခြင်းနှင့် error အမျိုးအစားခွဲခြင်း။ ပိုကြီးသော run များအတွက် command-line tool လည်း ဖြစ်သည်။ |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## အမြန်စတင်ခြင်း

Quick start ကို `reasoning_eval.py` နှင့် `requirements.txt` ပါဝင်သော မူရင်း source folder `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval` မှ run ပါ။ ဘာသာပြန် notebook ကို ဖွင့်လျှင် မျှဝေထားသော helper ကို import လုပ်သည့် cell များကို မ run မီ kernel working directory ကို ထိုမူရင်း folder သို့ သတ်မှတ်ပါ။

သီးခြား CLI command များကို မူရင်းသင်ခန်းစာ directory [LogicalReasoningEval](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/) မှ run ပါ။

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Foundry Local သို့မဟုတ် Ollama အတွက် notebook ၏ ပထမ cell ကို ကြည့်ပါ။ စမ်းသပ်ဖိုင်များကို အထက်ပါရင်းမြစ်များမှ တစ်ကြိမ် download လုပ်ပြီး `./data` တွင် cache လုပ်သည်။ နမူနာများကို fixed seed ဖြင့် ရွေးသဖြင့် model တိုင်း တူညီသော item များကို တွေ့ရသည်။

## ရလဒ်များ

အပြည့်အစုံ run တွင် deductive item 200 ခု (depth တစ်ခုလျှင် 50 ခု၊ True/False မျှတစွာ) နှင့် abductive item 200 ခု (Animal 100၊ Person 100) ကို A100 တစ်ခုတွင် vLLM ဖြင့် အသုံးပြုထားသည်။

* **Phi-4-mini-reasoning**: model card မှ sampling setting များ (temperature 0.8၊ top-p 0.95)၊ `max_tokens` 12288၊ run 3 ခု၏ ပျမ်းမျှ ± standard deviation။
* **Phi-4-mini-instruct**: တူညီသော prompt များ၊ greedy decoding၊ `max_tokens` 4096၊ run 1 ခု၊ reasoning မဟုတ်သော baseline အဖြစ် ထည့်သွင်းထားသည်။

| အပိုင်း | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abductive (အားလုံး)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abductive / Animal | 100 | 87.3 ± 7.2 | 66.0 |
| Abductive / Person | 100 | 89.0 ± 1.7 | 62.0 |
| **Deductive (အားလုံး)** | 200 | 74.0 ± 2.8 | **78.5** |
| Deductive / depth 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Deductive / depth 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Deductive / depth 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Deductive / depth 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Deductive / **ငြင်းဆိုမှုပါသော** စည်းမျဉ်းများ | 93 | **56.3 ± 3.8** | 64.5 |
| Deductive / ငြင်းဆိုမှုမပါသော စည်းမျဉ်းများ | 107 | 89.4 ± 1.9 | 90.7 |

ဤနမူနာများသည် သေးငယ်သောကြောင့် (depth တစ်ခုလျှင် n = 50) အမှတ်အနည်းငယ်ကွာခြားမှုများကို noise အဖြစ် သတ်မှတ်ပါ။

### ကိန်းဂဏန်းများက ပြသသောအရာ

1. **Abduction တွင် reasoning model က သိသိသာသာ အထောက်အကူပြုသည်** (+24 မှတ်)။ Instruct model ၏ အဓိက အားနည်းချက်မှာ ခန့်မှန်းချက်မှားခြင်း မဟုတ်ပါ။ အမှု 200 ခုအနက် 52 ခုတွင် observation သည် ဆက်စပ်ပြီးသားဟု ဆိုကာ တာဝန်၏ ယူဆချက်ကို ငြင်းပြီး `None` ဟု ဖြေသည်။ Phi-4-mini-reasoning သည် ထိုသို့ ပြုလုပ်လေ့မရှိပါ။
2. **ငြင်းဆိုမှုသည် deduction ၏ အားနည်းချက်ဖြစ်သည်။** ငြင်းဆိုမှုမပါလျှင် model နှစ်ခုလုံး 90% နီးပါး ရသည်။ Closed-world assumption (*ဆင်းသက်တွက်ချက်၍ မရခြင်း* သည် *မှားခြင်း* ဟုဆိုလိုသည်) အောက်တွင် ဖတ်ရမည့် `If someone is not big then they are poor` ကဲ့သို့သော စည်းမျဉ်းများတွင် Phi-4-mini-reasoning သည် ကျပန်းအဆင့်နှင့် နီးသော 56% သို့ ကျဆင်းသည်။ Trace များတွင် စဉ်းစားမှုတစ်ခုအတွင်း closed-world နှင့် open-world ဖတ်ပုံများကို ရောထွေးထားသည် (ကြောင်က အစွမ်းမရှိနိုင်ဟု ဆိုခြင်း)။
3. **ပိုမိုစဉ်းစားခြင်းသည် သတိပေးလက္ခဏာတစ်ခုဖြစ်သည်။** Run သုံးခုတွင် deductive item များ၏ *မှားသော* အဖြေများ၏ median completion length သည် မှန်သောအဖြေများထက် 2.6× ဖြစ်သည် (token 3,912 နှင့် 1,516)။ Abductive item များတွင် 4.2× ဖြစ်သည် (7,076 နှင့် 1,667)။ Token budget သည် ကုန်ကျစရိတ်နည်းသော ယုံကြည်မှုအချက်ပြတစ်ခုဖြစ်သည်။ ရှည်သော trace များကို ထပ်စစ်ခြင်း သို့မဟုတ် ပြန်စမ်းခြင်းသည် အသုံးဝင်သည်။
4. **Token 12k တွင် truncation ဖြစ်မှု ရှားသည်** (run တစ်ခုလျှင် 400 ခုအနက် 4-8 ခု)။ ပိုသေးသော `max_tokens` budget တွင် error များ၏ အမှန်တကယ်ရင်းမြစ် ဖြစ်လာနိုင်သဖြင့် model ကို အပြစ်မတင်မီ `finish_reason` ကို စစ်ဆေးပါ။ `max_tokens` တွင် ဖြတ်တောက်ခံရသော response ကို နောက်ဆုံးအဖြေစာကြောင်း ရေးပြီးမှသာ ထည့်တွက်သည်။
5. **အမှားခံနိုင်အောင် parse လုပ်ပါ။** Response များ၏ 2-5% တွင် Phi-4-mini-reasoning သည် ပုံစံမမှန်သော tag (ဥပမာ `</roll`) ဖြင့် reasoning ကို ပိတ်ပြီး ပုံမှန် `Final answer:` စာကြောင်းကို ပေးသည်။ Parser များသည် ပုံစံမှန်သော `</think>` ကို မှီခိုမည့်အစား နောက်ဆုံးအဖြေစာကြောင်းကို ဖတ်ပြီး server က အဖွင့် `<think>` tag ကို ပြန်ပေးသည်ဖြစ်စေ မပေးသည်ဖြစ်စေ အလုပ်လုပ်သည်။

## Error အမျိုးအစားများ

`reasoning_eval.py` သည် မှားသောအဖြေတိုင်းကို label သတ်မှတ်သဖြင့် trace 400 ခုလုံးကို ဖတ်မည့်အစား မအောင်မြင်မှုပုံစံများကို ရေတွက်နိုင်သည်။

| တာဝန် | Error အမျိုးအစား | အဓိပ္ပာယ် |
|---|---|---|
| deductive | `false_positive` / `false_negative` | မှားသောဖော်ပြချက်ကို True / မှန်သောဖော်ပြချက်ကို False ဟု ဖြေသည် |
| abductive | `wrong_attribute` | entity မှန်သော်လည်း property မှားသည် |
| abductive | `wrong_entity` | အခြား entity နှင့်ပတ်သက်သော အချက်ဖြစ်သည် |
| abductive | `restated_known_fact` | context တွင် ရှိပြီးသော အချက်ဖြင့် observation ကို ရှင်းပြသည် |
| abductive | `denied_missing_fact` | observation သည် ဆက်စပ်ပြီးသားဟု ဆိုကာ None ဟု ဖြေသည် |
| နှစ်မျိုးလုံး | `truncated` / `no_answer` | `max_tokens` တွင် ရပ်သွားခြင်း သို့မဟုတ် parse လုပ်နိုင်သော နောက်ဆုံးစာကြောင်း မရှိခြင်း |

## နမူနာကို ပြင်ဆင်အသုံးပြုခြင်း

* **အခြား model**: `MODEL` (သို့မဟုတ် `--model`) ကို ပြောင်းပါ။ Phi-4-reasoning၊ Phi-4-reasoning-plus နှင့် fine-tuned checkpoint များကို OpenAI နှင့် သဟဇာတဖြစ်သော API ဖြင့် ဝန်ဆောင်မှုပေးထားလျှင် အသုံးပြုနိုင်သည်။
* **ကိုယ်ပိုင်ဒေတာ**: `Example` object များ (`context`၊ `question`၊ `answer`) ကို ပြန်ပေးသော loader တစ်ခု ရေးပါ။ Prompt၊ parser နှင့် report များသည် မပြောင်းလဲပါ။
* **ပိုကြီးသော run များ**: `per_depth` / `per_domain` ကို တိုးပါ။ PARARULE-Plus depth တစ်ခုစီတွင် test item 2,700 ခန့်နှင့် AbductionRules domain တစ်ခုစီတွင် context 600 ခန့် ရှိသည်။

## ကန့်သတ်ချက်များ

* ဖန်တီးထားသော rule-based ဒေတာသည် စည်းမျဉ်းလိုက်နာမှုကို စစ်ဆေးခြင်းဖြစ်ပြီး လောကအသိပညာကို မစစ်ဆေးပါ။ ရမှတ်များကို ယေဘုယျ reasoning စွမ်းရည်ဟု မယူဆပါနှင့်။
* Abductive scoring သည် normalization လုပ်ပြီးနောက် အတိအကျ ကိုက်ညီမှုကို စစ်သည်။ *Simple* split တွင် observation တစ်ခုစီအတွက် မှန်ကန်သော ရှင်းလင်းချက် တစ်ခုသာရှိသဖြင့် မျှတသော်လည်း confounded split များအတွက် ခန့်မှန်းထားသော အချက်က observation ကို အမှန်တကယ် ဖြစ်ပေါ်စေကြောင်း စစ်သည့် checker လိုအပ်မည်။
* အထက်ပါရလဒ်များသည် prompt template တစ်ခုတည်းမှ ရရှိသည်။ Prompt စာသားသည် model နှစ်ခုလုံးကို သက်ရောက်စေပြီး အထူးသဖြင့် closed-world assumption ကို ရှင်းပြပုံက အရေးပါသည်။

## ကိုးကားချက်များ

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Phi-4-mini-reasoning model card](https://huggingface.co/microsoft/Phi-4-mini-reasoning) နှင့် [နည်းပညာအစီရင်ခံစာ](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)
