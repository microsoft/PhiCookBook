# Phi နှင့် Microsoft Foundry ဖြင့် Visual Studio Code Copilot Chat agent ဖန်တီးခြင်း

သဘာဝဘာသာစကား prompt သို့မဟုတ် ဇယားပုံမှ ကုဒ်ထုတ်ပေးသော participant ဖြစ်သည့် `@phicoding` ဖြင့် Copilot Chat ကို တိုးချဲ့ပါ။ Cloud inference အတွက် Microsoft Foundry Models ကိုလည်းကောင်း၊ စက်ပေါ်တွင် inference လုပ်ရန် Microsoft Foundry Local ကိုလည်းကောင်း အသုံးပြုပါ။

ဤနမူနာသည် ယခင်က GitHub Models ကို အသုံးပြုခဲ့ပြီး ထိုဝန်ဆောင်မှုကို ၂၀၂၆ ခုနှစ် ဇူလိုင်လတွင် ရပ်ဆိုင်းခဲ့သည်။

## Command များကို လေ့လာခြင်း

| Command | လုပ်ဆောင်ပုံ |
|---|---|
| `@phicoding /help` | VS Code Copilot language-model API မှတစ်ဆင့် လက်ထောက်ကို မိတ်ဆက်ပေးသည်။ Copilot အသုံးပြုခွင့် လိုအပ်သည်။ |
| `@phicoding /gen <prompt>` | ပြင်ဆင်ထားသော text model ဖြင့် ကုဒ်ထုတ်ပေးသည်။ |
| `@phicoding /image <url>` | Vision အသုံးပြုနိုင်သော model နှင့် PNG သို့မဟုတ် JPG URL ကို အသုံးပြုပြီး ဇယားပြန်ဖန်တီးရန် ကုဒ်ထုတ်ပေးသည်။ |

Participant မှတ်ပုံတင်ခြင်း၊ prompt များနှင့် generation parameter များသည် [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) တွင် ဆက်ရှိနေသည်။ ဤ command များသည် ထုတ်ပေးထားသော စာသားကို ပြန်ပေးပြီး execute လုပ်နိုင်သော tool call များကို မပြန်ပေးပါ။ ထုတ်ပေးသောကုဒ်ကို မ run မီ စစ်ဆေးပါ။

## Model များကို ပြင်ဆင်ခြင်း

[Foundry ပြင်ဆင်မှုနှင့် model mapping လမ်းညွှန်](../../../../../../code/README-foundry.md) ကို လိုက်နာပါ။ Cloud အတွက် Azure subscription၊ Foundry resource နှင့် project၊ သဟဇာတဖြစ်သော text နှင့် image model deployment များနှင့် OpenAI v1 endpoint အတွက် resource ပေါ်ရှိ **Cognitive Services OpenAI User** အသုံးပြုခွင့် လိုအပ်သည်။ `az login` ဖြင့် sign in ဝင်ပါ။ Entra ID သည် မူလနည်းလမ်းဖြစ်ပြီး API key ကို အတိအလင်း ရွေးချယ်နိုင်သော အစားထိုးနည်းလမ်းအဖြစ် အသုံးပြုသည်။

ယခင် `Phi-3.5-mini-instruct` model ကို `Phi-4-mini-instruct` ကဲ့သို့သော text deployment တစ်ခုနှင့် တွဲဖက်ထားသည်။ ယခင် `Phi-3.5-vision-instruct` ကို `Phi-4-multimodal-instruct` ကဲ့သို့ ပုံကို ကိုင်တွယ်နိုင်သော deployment တစ်ခုနှင့် တွဲဖက်ထားသည်။ သင်ရွေးချယ်ထားသော deployment ကို သင့်ဒေသတွင် ရရှိနိုင်မှုနှင့် v1 endpoint support ရှိမှုကို စစ်ဆေးပါ။ ပြင်ဆင်ရမည့်တန်ဖိုးမှာ သင့် deployment အမည်ဖြစ်ပြီး provider ရှေ့ဆက်ပါသော model ID မဟုတ်ပါ။

