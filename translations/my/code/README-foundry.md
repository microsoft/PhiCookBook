# Microsoft Foundry ဖြင့် ပြောင်းရွှေ့ထားသော Phi နမူနာများကို run ခြင်း

ဤနမူနာများသည် ပုံမှန်အားဖြင့် OpenAI SDK နှင့် Microsoft Foundry Models ကို အသုံးပြုသည်။ သို့မဟုတ် သင့်စက်ပေါ်ရှိ Microsoft Foundry Local ကို အသုံးပြုနိုင်သည်။ ဤနမူနာစုစည်းမှုသည် ယခင်က GitHub Models ကို အသုံးပြုခဲ့ပြီး ထိုဝန်ဆောင်မှုကို ၂၀၂၆ ခုနှစ် ဇူလိုင်လတွင် ရပ်ဆိုင်းခဲ့သည်။

## Cloud inference ကို ပြင်ဆင်ခြင်း

1. Azure subscription တစ်ခုကို အသုံးပြုပြီး [Microsoft Foundry](https://ai.azure.com) တွင် resource နှင့် project တစ်ခု ဖန်တီးပါ။ Chat model တစ်ခု deploy လုပ်ရန် [Foundry Models deploy လုပ်ခြင်း](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) ကို လိုက်နာပါ။ Vision နမူနာများအတွက် ပုံကို ကိုင်တွယ်နိုင်သော model တစ်ခုကိုလည်း deploy လုပ်ပါ။
2. [v1 ကြိုတင်လိုအပ်ချက်များ](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) တွင် ဖော်ပြထားသည့်အတိုင်း OpenAI v1 endpoint အတွက် resource ပေါ်တွင် သင့် identity ကို **Cognitive Services OpenAI User** ပေးရန် resource administrator ကို တောင်းဆိုပါ။ Resource အဆင့် inference အတွက် project access တစ်ခုတည်း မလုံလောက်ပါ။
3. [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) ကို ထည့်သွင်းပြီး `az login` ဖြင့် sign in ဝင်ပါ။ သင့် resource ပါဝင်သော subscription ကို `az account set --subscription <subscription-id>` ဖြင့် ရွေးပါ။
4. Resource ၏ deployment အသေးစိတ်မှ OpenAI-compatible endpoint ကို ကူးယူပါ။ `https://<resource>.openai.azure.com/openai/v1/` သို့မဟုတ် `https://<resource>.services.ai.azure.com/openai/v1/` ကို အသုံးပြုပါ။ Project URL သို့မဟုတ် ယခင် inference endpoint ကို မသုံးပါနှင့်။
5. Notebook server သို့မဟုတ် VS Code ကို စတင်မည့် terminal တွင် အောက်ပါ variable များကို သတ်မှတ်ပါ။ Placeholder များကို သင့် resource နှင့် deployment အမည်များဖြင့် အစားထိုးပါ။

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

Bash တွင် တူညီသော variable များအတွက် `export NAME="value"` ကို အသုံးပြုပါ။ Helper များသည် `DefaultAzureCredential` နှင့် `https://ai.azure.com/.default` ပါသော token ကို ပြန်လည်သက်တမ်းတိုးပေးသည့် provider ကို အသုံးပြုသည်။ [v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) သည် version ကို URL တွင် ထည့်ထားသောကြောင့် ရက်စွဲပါ `api-version` query parameter မလိုအပ်ပါ။

သင့် environment တွင် key လိုအပ်ပါက `FOUNDRY_AUTH=api-key` ကို အတိအလင်း သတ်မှတ်ပြီး `FOUNDRY_API_KEY` ကို process environment သို့မဟုတ် secret store မှ ပေးပါ။ Key ရှိနေခြင်းတစ်ခုတည်းကြောင့် Entra ID ကို အလိုအလျောက် အစားမထိုးပါ။ Key များကို VS Code settings၊ notebook၊ output cell သို့မဟုတ် source control တွင် မထည့်ပါနှင့်။ [Environment template](../../../code/.env.sample) တွင် placeholder များသာ ပါသည်။ Python သည် process variable များကို ဖတ်ပြီး `.env` ဖိုင်များကို အလိုအလျောက် မဖတ်ပါ။

## ညီမျှသော model ကို ရွေးချယ်ခြင်း

Deployment အမည်များသည် သင်ရွေးချယ်သော အမည်များဖြစ်ပြီး catalogue ID များ မဟုတ်ပါ။ ရရှိနိုင်မှုနှင့် deployment အမျိုးအစားများသည် ဒေသအလိုက် ကွဲပြားသည်။ နမူနာကို မ run မီ ရွေးချယ်ထားသော deployment သည် v1 Chat Completions API ကို ပံ့ပိုးကြောင်း စစ်ဆေးပါ။

| ယခင် model | ပြင်ဆင်ရန် cloud deployment | Local ရွေးချယ်မှု |
|---|---|---|
| `Phi-3.5-mini-instruct` | `Phi-4-mini-instruct` ၏ deployment သို့မဟုတ် ပံ့ပိုးထားသော ညီမျှသည့် text chat model | `phi-4-mini` alias |
| `Phi-3.5-vision-instruct` | `Phi-4-multimodal-instruct` ၏ deployment သို့မဟုတ် ပံ့ပိုးထားသော ညီမျှသည့် image-input model | အတိအလင်း ပြင်ဆင်ထားသော vision model၊ ဥပမာ vision support ရှိကြောင်း စာရင်းတွင် ဖော်ပြထားလျှင် `qwen3.5-9b` |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | သက်ဆိုင်ရာ reasoning model ၏ deployment | Catalogue ရှိ reasoning model တစ်ခု။ `phi-4-mini` သည် instruct အခြေခံ model သာဖြစ်ပြီး reasoning အတွက် ညီမျှသော အစားထိုး model မဟုတ်ပါ။ |

[Microsoft model catalogue](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) တွင် Phi ၏ input စွမ်းရည်များကို ဖော်ပြထားသည်။ စာသားသာ အသုံးပြုနိုင်သော model များသည် vision model များကို အစားမထိုးနိုင်ပါ။ Copilot နမူနာတွင် function-calling tool မရှိပါ။ `/gen` နှင့် `/image` သည် chat request များ ပို့ပြီး `/help` သည် VS Code Copilot language-model API ကို ဆက်လက်အသုံးပြုသည်။

> [!IMPORTANT]
> Workshop အတွက် ပြင်ဆင်ခြင်းမပြုမီ [model ရပ်ဆိုင်းမည့် အချိန်ဇယား](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) ကို စစ်ဆေးပါ။ ၂၀၂၆ ခုနှစ် ဒီဇင်ဘာလ ၄ ရက်တွင် စစ်ဆေးထားချက်အရ စာရင်းပါ Phi-4 cloud offer များကို ၂၀၂၇ ခုနှစ် ဇန်နဝါရီလ ၁၇ ရက်တွင် ရပ်ဆိုင်းရန် စီစဉ်ထားသည်။ ဤ mapping များသည် လက်ရှိစွမ်းရည်များကို ဖော်ပြခြင်းဖြစ်ပြီး အချိန်အကန့်အသတ်မရှိ ရရှိနိုင်မည်ဟု မဆိုလိုပါ။ အကြံပြုထားသော Managed Compute အစားထိုးမှုသည် ဤ factory အတွက် အလွယ်တကူ အစားထိုးသုံးနိုင်သော resource-v1 endpoint မဟုတ်ပါ။ ရရှိနိုင်ပြီး သဟဇာတဖြစ်သော cloud deployment ကို ရွေးချယ်ပါ သို့မဟုတ် Foundry Local ကို အသုံးပြုပါ။ Workshop မတိုင်မီ model စွမ်းရည်များကို ထပ်မံစစ်ဆေးပါ။

<a id="set-up-local-inference"></a>

## Local inference ကို ပြင်ဆင်ခြင်း

[Foundry Local CLI ကိုးကားချက်](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) ကို လိုက်နာပါ။ Windows တွင် `winget install Microsoft.FoundryLocal` ဖြင့် ထည့်သွင်းပြီး terminal ကို ပြန်ဖွင့်ပါ။ macOS Apple Silicon တွင် `brew tap microsoft/foundrylocal` ကို အသုံးပြုပြီးနောက် `brew install foundrylocal` ကို အသုံးပြုပါ။

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

တစ်နည်းအားဖြင့် `foundry run phi-4-mini` သည် interactive chat ကို download လုပ်ပြီး စတင်ပေးသည်။ လက်ရှိ CLI သည် server inference အတွက် `foundry model load` ကို အသုံးပြုပြီး `foundry model run` command မရှိပါ။ Alias ကို OpenAI SDK သို့ ပေးမည့်အစား public API URL နှင့် version suffix ပါဝင်လျှင် ၎င်းအပါအဝင် load လုပ်ထားသော model ID အပြည့်အစုံကို ကူးယူပါ။

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Endpoint သည် loopback HTTP ဖြစ်ရမည်။ Local request များသည် dummy SDK key ကို အသုံးပြုပြီး cloud credential များကို မည်သည့်အခါမျှ မပို့သကဲ့သို့ cloud သို့လည်း အသိပေးခြင်းမရှိဘဲ အလိုအလျောက် မပြောင်းပါ။ Local model inference အတွက် Azure subscription မလိုအပ်ပါ။

`/image` သို့မဟုတ် vision notebook အတွက် ပထမဦးစွာ `foundry model info qwen3.5-9b` ကို စစ်ဆေးပါ။ Catalogue တွင် vision support ရှိကြောင်း ဖော်ပြပြီး သင့် hardware က load လုပ်နိုင်လျှင် `foundry model load qwen3.5-9b` ကို run ပြီး `FOUNDRY_LOCAL_VISION_MODEL` ကို load လုပ်ထားသော ၎င်း၏ ID အပြည့်အစုံဖြင့် သတ်မှတ်ပါ။ ဤ variable မရှိလျှင် image request များသည် configuration error ဖြင့် မအောင်မြင်ပါ။ စာသားသာ အသုံးပြုနိုင်သော Phi model သည် ပုံနားလည်မှုအတွက် အစားထိုးမဟုတ်ပါ။

### Hardware

ပံ့ပိုးထားသော Windows x64/Arm64 သို့မဟုတ် macOS Apple Silicon စက်ကို အသုံးပြုပါ။ သဟဇာတဖြစ်သော CPU variant အတွက် သီးသန့် GPU သို့မဟုတ် NPU မလိုအပ်ပါ။ [Foundry Local ကြိုတင်လိုအပ်ချက်များ](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites) ကို ကြည့်ပါ။

ဤ workshop အတွက် **system RAM 16 GB** နှင့် ရွေးချယ်ထားသော model နှင့် runtime အတွက် လုံလောက်သော free disk space ကို စီစဉ်ပါ။ ဤသည် နမူနာအကြံပြုချက်ဖြစ်ပြီး ထုတ်လုပ်သူက အတည်ပြုထားသော အနိမ့်ဆုံးလိုအပ်ချက် မဟုတ်ပါ။ စစ်ဆေးထားသော catalogue တွင် Phi-4-mini CPU download ကို 4.8 GB ခန့်နှင့် Qwen3.5-9B CUDA download ကို 7 GB ခန့်ဟု ဖော်ပြထားသည်။ ပိုသေးသော စာသားသီးသန့် smoke test အတွက် `qwen2.5-0.5b-instruct-generic-cpu:4` variant သည် 822 MB ခန့်ရှိပြီး GPU driver dependency မလိုပါ။ သို့သော် ၎င်းသည် Phi သို့မဟုတ် reasoning အရည်အသွေးနှင့် ညီမျှမှု မရှိပါ။ Download size သည် အမြင့်ဆုံး RAM သို့မဟုတ် VRAM အသုံးပြုမှုပမာဏ မဟုတ်ပါ။ Context length၊ image input နှင့် execution provider တို့ကြောင့် ထပ်မံအသုံးပြုမှု ရှိသည်။ တရားဝင်စာမျက်နှာများတွင် model တစ်ခုစီအတွက် တစ်ပြေးညီ အနိမ့်ဆုံးပမာဏကို မဖော်ပြထားပါ။ `foundry model info <alias>` ကို စစ်ဆေးပြီး အသုံးပြုမည့် hardware ပေါ်တွင် load လုပ်၍ အတည်ပြုပါ။

Qwen3.5-9B CUDA variant ကို validation machine တွင် load လုပ်နိုင်ခဲ့သော်လည်း cuDNN Flash Attention error ကြောင့် inference မအောင်မြင်ခဲ့ပါ။ ပိုသေးပြီး 1 GB ခန့်ရှိသော `qwen3.5-0.8b-generic-cpu:3` အစားထိုး model သည် စာသားပြန်ပေးခဲ့သော်လည်း inline image data နှင့် extension ၏ image-URL request နှစ်မျိုးလုံးတွင် ပုံမပေးထားကြောင်း ပြောခဲ့သည်။ ထည့်သွင်းထားသော Foundry Local runtime တွင် vision နည်းလမ်းနှစ်ခုလုံး မအောင်မြင်ခဲ့ပါ။ သင်အသုံးပြုမည့် runtime တွင် local image understanding ကို အတည်မပြုမချင်း vision walkthrough အတွက် စစ်ဆေးပြီးသား ပုံကို ကိုင်တွယ်နိုင်သော cloud deployment ကို အသုံးပြုပါ။ Model ကို အောင်မြင်စွာ load လုပ်နိုင်ခြင်း သို့မဟုတ် HTTP 200 response ရခြင်းသည် ပုံကို နားလည်ကြောင်း အထောက်အထား မဟုတ်ပါ။

## Python notebook များကို run ခြင်း

Repository root မှ Python 3.12 သို့မဟုတ် နောက်ပိုင်း virtual environment တစ်ခု ဖန်တီးပြီး သတ်မှတ်ထားသော inference dependency များကို ထည့်သွင်းပါ။

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

macOS သို့မဟုတ် Linux တွင် `source .venv/bin/activate` ဖြင့် activate လုပ်ပါ။ Notebook server ကို မစတင်မီ provider variable များကို သတ်မှတ်ပါ။ ဤ checkout မှ notebook ကို ဖွင့်ပြီး ဤ environment ၏ kernel ကို ရွေးပါ။ ပြောင်းရွှေ့ထားသော notebook တစ်ခုစီသည် လက်ရှိ working directory မှ [foundry_client.py](../../../code/foundry_client.py) ကို ရှာဖွေသည်။ ထို directory သည် checkout အတွင်းတွင် ရှိရမည်။ Cell များကို အစဉ်လိုက် run ပါ။ လိုအပ်သည့်နေရာတွင် notebook ၏ setup cell က သတ်မှတ်ထားသော နောက်ထပ် package များကို ထည့်သွင်းသည်။

ထုတ်ပေးသော ကုဒ်ကို execute မလုပ်မီ စစ်ဆေးပါ၊ အထူးသဖြင့် vision နမူနာ၏ `exec` cell ကို စစ်ဆေးပါ။ ၎င်းသည် sandbox ဖြင့် ကန့်သတ်ထားခြင်း မရှိပါ။

Repository root မှ offline factory နှင့် RAG regression စစ်ဆေးမှုများကို run ရန်-

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

ဤစစ်ဆေးမှုများသည် cloud inference နှင့် search အတွက် mock များကို အသုံးပြုသည်။ တကယ့် deployment သို့မဟုတ် index walkthrough ကို အစားမထိုးနိုင်ပါ။

## Codespaces နှင့် continuous integration

Repository devcontainer သည် Python ကို ပံ့ပိုးသော်လည်း extension ဖန်တီးရေး tool အားလုံး မပါဝင်ပါ။ TypeScript နမူနာအတွက် development environment တွင် Node.js 22 LTS နှင့် Azure CLI ကို ဦးစွာ ထည့်သွင်းပါ။ Codespaces အတွင်း `az login` ဖြင့် sign in ဝင်ပြီး လျှို့ဝှက်ချက်မဟုတ်သော တူညီသည့် endpoint နှင့် deployment variable များကို ပြင်ဆင်ပါ။ Cloud inference အတွက် Azure ကုန်ကျစရိတ် ရှိသည်။ Codespaces သည် အခမဲ့ model inference မပေးပါ။

Foundry Local သည် browser အသုံးပြုနေသော ကွန်ပျူတာတွင် မဟုတ်ဘဲ extension သို့မဟုတ် notebook kernel ကို လက်ခံထားသော စက်တွင် run သည်။ Codespace ၏ `localhost` ကို သင့် laptop ပေါ်တွင် run နေသော model သို့ မညွှန်ပါနှင့်။ စက်ပေါ်တွင် အသုံးပြုရန် ပံ့ပိုးထားသော local OS ကို အသုံးပြုပါ။

နမူနာ workflow များအတွက် model secret မလိုအပ်ပါ။ လူကိုယ်တိုင် မကြီးကြပ်သော cloud test များအတွက် သင့်လျော်သော RBAC နှင့် environment configuration ပါသည့် federated workload identity ကို အသုံးပြုပါ။ Personal access token မထည့်ပါနှင့်။ Offline test များကို ရွေးချယ်မှ run သည့် ကုန်ကျစရိတ်ရှိသော live test များနှင့် ခွဲထားပါ။

## တရားဝင် API ကိုးကားချက်များ

| အကြောင်းအရာ | စစ်ဆေးထားသော ကိုးကားချက် |
|---|---|
| OpenAI SDK ပြောင်းရွှေ့မှု၊ Python နှင့် JavaScript package များ | [ပြောင်းရွှေ့မှုလမ်းညွှန်](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Endpoint၊ versioning၊ token scope နှင့် RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi deployment အမည်များနှင့် resource-v1 အသုံးပြုမှု | [Azure CLI သို့မဟုတ် Bicep ဖြင့် model များ deploy လုပ်ခြင်း](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| လက်ရှိ cloud offer ၏ lifecycle | [Model ရပ်ဆိုင်းမည့် အချိန်ဇယား](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`၊ `getBearerTokenProvider` နှင့် JavaScript client | [ပံ့ပိုးထားသော ဘာသာစကားများ](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` ထည့်သွင်းခြင်း၊ model load လုပ်ခြင်း၊ ID များနှင့် local API | [CLI ကိုးကားချက်](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python client factory နှင့် သီးသန့်စစ်ဆေးမှုများ | [အကောင်အထည်ဖော်မှု](../../../code/foundry_client.py)၊ [စမ်းသပ်မှုများ](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->