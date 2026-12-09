# Microsoft Foundry और OpenAI SDK के साथ Phi क्विकस्टार्ट

Microsoft Foundry Models के साथ बुनियादी, कई चरणों वाले और स्ट्रीमिंग चैट अनुरोध भेजें। आप अपने डिवाइस पर Microsoft Foundry Local भी इस्तेमाल कर सकते हैं।

इन नमूनों में पहले GitHub Models का इस्तेमाल होता था, जिसे जुलाई 2026 में बंद कर दिया गया।

## प्रदाता सेट करें

पहले [साझा Foundry सेटअप](../../code/README-foundry.md) पूरा करें। उसमें Azure सब्सक्रिप्शन और प्रोजेक्ट की पूर्वापेक्षाएँ, डिप्लॉयमेंट, **Cognitive Services OpenAI User** RBAC, `az login`, स्थानीय इंस्टॉलेशन और हार्डवेयर शामिल हैं। उदाहरण शुरू करने से पहले प्रोसेस के परिवेश में `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` और डिप्लॉयमेंट के वैरिएबल सेट करें।

क्लाउड इन्फ़रेंस के लिए `/openai/v1/` संसाधन एंडपॉइंट इस्तेमाल करें। API का यह वर्शन URL का हिस्सा है, इसलिए तारीख वाला `api-version` क्वेरी पैरामीटर न जोड़ें। स्थानीय इन्फ़रेंस के लिए CLI से सार्वजनिक `/v1/` एंडपॉइंट और लोड किए गए मॉडल की पूरी ID कॉपी करें।

## Python

रिपॉज़िटरी की रूट डायरेक्टरी से तय वर्शन वाली डिपेंडेंसी इंस्टॉल करें और साझा हेल्पर को इंपोर्ट करने के लिए उपलब्ध कराएँ।

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

bash में `export PYTHONPATH="$PWD/code"` का इस्तेमाल करें। हर स्निपेट को `sample.py` के रूप में सेव करें और इसी टर्मिनल से `python sample.py` चलाएँ।

### बुनियादी अनुरोध भेजें

```python
from foundry_client import create_model_client

client, model = create_model_client()
response = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the capital of France?"},
    ],
    temperature=1.0,
    max_tokens=1000,
    top_p=1.0,
)
print(response.choices[0].message.content)
client.close()
```

### बातचीत जारी रखें

```python
from foundry_client import create_model_client

client, model = create_model_client()
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is the capital of France?"},
    {"role": "assistant", "content": "The capital of France is Paris."},
    {"role": "user", "content": "What about Spain?"},
]
response = client.chat.completions.create(model=model, messages=messages)
print(response.choices[0].message.content)
client.close()
```

### जवाब स्ट्रीम करें

```python
from foundry_client import create_model_client

client, model = create_model_client()
response = client.chat.completions.create(
    model=model,
    stream=True,
    messages=[{"role": "user", "content": "Give me 5 good reasons why I should exercise every day."}],
)
for update in response:
    if update.choices:
        print(update.choices[0].delta.content or "", end="")
client.close()
```

## JavaScript और TypeScript

उसी प्रदाता चयन और प्रमाणीकरण के लिए सत्यापित [TypeScript क्लाइंट फ़ैक्टरी](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) इस्तेमाल करें। [एक्सटेंशन फ़ोल्डर](../../../../code/09.UpdateSamples/Aug/vscode/phiext/) में नीचे दिया गया कमांड चलाएँ।

```powershell
npm ci
npm run compile-tests
```

इस JavaScript उदाहरण को उसी फ़ोल्डर में `sample.cjs` के रूप में सेव करें और जिस टर्मिनल में परिवेश वैरिएबल कॉन्फ़िगर किए थे, वहाँ से `node sample.cjs` चलाएँ।

```javascript
const { createModelClient } = require("./out/modelClient.js");

async function main() {
    const { client, model } = createModelClient();
    const messages = [
        { role: "system", content: "You are a helpful assistant." },
        { role: "user", content: "What is the capital of France?" },
    ];
    const response = await client.chat.completions.create({ model, messages });
    const answer = response.choices[0]?.message.content;
    if (!answer) {
        throw new Error("The model returned no answer.");
    }
    console.log(answer);

    messages.push({ role: "assistant", content: answer });
    messages.push({ role: "user", content: "What about Spain?" });
    const stream = await client.chat.completions.create({ model, messages, stream: true });
    for await (const chunk of stream) {
        process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
    }
}

main().catch(error => {
    console.error(error);
    process.exitCode = 1;
});
```

फ़ैक्टरी तय वर्शन वाले `openai` और `@azure/identity` पैकेज इस्तेमाल करती है। VS Code डीबगर के बाहर यह `.env` को अपने आप लोड नहीं करती। पूरा Copilot Chat पार्टिसिपेंट चलाने के लिए [एक्सटेंशन का README](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) देखें।

## REST

क्लाउड इन्फ़रेंस के लिए डिफ़ॉल्ट रूप से कम अवधि वाला Entra टोकन इस्तेमाल करें। Azure CLI इंस्टॉल करने और साइन इन करने के बाद bash में नीचे दिए गए कमांड चलाएँ।

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

कई चरणों वाली चैट के लिए उपयोगकर्ता और असिस्टेंट के संदेश उसी तरह भेजें जैसे Python उदाहरण में दिखाया गया है। स्ट्रीम करने के लिए JSON बॉडी में `"stream": true` जोड़ें और `curl --no-buffer` इस्तेमाल करें।

API कुंजी का विकल्प स्पष्ट रूप से चुनने पर bearer हेडर की जगह `-H "api-key: $FOUNDRY_API_KEY"` इस्तेमाल करें। टोकन प्रिंट न करें और शेल ट्रेसिंग चालू न करें। स्थानीय इन्फ़रेंस के लिए `FOUNDRY_LOCAL_ENDPOINT` और `FOUNDRY_LOCAL_MODEL` इस्तेमाल करें और प्रमाणीकरण हेडर हटा दें।

## ज़िम्मेदार इस्तेमाल और संदर्भ

मॉडल का आउटपुट गलत हो सकता है। जनरेट की गई सामग्री की समीक्षा करें और अपनी ज़रूरतों के अनुसार क्लाउड डिप्लॉयमेंट के कॉन्टेंट फ़िल्टर कॉन्फ़िगर करें।

- [मौजूदा OpenAI SDK माइग्रेशन के तरीके](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)।
- [एंडपॉइंट, वर्शन प्रबंधन, टोकन स्कोप और RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)।
- [Azure CLI का टोकन कमांड](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token)।
- [Foundry Local कमांड](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)।


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->