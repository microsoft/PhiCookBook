# Microsoft Foundry နှင့် OpenAI SDK ဖြင့် Phi အမြန်စတင်ခြင်း

Microsoft Foundry Models ဖြင့် အခြေခံ၊ အပြန်အလှန် ဆက်တိုက်ပြောဆိုမှုနှင့် streaming chat request များကို ပြုလုပ်ပါ၊ သို့မဟုတ် သင့်စက်ပေါ်ရှိ Microsoft Foundry Local ကို အသုံးပြုပါ။

ဤနမူနာများသည် ယခင်က GitHub Models ကို အသုံးပြုခဲ့ပြီး ထိုဝန်ဆောင်မှုကို ၂၀၂၆ ခုနှစ် ဇူလိုင်လတွင် ရပ်ဆိုင်းခဲ့သည်။

## Provider ကို ပြင်ဆင်ခြင်း

ပထမဦးစွာ [မျှဝေထားသော Foundry ပြင်ဆင်မှုလမ်းညွှန်](../../../../code/README-foundry.md) ကို ပြီးစီးအောင် လုပ်ပါ။ ၎င်းတွင် Azure subscription နှင့် project လိုအပ်ချက်များ၊ deployment များ၊ **Cognitive Services OpenAI User** RBAC၊ `az login`၊ local ထည့်သွင်းမှုနှင့် hardware အကြောင်း ပါဝင်သည်။ နမူနာများကို မစတင်မီ process environment တွင် `MODEL_PROVIDER`၊ `FOUNDRY_ENDPOINT` နှင့် deployment variable များကို သတ်မှတ်ပါ။

Cloud inference အတွက် `/openai/v1/` resource endpoint ကို အသုံးပြုပါ။ ဤ API version သည် URL ၏ အစိတ်အပိုင်းဖြစ်သောကြောင့် ရက်စွဲပါ `api-version` query parameter ကို မထည့်ပါနှင့်။ Local inference အတွက် public `/v1/` endpoint နှင့် load လုပ်ထားသော model ID အပြည့်အစုံကို CLI မှ ကူးယူပါ။

## Python

Repository root မှ သတ်မှတ်ထားသော dependency များကို ထည့်သွင်းပြီး မျှဝေထားသော helper ကို import လုပ်နိုင်အောင် ပြင်ဆင်ပါ။

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

Bash တွင် `export PYTHONPATH="$PWD/code"` ကို အသုံးပြုပါ။ Snippet တစ်ခုစီကို `sample.py` အဖြစ် သိမ်းပြီး ဤ terminal မှ `python sample.py` ကို run ပါ။

### အခြေခံ request တစ်ခု ပြုလုပ်ခြင်း

```python
from foundry_client import create_model_client

client, model = create_model_client()
response = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the capital of France?"},
    ],
    temperature=1.0,
    max_tokens=1000,
    top_p=1.0,
)
print(response.choices[0].message.content)
client.close()
```

### ဆက်လက်ပြောဆိုခြင်း

```python
from foundry_client import create_model_client

client, model = create_model_client()
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is the capital of France?"},
    {"role": "assistant", "content": "The capital of France is Paris."},
    {"role": "user", "content": "What about Spain?"},
]
response = client.chat.completions.create(model=model, messages=messages)
print(response.choices[0].message.content)
client.close()
```

### တုံ့ပြန်ချက်ကို stream လုပ်ခြင်း

```python
from foundry_client import create_model_client

client, model = create_model_client()
response = client.chat.completions.create(
    model=model,
    stream=True,
    messages=[{"role": "user", "content": "Give me 5 good reasons why I should exercise every day."}],
)
for update in response:
    if update.choices:
        print(update.choices[0].delta.content or "", end="")
client.close()
```

## JavaScript နှင့် TypeScript

တူညီသော provider ရွေးချယ်မှုနှင့် authentication အတွက် စမ်းသပ်ထားသော [TypeScript client factory](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) ကို အသုံးပြုပါ။ [Extension folder](../../../../code/09.UpdateSamples/Aug/vscode/phiext/) တွင် အောက်ပါတို့ကို run ပါ။

```powershell
npm ci
npm run compile-tests
```

ဤ JavaScript နမူနာကို ထို folder တွင် `sample.cjs` အဖြစ် သိမ်းပြီး environment variable များကို ပြင်ဆင်ထားသော terminal မှ `node sample.cjs` ကို run ပါ။

```javascript
const { createModelClient } = require("./out/modelClient.js");

async function main() {
    const { client, model } = createModelClient();
    const messages = [
        { role: "system", content: "You are a helpful assistant." },
        { role: "user", content: "What is the capital of France?" },
    ];
    const response = await client.chat.completions.create({ model, messages });
    const answer = response.choices[0]?.message.content;
    if (!answer) {
        throw new Error("The model returned no answer.");
    }
    console.log(answer);

    messages.push({ role: "assistant", content: answer });
    messages.push({ role: "user", content: "What about Spain?" });
    const stream = await client.chat.completions.create({ model, messages, stream: true });
    for await (const chunk of stream) {
        process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
    }
}

main().catch(error => {
    console.error(error);
    process.exitCode = 1;
});
```

Factory သည် သတ်မှတ်ထားသော `openai` နှင့် `@azure/identity` package များကို အသုံးပြုသည်။ VS Code debugger ပြင်ပတွင် `.env` ကို အလိုအလျောက် load မလုပ်ပါ။ Copilot Chat participant အပြည့်အစုံကို run ရန် [extension README](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) ကို ကြည့်ပါ။

## REST

Cloud inference အတွက် ပုံမှန်အားဖြင့် သက်တမ်းတိုသော Entra token ကို အသုံးပြုပါ။ Azure CLI ကို ထည့်သွင်း၍ sign in ဝင်ထားသော bash တွင် အောက်ပါတို့ကို အသုံးပြုပါ။

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

အပြန်အလှန် ဆက်တိုက်ပြောဆိုမှုအတွက် Python နမူနာတွင် ပြထားသည့်အတိုင်း စကားပြောဆိုမှုရှိ user နှင့် assistant message များကို ပို့ပါ။ Stream လုပ်ရန် JSON body တွင် `"stream": true` ကို ထည့်ပြီး `curl --no-buffer` ကို အသုံးပြုပါ။

API-key ကို အတိအလင်း အစားထိုးအသုံးပြုရန် bearer header ကို `-H "api-key: $FOUNDRY_API_KEY"` ဖြင့် အစားထိုးပါ။ Token များကို print မလုပ်ပါနှင့်၊ shell tracing ကိုလည်း မဖွင့်ပါနှင့်။ Local inference အတွက် `FOUNDRY_LOCAL_ENDPOINT` နှင့် `FOUNDRY_LOCAL_MODEL` ကို အသုံးပြုပြီး authentication header ကို လုံးဝ ဖယ်ထားပါ။

## တာဝန်ယူအသုံးပြုမှုနှင့် ကိုးကားချက်များ

Model output သည် မှားယွင်းနိုင်သည်။ ထုတ်ပေးထားသော အကြောင်းအရာကို စစ်ဆေးပြီး သင့်လိုအပ်ချက်များနှင့် ကိုက်ညီရန် cloud deployment ၏ content filter များကို ပြင်ဆင်ပါ။

- [လက်ရှိ OpenAI SDK ပြောင်းရွှေ့မှုနည်းလမ်းများ](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)။
- [Endpoint၊ versioning၊ token scope နှင့် RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)။
- [Azure CLI token command](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token)။
- [Foundry Local command များ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->