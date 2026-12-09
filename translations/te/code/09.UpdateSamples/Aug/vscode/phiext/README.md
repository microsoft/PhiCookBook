# Visual Studio Code కోసం Phi కోడింగ్ అసిస్టెంట్

టెక్స్ట్ లేదా చార్ట్ చిత్రం నుంచి కోడ్‌ను రూపొందించే Copilot Chat పార్టిసిపెంట్‌ను సృష్టించండి. Microsoft Foundry Models డిఫాల్ట్ ప్రొవైడర్; Microsoft Foundry Local ఐచ్ఛిక ఆన్-డివైస్ ప్రొవైడర్.

ఈ నమూనా గతంలో GitHub Modelsను ఉపయోగించింది; అది జూలై 2026లో నిలిపివేయబడింది.

## ముందస్తు అవసరాలు

Node.js 22 LTS, npm మరియు GitHub Copilot Chat యాక్సెస్ ఉన్న Visual Studio Code 1.102 లేదా తదుపరి సంస్కరణను ఇన్‌స్టాల్ చేయండి. ఎక్స్‌టెన్షన్ హోస్ట్‌తో సహా, నిర్దిష్ట వెర్షన్‌లకు పిన్ చేసిన SDKలకు Node.js 22 అవసరం. `/help` కమాండ్ Copilot మోడల్‌ను ఉపయోగిస్తుంది; `/gen` మరియు `/image` కమాండ్లు మీరు ఎంచుకున్న Foundry ప్రొవైడర్‌ను ఉపయోగిస్తాయి.

క్లౌడ్ ఇన్‌ఫరెన్స్ కోసం మీకు Azure సబ్‌స్క్రిప్షన్, Foundry రిసోర్స్ మరియు ప్రాజెక్ట్, అనుకూలమైన టెక్స్ట్ మరియు విజన్ మోడల్ డిప్లాయ్‌మెంట్లు, Azure CLI, అలాగే రిసోర్స్‌పై **Cognitive Services OpenAI User** యాక్సెస్ అవసరం. డిప్లాయ్‌మెంట్, RBAC, Entra ID ప్రామాణీకరణ, మోడల్ మ్యాపింగ్‌లు, స్థానిక ఇన్‌స్టాలేషన్, హార్డ్‌వేర్ మరియు Codespaces సూచనల కోసం [సాధారణ Foundry సెటప్](../../../../README-foundry.md)ను అనుసరించండి.

## కాన్ఫిగర్ చేసి అమలు చేయండి

1. టెర్మినల్‌లో, మీ చెక్అవుట్ నుంచి ఈ ఫోల్డర్‌ను తెరవండి:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. మీ రిసోర్స్ ఎండ్‌పాయింట్ మరియు డిప్లాయ్‌మెంట్ పేర్లతో `.env`ను సవరించండి. `MODEL_PROVIDER=foundry` మరియు `FOUNDRY_AUTH=entra`లను అలాగే ఉంచండి. ఈ వాతావరణంలో `az login`తో సైన్ ఇన్ చేయండి. డీబగ్గర్ `.env`ను చదువుతుంది; కీలు VS Code సెట్టింగ్‌లలో నిల్వ చేయబడవు. v1 ఎండ్‌పాయింట్‌కు తేదీ ఉన్న API వెర్షన్ సెట్టింగ్ అవసరం లేదు.
3. ఈ ఫోల్డర్‌ను VS Codeలో తెరవండి. `npm run compile`ను అమలు చేసి, ఆపై Extension Development Hostను ప్రారంభించడానికి **F5** నొక్కండి.
4. కొత్త విండోలో Copilot Chatను తెరిచి, `@phicoding /help`, `@phicoding /gen Write a Python sorting function` మరియు `@phicoding /image https://YOUR-HOST/chart.png`లను ప్రయత్నించండి. సున్నితమైన సమాచారం లేని నమూనా డేటాను కలిగి, యాక్సెస్ చేయగల PNG లేదా JPG URLను ఉపయోగించండి.

కీ ప్రామాణీకరణ అవసరమైనప్పుడు మాత్రమే, విస్మరించబడే మీ `.env`లో `FOUNDRY_AUTH=api-key` మరియు `FOUNDRY_API_KEY`లను స్పష్టంగా సెట్ చేయండి. ఆ ఫైల్‌ను ఎప్పుడూ కమిట్ చేయవద్దు.

