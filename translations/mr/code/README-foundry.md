# Microsoft Foundry सह स्थलांतरित Phi नमुने चालवा

हे नमुने डीफॉल्टनुसार Microsoft Foundry मॉडेलसह किंवा तुमच्या उपकरणावर Microsoft Foundry Local सह OpenAI SDK वापरतात. हा नमुना संग्रह यापूर्वी GitHub मॉडेल वापरायचा, जो जुलै 2026 मध्ये बंद करण्यात आला होता.

## क्लाउड अनुमान सेट करा

1. Azure सदस्यता वापरा आणि [Microsoft Foundry](https://ai.azure.com) मध्ये एक स्रोत आणि प्रकल्प तयार करा. चॅट मॉडेल तैनात करण्यासाठी [Foundry मॉडेल तैनात करा](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) चे अनुसरण करा. व्हिजन उदाहरणांसाठी प्रतिमा-क्षमता असलेले मॉडेल देखील तैनात करा.
2. OpenAI v1 एंडपॉइंटसाठी स्रोतावर तुमच्या ओळखीला **Cognitive Services OpenAI User** परवानगी देण्यासाठी तुमच्या स्रोत प्रशासकाशी बोला, जसे की [v1 पूर्वशर्ती](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) मध्ये वर्णन केले आहे. प्रकल्प प्रवेश फक्त स्रोत-स्तरीय अनुमानासाठी पुरेसा नाही.
3. [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) स्थापित करा आणि `az login` सह साइन इन करा. तुमच्या स्रोताचा समावेश असलेल्या सदस्यतेची निवड करण्यासाठी `az account set --subscription <subscription-id>` वापरा.
4. तैनाती तपशीलांमधून स्रोताचा OpenAI-योग्य एंडपॉइंट कॉपी करा. `https://<resource>.openai.azure.com/openai/v1/` किंवा `https://<resource>.services.ai.azure.com/openai/v1/` वापरा, प्रकल्प URL किंवा जुनाट अनुमान एंडपॉइंट वापरू नका.
5. ज्या टर्मिनलवर तुमची नोटबुक सर्वर किंवा VS Code सुरू होईल, त्यामध्ये खालील चल सेट करा. प्लेसहोल्डर तुमच्या स्रोत आणि तैनाती नावांनी बदला.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

bash मध्ये त्याच चलांसाठी `export NAME="value"` वापरा. साहाय्यक `DefaultAzureCredential` आणि `https://ai.azure.com/.default` सह रिफ्रेश टोकन प्रदाता वापरतात. [v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) मध्ये URL मध्ये त्याचा आवृत्ती समाविष्ट आहे: तारखेचा `api-version` क्वेरी पॅरामीटर आवश्यक नाही.

जर तुमच्या पर्यावरणात की आवश्यक असेल तर स्पष्टपणे `FOUNDRY_AUTH=api-key` सेट करा आणि प्रक्रिया पर्यावरण किंवा सिक्रेट स्टोरद्वारे `FOUNDRY_API_KEY` पुरवा. उपलब्ध की कधीही आपोआप Entra ID ओलांडत नाही. VS Code सेटिंग्ज, नोटबुक, आउटपुट सेल किंवा स्त्रोत नियंत्रणात की ठेऊ नका. [पर्यावरण टेम्पलेट](../../../code/.env.sample) फक्त प्लेसहोल्डर्स ठेवते; Python प्रक्रिया चल वाचते, `.env` फाइल्स आपोआप वाचत नाही.

## तुल्य मॉडेल निवडा

तैनाती नावे तुम्ही निवडता, सूची ID नाहीत. उपलब्धता आणि तैनाती प्रकार क्षेत्रानुसार वेगवेगळे असतात; नमुना चालवण्यापूर्वी निवडलेल्या तैनातीमध्ये v1 चॅट पूर्णता API उपलब्ध आहे का ते तपासा.

| मागील मॉडेल | रचनेसाठी क्लाउड तैनाती | स्थानिक पर्याय |
|---|---|---|
| `Phi-3.5-mini-instruct` | `Phi-4-mini-instruct` चा तैनात किंवा समर्थित मजकूर चॅट तुल्य | `phi-4-mini` उपनाम |
| `Phi-3.5-vision-instruct` | `Phi-4-multimodal-instruct` चा तैनात किंवा समर्थित प्रतिमा-इनपुट तुल्य | स्पष्टपणे संरचित व्हिजन मॉडेल, उदा. व्हिजन समर्थनासह सूचीबद्ध `qwen3.5-9b` |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | संबंधित reasoning मॉडेल चा तैनात | सूचीबद्ध reasoning मॉडेल; `phi-4-mini` फक्त एक निर्देशित बेसलाइन आहे, reasoning तुल्य बदल नाही |

[Microsoft मॉडेल सूची](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) Phi इनपुट क्षमतांची नोंद करते. केवळ मजकूर मॉडेल्स व्हिजन मॉडेल्स ची जागा घेऊ शकत नाहीत. Copilot नमुन्यामध्ये फंक्शन कॉलिंग टूल नाहीत: `/gen` आणि `/image` चॅट विनंत्या पाठवतात, तर `/help` अद्याप VS Code Copilot भाषा-मॉडेल API वापरते.

> [!IMPORTANT]
> कार्यशाळा आयोजित करण्यापूर्वी [मॉडेल निवृत्ती वेळापत्रक](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) तपासा. 4 डिसेंबर 2026 रोजी तपासल्याप्रमाणे, दिलेल्या Phi-4 क्लाउड ऑफर 17 जानेवारी 2027 रोजी निवृत्त होण्याच्या वेळापत्रकावर आहेत. हे मॅपिंग सध्याची क्षमता दर्शवते, अनिश्चित उपलब्धता नव्हे. सुचवलेल्या Managed Compute बदल्याला factory साठी drop-in resource-v1 एंडपॉइंट नाही. उपलब्ध, सुसंगत क्लाउड तैनाती निवडा किंवा Foundry Local वापरा आणि कार्यशाळेपूर्वी मॉडेल क्षमतांची पुनःतपासणी करा.

## स्थानिक अनुमान सेट करा

[Foundry Local CLI संदर्भ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) चे अनुसरण करा. Windows वर `winget install Microsoft.FoundryLocal` सह स्थापित करा, नंतर टर्मिनल पुन्हा उघडा. macOS Apple Silicon वर `brew tap microsoft/foundrylocal` नंतर `brew install foundrylocal` वापरा.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

पर्यायी, `foundry run phi-4-mini` इंटरएक्टिव्ह चॅट डाउनलोड आणि सुरू करतो. वर्तमान CLI मध्ये सर्व्हर अनुमानासाठी `foundry model load` वापरले आहे; `foundry model run` आदेश नाही. सार्वजनिक API URL आणि पूर्ण लोड केलेली मॉडेल ID, कोणताही आवृत्ती उपसर्गसह, कॉपी करा, उपनाम OpenAI SDK ला देऊ नका.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

एंडपॉइंट लूपबॅक HTTP असणे आवश्यक आहे. स्थानिक विनंत्यांसाठी डमी SDK की वापरली जाते, क्लाउड क्रेडेन्शियल्स कधीही पाठविले जात नाहीत किंवा शांतपणे क्लाउडकडे परत जात नाही. स्थानिक मॉडेल अनुमानासाठी Azure सदस्यता आवश्यक नाही.

`/image` किंवा व्हिजन नोटबुकसाठी, प्रथम `foundry model info qwen3.5-9b` तपासा. जर सूची व्हिजन समर्थन दर्शवते आणि तुमच्या हार्डवेअरला ते लोड करता येते, तर `foundry model load qwen3.5-9b` चालवा आणि `FOUNDRY_LOCAL_VISION_MODEL` त्याच्या पूर्ण लोड आयडी वर सेट करा. या चलाशिवाय, प्रतिमा विनंत्या कॉन्फिगरेशन त्रुटीने अपयशी होतात. केवळ मजकूर Phi मॉडेल प्रतिमा समजुतीसाठी पर्याय नाही.

### हार्डवेअर

समर्थित Windows x64/Arm64 किंवा macOS Apple Silicon उपकरण वापरा. जुळणारी CPU प्रकारासाठी समर्पित GPU किंवा NPU आवश्यक नाही; पहा [Foundry Local पूर्वशर्ती](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

या कार्यशाळेसाठी, **16 GB सिस्टम RAM** आणि निवडलेल्या मॉडेल व रनटाइमसाठी पुरेशी रिकामी डिस्क जागा याची योजना करा. ही एक नमुना शिफारस आहे, उत्पादक प्रमाणित किमान नाही. तपासलेल्या सूचीमध्ये Phi-4-mini CPU डाउनलोड सुमारे 4.8 GB आणि Qwen3.5-9B CUDA डाउनलोड सुमारे 7 GB आहे. लहान मजकूर-फक्त स्मोक टेस्टसाठी `qwen2.5-0.5b-instruct-generic-cpu:4` पर्याय सुमारे 822 MB आहे आणि GPU-ड्रायव्हर अवलंबित्व टाळतो; तो Phi किंवा reasoning-गुणवत्तेचा तुल्य नाही. डाउनलोड आकार चरम RAM किंवा VRAM नाही: संदर्भ लांबी, प्रतिमा इनपुट्स आणि अंमलबजावणी प्रदाता यामुळे ओव्हरहेड वाढतो. अधिकारिक पृष्ठे सार्वत्रिक प्रति मॉडेल किमान निर्दिष्ट करत नाहीत; `foundry model info <alias>` तपासा आणि लक्षित हार्डवेअरवर लोड सत्यापित करा.

वैलिडेशन मशीनवर Qwen3.5-9B CUDA पर्याय लोड झाला पण cuDNN Flash Attention त्रुटीसह अनुमान अयशस्वी झाले. एक लहान सुमारे 1 GB `qwen3.5-0.8b-generic-cpu:3` पर्याय मजकूर परतविला पण म्हणाला की प्रतिमा पुरवली गेली नाही, दोन्ही इनलाइन प्रतिमा डेटा आणि विस्ताराच्या प्रतिमा-URL विनंतीसह. इतर व्हिजन मार्ग स्थापित Foundry Local रनटाइमवर पास झाले नाहीत. तुम्ही लक्षित रनटाइमवर स्थानिक प्रतिमा समजून घेतल्याची पुष्टी होईपर्यंत व्हिजन वॉकथ्रूसाठी योग्य प्रतिमा-क्षम क्लाउड तैनाती वापरा. यशस्वी मॉडेल लोड किंवा HTTP 200 प्रतिसाद प्रतिमा समजुतीसाठी पुरावा नाही.

## Python नोटबुक चालवा

रिपॉझिटरी मूळातून, Python 3.12 किंवा त्यानंतरचे वर्चुअल वातावरण तयार करा, नंतर निश्चित केलेले अनुमान अवलंबित स्थापित करा:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

macOS किंवा Linux वर, `source .venv/bin/activate` सह सक्रिय करा. नोटबुक सर्व्हर सुरू करण्यापूर्वी प्रदाता चल सेट करा. या चेकआउटमधून नोटबुक उघडा आणि या वातावरणाचा कर्नेल निवडा. प्रत्येक स्थलांतरित नोटबुक सध्याच्या कार्य निर्देशिका पासून [foundry_client.py](../../../code/foundry_client.py) शोधतो, जी चेकआउटमध्ये असणे आवश्यक आहे. क्रमाने सेल चालवा. अतिरिक्त निश्चित पॅकेजेस नोटबुकच्या सेटअप सेलद्वारे आवश्यकतेनुसार स्थापित होतात.

कोड चालवण्यापूर्वी तयार झालेला कोड तपासा. विशेषतः व्हिजन प्रात्यक्षिकातील `exec` सेल तपासा. हा कोड चालवण्यासाठी विलग सँडबॉक्स वातावरण वापरले जात नाही.

रिपॉझिटरी मूळातून ऑफलाइन फॅक्टरी आणि RAG प्रतिगमन तपासणीसाठी:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

हे तपासण्या क्लाउड अनुमान आणि शोधासाठी मॉक वापरतात. त्या थेट तैनाती किंवा निर्देशांनुसार पर्याय नाहीत.

## कोडस्पेसेस आणि सतत समाकलन

रिपॉझिटरी देवकंटेनर Python देते, सर्व विस्तार-विकास साधने नाहीत. TypeScript नमुन्यासाठी प्रथम Node.js 22 LTS आणि Azure CLI विकास वातावरणात स्थापित करा. Codespaces अंतर्गत `az login` सह साइन इन करा आणि समान गैर-माहितगृह एंडपॉइंट आणि तैनाती चल कॉन्फिगर करा. क्लाउड अनुमानावर Azure शुल्क आकारले जातात; Codespaces मोफत मॉडेल अनुमान देत नाही.

Foundry Local हा विस्तार किंवा नोटबुक कर्नेल होस्ट करणाऱ्या मशीनवर चालतो, तुमच्या ब्राउझरच्या संगणकावर नाही. तुमच्या लॅपटॉपवर चालणाऱ्या मॉडेलकडे Codespace चा `localhost` निर्देशित करू नका. ऑन-डिव्हाइस मार्गासाठी समर्थित स्थानिक OS वापरा.

कोणीही नमुना कार्यप्रवाह मॉडेल गुपित आवश्यक नाही. अनुल्लेख क्लाउड चाचण्या करायला योग्य RBAC आणि पर्यावरण कॉन्फिगरेशनसह फेडरेटेड वर्कलोड ओळख वापरा; वैयक्तिक प्रवेश टोकन वापरू नका. ऑफलाइन चाचण्या आणि बिल्लेबल लाइव्ह चाचण्या वेगळ्या ठेवा.

## अधिकृत API संदर्भ

| आयटम | संदर्भ तपासला |
|---|---|
| OpenAI SDK स्थलांतर, Python आणि JavaScript पॅकेजेस | [स्थलांतर मार्गदर्शक](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| एंडपॉइंट, आवृत्ती, टोकन व्याप्ती आणि RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi तैनाती नावे आणि स्रोत-v1 वापर | [Azure CLI किंवा Bicep सह मॉडेल तैनात करा](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| सध्याचा क्लाउड ऑफर जीवनचक्र | [मॉडेल निवृत्ती वेळापत्रक](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` आणि JavaScript क्लायंट | [समर्थित भाषा](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` स्थापित करणे, मॉडेल लोड करणे, आयडी आणि स्थानिक API | [CLI संदर्भ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python क्लायंट फॅक्टरी आणि लक्ष केंद्रीत तपासणी | [अमलबजावणी](../../../code/foundry_client.py), [चाचण्या](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->