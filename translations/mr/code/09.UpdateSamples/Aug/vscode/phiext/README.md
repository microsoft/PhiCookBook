# Visual Studio Code साठी फाय कोडिंग सहाय्यक

टेक्स्ट किंवा चार्ट प्रतिमेपासून कोड तयार करणारा Copilot Chat सहभागी तयार करा. Microsoft Foundry Models हे डीफॉल्ट प्रदाता आहे; Microsoft Foundry Local ही पर्यायी ऑन-डिव्हाइस प्रदाता आहे.

हे नमुना पूर्वी GitHub Models वापरत होते, ज्याचे निवृत्ती जुलै 2026 मध्ये झाले.

## पूर्वस्थिती

Node.js 22 LTS, npm आणि Visual Studio Code 1.102 किंवा नंतर स्थापित करा ज्याला GitHub Copilot Chat प्रवेश आहे. ठिपकलेले SDKs मध्ये Node.js 22 आवश्यक आहे, विस्तार होस्ट मध्ये देखील. `/help` कमांड कॉपायलट मॉडेल वापरते; `/gen` आणि `/image` कमांड्स तुमच्या निवडलेल्या Foundry प्रदात्याचा वापर करतात.

क्लाउड इन्फरन्ससाठी, तुम्हाला Azure सदस्यता, Foundry संसाधन आणि प्रकल्प, सुसंगत टेक्स्ट व व्हिजन मॉडेल डिप्लॉयमेंट्स, Azure CLI आणि संसाधनावर **Cognitive Services OpenAI User** प्रवेश आवश्यक आहे. डिप्लॉयमेंट, RBAC, Entra ID प्रमाणीकरण, मॉडेल नकाशे, स्थानिक स्थापना, हार्डवेअर आणि Codespaces सूचना यासाठी [सामायिक Foundry सेटअप](../../../../README-foundry.md)चा पाठपुरावा करा.

## संयोजित करा आणि चालवा

1. टर्मिनलमध्ये, तुमच्या चेकआउटमधील हा फोल्डर उघडा:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. तुमच्या रिसोर्स एंडपॉइंट आणि डिप्लॉयमेंट नावांसह `.env` संपादित करा. `MODEL_PROVIDER=foundry` आणि `FOUNDRY_AUTH=entra` ठेवा. या वातावरणात `az login` सह साइन इन करा. डिबगर `.env` वाचतो; कीज VS Code सेटिंग्जमध्ये साठविल्या जात नाहीत. v1 एंडपॉइंटला कालबद्ध API-आवृत्ती सेटिंगची गरज नाही.
3. हा फोल्डर VS Code मध्ये उघडा. `npm run compile` चालवा, नंतर **F5** दाबून Extension Development Host सुरु करा.
4. नवीन विंडो मध्ये, Copilot Chat उघडा आणि `@phicoding /help`, `@phicoding /gen Write a Python sorting function` आणि `@phicoding /image https://YOUR-HOST/chart.png` प्रयत्न करा. अजागरूक नमुना डेटासह पोहोचता येणारा PNG किंवा JPG URL वापरा.

की प्रमाणीकरण फक्त आवश्यक असताना, स्पष्टपणे तुमच्या दुर्लक्षित `.env` मध्ये `FOUNDRY_AUTH=api-key` आणि `FOUNDRY_API_KEY` सेट करा. फाईल कधीही कमिट करू नका.

## Foundry Local वापरा

CLI स्थापित करा आणि [स्थानिक सेटअप](../../../../README-foundry.md#स्थानिक-अनुमान-सेट-करा) प्रमाणे कॅटालॉग तपासा. `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` आणि `foundry model list --loaded --verbose` चालवा. `.env` अद्यावत करा:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

CLI आउटपुटसह `PORT` आणि मॉडेल ID बदला, नंतर Extension Development Host पुनःप्रारंभ करा. Phi-4-mini फक्त टेक्स्टसाठी आहे. `/image` साठी, असा मॉडेल लोड करा ज्याचा `foundry model info` आउटपुट व्हिजन समर्थन पुष्टी करतो, जसे की उपलब्ध असल्यास `qwen3.5-9b`, आणि त्याचा पूर्ण लोड केलेला ID `FOUNDRY_LOCAL_VISION_MODEL` मध्ये सेट करा. त्याशिवाय, कमांड चित्रांचे टेक्स्ट मॉडेलकडे किंवा क्लाउडकडे पाठविण्याऐवजी अनुपस्थित संरचना दर्शवेल.

## नमुना तपासा

```powershell
npm run test:unit
npm run lint
npm run package
```

युनिट चाचण्या फॅक्टरी आणि सर्व तीन कमांड हँडलर्सना मॉक स्थानिक HTTP एंडपॉइंट आणि मॉक VS Code API सह तपासतात. त्या वास्तविक मॉडेल इन्फरन्स किंवा कॉपायलट सेशन्सचे पुरावे नाहीत. तयार आउटपुट तपासण्यासाठी वरील तीनही कमांड्स तुमच्या डिप्लॉयमेंट्स आणि स्थानिक मॉडेल्सवर हाताने चालवा. `/gen` आणि `/image` कोड परत करतात; तयार केलेल्या फंक्शन्स चालवत नाहीत.

[स्क्रीनशॉट आवश्यक: एंट्रा-प्रमाणित Foundry संरचना आणि /gen आउटपुट.]

[स्क्रीनशॉट आवश्यक: Foundry Local व्हिजन मॉडेल संरचना आणि /image आउटपुट.]

## अंमलबजावणी आणि संदर्भ

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) कमांड आणि प्रॉम्प्ट ठेवतो. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) प्रदाता निवड, क्रेडेन्शियल आणि मॉडेल नावे केंद्रीकृत करतो. जुने टोकन सेटिंग्ज काढून टाकण्यात आल्या आहेत.

[OpenAI SDK स्थलांतर मार्गदर्शक](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [v1 प्रमाणीकरण संदर्भ](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [Foundry स्थानिक CLI संदर्भ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) आणि [VS Code चॅट API](https://code.visualstudio.com/api/extension-guides/chat) पहा.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->