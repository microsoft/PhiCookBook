# Microsoft Foundry र OpenAI SDK सँग Phi छिटो सुरुवात

Microsoft Foundry मोडेलहरूसँग आधारभूत, बहु-पटक र स्ट्रिमिङ च्याट अनुरोधहरू बनाउनुहोस्, वा तपाईंको उपकरणमा Microsoft Foundry Local प्रयोग गर्नुहोस्।

यी नमूनाहरू पहिले GitHub मोडेलहरू प्रयोग गर्थे, जुन जुलाई २०२६ मा बन्द गरियो।

## प्रदायक सेट अप गर्नुहोस्

पहिले [सेयर गरिएको Foundry सेटअप](../../code/README-foundry.md) पूरा गर्नुहोस्। यसले Azure सदस्यता र परियोजना पूर्वआवश्यकताहरू, परिनियोजनहरू, **Cognitive Services OpenAI User** RBAC, `az login`, स्थानीय स्थापना र हार्डवेयर समेट्छ। उदाहरणहरू सुरु गर्नुभन्दा पहिले प्रक्रिया वातावरणमा `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` र परिनियोजन भेरिएबलहरू सेट गर्नुहोस्।

क्लाउड अनुमा लागि `/openai/v1/` स्रोत अन्त बिन्दु प्रयोग गर्नुहोस्। यो API संस्करण URL को हिस्सा हो; मिति भएको `api-version` क्वेरी प्यारामिटर थप्नुहोस्ैन। स्थानीय अनुमा लागि, CLI बाट सार्वजनिक `/v1/` अन्त बिन्दु र पूर्ण लोड गरिएको मोडेल ID कपी गर्नुहोस्।

## Python

भण्डार मूल बाट, निश्चित निर्भरता स्थापना गर्नुहोस् र साझेदार सहयोगी आयात योग्य बनाउनुहोस्:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

bash मा, `export PYTHONPATH="$PWD/code"` प्रयोग गर्नुहोस्। प्रत्येक स्निपेटलाई `sample.py` को रूपमा बचत गर्नुहोस् र यस टर्मिनलबाट `python sample.py` चलाउनुहोस्।

### एक आधारभूत अनुरोध गर्नुहोस्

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

### वार्ता जारी राख्नुहोस्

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

### प्रतिक्रिया स्ट्रिम गर्नुहोस्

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

## JavaScript र TypeScript

त्यहि प्रदायक चयन र प्रमाणीकरणको लागि परीक्षण गरिएको [TypeScript क्लाइन्ट फैक्ट्री](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) प्रयोग गर्नुहोस्। [एक्सटेन्सन फोल्डर](../../../../code/09.UpdateSamples/Aug/vscode/phiext/) मा, चलाउनुहोस्:

```powershell
npm ci
npm run compile-tests
```

यो JavaScript उदाहरणलाई उक्त फोल्डरमा `sample.cjs` को रूपमा बचत गर्नुहोस् र वातावरण भेरिएबलहरू कन्फिगर गरेको टर्मिनलबाट `node sample.cjs` चलाउनुहोस्:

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

फैक्ट्रीले निश्चित गरिएको `openai` र `@azure/identity` प्याकेजहरू प्रयोग गर्दछ। VS Code डिबगर बाहिर `.env` स्वचालित रूपमा लोड गर्दैन। पूर्ण Copilot Chat सहभागी चलाउन [एक्सटेन्सन README](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) हेर्नुहोस्।

## REST

क्लाउड अनुमा लागि, डिफल्ट रूपमा छोटो अवधिको Entra टोकन प्रयोग गर्नुहोस्। Azure CLI इन्स्टल गरेर साइन इन गरिएको bash मा:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

बहु-पटक च्याटका लागि, Python उदाहरणमा देखाइएझैं वार्ताको प्रयोगकर्ता र सहायक सन्देशहरू पठाउनुहोस्। स्ट्रिम गर्न JSON बडीमा `"stream": true` थप्नुहोस् र `curl --no-buffer` प्रयोग गर्नुहोस्।

स्पष्ट API-कुंजी फलब्याकको लागि, बेयरर हेडरलाई `-H "api-key: $FOUNDRY_API_KEY"` सँग प्रतिस्थापन गर्नुहोस्। टोकनहरू प्रिन्ट नगर्नुहोस् वा शेल ट्रेसिङ सक्षम नगर्नुहोस्। स्थानीय अनुमा लागि, `FOUNDRY_LOCAL_ENDPOINT` र `FOUNDRY_LOCAL_MODEL` प्रयोग गर्नुहोस् र प्रमाणीकरण हेडर पूर्ण रूपमा छोड्नुहोस्।

## उत्तरदायी प्रयोग र सन्दर्भहरू

मोडेलको आउटपुट गलत हुन सक्छ। उत्पादन गरिएको सामग्री समीक्षा गर्नुहोस् र तपाईंका आवश्यकताहरू अनुसार क्लाउड परिनियोजनको सामग्री फिल्टरहरू कन्फिगर गर्नुहोस्।

- [हालको OpenAI SDK माइग्रेशन ढाँचाहरू](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)।
- [एन्डपोइन्ट, संस्करण, टोकन दायरा र RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)।
- [Azure CLI टोकन कमान्ड](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token)।
- [Foundry Local कमान्डहरू](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)।


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->