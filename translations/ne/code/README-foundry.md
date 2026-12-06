# Microsoft Foundry सँग माइग्रेट गरिएका Phi नमूनाहरू चलाउनुहोस्

यी नमूनाहरूले डिफ़ल्ट रूपमा Microsoft Foundry मोडेलहरूसँग OpenAI SDK वा तपाईंको उपकरणमा Microsoft Foundry Local प्रयोग गर्छन्। यो नमूना संग्रह पहिले GitHub मोडेलहरू प्रयोग गर्थ्यो, जुन जुलाई २०२६ मा बन्द गरियो।

## क्लाउड इन्फरेन्स सेटअप गर्नुहोस्

1. Azure सदस्यता प्रयोग गरेर [Microsoft Foundry](https://ai.azure.com) मा एक स्रोत र परियोजना सिर्जना गर्नुहोस्। च्याट मोडेल डिप्लॉय गर्न [Deploy Foundry Models](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) पालना गर्नुहोस्। भिजन उदाहरणहरूको लागि छवि-समर्थ मोडेल पनि डिप्लॉय गर्नुहोस्।
2. तपाईंको स्रोत प्रशासकलाई OpenAI v1 अन्तबिन्दुका लागि स्रोतमा तपाईंको पहिचानलाई **Cognitive Services OpenAI User** दिन अनुरोध गर्नुहोस्, जुन [v1 पूर्व आवश्यकताहरू](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) मा वर्णित छ। परियोजना पहुँच मात्र स्रोत-स्तर इन्फरेन्सका लागि पर्याप्त छैन।
3. [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) इन्स्टल गरेर `az login` सँग साइन इन गर्नुहोस्। तपाईंको स्रोत समावेश गरेको सदस्यता छान्न `az account set --subscription <subscription-id>` प्रयोग गर्नुहोस्।
4. तपाईंको स्रोतको OpenAI-योग्य अन्तबिन्दु यसको डिप्लॉयमेन्ट विवरणबाट प्रतिलिपि गर्नुहोस्। `https://<resource>.openai.azure.com/openai/v1/` वा `https://<resource>.services.ai.azure.com/openai/v1/` प्रयोग गर्नुहोस्, परियोजना URL वा पुरानो इन्फरेन्स अन्तबिन्दु होइन।
5. तपाईंको नोटबुक सर्भर वा VS Code सुरु गर्ने टर्मिनलमा तलका चरहरू सेट गर्नुहोस्। तपाईंको स्रोत र डिप्लॉयमेन्ट नामहरू प्लेसहोल्डरहरूलाई प्रतिस्थापन गर्नुहोस्।

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

बाशमा, ति चरहरूको लागि `export NAME="value"` प्रयोग गर्नुहोस्। सहायकहरूले `DefaultAzureCredential` र `https://ai.azure.com/.default` संग टोकन प्रदायक पुनः ताजा गर्ने प्रयोग गर्छन्। [v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) ले यसको संस्करण URL मा एम्बेड गर्छ: कुनै मिति-संकेतित `api-version` क्वेरी प्यारामिटर आवश्यक छैन।

यदि तपाईंको वातावरणले कुञ्जी आवश्यक छ भने, स्पष्ट रूपमा `FOUNDRY_AUTH=api-key` सेट गर्नुहोस् र `FOUNDRY_API_KEY` प्रक्रिया वातावरण वा गोप्य भण्डार मार्फत आपूर्ति गर्नुहोस्। पहिलेको कुञ्जीले स्वतः Entra ID लाई ओभरराइड गर्दैन। कुञ्जीहरू VS Code सेटिङ्स, नोटबुकहरू, आउटपुट सेलहरू वा स्रोत नियन्त्रणमा नहालीं। [पर्यावरण टेम्पलेट](../../../code/.env.sample) मा केवल प्लेसहोल्डरहरू छन्; पायथनले स्वतः प्रक्रिया चरहरू पढ्छ, `.env` फाइलहरू होइन।

## समतुल्य मोडेल रोज्नुहोस्

डिप्लॉयमेन्ट नाम तपाईंले रोजेका नामहरू हुन्, सूचीका ID होइनन्। उपलब्धता र डिप्लॉयमेन्ट प्रकारहरू क्षेत्र अनुसार फरक पर्न सक्छन्; नमूना चलाउनु अघि तपाईँले छानेको डिप्लॉयमेन्टले v1 Chat Completions API प्रकट गर्छ भनी पुष्टि गर्नुहोस्।

| अघिल्लो मोडेल | कन्फिगर गर्न क्लाउड डिप्लॉयमेन्ट | स्थानीय विकल्प |
|---|---|---|
| `Phi-3.5-mini-instruct` | `Phi-4-mini-instruct` को डिप्लॉयमेन्ट, वा समर्थित टेक्स्ट च्याट समतुल्य | `phi-4-mini` उपनाम |
| `Phi-3.5-vision-instruct` | `Phi-4-multimodal-instruct` को डिप्लॉयमेन्ट, वा समर्थित छवि-इनपुट समतुल्य | स्पष्ट रूपमा कन्फिगर गरिएको भिजन मोडेल, जैसे `qwen3.5-9b` भिजन समर्थनसहित सूचीकृत छ |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | सम्बन्धित तर्क मोडेलको डिप्लॉयमेन्ट | सूचीको तर्क मोडेल; `phi-4-mini` मात्र एक निर्देशन आधार हो, तर्क-समान विकल्प होइन |

[Microsoft मोडेल सूची](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft)ले Phi इनपुट क्षमताहरू कागजात गर्छ। पाठ-मात्र मोडेलहरूले भिजन मोडेलहरू प्रतिस्थापन गर्न सक्दैनन्। Copilot नमूनामा कुनै फङ्सन-कलिङ उपकरण छैन: `/gen` र `/image` ले च्याट अनुरोधहरू पठाउँछन्, जबकि `/help` VS Code Copilot भाषा-मोडेल API जारी राख्छ।

> [!IMPORTANT]
> कार्यशाला प्रावधान अघि [मोडेल अवकाश तालिका](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) जाँच गर्नुहोस्। ४ डिसेम्बर २०२६ तारिखसम्म जाँच गरे अनुसार, सूचीबद्ध Phi-4 क्लाउड प्रस्तावहरू १७ जनवरी २०२७ मा अवकाश हुने तय छ। यी मानचित्रहरूले वर्तमान क्षमताहरू बताउँछन्, अनन्त उपलब्धता होइन। सुझाव गरिएको Managed Compute विकल्प यो फैक्टरीको लागि resource-v1 अन्तबिन्दु होइन। उपलब्ध, उपयुक्त क्लाउड डिप्लॉयमेन्ट छान्नुहोस् वा Foundry Local प्रयोग गर्नुहोस्, र कार्यशाला अघि मोडेल क्षमताहरू पुन: प्रमाणित गर्नुहोस्।

## स्थानीय इन्फरेन्स सेटअप गर्नुहोस्

[Foundry Local CLI सन्दर्भ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) अनुसरण गर्नुहोस्। विन्डोजमा, `winget install Microsoft.FoundryLocal` सँग इन्स्टल गर्नुहोस्, त्यसपछि टर्मिनल पुन: खोल्नुहोस्। macOS Apple Silicon मा, `brew tap microsoft/foundrylocal` र त्यसपछि `brew install foundrylocal` प्रयोग गर्नुहोस्।

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

अर्कोतर्फ, `foundry run phi-4-mini` एक अन्तरक्रियात्मक च्याट डाउनलोड र सुरु गर्छ। हालको CLI ले सर्भर इन्फरेन्सका लागि `foundry model load` प्रयोग गर्छ; कुनै `foundry model run` आदेश छैन। सार्वजनिक API URL र पूर्ण लोड गरिएको मोडेल ID प्रतिलिपि गर्नुहोस्, कुनै पनि संस्करण उपसर्ग सहित, उपनामलाई OpenAI SDK मा नपठाउनुहोस्।

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

अन्तबिन्दु loopback HTTP हुनुपर्छ। स्थानीय अनुरोधहरूले डमी SDK कुञ्जी प्रयोग गर्छन् र कहिल्यै क्लाउड प्रमाणपत्र पठाउँदैनन् वा मौन रूपमा क्लाउडमा फर्कँदैनन्। स्थानीय मोडेल इन्फरेन्सका लागि Azure सदस्यता आवश्यक पर्दैन।

`/image` वा भिजन नोटबुकका लागि, पहिले `foundry model info qwen3.5-9b` जाँच गर्नुहोस्। यदि सूचीले भिजन समर्थन देखाउँछ र तपाईंको हार्डवेयरले लोड गर्न सक्छ भने, `foundry model load qwen3.5-9b` चलाउनुहोस् र `FOUNDRY_LOCAL_VISION_MODEL` लाई यसको पूर्ण लोड गरिएको ID मा सेट गर्नुहोस्। यो चर बिना, छवि अनुरोधहरू कन्फिगरेसन त्रुटिसँग असफल हुन्छन्। पाठ मात्र Phi मोडेल छवि बुझाइको विकल्प होइन।

### हार्डवेयर

समर्थित Windows x64/Arm64 वा macOS Apple Silicon उपकरण प्रयोग गर्नुहोस्। उपयुक्त CPU प्रकारले समर्पित GPU वा NPU आवश्यक पार्दैन; हेर्नुहोस् [Foundry Local पूर्व आवश्यकताहरू](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites)।

यस कार्यशालाका लागि, **16 GB सिस्टम RAM** र चयन गरिएको मोडेल र रनटाइमका लागि पर्याप्त खाली डिस्क योजना गर्नुहोस्। यो नमूना सिफारिस हो, निर्माता-प्रमाणित न्यूनतम होइन। जाँचिएको सूचीले लगभग 4.8 GB Phi-4-mini CPU डाउनलोड र लगभग 7 GB Qwen3.5-9B CUDA डाउनलोड बताउँछ। सानो पाठ मात्र स्टीम परीक्षणका लागि `qwen2.5-0.5b-instruct-generic-cpu:4` प्रकार लगभग 822 MB छ र GPU-ड्राइभर निर्भरता टार्छ; यो Phi वा तर्क-गुणस्तर समतुल्य होइन। डाउनलोड साइज पिक RAM वा VRAM होइन: सन्दर्भ लम्बाइ, छवि इनपुट र कार्यान्वयन प्रदायकले अतिरिक्त भार थप्छ। आधिकारिक पृष्ठहरूले सार्वभौमिक प्रति-मोडेल न्यूनतम निर्दिष्ट गर्दैनन्; `foundry model info <alias>` जाँच्नुहोस् र लक्ष्य हार्डवेयरमा लोड प्रमाणित गर्नुहोस्।

मान्यकरण मेसिनमा Qwen3.5-9B CUDA प्रकार लोड भयो तर इन्फरेन्स cuDNN Flash Attention त्रुटिसँग असफल भयो। सानो, लगभग 1 GB `qwen3.5-0.8b-generic-cpu:3` विकल्पले पाठ फर्कायो तर भनेको छ कि छवि प्रदान गरिएको छैन, जे भए पनि इनलाइन छवि डेटा र विस्तारको छवि-URL अनुरोध दुवै छन्। स्थापना गरिएको Foundry Local रनटाइममा कुनै पनि भिजन मार्ग पास भएन। लक्ष्य रनटाइममा स्थानीय छवि बुझाइ पुष्टि नभएसम्म भिजन वाकथ्रुका लागि प्रमाणित छवि-समर्थ क्लाउड डिप्लॉयमेन्ट प्रयोग गर्नुहोस्। सफल मोडेल लोड वा HTTP 200 प्रतिक्रिया छवि बुझाईको प्रमाण होइन।

## Python नोटबुकहरू चलाउनुहोस्

रेकिप्जिटोरी रुटबाट, Python 3.12 वा पछिको भर्चुअल वातावरण सिर्जना गरी पिन गरिएको इन्फरेन्स निर्भरताहरू इन्स्टल गर्नुहोस्:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

macOS वा Linux मा, `source .venv/bin/activate` सँग सक्रिय गर्नुहोस्। नोटबुक सर्भर सुरु गर्नु अघि प्रदायक चरहरू सेट गर्नुहोस्। यस चेकआउटबाट नोटबुक खोलेर यस वातावरणको कर्नेल छान्नुहोस्। प्रत्येक माइग्रेट गरिएको नोटबुकले यसको वर्तमान कार्य निर्देशिकाबाट [foundry_client.py](../../../code/foundry_client.py) पत्ता लगाउँछ, जुन चेकआउट भित्र हुनुपर्छ। कक्षहरू क्रमले चलाउनुहोस्। आवश्यक भएमा थप पिन गरिएको प्याकेज नोटबुकको सेटअप सेलले इन्स्टल गर्छ।

कोड चलाउनुअघि उत्पन्न भएको कोड समीक्षा गर्नुहोस्। विशेष गरी भिजन प्रदर्शनको `exec` सेल जाँच गर्नुहोस्। यो कोड चलाउँदा स्यान्डबक्सद्वारा अलग गरिएको हुँदैन।

रेकिप्जिटोरी रुटबाट अफलाइन फैक्टरी र RAG पुनरावृत्ति परीक्षणहरू चलाउनका लागि:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

यी परीक्षणहरूले क्लाउड इन्फरेन्स र खोजका लागि मोकहरू प्रयोग गर्छन्। तिनीहरूले प्रत्यक्ष डिप्लॉयमेन्ट वा सूची वाकथ्रुको विकल्प होइनन्।

## Codespaces र निरन्तर समाकरण

रेकिप्जिटोरी devcontainer ले Python प्रदान गर्छ, सबै विस्तार-विकास उपकरण होइन। TypeScript नमूनाका लागि, विकास वातावरणमा पहिले Node.js 22 LTS र Azure CLI इन्स्टल गर्नुहोस्। Codespaces भित्र `az login` सँग साइन इन गर्नुहोस्, र उही असंरक्षित अन्तबिन्दु र डिप्लॉयमेन्ट चरहरू कन्फिगर गर्नुहोस्। क्लाउड इन्फरेन्समा Azure शुल्क लाग्छ; Codespaces मा निःशुल्क मोडेल इन्फरेन्स हुँदैन।

Foundry Local त्यो मशीनमा चल्छ जहाँ विस्तार वा नोटबुक कर्नेल होस्ट गरिएको छ, तपाईंको ब्राउजर कम्प्युटरमा होइन। Codespace को `localhost` लाई तपाईंको ल्यापटपमा चलिरहेको मोडेलतर्फ नझिक्नुहोस्। उपकरण-मा पथका लागि समर्थित स्थानीय OS प्रयोग गर्नुहोस्।

कुनै नमूना कार्यप्रवाहमा मोडेल गोप्य कुञ्जी आवश्यक छैन। अप्रत्याशित क्लाउड परीक्षणका लागि उपयुक्त RBAC र वातावरण सँगसँगै संघीय कार्यभार पहिचान प्रयोग गर्नुहोस्; व्यक्तिगत पहुँच टोकन नछोप्नुहोस्। अफलाइन परीक्षणहरू बिलिङ योग्य प्रत्यक्ष परीक्षणबाट अलग राख्नुहोस्।

## अधिकारिक API सन्दर्भहरू

| वस्तु | सन्दर्भ जाँचिएको |
|---|---|
| OpenAI SDK माइग्रेशन, Python र JavaScript प्याकेजहरू | [माइग्रेशन गाइड](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| अन्तबिन्दु, संस्करण, टोकन दायरा र RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi डिप्लॉयमेन्ट नामहरू र स्रोत-v1 प्रयोग | [Azure CLI वा Bicep सँग मोडेल डिप्लॉय गर्नुहोस्](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| वर्तमान क्लाउड प्रस्ताव जीवनचक्र | [मोडेल अवकाश तालिका](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` र JavaScript क्लाइन्ट | [समर्थित भाषाहरू](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` स्थापना, मोडेल लोड, ID र स्थानीय API | [CLI सन्दर्भ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python क्लाइन्ट फैक्टरी र केन्द्रित परीक्षणहरू | [कार्यान्वयन](../../../code/foundry_client.py), [परीक्षणहरू](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->