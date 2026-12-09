# Phi आणि Microsoft Foundry सह Visual Studio Code Copilot Chat एजंट तयार करा

Copilot Chat ला `@phicoding` सह वाढवा, जो नैसर्गिक-भाषा प्रॉम्प्ट किंवा चार्ट प्रतिमेतून कोड तयार करतो. क्लाउड इन्फेरन्स साठी Microsoft Foundry मॉडेल्स वापरा, किंवा डिव्हाइसवर इन्फेरन्स साठी Microsoft Foundry Local वापरा.

हे नमुना यापूर्वी GitHub मॉडेल्स वापरत होते, जे जुलै 2026 मध्ये बंद करण्यात आले.

## कमांड्स एक्सप्लोर करा

| कमांड | वर्तन |
|---|---|
| `@phicoding /help` | VS Code Copilot भाषा-मॉडेल API द्वारे सहाय्यक परिचय करतो. Copilot प्रवेश आवश्यक आहे. |
| `@phicoding /gen <prompt>` | कॉन्फिगर केलेल्या टेक्स्ट मॉडेलचा वापर करून कोड तयार करतो. |
| `@phicoding /image <url>` | विजन-क्षम मॉडेल आणि PNG किंवा JPG URL वापरून चार्ट पुनर्निर्मिती कोड तयार करतो. |

पार्टिसिपंट नोंदणी, प्रॉम्प्ट आणि जनरेशन पॅरामीटर्स [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) मध्ये राहतात. हे कमांड्ज तयार केलेला मजकूर परत करतात, चालवण्यायोग्य टूल कॉल्स नाहीत. चालवण्यापूर्वी तयार केलेला कोड तपासा.

## मॉडेल सेट करा

[Foundry सेटअप आणि मॉडेल मॅपिंग्ज](../../../../code/README-foundry.md) अनुसरा. क्लाउड पूर्वप्रत्ययामध्ये Azure सबस्क्रिप्शन, Foundry रिसोर्स आणि प्रोजेक्ट, सुसंगत टेक्स्ट आणि इमेज मॉडेल डिप्लॉयमेंट्स, आणि OpenAI v1 एंडपॉइंटसाठी रिसोर्सवर **Cognitive Services OpenAI User** प्रवेश असणे आवश्यक आहे. `az login` सह साइन इन करा. Entra ID ही डीफॉल्ट आहे; API की ही स्पष्ट फॉलबॅक आहे.

पूर्वीचा `Phi-3.5-mini-instruct` मॉडेल टेक्स्ट डिप्लॉयमेंटला मॅप होतो जसे `Phi-4-mini-instruct`. पूर्वीचा `Phi-3.5-vision-instruct` हे व्हिजन-क्षम डिप्लॉयमेंट जसे `Phi-4-multimodal-instruct` याशी मॅप होतो. तुम्ही निवडलेल्या डिप्लॉयमेंटची क्षेत्रीय उपलब्धता आणि v1 एंडपॉइंट समर्थन तपासा; कॉन्फिगर केलेली किंमत तुमच्या डिप्लॉयमेंटचे नाव आहे, प्रदाता-आधारित मॉडेल आयडी नाही.

स्थानिक वापरासाठी, Foundry Local इंस्टॉल करा आणि त्याचा कॅटलॉग तपासा. टेक्स्टसाठी `foundry model load phi-4-mini` पासून सुरुवात करा. प्रतिमांसाठी जिथे उपलब्ध असेल तिथे `qwen3.5-9b` सारख्या स्पष्टपणे व्हिजन समर्थन असलेल्या मॉडेलची निवड करा. हार्डवेअर आणि डाउनलोड आवश्यकतांची माहिती सामायिक सेटअप मध्ये दिली आहे; `/image` साठी फक्त टेक्स्ट मॉडेल वापरू नका.

## एक्सटेंशन चालवा

1. हे रिपॉझिटरी क्लोन करा आणि Visual Studio Code मध्ये [एक्सटेंशन फोल्डर](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) उघडा.
2. Node.js 22 LTS आणि npm इंस्टॉल करा. एक्सटेंशन फोल्डरमध्ये `npm ci` चालवा.
3. `.env.sample` ला `.env` मध्ये कॉपी करा. `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` आणि `FOUNDRY_VISION_DEPLOYMENT` सेट करा किंवा `MODEL_PROVIDER=foundry-local` निवडा आणि स्थानिक एंडपॉइंट तसेच पूर्ण लोड केलेल्या मॉडेल आयडी कॉन्फिगर करा.
4. `npm run compile` चालवा, नंतर **F5** दाबा. Extension Development Host मध्ये Copilot Chat उघडा आणि वरील तीन कमांड वापरून पाहा.

[नमुना README](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) मध्ये संपूर्ण कॉन्फिगरेशन आणि पडताळणी चरण समाविष्ट आहेत. डिबगर दुर्लक्षित केलेले `.env` वाचतो; गुपिते आता VS Code सेटिंग्जमध्ये नाहीत.

## क्लायंट समजून घ्या

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) हा एकमेव पुरवठादार फॅक्टरी आहे. हे OpenAI SDK आणि टोकन रिफ्रेशिंग पुरवठादारासह `DefaultAzureCredential` वापरते क्लाऊड इन्फेरन्स साठी. स्थानिक इन्फेरन्ससाठी लूपबॅक OpenAI-सुसंगत एंडपॉइंट असतो आणि क्लाऊड क्रेडेन्शियल्स नाहीत. फॅक्टरी गहाळ सेटिंग्ज नाकारते आणि पुरवठादारांमध्ये गुपचूप फॉलबॅक कधीही करत नाही.

v1 क्लाउड एंडपॉइंट `/openai/v1/` वर समाप्त होतो; जुना `api-version` पॅरामीटर आवश्यक नाही. [अधिकृत माइग्रेशन मार्गदर्शक](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) आणि [v1 प्रमाणीकरण संदर्भ](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) पहा.

संबंधित Python डेमो वापरून पहा:

- [प्रॉम्प्टमधून कोड तयार करा](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [चार्ट प्रतिमेमधून कोड तयार करा](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## स्क्रीनशॉट्स आणि संदर्भ

जुन्या पुरवठादाराचे स्क्रीनशॉट्स आता सेटअपचे वर्णन करत नाहीत आणि येथे दाखवलेले नाहीत.

[स्क्रीनशॉट आवश्यक: Foundry डिप्लॉयमेंट एंडपॉइंट आणि Entra-प्रमाणित एक्सटेंशन कॉन्फिगरेशन.]

[स्क्रीनशॉट आवश्यक: Extension Development Host मध्ये @phicoding /help आणि /gen.]

[स्क्रीनशॉट आवश्यक: व्हिजन-क्षम Foundry Local मॉडेलसह @phicoding /image.]

- [Foundry Local CLI संदर्भ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [VS Code एक्सटेंशन तयार करा](https://code.visualstudio.com/api/get-started/your-first-extension).
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->