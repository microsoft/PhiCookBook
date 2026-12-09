# Phi कोडिङ सहायक Visual Studio Code को लागि

टेक्स्ट वा चार्ट छविबाट कोड उत्पादन गर्ने Copilot Chat सहभागी सिर्जना गर्नुहोस्। डिफल्ट प्रदायक Microsoft Foundry Models हो; Microsoft Foundry Local वैकल्पिक अन-डिभाइस प्रदायक हो।

यस नमुनाले पहिले GitHub Models प्रयोग गर्थ्यो, जुन जुलाई 2026 मा बन्द गरियो।

## पूर्वशर्तहरू

Node.js 22 LTS , npm र Visual Studio Code 1.102 वा त्यसपछि GitHub Copilot Chat पहुँच सहित स्थापना गर्नुहोस्। पिन गरिएको SDK हरूलाई Node.js 22 चाहिन्छ, विस्तार होस्टमा सहित। `/help` कमाण्डले Copilot मोडेल प्रयोग गर्छ; `/gen` र `/image` कमाण्डहरूले तपाईंको चयनित Foundry प्रदायक प्रयोग गर्छ।

क्लाउड इनफेरेन्सको लागि, तपाईंलाई Azure सदस्यता, Foundry स्रोत र प्रोजेक्ट, उपयुक्त टेक्स्ट र भिजन मोडेल डिप्लोयमेन्टहरू, Azure CLI र स्रोतमा **Cognitive Services OpenAI User** पहुँच आवश्यक छ। डिप्लोयमेन्ट, RBAC , Entra ID प्रमाणीकरण, मोडेल म्यापिङ, स्थानीय स्थापना, हार्डवेयर र Codespaces निर्देशनहरूका लागि [साझा गरिएको Foundry सेटअप](../../../../README-foundry.md) पालना गर्नुहोस्।

## कन्फिगर र चलाउनुहोस्

1. टर्मिनलमा, आफ्नो चेकआउटबाट यो फोल्डर खोल्नुहोस्:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. `.env` लाई आफ्नो स्रोत अन्त बिन्दु र डिप्लोयमेन्ट नामहरूले सम्पादन गर्नुहोस्। `MODEL_PROVIDER=foundry` र `FOUNDRY_AUTH=entra` राख्नुहोस्। यस वातावरणमा `az login` सँग साइन इन गर्नुहोस्। डिबगरले `.env` पढ्छ; कुञ्जीहरू VS Code सेटिङमा संग्रहित हुँदैनन्। v1 अन्त बिन्दुले मिति भएको API संस्करण सेटिङ आवश्यक पर्दैन।
3. यो फोल्डर VS Code मा खोल्नुहोस्। `npm run compile` चलाउनुहोस्, त्यसपछि **F5** थिचेर Extension Development Host सुरु गर्नुहोस्।
4. नयाँ विन्डोमा, Copilot Chat खोल्नुहोस् र `@phicoding /help` , `@phicoding /gen Write a Python sorting function` र `@phicoding /image https://YOUR-HOST/chart.png` प्रयास गर्नुहोस्। गैर-संवेदनशील नमूना डाटा भएको पुग्नसक्ने PNG वा JPG URL प्रयोग गर्नुहोस्।

जब आवश्यक मात्र कुञ्जी प्रमाणीकरणका लागि, स्पष्ट रूपमा तपाईंबाट अनदेखा गरिएको `.env` मा `FOUNDRY_AUTH=api-key` र `FOUNDRY_API_KEY` सेट गर्नुहोस्। फाइल कहिल्यै कमिट नगर्नुहोस्।

## Foundry Local प्रयोग गर्नुहोस्

CLI स्थापना गरेर र क्याटलग निरीक्षण गरी [स्थानीय सेटअप](../../../../README-foundry.md#स्थानीय-इन्फरेन्स-सेटअप-गर्नुहोस्) अनुसार चलाउनुहोस्। `foundry server start` , `foundry model load phi-4-mini` , `foundry server status` र `foundry model list --loaded --verbose` चलाउनुहोस्। `.env` अपडेट गर्नुहोस्:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

CLI आऊटपुटसँग `PORT` र मोडेल ID बदल्नुहोस्, त्यसपछि Extension Development Host पुनः सुरु गर्नुहोस्। Phi-4-mini केवल टेक्स्ट हो। `/image` का लागि, यस्तो मोडेल लोड गर्नुहोस् जसको `foundry model info` आउटपुटले भिजन समर्थन पुष्टि गर्छ, उदाहरणको लागि उपलब्ध ठाउँमा `qwen3.5-9b` , र यसको पूर्ण लोड गरिएको ID सेट गर्न `FOUNDRY_LOCAL_VISION_MODEL` सेट गर्नुहोस्। यसबिना कमाण्डले कन्फिगरेसन छुटेको रिपोर्ट गर्छ, छविहरू टेक्स्ट मोडेल वा क्लाउडमा पठाउँदै छैन।

## नमूना जाँच गर्नुहोस्

```powershell
npm run test:unit
npm run lint
npm run package
```

यूनिट टेस्टहरूले कारखाना र तीनवटा कमाण्ड ह्यान्डलरहरू मॉक स्थानीय HTTP अन्त बिन्दु र मॉक VS Code API सँग चलाउँछन्। तिनीहरू वास्तविक मोडेल इन्फेरेन्स वा वास्तविक Copilot सत्रको प्रमाण होइनन्। उत्पादन परीक्षणका लागि माथिका सबै तीन कमाण्डहरू तपाईंका डिप्लोयमेन्ट र स्थानीय मोडेलहरूमा म्यानुअली चलाउनुहोस्। `/gen` र `/image` कोड फर्काउँछन्; तिनीहरूले उत्पादित फंक्शन्सहरू चलाउँदैनन्।

[स्क्रिनसट आवश्यक: Entra प्रमाणीकरण गरिएको Foundry कन्फिगरेसन र /gen आऊटपुट।]

[स्क्रिनसट आवश्यक: Foundry Local भिजन मोडेल कन्फिगरेसन र /image आऊटपुट।]

## इम्प्लेमेंटेसन र सन्दर्भहरू

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) ले कमाण्डहरू र प्रम्प्टहरू राख्छ। [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) प्रदायक चयन, प्रमाणपत्र र मोडेल नामहरू केन्द्रित गर्छ। पुराना टोकन सेटिङहरू हटाइएको छ।

[OpenAI SDK माइग्रेशन मार्गदर्शिका](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [v1 प्रमाणीकरण सन्दर्भ](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [Foundry स्थानीय CLI सन्दर्भ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) र [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat) हेर्नुहोस्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->