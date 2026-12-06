# Visual Studio Code အတွက် Phi ကုဒ်ရေးသားရေး လက်ထောက်

စာသား သို့မဟုတ် ဇယားပုံမှ ကုဒ်ထုတ်ပေးသော Copilot Chat participant တစ်ခုကို ဖန်တီးပါ။ Microsoft Foundry Models သည် မူလ provider ဖြစ်ပြီး Microsoft Foundry Local ကို စက်ပေါ်တွင် အသုံးပြုရန် ရွေးချယ်နိုင်သည်။

ဤနမူနာသည် ယခင်က GitHub Models ကို အသုံးပြုခဲ့ပြီး ထိုဝန်ဆောင်မှုကို ၂၀၂၆ ခုနှစ် ဇူလိုင်လတွင် ရပ်ဆိုင်းခဲ့သည်။

## ကြိုတင်လိုအပ်ချက်များ

Node.js 22 LTS၊ npm နှင့် GitHub Copilot Chat ကို အသုံးပြုခွင့်ရှိသော Visual Studio Code 1.102 သို့မဟုတ် နောက်ပိုင်းဗားရှင်းကို ထည့်သွင်းပါ။ သတ်မှတ်ထားသော SDK များအတွက် extension host အပါအဝင် Node.js 22 လိုအပ်သည်။ `/help` command သည် Copilot model ကို အသုံးပြုပြီး `/gen` နှင့် `/image` command များသည် သင်ရွေးချယ်ထားသော Foundry provider ကို အသုံးပြုသည်။

Cloud inference အတွက် Azure subscription၊ Foundry resource နှင့် project၊ သဟဇာတဖြစ်သော text နှင့် vision model deployment များ၊ Azure CLI နှင့် resource ပေါ်ရှိ **Cognitive Services OpenAI User** အသုံးပြုခွင့် လိုအပ်သည်။ Deployment၊ RBAC၊ Entra ID authentication၊ model mapping၊ local ထည့်သွင်းမှု၊ hardware နှင့် Codespaces လမ်းညွှန်များအတွက် [မျှဝေထားသော Foundry ပြင်ဆင်မှုလမ်းညွှန်](../../../../../../../code/README-foundry.md) ကို လိုက်နာပါ။

## ပြင်ဆင်ပြီး run ခြင်း

1. Terminal တွင် သင့် checkout မှ ဤ folder ကို ဖွင့်ပါ။

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. `.env` တွင် သင့် resource endpoint နှင့် deployment အမည်များကို ပြင်ပါ။ `MODEL_PROVIDER=foundry` နှင့် `FOUNDRY_AUTH=entra` ကို ဆက်ထားပါ။ ဤ environment တွင် `az login` ဖြင့် sign in ဝင်ပါ။ Debugger သည် `.env` ကို ဖတ်သည်။ Key များကို VS Code settings တွင် သိမ်းမထားပါ။ v1 endpoint အတွက် ရက်စွဲပါ API-version setting မလိုအပ်ပါ။
3. ဤ folder ကို VS Code တွင် ဖွင့်ပါ။ `npm run compile` ကို run ပြီး Extension Development Host ကို စတင်ရန် **F5** ကို နှိပ်ပါ။
4. Window အသစ်တွင် Copilot Chat ကို ဖွင့်ပြီး `@phicoding /help`၊ `@phicoding /gen Write a Python sorting function` နှင့် `@phicoding /image https://YOUR-HOST/chart.png` တို့ကို စမ်းပါ။ အရေးမကြီးသော နမူနာဒေတာပါဝင်ပြီး ဝင်ရောက်နိုင်သည့် PNG သို့မဟုတ် JPG URL ကို အသုံးပြုပါ။

Key authentication လိုအပ်မှသာ ignore လုပ်ထားသော သင့် `.env` တွင် `FOUNDRY_AUTH=api-key` နှင့် `FOUNDRY_API_KEY` ကို အတိအလင်း သတ်မှတ်ပါ။ ထိုဖိုင်ကို မည်သည့်အခါမျှ commit မလုပ်ပါနှင့်။

## Foundry Local အသုံးပြုခြင်း

[Local ပြင်ဆင်မှုလမ်းညွှန်](../../../../../../../code/README-foundry.md#set-up-local-inference) တွင် ဖော်ပြထားသည့်အတိုင်း CLI ကို ထည့်သွင်းပြီး catalogue ကို ကြည့်ပါ။ `foundry server start`၊ `foundry model load phi-4-mini`၊ `foundry server status` နှင့် `foundry model list --loaded --verbose` တို့ကို run ပါ။ `.env` ကို ပြင်ပါ။

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

`PORT` နှင့် model ID ကို CLI output မှ တန်ဖိုးများဖြင့် အစားထိုးပြီး Extension Development Host ကို ပြန်စပါ။ Phi-4-mini သည် စာသားသာ အသုံးပြုနိုင်သည်။ `/image` အတွက် `foundry model info` output တွင် vision support ရှိကြောင်း အတည်ပြုထားသော model ကို load လုပ်ပါ၊ ဥပမာ ရရှိနိုင်သောနေရာတွင် `qwen3.5-9b` ကို အသုံးပြုနိုင်သည်။ `FOUNDRY_LOCAL_VISION_MODEL` ကို load လုပ်ထားသော ၎င်း၏ ID အပြည့်အစုံဖြင့် သတ်မှတ်ပါ။ ထို setting မရှိလျှင် command သည် ပုံများကို စာသား model သို့မဟုတ် cloud သို့ ပို့မည့်အစား configuration မရှိကြောင်း ပြသမည်။

## နမူနာကို စစ်ဆေးခြင်း

```powershell
npm run test:unit
npm run lint
npm run package
```

Unit test များသည် mock local HTTP endpoint နှင့် mock VS Code API ကို အသုံးပြုပြီး factory နှင့် command handler သုံးခုလုံးကို စမ်းသပ်သည်။ ၎င်းတို့သည် တကယ့် model inference သို့မဟုတ် တကယ့် Copilot session ကို စမ်းသပ်ခဲ့ကြောင်း အထောက်အထား မဟုတ်ပါ။ ထုတ်ပေးသောရလဒ်ကို စစ်ရန် အထက်ပါ command သုံးခုလုံးကို သင့် deployment နှင့် local model များတွင် ကိုယ်တိုင် run ပါ။ `/gen` နှင့် `/image` သည် ကုဒ်ကို ပြန်ပေးပြီး ထုတ်ပေးထားသော function များကို execute မလုပ်ပါ။

[SCREENSHOT NEEDED: Entra-authenticated Foundry configuration and /gen output.]

[SCREENSHOT NEEDED: Foundry Local vision model configuration and /image output.]

## အကောင်အထည်ဖော်မှုနှင့် ကိုးကားချက်များ

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) တွင် command များနှင့် prompt များကို ဆက်လက်ထားရှိသည်။ [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) သည် provider ရွေးချယ်မှု၊ credential နှင့် model အမည်များကို တစ်နေရာတည်းတွင် စီမံသည်။ ယခင် token setting များကို ဖယ်ရှားထားသည်။

[OpenAI SDK ပြောင်းရွှေ့မှုလမ်းညွှန်](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)၊ [v1 authentication ကိုးကားချက်](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)၊ [Foundry Local CLI ကိုးကားချက်](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) နှင့် [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat) တို့ကို ကြည့်ပါ။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->