Local အသုံးပြုရန် Foundry Local ကို ထည့်သွင်းပြီး ၎င်း၏ catalogue ကို ကြည့်ပါ။ Text အတွက် `foundry model load phi-4-mini` ဖြင့် စတင်ပါ။ ပုံများအတွက် vision support ရှိကြောင်း အတိအလင်း ဖော်ပြထားသော model ကို ရွေးချယ်ပါ၊ ဥပမာ ရရှိနိုင်သောနေရာတွင် `qwen3.5-9b` ကို အသုံးပြုနိုင်သည်။ Hardware နှင့် download လိုအပ်ချက်များကို မျှဝေထားသော ပြင်ဆင်မှုလမ်းညွှန်တွင် ဖော်ပြထားသည်။ `/image` အတွက် စာသားသာ အသုံးပြုနိုင်သော model ကို အစားမထိုးပါနှင့်။

## Extension ကို run ခြင်း

1. ဤ repository ကို clone လုပ်ပြီး Visual Studio Code တွင် [extension folder](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) ကို ဖွင့်ပါ။
2. Node.js 22 LTS နှင့် npm ကို ထည့်သွင်းပါ။ Extension folder တွင် `npm ci` ကို run ပါ။
3. `.env.sample` ကို `.env` အဖြစ် ကူးယူပါ။ `FOUNDRY_ENDPOINT`၊ `FOUNDRY_MODEL_DEPLOYMENT` နှင့် `FOUNDRY_VISION_DEPLOYMENT` ကို သတ်မှတ်ပါ၊ သို့မဟုတ် `MODEL_PROVIDER=foundry-local` ကို ရွေးပြီး local endpoint နှင့် load လုပ်ထားသော model ID အပြည့်အစုံများကို ပြင်ဆင်ပါ။
4. `npm run compile` ကို run ပြီး **F5** ကို နှိပ်ပါ။ Extension Development Host တွင် Copilot Chat ကို ဖွင့်ပြီး အထက်ပါ command သုံးခုကို စမ်းပါ။

[နမူနာ README](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) တွင် ပြည့်စုံသော configuration နှင့် validation အဆင့်များ ပါရှိသည်။ Debugger သည် ignore လုပ်ထားသော `.env` ကို ဖတ်သည်။ လျှို့ဝှက်ချက်များကို VS Code settings တွင် ထည့်ရန် မလိုတော့ပါ။

## Client အကြောင်း နားလည်ခြင်း

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) သည် provider factory တစ်ခုတည်း ဖြစ်သည်။ Cloud inference အတွက် OpenAI SDK နှင့် token ကို ပြန်လည်သက်တမ်းတိုးပေးသည့် provider ပါသော `DefaultAzureCredential` ကို အသုံးပြုသည်။ Local inference သည် loopback OpenAI-compatible endpoint ကို အသုံးပြုပြီး cloud credential မလိုပါ။ Factory သည် လိုအပ်သော setting များ မရှိလျှင် ငြင်းပယ်ပြီး provider များအကြား အသိပေးခြင်းမရှိဘဲ အလိုအလျောက် မပြောင်းပါ။

v1 cloud endpoint သည် `/openai/v1/` ဖြင့် ဆုံးပြီး ရက်စွဲပါ `api-version` parameter မလိုအပ်ပါ။ [တရားဝင် ပြောင်းရွှေ့မှုလမ်းညွှန်](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) နှင့် [v1 authentication ကိုးကားချက်](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) ကို ကြည့်ပါ။

ဆက်စပ် Python နမူနာများကို စမ်းပါ။

- [Prompt မှ ကုဒ်ထုတ်ခြင်း](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb)။
- [ဇယားပုံမှ ကုဒ်ထုတ်ခြင်း](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb)။

## Screenshot များနှင့် ကိုးကားချက်များ

ယခင် provider ၏ screenshot များသည် လက်ရှိပြင်ဆင်မှုကို မဖော်ပြတော့သဖြင့် ဤနေရာတွင် မပြထားပါ။

[SCREENSHOT NEEDED: Foundry deployment endpoint and Entra-authenticated extension configuration.]

[SCREENSHOT NEEDED: @phicoding /help and /gen in the Extension Development Host.]

[SCREENSHOT NEEDED: @phicoding /image using a vision-capable Foundry Local model.]

- [Foundry Local CLI ကိုးကားချက်](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)။
- [VS Code extension တစ်ခု ဖန်တီးခြင်း](https://code.visualstudio.com/api/get-started/your-first-extension)။
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat)။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->