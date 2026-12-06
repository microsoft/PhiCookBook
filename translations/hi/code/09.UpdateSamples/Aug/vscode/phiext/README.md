# Visual Studio Code के लिए Phi कोडिंग असिस्टेंट

टेक्स्ट या चार्ट की इमेज से कोड जनरेट करने वाला Copilot Chat पार्टिसिपेंट बनाएँ। Microsoft Foundry Models डिफ़ॉल्ट प्रदाता है। डिवाइस पर चलाने के लिए वैकल्पिक प्रदाता Microsoft Foundry Local इस्तेमाल कर सकते हैं।

इस नमूने में पहले GitHub Models का इस्तेमाल होता था, जिसे जुलाई 2026 में बंद कर दिया गया।

## पूर्वापेक्षाएँ

Node.js 22 LTS, npm और Visual Studio Code 1.102 या बाद का वर्शन इंस्टॉल करें और GitHub Copilot Chat की पहुँच सुनिश्चित करें। तय वर्शन वाले SDK को Node.js 22 की ज़रूरत है। यह एक्सटेंशन होस्ट पर भी लागू होता है। `/help` कमांड Copilot मॉडल इस्तेमाल करता है। `/gen` और `/image` चुने गए Foundry प्रदाता को इस्तेमाल करते हैं।

क्लाउड इन्फ़रेंस के लिए Azure सब्सक्रिप्शन, Foundry संसाधन और प्रोजेक्ट, संगत टेक्स्ट और विज़न मॉडल डिप्लॉयमेंट, Azure CLI और उस संसाधन पर **Cognitive Services OpenAI User** की पहुँच चाहिए। डिप्लॉयमेंट, RBAC, Entra ID प्रमाणीकरण, समकक्ष मॉडल, स्थानीय इंस्टॉलेशन, हार्डवेयर और Codespaces के निर्देशों के लिए [साझा Foundry सेटअप](../../../../README-foundry.md) देखें।

## कॉन्फ़िगर करें और चलाएँ

1. टर्मिनल में अपने चेकआउट से यह फ़ोल्डर खोलें।

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. `.env` में संसाधन का एंडपॉइंट और डिप्लॉयमेंट के नाम सेट करें। `MODEL_PROVIDER=foundry` और `FOUNDRY_AUTH=entra` वैसे ही रखें। इस परिवेश में `az login` से साइन इन करें। डीबगर `.env` पढ़ता है। कुंजियाँ VS Code की सेटिंग में सेव नहीं की जाती हैं। v1 एंडपॉइंट के लिए तारीख वाली API वर्शन सेटिंग ज़रूरी नहीं है।
3. VS Code में यह फ़ोल्डर खोलें। `npm run compile` चलाएँ, फिर Extension Development Host शुरू करने के लिए **F5** दबाएँ।
4. नई विंडो में Copilot Chat खोलें और `@phicoding /help`, `@phicoding /gen Write a Python sorting function` और `@phicoding /image https://YOUR-HOST/chart.png` आज़माएँ। ऐसे PNG या JPG का उपलब्ध URL इस्तेमाल करें जिसमें गैर-संवेदनशील नमूना डेटा हो।

कुंजी से प्रमाणीकरण ज़रूरी हो तभी Git से बाहर रखी गई `.env` फ़ाइल में `FOUNDRY_AUTH=api-key` और `FOUNDRY_API_KEY` को स्पष्ट रूप से सेट करें। इस फ़ाइल को कभी कमिट न करें।

## Foundry Local इस्तेमाल करें

[स्थानीय सेटअप](../../../../README-foundry.md#स्थानीय-इन्फ़रेंस-सेट-करें) के निर्देशों के अनुसार CLI इंस्टॉल करें और कैटलॉग देखें। `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` और `foundry model list --loaded --verbose` चलाएँ। `.env` अपडेट करें।

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

CLI के आउटपुट से `PORT` और मॉडल ID बदलें, फिर Extension Development Host दोबारा शुरू करें। Phi-4-mini केवल टेक्स्ट के लिए है। `/image` के लिए ऐसा मॉडल लोड करें जिसका विज़न समर्थन `foundry model info` के आउटपुट में दिखता हो, जैसे उपलब्ध होने पर `qwen3.5-9b`। `FOUNDRY_LOCAL_VISION_MODEL` को लोड किए गए मॉडल की पूरी ID पर सेट करें। इसके बिना कमांड किसी टेक्स्ट मॉडल या क्लाउड को इमेज भेजने की जगह अधूरे कॉन्फ़िगरेशन की त्रुटि देता है।

## नमूने का सत्यापन करें

```powershell
npm run test:unit
npm run lint
npm run package
```

यूनिट टेस्ट मॉक स्थानीय HTTP एंडपॉइंट और मॉक VS Code API से फ़ैक्टरी और तीनों कमांड हैंडलर जाँचते हैं। ये वास्तविक मॉडल इन्फ़रेंस या Copilot सेशन की जाँच नहीं करते। जनरेट किया हुआ आउटपुट सत्यापित करने के लिए ऊपर दिए गए तीनों कमांड अपने डिप्लॉयमेंट और स्थानीय मॉडल पर मैन्युअल रूप से चलाएँ। `/gen` और `/image` कोड लौटाते हैं। वे जनरेट किए हुए फ़ंक्शन चलाते नहीं हैं।

[स्क्रीनशॉट चाहिए: Entra प्रमाणीकरण वाला Foundry कॉन्फ़िगरेशन और /gen का आउटपुट।]

[स्क्रीनशॉट चाहिए: Foundry Local का विज़न मॉडल कॉन्फ़िगरेशन और /image का आउटपुट।]

## कार्यान्वयन और संदर्भ

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) में कमांड और प्रॉम्प्ट हैं। [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) प्रदाता का चयन, क्रेडेंशियल और मॉडल के नाम एक जगह संभालता है। टोकन की पुरानी सेटिंग हटा दी गई हैं।

[OpenAI SDK माइग्रेशन गाइड](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [v1 प्रमाणीकरण संदर्भ](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [Foundry Local CLI संदर्भ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) और [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat) देखें।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->