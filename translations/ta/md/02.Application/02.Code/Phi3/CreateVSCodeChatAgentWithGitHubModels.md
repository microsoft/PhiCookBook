# Phi மற்றும் Microsoft Foundry மூலம் Visual Studio Code Copilot Chat முகவரியை உருவாக்குதல்

இயல்பான மொழி prompt அல்லது விளக்கப்படப் படத்திலிருந்து குறியீட்டை உருவாக்கும் `@phicoding` பங்கேற்பாளர் மூலம் Copilot Chat ஐ விரிவாக்கவும். கிளவுட் inference க்கு Microsoft Foundry Models ஐ அல்லது சாதன உள்ளூர் inference க்கு Microsoft Foundry Local ஐப் பயன்படுத்தவும்.

இந்த மாதிரி முன்பு GitHub Models ஐப் பயன்படுத்தியது; அது ஜூலை 2026 இல் நிறுத்தப்பட்டது.

## கட்டளைகளை அறிதல்

| கட்டளை | செயல்பாடு |
|---|---|
| `@phicoding /help` | VS Code Copilot மொழி மாதிரி API மூலம் உதவியாளரை அறிமுகப்படுத்துகிறது. Copilot அணுகல் தேவை. |
| `@phicoding /gen <prompt>` | உள்ளமைக்கப்பட்ட உரை மாதிரியைப் பயன்படுத்திக் குறியீட்டை உருவாக்குகிறது. |
| `@phicoding /image <url>` | பார்வைத் திறனுள்ள மாதிரி மற்றும் PNG அல்லது JPG URL ஐப் பயன்படுத்தி விளக்கப்படத்தை மீண்டும் உருவாக்குவதற்கான குறியீட்டை உருவாக்குகிறது. |

பங்கேற்பாளர் பதிவு, prompt கள் மற்றும் உருவாக்க அளவுருக்கள் [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) இல் உள்ளன. இந்தக் கட்டளைகள் உருவாக்கப்பட்ட உரையைத் திருப்பித் தருகின்றன; இயக்கக்கூடிய கருவி அழைப்புகளை அல்ல. உருவாக்கப்பட்ட குறியீட்டை இயக்கும் முன் மதிப்பாய்வு செய்யவும்.

## மாதிரிகளை அமைத்தல்

[Foundry அமைவு மற்றும் மாதிரி இணைப்புகள்](../../../../code/README-foundry.md) வழிகாட்டியைப் பின்பற்றவும். கிளவுட் முன்தேவைகள்: Azure சந்தா, Foundry வளம் மற்றும் திட்டம், இணக்கமான உரை மற்றும் பட மாதிரி deployments, OpenAI v1 endpoint க்காக வளத்தில் **Cognitive Services OpenAI User** அணுகல். `az login` மூலம் உள்நுழையவும். Entra ID இயல்புநிலையாகும்; API விசையை மாற்று முறையாக வெளிப்படையாக அமைக்கலாம்.

முந்தைய `Phi-3.5-mini-instruct` மாதிரி `Phi-4-mini-instruct` போன்ற உரை deployment உடன் இணைக்கப்படுகிறது. முந்தைய `Phi-3.5-vision-instruct` மாதிரி `Phi-4-multimodal-instruct` போன்ற படத் திறனுள்ள deployment உடன் இணைக்கப்படுகிறது. நீங்கள் தேர்ந்தெடுக்கும் deployment க்கான பிராந்தியக் கிடைக்கும் தன்மையையும் v1 endpoint ஆதரவையும் சரிபார்க்கவும்; உள்ளமைக்கப்படும் மதிப்பு உங்கள் deployment பெயராக இருக்க வேண்டும், வழங்குநர் முன்னொட்டுடன் கூடிய மாதிரி ID ஆக அல்ல.

உள்ளூர் பயன்பாட்டிற்கு Foundry Local ஐ நிறுவி அதன் மாதிரிப் பட்டியலை ஆய்வு செய்யவும். உரைக்கு `foundry model load phi-4-mini` உடன் தொடங்கவும். படங்களுக்கு, கிடைக்கும் இடத்தில் `qwen3.5-9b` போன்ற பார்வை ஆதரவை வெளிப்படையாகக் குறிப்பிடும் மாதிரியைத் தேர்ந்தெடுக்கவும். வன்பொருள் மற்றும் பதிவிறக்கத் தேவைகள் பொதுவான அமைவு வழிகாட்டியில் விவரிக்கப்பட்டுள்ளன; `/image` க்கு மாற்றாக உரையை மட்டும் ஆதரிக்கும் மாதிரியைப் பயன்படுத்த வேண்டாம்.

