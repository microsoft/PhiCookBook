# இடம்பெயர்த்த Phi மாதிரிகளை Microsoft Foundry மூலம் இயக்குதல்

இந்த மாதிரிகள் இயல்பாக Microsoft Foundry Models உடன் OpenAI SDK ஐப் பயன்படுத்துகின்றன; அல்லது உங்கள் சாதனத்தில் Microsoft Foundry Local ஐப் பயன்படுத்துகின்றன. இந்த மாதிரித் தொகுப்பு முன்பு GitHub Models ஐப் பயன்படுத்தியது; அது ஜூலை 2026 இல் நிறுத்தப்பட்டது.

## கிளவுட் inference ஐ அமைத்தல்

1. Azure சந்தாவைப் பயன்படுத்தி [Microsoft Foundry](https://ai.azure.com) இல் ஒரு வளத்தையும் திட்டத்தையும் உருவாக்கவும். அரட்டை மாதிரியை deploy செய்ய [Foundry Models ஐ deploy செய்தல்](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) வழிகாட்டியைப் பின்பற்றவும். பார்வை எடுத்துக்காட்டுகளுக்கு படங்களைப் புரிந்துகொள்ளக்கூடிய மாதிரியையும் deploy செய்யவும்.
2. [v1 முன்தேவைகளில்](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) விவரித்தபடி, OpenAI v1 endpoint க்காக வளத்தில் உங்கள் அடையாளத்திற்கு **Cognitive Services OpenAI User** வழங்குமாறு வள நிர்வாகியிடம் கேட்கவும். வள மட்ட inference க்கு திட்ட அணுகல் மட்டும் போதாது.
3. [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) ஐ நிறுவி `az login` மூலம் உள்நுழையவும். `az account set --subscription <subscription-id>` மூலம் உங்கள் வளம் உள்ள சந்தாவைத் தேர்ந்தெடுக்கவும்.
4. வளத்தின் deployment விவரங்களிலிருந்து OpenAI உடன் இணக்கமான endpoint ஐ நகலெடுக்கவும். திட்ட URL அல்லது பழைய inference endpoint ஐப் பயன்படுத்தாமல், `https://<resource>.openai.azure.com/openai/v1/` அல்லது `https://<resource>.services.ai.azure.com/openai/v1/` ஐப் பயன்படுத்தவும்.
5. உங்கள் notebook சேவையகம் அல்லது VS Code ஐத் தொடங்கும் முனையத்தில் பின்வரும் மாறிகளை அமைக்கவும். இடப்பிடிப்புகளை உங்கள் வளம் மற்றும் deployment பெயர்களால் மாற்றவும்.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

bash இல், அதே மாறிகளுக்கு `export NAME="value"` ஐப் பயன்படுத்தவும். உதவிச் செயல்பாடுகள் `DefaultAzureCredential` மற்றும் `https://ai.azure.com/.default` உடன் புதுப்பிக்கப்படும் token வழங்குநரைப் பயன்படுத்துகின்றன. [v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) அதன் பதிப்பை URL இல் கொண்டுள்ளது: தேதியிட்ட `api-version` query அளவுரு தேவையில்லை.

உங்கள் சூழலுக்கு விசை தேவைப்பட்டால், `FOUNDRY_AUTH=api-key` ஐ வெளிப்படையாக அமைத்து, செயல்முறைச் சூழல் அல்லது ரகசியச் சேமிப்பகம் வழியாக `FOUNDRY_API_KEY` ஐ வழங்கவும். விசை இருந்தாலும் அது Entra ID ஐத் தானாக மாற்றிப் பயன்படுத்தாது. VS Code அமைப்புகள், notebooks, வெளியீட்டுக் கலங்கள் அல்லது மூலக் கட்டுப்பாட்டில் விசைகளைச் சேர்க்க வேண்டாம். [சூழல் வார்ப்புருவில்](../../../code/.env.sample) இடப்பிடிப்புகள் மட்டுமே உள்ளன; Python செயல்முறை மாறிகளைப் படிக்கிறது, `.env` கோப்புகளைத் தானாகப் படிப்பதில்லை.

## இணையான மாதிரியைத் தேர்ந்தெடுத்தல்

Deployment பெயர்கள் நீங்கள் தேர்ந்தெடுக்கும் பெயர்கள்; அவை மாதிரிப் பட்டியல் ID கள் அல்ல. கிடைக்கும் தன்மையும் deployment வகைகளும் பகுதிக்கு ஏற்ப மாறுபடும்; மாதிரியை இயக்கும் முன், நீங்கள் தேர்ந்தெடுத்த deployment v1 Chat Completions API ஐ வழங்குவதை உறுதிசெய்யவும்.

| முந்தைய மாதிரி | உள்ளமைக்க வேண்டிய கிளவுட் deployment | உள்ளூர் தேர்வு |
|---|---|---|
| `Phi-3.5-mini-instruct` | `Phi-4-mini-instruct` இன் deployment அல்லது ஆதரிக்கப்படும் இணையான உரை அரட்டை மாதிரி | `phi-4-mini` மாற்றுப்பெயர் |
| `Phi-3.5-vision-instruct` | `Phi-4-multimodal-instruct` இன் deployment அல்லது பட உள்ளீட்டை ஆதரிக்கும் இணையான மாதிரி | பார்வை ஆதரவுடன் பட்டியலிடப்பட்டிருந்தால் `qwen3.5-9b` போன்ற வெளிப்படையாக உள்ளமைக்கப்பட்ட பார்வை மாதிரி |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | தொடர்புடைய பகுத்தறிவு மாதிரியின் deployment | மாதிரிப் பட்டியலில் உள்ள பகுத்தறிவு மாதிரி; `phi-4-mini` என்பது அறிவுறுத்தல் பின்பற்றலுக்கான அடிப்படை மாதிரி மட்டுமே, பகுத்தறிவில் இணையான மாற்று அல்ல |

[Microsoft மாதிரிப் பட்டியல்](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) Phi இன் உள்ளீட்டுத் திறன்களை விவரிக்கிறது. உரையை மட்டும் ஆதரிக்கும் மாதிரிகள் பார்வை மாதிரிகளுக்கு மாற்றாக அமையாது. Copilot மாதிரியில் செயல்பாடுகளை அழைக்கும் கருவிகள் இல்லை: `/gen` மற்றும் `/image` அரட்டைக் கோரிக்கைகளை அனுப்புகின்றன; `/help` தொடர்ந்து VS Code Copilot மொழி மாதிரி API ஐப் பயன்படுத்துகிறது.

> [!IMPORTANT]
> பயிலரங்கிற்கான வளங்களைத் தயாரிக்கும் முன் [மாதிரிகள் நிறுத்தப்படும் அட்டவணையைப்](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) பார்க்கவும். 4 டிசம்பர் 2026 அன்று சரிபார்த்தபடி, பட்டியலிடப்பட்ட Phi-4 கிளவுட் சேவைகள் 17 ஜனவரி 2027 அன்று நிறுத்தத் திட்டமிடப்பட்டுள்ளன. இந்த இணைப்புகள் தற்போதைய திறன்களையே விவரிக்கின்றன; காலவரையற்ற கிடைக்கும் தன்மையை அல்ல. பரிந்துரைக்கப்பட்ட Managed Compute மாற்று, இந்த factory க்கு நேரடியாகப் பயன்படுத்தக்கூடிய resource-v1 endpoint அல்ல. கிடைக்கக்கூடிய, இணக்கமான கிளவுட் deployment ஐத் தேர்ந்தெடுக்கவும் அல்லது Foundry Local ஐப் பயன்படுத்தவும்; பயிலரங்கிற்கு முன் மாதிரித் திறன்களை மீண்டும் சரிபார்க்கவும்.

<a id="set-up-local-inference"></a>

## உள்ளூர் inference ஐ அமைத்தல்

[Foundry Local CLI குறிப்பைப்](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) பின்பற்றவும். Windows இல் `winget install Microsoft.FoundryLocal` மூலம் நிறுவி, முனையத்தை மீண்டும் திறக்கவும். macOS Apple Silicon இல் முதலில் `brew tap microsoft/foundrylocal` ஐயும் பின்னர் `brew install foundrylocal` ஐயும் பயன்படுத்தவும்.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

மாற்றாக, `foundry run phi-4-mini` ஒரு ஊடாடும் அரட்டையைப் பதிவிறக்கம் செய்து தொடங்குகிறது. தற்போதைய CLI சேவையக inference க்கு `foundry model load` ஐப் பயன்படுத்துகிறது; `foundry model run` கட்டளை இல்லை. OpenAI SDK க்கு மாற்றுப்பெயரை வழங்குவதற்குப் பதிலாக, பொது API URL மற்றும் ஏற்றப்பட்ட மாதிரியின் முழு ID ஐ, ஏதேனும் பதிப்புப் பின்னொட்டு உட்பட, நகலெடுக்கவும்.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Endpoint என்பது loopback HTTP ஆக இருக்க வேண்டும். உள்ளூர் கோரிக்கைகள் போலியான SDK விசையைப் பயன்படுத்துகின்றன; அவை கிளவுட் நற்சான்றுகளை அனுப்புவதோ, அறிவிப்பின்றி கிளவுடுக்கு மாறுவதோ இல்லை. உள்ளூர் மாதிரி inference க்கு Azure சந்தா தேவையில்லை.

`/image` அல்லது பார்வை notebook க்கு, முதலில் `foundry model info qwen3.5-9b` ஐ ஆய்வு செய்யவும். மாதிரிப் பட்டியல் பார்வை ஆதரவைக் காட்டி, உங்கள் வன்பொருளால் அதை ஏற்ற முடிந்தால், `foundry model load qwen3.5-9b` ஐ இயக்கி `FOUNDRY_LOCAL_VISION_MODEL` ஐ அதன் முழு ஏற்றப்பட்ட ID ஆக அமைக்கவும். இந்த மாறி இல்லாமல் படக் கோரிக்கைகள் உள்ளமைவுப் பிழையுடன் தோல்வியடையும். உரையை மட்டும் ஆதரிக்கும் Phi மாதிரி படங்களைப் புரிந்துகொள்வதற்கான மாற்று அல்ல.

### வன்பொருள்

ஆதரிக்கப்படும் Windows x64/Arm64 அல்லது macOS Apple Silicon சாதனத்தைப் பயன்படுத்தவும். இணக்கமான CPU மாறுபாட்டிற்குத் தனியான GPU அல்லது NPU தேவையில்லை; [Foundry Local முன்தேவைகளைப்](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites) பார்க்கவும்.

இந்தப் பயிலரங்கிற்கு **16 GB கணினி RAM** மற்றும் தேர்ந்தெடுத்த மாதிரி மற்றும் runtime க்குப் போதுமான காலி வட்டு இடத்தைத் திட்டமிடவும். இது மாதிரிக்கான பரிந்துரை; உற்பத்தியாளர் சான்றளித்த குறைந்தபட்சத் தேவை அல்ல. ஆய்வு செய்யப்பட்ட மாதிரிப் பட்டியலில் Phi-4-mini CPU பதிவிறக்கம் சுமார் 4.8 GB ஆகவும் Qwen3.5-9B CUDA பதிவிறக்கம் சுமார் 7 GB ஆகவும் உள்ளது. சிறிய, உரையை மட்டும் சோதிக்கும் ஆரம்பச் சோதனைக்கு `qwen2.5-0.5b-instruct-generic-cpu:4` மாறுபாடு சுமார் 822 MB ஆகும்; அதற்கு GPU இயக்கிகள் தேவையில்லை. ஆனால் அது Phi அல்லது பகுத்தறிவுத் தரத்திற்கு இணையானது அல்ல. பதிவிறக்க அளவு உச்ச RAM அல்லது VRAM பயன்பாட்டைக் குறிக்காது: சூழல் நீளம், பட உள்ளீடுகள் மற்றும் செயலாக்க வழங்குநர் கூடுதல் நினைவகத்தைப் பயன்படுத்துகின்றன. அதிகாரப்பூர்வப் பக்கங்கள் ஒவ்வொரு மாதிரிக்கும் பொதுவான குறைந்தபட்சத் தேவையைக் குறிப்பிடவில்லை; `foundry model info <alias>` ஐ ஆய்வு செய்து, இலக்கு வன்பொருளில் மாதிரியை ஏற்றிச் சரிபார்க்கவும்.

Qwen3.5-9B CUDA மாறுபாடு சரிபார்ப்புக் கணினியில் ஏற்றப்பட்டது; ஆனால் cuDNN Flash Attention பிழையால் inference தோல்வியடைந்தது. சுமார் 1 GB அளவுள்ள சிறிய `qwen3.5-0.8b-generic-cpu:3` மாற்று உரையைத் திருப்பித் தந்தாலும், inline படத் தரவு மற்றும் நீட்டிப்பின் பட URL கோரிக்கை இரண்டிலும் படம் வழங்கப்படவில்லை எனத் தெரிவித்தது. நிறுவப்பட்ட Foundry Local runtime இல் இரண்டு பார்வை முறைகளும் வெற்றி பெறவில்லை. உங்கள் இலக்கு runtime இல் உள்ளூர் படப் புரிதலைச் சரிபார்க்கும் வரை, பார்வை விளக்கத்திற்கு சரிபார்க்கப்பட்ட படத் திறனுள்ள கிளவுட் deployment ஐப் பயன்படுத்தவும். மாதிரி வெற்றிகரமாக ஏற்றப்படுவதோ HTTP 200 பதில் கிடைப்பதோ படப் புரிதலுக்கான ஆதாரம் அல்ல.

## Python notebooks ஐ இயக்குதல்

களஞ்சியத்தின் மூலக் கோப்புறையிலிருந்து Python 3.12 அல்லது அதற்குப் பிந்தைய பதிப்புக்கான மெய்நிகர் சூழலை உருவாக்கி, நிலையான பதிப்புகளில் குறிப்பிடப்பட்ட inference சார்புகளை நிறுவவும்:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

macOS அல்லது Linux இல் `source .venv/bin/activate` மூலம் செயல்படுத்தவும். Notebook சேவையகத்தைத் தொடங்கும் முன் வழங்குநர் மாறிகளை அமைக்கவும். இந்த checkout இலிருந்து notebook ஐத் திறந்து, இந்தச் சூழலின் kernel ஐத் தேர்ந்தெடுக்கவும். இடம்பெயர்த்த ஒவ்வொரு notebook உம் அதன் தற்போதைய செயல்பாட்டுக் கோப்புறையிலிருந்து [foundry_client.py](../../../code/foundry_client.py) ஐக் கண்டறிகிறது; அந்தக் கோப்புறை checkout க்குள் இருக்க வேண்டும். கலங்களை வரிசையாக இயக்கவும். தேவைப்படும் இடங்களில், நிலையான பதிப்புகளில் குறிப்பிடப்பட்ட கூடுதல் தொகுப்புகள் notebook இன் அமைவுக் கலத்தால் நிறுவப்படுகின்றன.

உருவாக்கப்பட்ட குறியீட்டை இயக்கும் முன் மதிப்பாய்வு செய்யவும்; குறிப்பாகப் பார்வை விளக்கத்தின் `exec` கலத்தைச் சரிபார்க்கவும். அது sandbox இல் இயங்குவதில்லை.

களஞ்சியத்தின் மூலக் கோப்புறையிலிருந்து இணையமற்ற factory மற்றும் RAG பின்னடைவு சோதனைகளை இயக்க:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

இந்தச் சோதனைகள் கிளவுட் inference மற்றும் தேடலுக்குப் போலி செயலாக்கங்களைப் பயன்படுத்துகின்றன. அவை நேரடி deployment அல்லது குறியீட்டின் செயல்முறை விளக்கத்திற்கு மாற்றாகாது.

## Codespaces மற்றும் தொடர்ச்சியான ஒருங்கிணைப்பு

களஞ்சியத்தின் devcontainer Python ஐ வழங்குகிறது; நீட்டிப்பு உருவாக்கத்திற்கான எல்லாக் கருவிகளையும் வழங்குவதில்லை. TypeScript மாதிரிக்கு, முதலில் உருவாக்கச் சூழலில் Node.js 22 LTS மற்றும் Azure CLI ஐ நிறுவவும். Codespaces க்குள் `az login` மூலம் உள்நுழைந்து, அதே ரகசியமற்ற endpoint மற்றும் deployment மாறிகளை உள்ளமைக்கவும். கிளவுட் inference க்கு Azure கட்டணங்கள் ஏற்படும்; Codespaces இலவச மாதிரி inference ஐ வழங்குவதில்லை.

Foundry Local என்பது நீட்டிப்பு அல்லது notebook kernel இயங்கும் கணினியில் இயங்குகிறது; உங்கள் உலாவி இயங்கும் கணினியில் அல்ல. Codespace இன் `localhost` ஐ உங்கள் மடிக்கணினியில் இயங்கும் மாதிரிக்கு அமைக்க வேண்டாம். சாதன உள்ளூர் பயன்பாட்டிற்கு ஆதரிக்கப்படும் உள்ளூர் இயக்க முறைமையைப் பயன்படுத்தவும்.

எந்த மாதிரிப் பணிப்பாய்வுக்கும் மாதிரி ரகசிய விசை தேவையில்லை. தானியங்கிக் கிளவுட் சோதனைகளுக்கு, பொருத்தமான RBAC மற்றும் சூழல் உள்ளமைவுடன் கூட்டமைக்கப்பட்ட பணிச்சுமை அடையாளத்தைப் பயன்படுத்தவும்; தனிப்பட்ட அணுகல் token ஐச் சேர்க்க வேண்டாம். இணையமற்ற சோதனைகளை விருப்பத்துடன் இயக்கப்படும் கட்டண நேரடிச் சோதனைகளிலிருந்து தனியாக வைத்திருக்கவும்.

## அதிகாரப்பூர்வ API குறிப்புகள்

| உருப்படி | சரிபார்க்கப்பட்ட குறிப்பு |
|---|---|
| OpenAI SDK இடம்பெயர்வு, Python மற்றும் JavaScript தொகுப்புகள் | [இடம்பெயர்வு வழிகாட்டி](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Endpoint, பதிப்பு நிர்வாகம், token வரம்பு மற்றும் RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi deployment பெயர்கள் மற்றும் resource-v1 பயன்பாடு | [Azure CLI அல்லது Bicep மூலம் மாதிரிகளை deploy செய்தல்](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| தற்போதைய கிளவுட் சேவைகளின் வாழ்நாள் சுழற்சி | [மாதிரிகள் நிறுத்தப்படும் அட்டவணை](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` மற்றும் JavaScript client | [ஆதரிக்கப்படும் மொழிகள்](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` நிறுவல், மாதிரி ஏற்றுதல், ID கள் மற்றும் உள்ளூர் API | [CLI குறிப்பு](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python client factory மற்றும் குறிப்பிட்ட சோதனைகள் | [செயலாக்கம்](../../../code/foundry_client.py), [சோதனைகள்](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**: இந்த மொழிபெயர்ப்பு செயற்கை நுண்ணறிவின் உதவியுடன் தயாரிக்கப்பட்டது. வேறுபாடுகள் இருந்தால் ஆங்கில மூலத்தைப் பார்க்கவும்.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->