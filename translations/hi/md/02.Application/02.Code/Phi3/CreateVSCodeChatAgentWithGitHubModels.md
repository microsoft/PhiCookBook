# Phi और Microsoft Foundry के साथ Visual Studio Code Copilot Chat एजेंट बनाएँ

Copilot Chat में `@phicoding` जोड़ें। यह पार्टिसिपेंट प्राकृतिक भाषा में दिए गए प्रॉम्प्ट या चार्ट की इमेज से कोड जनरेट करता है। क्लाउड इन्फ़रेंस के लिए Microsoft Foundry Models और डिवाइस पर इन्फ़रेंस के लिए Microsoft Foundry Local इस्तेमाल करें।

इस नमूने में पहले GitHub Models का इस्तेमाल होता था, जिसे जुलाई 2026 में बंद कर दिया गया।

## कमांड देखें

| कमांड | काम |
|---|---|
| `@phicoding /help` | VS Code Copilot के भाषा मॉडल API के ज़रिए असिस्टेंट का परिचय देता है। इसके लिए Copilot की पहुँच ज़रूरी है। |
| `@phicoding /gen <prompt>` | कॉन्फ़िगर किए गए टेक्स्ट मॉडल से कोड जनरेट करता है। |
| `@phicoding /image <url>` | विज़न समर्थित मॉडल और PNG या JPG के URL से चार्ट दोबारा बनाने का कोड जनरेट करता है। |

पार्टिसिपेंट का रजिस्ट्रेशन, प्रॉम्प्ट और जनरेशन पैरामीटर [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) में हैं। ये कमांड जनरेट किया गया टेक्स्ट लौटाते हैं। ये चलाए जा सकने वाले टूल कॉल नहीं लौटाते। जनरेट किए गए कोड को चलाने से पहले उसकी समीक्षा करें।

## मॉडल सेट करें

[Foundry सेटअप और मॉडल के समकक्ष विकल्प](../../../../code/README-foundry.md) देखें। क्लाउड के लिए Azure सब्सक्रिप्शन, Foundry संसाधन और प्रोजेक्ट, संगत टेक्स्ट और इमेज मॉडल डिप्लॉयमेंट और OpenAI v1 एंडपॉइंट वाले संसाधन पर **Cognitive Services OpenAI User** की पहुँच चाहिए। `az login` से साइन इन करें। Entra ID डिफ़ॉल्ट है। API कुंजी का विकल्प स्पष्ट रूप से सेट करना होता है।

पहले इस्तेमाल किए गए `Phi-3.5-mini-instruct` मॉडल के लिए `Phi-4-mini-instruct` जैसा टेक्स्ट डिप्लॉयमेंट इस्तेमाल करें। पुराने `Phi-3.5-vision-instruct` के लिए `Phi-4-multimodal-instruct` जैसा इमेज इनपुट समर्थित डिप्लॉयमेंट इस्तेमाल करें। चुने गए डिप्लॉयमेंट की क्षेत्रीय उपलब्धता और v1 एंडपॉइंट का समर्थन जाँचें। कॉन्फ़िगरेशन में अपने डिप्लॉयमेंट का नाम दें। प्रदाता के प्रीफ़िक्स वाली मॉडल ID इस्तेमाल न करें।

स्थानीय इस्तेमाल के लिए Foundry Local इंस्टॉल करें और उसका कैटलॉग देखें। टेक्स्ट के लिए `foundry model load phi-4-mini` से शुरू करें। इमेज के लिए ऐसा मॉडल चुनें जिसके कैटलॉग विवरण में विज़न समर्थन स्पष्ट रूप से दिया गया हो, जैसे उपलब्ध होने पर `qwen3.5-9b`। हार्डवेयर और डाउनलोड की ज़रूरतें साझा सेटअप में दी गई हैं। `/image` के लिए केवल टेक्स्ट वाला मॉडल इस्तेमाल न करें।

## एक्सटेंशन चलाएँ

1. इस रिपॉज़िटरी को क्लोन करें और Visual Studio Code में [एक्सटेंशन फ़ोल्डर](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) खोलें।
2. Node.js 22 LTS और npm इंस्टॉल करें। एक्सटेंशन फ़ोल्डर में `npm ci` चलाएँ।
3. `.env.sample` को `.env` में कॉपी करें। `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` और `FOUNDRY_VISION_DEPLOYMENT` सेट करें या `MODEL_PROVIDER=foundry-local` चुनकर स्थानीय एंडपॉइंट और लोड किए गए मॉडल की पूरी ID कॉन्फ़िगर करें।
4. `npm run compile` चलाएँ, फिर **F5** दबाएँ। Extension Development Host में Copilot Chat खोलें और ऊपर दिए गए तीनों कमांड आज़माएँ।

[नमूने का README](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) कॉन्फ़िगरेशन और सत्यापन के पूरे चरण देता है। डीबगर स्रोत नियंत्रण से बाहर रखी गई `.env` फ़ाइल पढ़ता है। अब सीक्रेट VS Code की सेटिंग में न रखें।

## क्लाइंट की कार्यप्रणाली

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) सभी प्रदाताओं की साझा फ़ैक्टरी है। क्लाउड इन्फ़रेंस के लिए यह OpenAI SDK और `DefaultAzureCredential` के साथ रिफ़्रेश होने वाला टोकन प्रदाता इस्तेमाल करती है। स्थानीय इन्फ़रेंस लूपबैक OpenAI-संगत एंडपॉइंट इस्तेमाल करता है और क्लाउड क्रेडेंशियल इस्तेमाल नहीं करता। सेटिंग न होने पर फ़ैक्टरी त्रुटि देती है और बिना बताए दूसरे प्रदाता पर स्विच नहीं करती।

v1 क्लाउड एंडपॉइंट के अंत में `/openai/v1/` होता है। तारीख वाले `api-version` पैरामीटर की ज़रूरत नहीं है। [आधिकारिक माइग्रेशन गाइड](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) और [v1 प्रमाणीकरण संदर्भ](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) देखें।

Python के संबंधित डेमो आज़माएँ।

- [प्रॉम्प्ट से कोड जनरेट करें](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb)।
- [चार्ट की इमेज से कोड जनरेट करें](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb)।

## स्क्रीनशॉट और संदर्भ

पुराने प्रदाता के स्क्रीनशॉट इस सेटअप पर लागू नहीं होते, इसलिए उन्हें यहाँ नहीं दिखाया गया है।

[स्क्रीनशॉट चाहिए: Foundry डिप्लॉयमेंट का एंडपॉइंट और Entra प्रमाणीकरण वाला एक्सटेंशन कॉन्फ़िगरेशन।]

[स्क्रीनशॉट चाहिए: Extension Development Host में @phicoding /help और /gen।]

[स्क्रीनशॉट चाहिए: विज़न समर्थित Foundry Local मॉडल के साथ @phicoding /image।]

- [Foundry Local CLI संदर्भ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)।
- [VS Code एक्सटेंशन बनाएँ](https://code.visualstudio.com/api/get-started/your-first-extension)।
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat)।


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->