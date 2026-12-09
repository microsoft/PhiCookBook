# Microsoft Foundry के साथ माइग्रेट किए गए Phi नमूने चलाएँ

ये नमूने डिफ़ॉल्ट रूप से Microsoft Foundry Models के साथ OpenAI SDK का इस्तेमाल करते हैं। आप अपने डिवाइस पर Microsoft Foundry Local का भी इस्तेमाल कर सकते हैं। इस नमूना संग्रह में पहले GitHub Models का इस्तेमाल होता था, जिसे जुलाई 2026 में बंद कर दिया गया।

## क्लाउड इन्फ़रेंस सेट करें

1. Azure सब्सक्रिप्शन का इस्तेमाल करके [Microsoft Foundry](https://ai.azure.com) में संसाधन और प्रोजेक्ट बनाएँ। चैट मॉडल डिप्लॉय करने के लिए [Foundry मॉडल डिप्लॉय करें](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) के निर्देशों का पालन करें। विज़न उदाहरणों के लिए ऐसा मॉडल भी डिप्लॉय करें जो इमेज इनपुट ले सके।
2. [v1 की पूर्वापेक्षाओं](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) में दिए गए निर्देशों के अनुसार, संसाधन व्यवस्थापक से कहें कि वह OpenAI v1 एंडपॉइंट वाले संसाधन पर आपकी पहचान को **Cognitive Services OpenAI User** प्रदान करे। संसाधन स्तर पर इन्फ़रेंस के लिए केवल प्रोजेक्ट की पहुँच पर्याप्त नहीं है।
3. [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) इंस्टॉल करें और `az login` से साइन इन करें। `az account set --subscription <subscription-id>` से वह सब्सक्रिप्शन चुनें जिसमें आपका संसाधन है।
4. डिप्लॉयमेंट के विवरण से संसाधन का OpenAI-संगत एंडपॉइंट कॉपी करें। `https://<resource>.openai.azure.com/openai/v1/` या `https://<resource>.services.ai.azure.com/openai/v1/` इस्तेमाल करें। प्रोजेक्ट URL या पुराने इन्फ़रेंस एंडपॉइंट का इस्तेमाल न करें।
5. जिस टर्मिनल से आप नोटबुक सर्वर या VS Code शुरू करेंगे, उसमें नीचे दिए गए वैरिएबल सेट करें। प्लेसहोल्डर की जगह अपने संसाधन और डिप्लॉयमेंट के नाम डालें।

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

bash में इन्हीं वैरिएबल के लिए `export NAME="value"` का इस्तेमाल करें। हेल्पर `DefaultAzureCredential` और `https://ai.azure.com/.default` के साथ ऐसा टोकन प्रदाता इस्तेमाल करते हैं जो टोकन रिफ़्रेश करता है। [v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) में वर्शन URL में ही शामिल है, इसलिए तारीख वाला `api-version` क्वेरी पैरामीटर ज़रूरी नहीं है।

अगर आपके परिवेश में कुंजी ज़रूरी है, तो `FOUNDRY_AUTH=api-key` को स्पष्ट रूप से सेट करें और प्रोसेस के परिवेश या सीक्रेट स्टोर से `FOUNDRY_API_KEY` दें। कुंजी मौजूद होने पर भी उसे Entra ID से अपने आप प्राथमिकता नहीं मिलती। कुंजियाँ VS Code की सेटिंग, नोटबुक, आउटपुट सेल या स्रोत नियंत्रण में न रखें। [परिवेश टेम्पलेट](../../../code/.env.sample) में सिर्फ़ प्लेसहोल्डर हैं। Python प्रोसेस के वैरिएबल पढ़ता है। वह `.env` फ़ाइलें अपने आप नहीं पढ़ता।

## समकक्ष मॉडल चुनें

डिप्लॉयमेंट का नाम आप तय करते हैं। यह कैटलॉग ID से अलग होता है। उपलब्धता और डिप्लॉयमेंट के प्रकार क्षेत्र के अनुसार बदलते हैं। नमूना चलाने से पहले पुष्टि करें कि चुने गए डिप्लॉयमेंट पर v1 Chat Completions API उपलब्ध है।

| पहले इस्तेमाल किया गया मॉडल | कॉन्फ़िगर किया जाने वाला क्लाउड डिप्लॉयमेंट | स्थानीय विकल्प |
|---|---|---|
| `Phi-3.5-mini-instruct` | `Phi-4-mini-instruct` का डिप्लॉयमेंट या कोई समर्थित समकक्ष टेक्स्ट चैट मॉडल | `phi-4-mini` उपनाम |
| `Phi-3.5-vision-instruct` | `Phi-4-multimodal-instruct` का डिप्लॉयमेंट या कोई समर्थित समकक्ष मॉडल जो इमेज इनपुट ले सके | स्पष्ट रूप से कॉन्फ़िगर किया गया विज़न मॉडल, जैसे `qwen3.5-9b` अगर कैटलॉग में उसके लिए विज़न समर्थन दिया गया हो |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | संबंधित रीजनिंग मॉडल का डिप्लॉयमेंट | कैटलॉग में उपलब्ध रीजनिंग मॉडल। `phi-4-mini` केवल निर्देशों का पालन करने वाला बेसलाइन मॉडल है, इसलिए यह रीजनिंग मॉडल का समकक्ष विकल्प नहीं है। |

[Microsoft मॉडल कैटलॉग](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) में Phi के समर्थित इनपुट दिए गए हैं। केवल टेक्स्ट वाले मॉडल विज़न मॉडल की जगह नहीं ले सकते। Copilot नमूने में फ़ंक्शन कॉलिंग टूल नहीं हैं। `/gen` और `/image` चैट अनुरोध भेजते हैं, जबकि `/help` VS Code Copilot का भाषा मॉडल API इस्तेमाल करता रहता है।

> [!IMPORTANT]
> वर्कशॉप के लिए संसाधन तैयार करने से पहले [मॉडल बंद करने की समय-सारणी](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) देखें। 4 दिसंबर 2026 को की गई जाँच के अनुसार, सूची में दी गई Phi-4 क्लाउड पेशकशें 17 जनवरी 2027 को बंद होने वाली हैं। यहाँ दिए गए समकक्ष विकल्प मौजूदा क्षमताओं पर आधारित हैं। इनके हमेशा उपलब्ध रहने की गारंटी नहीं है। सुझाया गया Managed Compute इस फ़ैक्टरी में संसाधन स्तर के v1 एंडपॉइंट की सीधे जगह नहीं ले सकता। उपलब्ध और संगत क्लाउड डिप्लॉयमेंट चुनें या Foundry Local इस्तेमाल करें। वर्कशॉप से पहले मॉडल की क्षमताओं की फिर से पुष्टि करें।

## स्थानीय इन्फ़रेंस सेट करें

[Foundry Local CLI संदर्भ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) के निर्देशों का पालन करें। Windows पर `winget install Microsoft.FoundryLocal` से इंस्टॉल करें, फिर टर्मिनल दोबारा खोलें। Apple Silicon वाले macOS पर पहले `brew tap microsoft/foundrylocal` और फिर `brew install foundrylocal` इस्तेमाल करें।

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

वैकल्पिक रूप से, `foundry run phi-4-mini` मॉडल डाउनलोड करके इंटरैक्टिव चैट शुरू करता है। मौजूदा CLI में सर्वर इन्फ़रेंस के लिए `foundry model load` इस्तेमाल होता है। `foundry model run` कमांड उपलब्ध नहीं है। OpenAI SDK को उपनाम देने की जगह, सार्वजनिक API URL और लोड किए गए मॉडल की पूरी ID कॉपी करें। ID में वर्शन का प्रत्यय भी शामिल करें।

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

एंडपॉइंट को लूपबैक HTTP इस्तेमाल करना चाहिए। स्थानीय अनुरोधों में डमी SDK कुंजी इस्तेमाल होती है। ये अनुरोध क्लाउड क्रेडेंशियल नहीं भेजते और बिना बताए क्लाउड पर स्विच नहीं करते। स्थानीय मॉडल इन्फ़रेंस के लिए Azure सब्सक्रिप्शन की ज़रूरत नहीं है।

`/image` या विज़न नोटबुक के लिए, पहले `foundry model info qwen3.5-9b` देखें। अगर कैटलॉग में विज़न समर्थन दिया गया है और आपका हार्डवेयर मॉडल को लोड कर सकता है, तो `foundry model load qwen3.5-9b` चलाएँ और `FOUNDRY_LOCAL_VISION_MODEL` को लोड किए गए मॉडल की पूरी ID पर सेट करें। इस वैरिएबल के बिना इमेज अनुरोध कॉन्फ़िगरेशन त्रुटि के साथ विफल होते हैं। केवल टेक्स्ट वाला Phi मॉडल इमेज समझने वाले मॉडल की जगह नहीं ले सकता।

### हार्डवेयर

समर्थित Windows x64 या Arm64 डिवाइस या Apple Silicon वाला macOS डिवाइस इस्तेमाल करें। संगत CPU वेरिएंट के लिए अलग GPU या NPU की ज़रूरत नहीं है। [Foundry Local की पूर्वापेक्षाएँ](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites) देखें।

इस वर्कशॉप के लिए **16 GB सिस्टम RAM** और चुने गए मॉडल और रनटाइम के लिए पर्याप्त खाली डिस्क स्पेस रखें। यह नमूने के लिए सुझाई गई क्षमता है। निर्माता ने इसे न्यूनतम आवश्यकता के तौर पर प्रमाणित नहीं किया है। जाँचे गए कैटलॉग में Phi-4-mini के CPU डाउनलोड का आकार करीब 4.8 GB और Qwen3.5-9B के CUDA डाउनलोड का आकार करीब 7 GB है। केवल टेक्स्ट की छोटी शुरुआती जाँच के लिए करीब 822 MB के `qwen2.5-0.5b-instruct-generic-cpu:4` वेरिएंट का इस्तेमाल कर सकते हैं, जिसे GPU ड्राइवर की ज़रूरत नहीं है। यह Phi का समकक्ष मॉडल नहीं है और न ही उसी स्तर की रीजनिंग देता है। डाउनलोड का आकार RAM या VRAM के अधिकतम इस्तेमाल से अलग है। कॉन्टेक्स्ट की लंबाई, इमेज इनपुट और एक्ज़ीक्यूशन प्रदाता के कारण अतिरिक्त मेमोरी लगती है। आधिकारिक पेज मॉडल के लिए ऐसी कोई न्यूनतम आवश्यकता नहीं बताते जो हर परिवेश पर लागू हो। `foundry model info <alias>` देखें और पुष्टि करें कि मॉडल लक्षित हार्डवेयर पर लोड होता है।

सत्यापन मशीन पर Qwen3.5-9B का CUDA वेरिएंट लोड हुआ, लेकिन cuDNN Flash Attention त्रुटि के कारण इन्फ़रेंस विफल रहा। करीब 1 GB के छोटे `qwen3.5-0.8b-generic-cpu:3` विकल्प ने टेक्स्ट लौटाया, लेकिन बताया कि उसे कोई इमेज नहीं दी गई थी। इनलाइन इमेज डेटा भेजने और एक्सटेंशन से इमेज URL वाला अनुरोध भेजने पर एक ही परिणाम मिला। इंस्टॉल किए गए Foundry Local रनटाइम पर विज़न के दोनों तरीके सत्यापन में विफल रहे। जब तक आप लक्षित रनटाइम पर स्थानीय इमेज समझ की पुष्टि नहीं कर लेते, विज़न अभ्यास के लिए इमेज इनपुट समर्थित और सत्यापित क्लाउड डिप्लॉयमेंट इस्तेमाल करें। मॉडल लोड हो जाना या HTTP 200 जवाब मिलना इस बात का प्रमाण नहीं है कि मॉडल ने इमेज समझी।

## Python नोटबुक चलाएँ

रिपॉज़िटरी की रूट डायरेक्टरी से Python 3.12 या उसके बाद के वर्शन का वर्चुअल परिवेश बनाएँ, फिर इन्फ़रेंस के लिए तय वर्शन वाली डिपेंडेंसी इंस्टॉल करें।

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

macOS या Linux पर `source .venv/bin/activate` से परिवेश सक्रिय करें। नोटबुक सर्वर शुरू करने से पहले प्रदाता के वैरिएबल सेट करें। इस चेकआउट से नोटबुक खोलें और इसी परिवेश का कर्नेल चुनें। हर माइग्रेट की गई नोटबुक अपनी मौजूदा वर्किंग डायरेक्टरी से [foundry_client.py](../../../code/foundry_client.py) खोजती है। यह डायरेक्टरी चेकआउट के भीतर होनी चाहिए। सेल क्रम से चलाएँ। ज़रूरत पड़ने पर नोटबुक का सेटअप सेल तय वर्शन वाले अतिरिक्त पैकेज इंस्टॉल करता है।

जनरेट किए गए कोड को चलाने से पहले उसकी समीक्षा करें, ख़ास तौर पर विज़न डेमो के `exec` सेल की। यह सेल सैंडबॉक्स में नहीं चलता।

रिपॉज़िटरी की रूट डायरेक्टरी से फ़ैक्टरी और RAG की ऑफ़लाइन रिग्रेशन जाँच इन कमांड से चलाएँ।

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

इन जाँचों में क्लाउड इन्फ़रेंस और खोज के लिए मॉक इस्तेमाल होते हैं। वास्तविक डिप्लॉयमेंट या इंडेक्स के साथ अभ्यास अलग से करना होगा।

## Codespaces और सतत इंटीग्रेशन

रिपॉज़िटरी के devcontainer में Python है, लेकिन एक्सटेंशन विकसित करने के सभी टूल उपलब्ध नहीं हैं। TypeScript नमूने के लिए पहले डेवलपमेंट परिवेश में Node.js 22 LTS और Azure CLI इंस्टॉल करें। Codespaces के भीतर `az login` से साइन इन करें और एंडपॉइंट और डिप्लॉयमेंट वाले वही वैरिएबल कॉन्फ़िगर करें जिनमें सीक्रेट शामिल नहीं हैं। क्लाउड इन्फ़रेंस पर Azure शुल्क लगता है। Codespaces मुफ़्त मॉडल इन्फ़रेंस उपलब्ध नहीं कराता।

Foundry Local उस मशीन पर चलता है जो एक्सटेंशन या नोटबुक कर्नेल को होस्ट करती है। यह ब्राउज़र वाले कंप्यूटर पर नहीं चलता। Codespace के `localhost` को अपने लैपटॉप पर चल रहे मॉडल पर सेट न करें। डिवाइस पर इन्फ़रेंस के लिए समर्थित स्थानीय ऑपरेटिंग सिस्टम इस्तेमाल करें।

किसी भी नमूना वर्कफ़्लो के लिए मॉडल सीक्रेट की ज़रूरत नहीं होती। बिना मानवीय हस्तक्षेप वाले क्लाउड परीक्षणों के लिए उपयुक्त RBAC और परिवेश कॉन्फ़िगरेशन के साथ फ़ेडरेटेड वर्कलोड पहचान इस्तेमाल करें। व्यक्तिगत एक्सेस टोकन न जोड़ें। ऑफ़लाइन परीक्षणों को उन लाइव परीक्षणों से अलग रखें जिन्हें आप अपनी सहमति से चलाते हैं और जिन पर शुल्क लगता है।

## आधिकारिक API संदर्भ

| विषय | जाँचा गया संदर्भ |
|---|---|
| OpenAI SDK माइग्रेशन, Python और JavaScript पैकेज | [माइग्रेशन गाइड](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| एंडपॉइंट, वर्शन प्रबंधन, टोकन स्कोप और RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi डिप्लॉयमेंट के नाम और संसाधन स्तर के v1 API का इस्तेमाल | [Azure CLI या Bicep से मॉडल डिप्लॉय करें](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| मौजूदा क्लाउड पेशकश का जीवनचक्र | [मॉडल बंद करने की समय-सारणी](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` और JavaScript क्लाइंट | [समर्थित भाषाएँ](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` इंस्टॉलेशन, मॉडल लोड करना, ID और स्थानीय API | [CLI संदर्भ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python क्लाइंट फ़ैक्टरी और उससे संबंधित जाँच | [कार्यान्वयन](../../../code/foundry_client.py), [परीक्षण](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->