## நீட்டிப்பை இயக்குதல்

1. இந்தக் களஞ்சியத்தை clone செய்து, Visual Studio Code இல் [நீட்டிப்புக் கோப்புறையைத்](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) திறக்கவும்.
2. Node.js 22 LTS மற்றும் npm ஐ நிறுவவும். நீட்டிப்புக் கோப்புறையில் `npm ci` ஐ இயக்கவும்.
3. `.env.sample` ஐ `.env` க்கு நகலெடுக்கவும். `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` மற்றும் `FOUNDRY_VISION_DEPLOYMENT` ஐ அமைக்கவும் அல்லது `MODEL_PROVIDER=foundry-local` ஐத் தேர்ந்தெடுத்து உள்ளூர் endpoint மற்றும் ஏற்றப்பட்ட மாதிரிகளின் முழு ID களை உள்ளமைக்கவும்.
4. `npm run compile` ஐ இயக்கி, பின்னர் **F5** ஐ அழுத்தவும். Extension Development Host இல் Copilot Chat ஐத் திறந்து மேலே உள்ள மூன்று கட்டளைகளை முயற்சிக்கவும்.

[மாதிரி README](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) முழுமையான உள்ளமைவு மற்றும் சரிபார்ப்புப் படிகளைக் கொண்டுள்ளது. பிழைத்திருத்தி புறக்கணிக்கப்பட்ட `.env` ஐப் படிக்கிறது; ரகசியங்களை இனி VS Code அமைப்புகளில் வைக்கக்கூடாது.

## Client ஐப் புரிந்துகொள்ளுதல்

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) மட்டுமே வழங்குநர் factory ஆகும். இது கிளவுட் inference க்கு OpenAI SDK மற்றும் புதுப்பிக்கப்படும் token வழங்குநருடன் `DefaultAzureCredential` ஐப் பயன்படுத்துகிறது. உள்ளூர் inference, OpenAI உடன் இணக்கமான loopback endpoint ஐப் பயன்படுத்துகிறது; கிளவுட் நற்சான்றுகளைப் பயன்படுத்துவதில்லை. தேவையான அமைப்புகள் இல்லாவிட்டால் factory அவற்றை நிராகரிக்கிறது; வழங்குநர்களிடையே அறிவிப்பின்றி மாறுவதில்லை.

v1 கிளவுட் endpoint `/openai/v1/` இல் முடிவடைகிறது; தேதியிட்ட `api-version` அளவுரு தேவையில்லை. [அதிகாரப்பூர்வ இடம்பெயர்வு வழிகாட்டி](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) மற்றும் [v1 அங்கீகாரக் குறிப்பைப்](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) பார்க்கவும்.

தொடர்புடைய Python விளக்கங்களை முயற்சிக்கவும்:

- [Prompt இலிருந்து குறியீட்டை உருவாக்குதல்](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [விளக்கப்படப் படத்திலிருந்து குறியீட்டை உருவாக்குதல்](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## திரைப்பிடிப்புகள் மற்றும் மேற்கோள்கள்

பழைய வழங்குநரின் திரைப்பிடிப்புகள் தற்போதைய அமைவை விளக்குவதில்லை; எனவே அவை இங்கே காட்டப்படவில்லை.

[திரைப்பிடிப்பு தேவை: Foundry deployment endpoint மற்றும் Entra மூலம் அங்கீகரிக்கப்பட்ட நீட்டிப்பு உள்ளமைவு.]

[திரைப்பிடிப்பு தேவை: Extension Development Host இல் @phicoding /help மற்றும் /gen.]

[திரைப்பிடிப்பு தேவை: பார்வைத் திறனுள்ள Foundry Local மாதிரியுடன் @phicoding /image.]

- [Foundry Local CLI குறிப்பு](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [VS Code நீட்டிப்பை உருவாக்குதல்](https://code.visualstudio.com/api/get-started/your-first-extension).
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**: இந்த மொழிபெயர்ப்பு செயற்கை நுண்ணறிவின் உதவியுடன் தயாரிக்கப்பட்டது. வேறுபாடுகள் இருந்தால் ஆங்கில மூலத்தைப் பார்க்கவும்.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->