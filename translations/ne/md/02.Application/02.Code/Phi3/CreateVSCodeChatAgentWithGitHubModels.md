# Phi र Microsoft Foundry सँग Visual Studio Code Copilot Chat एजेन्ट बनाउनुहोस्

Copilot Chat लाई `@phicoding` सँग विस्तार गर्नुहोस्, प्राकृतिक भाषा प्रॉम्प्ट वा चार्ट छविबाट कोड उत्पन्न गर्ने सहभागी। क्लाउड इन्फरेन्सका लागि Microsoft Foundry मोडेलहरू वा उपकरणमा इन्फरेन्सका लागि Microsoft Foundry Local प्रयोग गर्नुहोस्।

यो नमूना पहिले GitHub मोडेलहरू प्रयोग गर्थ्यो, जुन जुलाई २०२६ मा बन्द भयो।

## आदेशहरू अन्वेषण गर्नुहोस्

| आदेश | व्यवहार |
|---|---|
| `@phicoding /help` | VS Code Copilot भाषा मोडेल API मार्फत सहायक परिचय गराउँछ। Copilot पहुँच आवश्यक छ। |
| `@phicoding /gen <prompt>` | कन्फिगर गरिएको पाठ मोडेल प्रयोग गरी कोड उत्पन्न गर्दछ। |
| `@phicoding /image <url>` | दृष्टि सक्षम मोडेल र PNG वा JPG URL प्रयोग गरी चार्ट पुनःनिर्माण कोड उत्पन्न गर्दछ। |

प्रतिभागी दर्ता, प्रॉम्प्टहरू र उत्पादन प्यारामिटरहरू [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) मा रहन्छन्। यी आदेशहरूले चलाउन सकिने टुल कलहरू होइन, उत्पन्न पाठ फर्काउँछन्। चलाउनुअघि उत्पन्न कोड समीक्षा गर्नुहोस्।

## मोडेलहरू सेट अप गर्नुहोस्

[Foundry सेटअप र मोडेल म्यापिङहरू](../../../../code/README-foundry.md) अनुसरण गर्नुहोस्। क्लाउड पूर्वाधारहरूमा Azure सदस्यता, Foundry स्रोत र परियोजना, अनुकूल पाठ र छवि मोडेल तैनातीहरू, र OpenAI v1 अन्तबिन्दुका लागि स्रोतमा **Cognitive Services OpenAI User** पहुँच आवश्यक छ। `az login` सँग साइन इन गर्नुहोस्। Entra ID पूर्वनिर्धारित हो; API कुञ्जी स्पष्ट रूपमा प्रतिस्थापन हो।

पहिलेको `Phi-3.5-mini-instruct` मोडेल पाठ तैनाती जस्तै `Phi-4-mini-instruct` सँग म्याप हुन्छ। पहिलेको `Phi-3.5-vision-instruct` दृष्टि सक्षम तैनाती जस्तै `Phi-4-multimodal-instruct` सँग म्याप हुन्छ। चयन गरेको तैनातीको क्षेत्रीय उपलब्धता र v1 अन्तबिन्दु समर्थन जाँच गर्नुहोस्; कन्फिगर गरिएको मान तपाईंको तैनाती नाम हो, प्रदायक-पूर्वसर्ग गरिएको मोडेल ID होइन।

स्थानीय प्रयोगका लागि Foundry Local स्थापना गर्नुहोस् र यसको क्याटलग निरीक्षण गर्नुहोस्। पाठका लागि `foundry model load phi-4-mini` बाट सुरु गर्नुहोस्। छविहरूका लागि, स्पष्ट रूपमा दृष्टि समर्थन विज्ञापन गर्ने मोडेल चयन गर्नुहोस्, जस्तै जहाँ उपलब्ध छ `qwen3.5-9b`। हार्डवेयर र डाउनलोड आवश्यकताहरू साझा सेटअपमा वर्णन गरिएको छ; `/image` को लागि मात्र पाठ मोडेल प्रतिस्थापन नगर्नुहोस्।

## विस्तार चलाउनुहोस्

1. यो भण्डार क्लोन गर्नुहोस् र Visual Studio Code मा [विस्तार फोल्डर](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) खोल्नुहोस्।
2. Node.js २२ LTS र npm स्थापना गर्नुहोस्। विस्तार फोल्डरमा `npm ci` चलाउनुहोस्।
3. `.env.sample` लाई `.env` मा प्रतिलिपि गर्नुहोस्। `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` र `FOUNDRY_VISION_DEPLOYMENT` सेट गर्नुहोस्, वा `MODEL_PROVIDER=foundry-local` चयन गरी स्थानीय अन्तबिन्दु र पूर्ण लोड गरिएको मोडेल IDहरू कन्फिगर गर्नुहोस्।
4. `npm run compile` चलाउनुहोस्, त्यसपछि **F5** थिच्नुहोस्। विस्तार विकास होस्टमा, Copilot Chat खोल्नुहोस् र माथिका तीन आदेशहरू प्रयास गर्नुहोस्।

[नमूना README](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) मा पूर्ण कन्फिगरेसन र प्रमाणीकरण चरणहरू छन्। डीबगरले अचेकिएका `.env` पढ्छ; गोप्य तथ्याङ्कहरू अब VS Code सेटिङहरूमा हुँदैनन्।

## क्लाइन्ट बुझ्नुहोस्

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) एकल प्रदायक कारखाना हो। यसले OpenAI SDK र क्लाउड इन्फरेन्सका लागि टोकन प्रदायक सहितको `DefaultAzureCredential` प्रयोग गर्छ। स्थानीय इन्फरेन्सले लूपब्याक OpenAI-अनुकूल अन्तबिन्दु र कुनै क्लाउड प्रमाणपत्रहरू प्रयोग गर्दैन। कारखानाले हराएका सेटिङहरू अस्वीकृत गर्दछ र कहिल्यै प्रदायकहरू बीच मौन पूर्वनिर्धारण गर्दैन।

v1 क्लाउड अन्तबिन्दु `/openai/v1/` मा समाप्त हुन्छ; पुरानो `api-version` प्यारामिटर आवश्यक पर्दैन। हेर्नुहोस् [अधिकारिक माइग्रेशन गाइड](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) र [v1 प्रमाणीकरण सन्दर्भ](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)।

सम्बन्धित Python प्रर्दशनहरू प्रयास गर्नुहोस्:

- [प्रॉम्प्टबाट कोड उत्पन्न गर्नुहोस्](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [चार्ट छविबाट कोड उत्पन्न गर्नुहोस्](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## स्क्रीनशटहरू र सन्दर्भहरू

पुरानो प्रदायकका स्क्रीनशटहरूले अब सेटअप वर्णन गर्दैनन् र यहाँ देखाइएको छैनन्।

[स्क्रीनशट आवश्यक: Foundry तैनाती अन्तबिन्दु र Entra-प्रमाणीकृत विस्तार संरचना।]

[स्क्रीनशट आवश्यक: Extension Development Host मा @phicoding /help र /gen।]

[स्क्रीनशट आवश्यक: दृष्टि सक्षम Foundry Local मोडेलको प्रयोग गर्दै @phicoding /image।]

- [Foundry Local CLI सन्दर्भ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [VS Code विस्तार बनाउनुहोस्](https://code.visualstudio.com/api/get-started/your-first-extension).
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->