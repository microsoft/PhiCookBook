# Visual Studio Code க்கான Phi நிரலாக்க உதவியாளர்

உரை அல்லது விளக்கப்படப் படத்திலிருந்து குறியீட்டை உருவாக்கும் Copilot Chat பங்கேற்பாளரை உருவாக்கவும். Microsoft Foundry Models இயல்புநிலை வழங்குநர்; Microsoft Foundry Local விருப்பமான சாதன உள்ளூர் வழங்குநர்.

இந்த மாதிரி முன்பு GitHub Models ஐப் பயன்படுத்தியது; அது ஜூலை 2026 இல் நிறுத்தப்பட்டது.

## முன்தேவைகள்

Node.js 22 LTS, npm மற்றும் GitHub Copilot Chat அணுகலுடன் கூடிய Visual Studio Code 1.102 அல்லது அதற்குப் பிந்தைய பதிப்பை நிறுவவும். நிலையான பதிப்பில் குறிப்பிடப்பட்ட SDK களுக்கு, நீட்டிப்பு host உட்பட, Node.js 22 தேவை. `/help` கட்டளை Copilot மாதிரியைப் பயன்படுத்துகிறது; `/gen` மற்றும் `/image` கட்டளைகள் நீங்கள் தேர்ந்தெடுத்த Foundry வழங்குநரைப் பயன்படுத்துகின்றன.

கிளவுட் inference க்கு Azure சந்தா, Foundry வளம் மற்றும் திட்டம், இணக்கமான உரை மற்றும் பார்வை மாதிரி deployments, Azure CLI மற்றும் வளத்தில் **Cognitive Services OpenAI User** அணுகல் தேவை. deployment, RBAC, Entra ID அங்கீகாரம், மாதிரி இணைப்புகள், உள்ளூர் நிறுவல், வன்பொருள் மற்றும் Codespaces வழிமுறைகளுக்கு [பொதுவான Foundry அமைவு வழிகாட்டியைப்](../../../../README-foundry.md) பின்பற்றவும்.

## உள்ளமைத்து இயக்குதல்

1. முனையத்தில், உங்கள் checkout இலிருந்து இந்தக் கோப்புறையைத் திறக்கவும்:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. உங்கள் வள endpoint மற்றும் deployment பெயர்களைக் கொண்டு `.env` ஐத் திருத்தவும். `MODEL_PROVIDER=foundry` மற்றும் `FOUNDRY_AUTH=entra` ஐ அப்படியே வைத்திருக்கவும். இந்தச் சூழலில் `az login` மூலம் உள்நுழையவும். பிழைத்திருத்தி `.env` ஐப் படிக்கிறது; விசைகள் VS Code அமைப்புகளில் சேமிக்கப்படுவதில்லை. v1 endpoint க்கு தேதியிட்ட API பதிப்பு அமைப்பு தேவையில்லை.
3. இந்தக் கோப்புறையை VS Code இல் திறக்கவும். `npm run compile` ஐ இயக்கி, பின்னர் Extension Development Host ஐத் தொடங்க **F5** ஐ அழுத்தவும்.
4. புதிய சாளரத்தில் Copilot Chat ஐத் திறந்து, `@phicoding /help`, `@phicoding /gen Write a Python sorting function` மற்றும் `@phicoding /image https://YOUR-HOST/chart.png` ஐ முயற்சிக்கவும். உணர்திறன் மிக்கதல்லாத மாதிரித் தரவைக் கொண்ட, அணுகக்கூடிய PNG அல்லது JPG URL ஐப் பயன்படுத்தவும்.

விசை அங்கீகாரம் தேவைப்படும் போது மட்டும், புறக்கணிக்கப்பட்ட உங்கள் `.env` இல் `FOUNDRY_AUTH=api-key` மற்றும் `FOUNDRY_API_KEY` ஐ வெளிப்படையாக அமைக்கவும். அந்தக் கோப்பை ஒருபோதும் commit செய்ய வேண்டாம்.

## Foundry Local ஐப் பயன்படுத்துதல்

[உள்ளூர் அமைவு வழிகாட்டியில்](../../../../README-foundry.md#set-up-local-inference) விவரித்தபடி CLI ஐ நிறுவி மாதிரிப் பட்டியலை ஆய்வு செய்யவும். `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` மற்றும் `foundry model list --loaded --verbose` ஐ இயக்கவும். `.env` ஐப் புதுப்பிக்கவும்:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

`PORT` மற்றும் மாதிரி ID ஐ CLI வெளியீட்டில் உள்ள மதிப்புகளால் மாற்றி, பின்னர் Extension Development Host ஐ மறுதொடக்கம் செய்யவும். Phi-4-mini உரையை மட்டும் ஆதரிக்கிறது. `/image` க்கு, `foundry model info` வெளியீட்டில் பார்வை ஆதரவு உறுதிப்படுத்தப்பட்ட மாதிரியை, எடுத்துக்காட்டாகக் கிடைக்கும் இடத்தில் `qwen3.5-9b` ஐ, ஏற்றி, `FOUNDRY_LOCAL_VISION_MODEL` ஐ அதன் முழு ஏற்றப்பட்ட ID ஆக அமைக்கவும். இது இல்லாவிட்டால், உரை மாதிரிக்கோ கிளவுடுக்கோ படங்களை அனுப்புவதற்குப் பதிலாக, உள்ளமைவு இல்லை என்று கட்டளை தெரிவிக்கும்.

## மாதிரியைச் சரிபார்த்தல்

```powershell
npm run test:unit
npm run lint
npm run package
```

அலகுச் சோதனைகள் போலியான உள்ளூர் HTTP endpoint மற்றும் போலியான VS Code API மூலம் factory மற்றும் மூன்று கட்டளைக் கையாளிகளையும் சோதிக்கின்றன. அவை உண்மையான மாதிரி inference அல்லது உண்மையான Copilot அமர்வுக்கான ஆதாரம் அல்ல. உருவாக்கப்பட்ட வெளியீட்டைச் சரிபார்க்க, மேலே உள்ள மூன்று கட்டளைகளையும் உங்கள் deployments மற்றும் உள்ளூர் மாதிரிகளுடன் கைமுறையாக இயக்கவும். `/gen` மற்றும் `/image` குறியீட்டைத் திருப்பித் தருகின்றன; உருவாக்கப்பட்ட செயல்பாடுகளை இயக்குவதில்லை.

[திரைப்பிடிப்பு தேவை: Entra மூலம் அங்கீகரிக்கப்பட்ட Foundry உள்ளமைவு மற்றும் /gen வெளியீடு.]

[திரைப்பிடிப்பு தேவை: Foundry Local பார்வை மாதிரி உள்ளமைவு மற்றும் /image வெளியீடு.]

## செயலாக்கம் மற்றும் மேற்கோள்கள்

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) கட்டளைகளையும் prompt களையும் கொண்டுள்ளது. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) வழங்குநர் தேர்வு, நற்சான்றுகள் மற்றும் மாதிரிப் பெயர்களை மையப்படுத்துகிறது. பழைய token அமைப்புகள் நீக்கப்பட்டுள்ளன.

[OpenAI SDK இடம்பெயர்வு வழிகாட்டி](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [v1 அங்கீகாரக் குறிப்பு](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [Foundry Local CLI குறிப்பு](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) மற்றும் [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat) ஆகியவற்றைப் பார்க்கவும்.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**: இந்த மொழிபெயர்ப்பு செயற்கை நுண்ணறிவின் உதவியுடன் தயாரிக்கப்பட்டது. வேறுபாடுகள் இருந்தால் ஆங்கில மூலத்தைப் பார்க்கவும்.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->