## Foundry Localను ఉపయోగించండి

[స్థానిక సెటప్](../../../../README-foundry.md#set-up-local-inference)లో వివరించిన విధంగా CLIని ఇన్‌స్టాల్ చేసి, కేటలాగ్‌ను పరిశీలించండి. `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` మరియు `foundry model list --loaded --verbose`లను అమలు చేయండి. `.env`ను నవీకరించండి:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

`PORT` మరియు మోడల్ ID స్థానంలో CLI అవుట్‌పుట్‌లోని విలువలను ఉంచి, ఆపై Extension Development Hostను పునఃప్రారంభించండి. Phi-4-mini టెక్స్ట్‌కు మాత్రమే పరిమితం. `/image` కోసం, `foundry model info` అవుట్‌పుట్ విజన్ మద్దతును నిర్ధారించే మోడల్‌ను లోడ్ చేయండి; ఉదాహరణకు అందుబాటులో ఉన్న చోట `qwen3.5-9b`ను ఉపయోగించండి. దాని పూర్తి లోడ్ చేసిన IDని `FOUNDRY_LOCAL_VISION_MODEL`గా సెట్ చేయండి. అది లేకపోతే, చిత్రాలను టెక్స్ట్ మోడల్‌కు లేదా క్లౌడ్‌కు పంపకుండా, కాన్ఫిగరేషన్ లేదని కమాండ్ నివేదిస్తుంది.

## నమూనాను తనిఖీ చేయండి

```powershell
npm run test:unit
npm run lint
npm run package
```

యూనిట్ పరీక్షలు మాక్ స్థానిక HTTP ఎండ్‌పాయింట్ మరియు మాక్ VS Code APIతో ఫ్యాక్టరీని, మూడు కమాండ్ హ్యాండ్లర్‌లను పరీక్షిస్తాయి. అవి నిజమైన మోడల్ ఇన్‌ఫరెన్స్‌కు లేదా నిజమైన Copilot సెషన్‌కు ఆధారం కావు. రూపొందించిన అవుట్‌పుట్‌ను తనిఖీ చేయడానికి పైన ఉన్న మూడు కమాండ్లను మీ డిప్లాయ్‌మెంట్లు మరియు స్థానిక మోడళ్లపై మాన్యువల్‌గా అమలు చేయండి. `/gen` మరియు `/image` కోడ్‌ను తిరిగి ఇస్తాయి; రూపొందించిన ఫంక్షన్‌లను అమలు చేయవు.

[స్క్రీన్‌షాట్ అవసరం: Entra ద్వారా ప్రామాణీకరించిన Foundry కాన్ఫిగరేషన్ మరియు /gen అవుట్‌పుట్.]

[స్క్రీన్‌షాట్ అవసరం: Foundry Local విజన్ మోడల్ కాన్ఫిగరేషన్ మరియు /image అవుట్‌పుట్.]

## అమలు విధానం మరియు సూచనలు

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts)లో కమాండ్లు మరియు ప్రాంప్ట్‌లు ఉంటాయి. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) ప్రొవైడర్ ఎంపిక, క్రెడెన్షియల్స్ మరియు మోడల్ పేర్లను ఒకే చోట నిర్వహిస్తుంది. పాత టోకెన్ సెట్టింగ్‌లు తొలగించబడ్డాయి.

[OpenAI SDK మైగ్రేషన్ మార్గదర్శిని](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [v1 ప్రామాణీకరణ రిఫరెన్స్](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [Foundry Local CLI రిఫరెన్స్](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) మరియు [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat) చూడండి.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
బాధ్యత మినహాయింపు:
ఈ పత్రం AI అనువాద సేవ (Co-op Translator: https://github.com/Azure/co-op-translator) ద్వారా అనువదించబడింది. మేము ఖచ్చితత్వానికి శ్రద్ధ వహిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాల్లో లోపాలు లేదా తప్పులు ఉండవచ్చని దయచేసి గమనించండి. మూల పత్రాన్ని దాని మూల భాషలో అధికారిక మూలంగా పరిగణించాలి. కీలకమైన సమాచారానికి వృత్తిపరులైన మానవ అనువాదం చేయించుకోవాలని సూచిస్తాము. ఈ అనువాదాన్ని ఉపయోగించడం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుగా అర్థం చేసుకోవడాలకు మేము బాధ్యులు కాదామన్నారు.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->