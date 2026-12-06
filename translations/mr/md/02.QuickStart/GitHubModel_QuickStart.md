# Microsoft Foundry आणि OpenAI SDK सह Phi जलद प्रारंभ

Microsoft Foundry मॉडेल्ससह मूलभूत, बहु-फेऱ्या आणि स्ट्रीमिंग चॅट विनंत्या करा, किंवा आपल्या डिव्हाइसवरील Microsoft Foundry Local वापरा.

हे नमुने पूर्वी GitHub मॉडेल्स वापरत होते, जे जुलै 2026 मध्ये बंद करण्यात आले.

## प्रदाता सेट करा

सर्वप्रथम [सामायिक Foundry सेटअप](../../code/README-foundry.md) पूर्ण करा. यात Azure सदस्यता आणि प्रकल्प पूर्तता, डिप्लॉयमेंट्स, **Cognitive Services OpenAI User** RBAC, `az login`, स्थानिक इंस्टॉलेशन आणि हार्डवेअर समाविष्ट आहे. उदाहरणे सुरू करण्यापूर्वी प्रक्रिया पर्यावरणात `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` आणि डिप्लॉयमेंट बदल सेट करा.

क्लाउड इन्फरन्ससाठी `/openai/v1/` संसाधन एन्डपॉईंट वापरा. या API आवृत्ती URL चा भाग आहे; तरीही `api-version` तारीख आधारित क्वेरी टोपण टाळा. स्थानिक इन्फरन्ससाठी, CLI मधून सार्वजनिक `/v1/` एन्डपॉईंट आणि पूर्ण लोड केलेले मॉडेल आयडी कॉपी करा.

## Python

रिपॉझिटरी रूटवरून, निर्धारित अवलंबन इन्स्टॉल करा आणि सामायिक सहाय्यक आयातयोग्य करा:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

bash मध्ये `export PYTHONPATH="$PWD/code"` वापरा. प्रत्येक स्निपेट `sample.py` म्हणून जतन करा आणि या टर्मिनलवरून `python sample.py` चालवा.

### मूलभूत विनंती करा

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

### संवाद चालू ठेवा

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

### प्रतिसाद स्ट्रीम करा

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

## JavaScript आणि TypeScript

त्या प्रदात्याच्या निवडीसाठी आणि प्रमाणीकरणासाठी तपासलेला [TypeScript क्लायंट फॅक्टरी](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) वापरा. [एक्सटेंशन फोल्डर](../../../../code/09.UpdateSamples/Aug/vscode/phiext/) मध्ये चालवा:

```powershell
npm ci
npm run compile-tests
```

या JavaScript उदाहरणाला त्या फोल्डरमध्ये `sample.cjs` म्हणून जतन करा आणि त्या पर्यावरणीय चल सेट केलेल्या टर्मिनलमधून `node sample.cjs` चालवा:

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

फॅक्टरी निर्धारित `openai` आणि `@azure/identity` पॅकेज वापरते. VS Code डिबगर बाहेर `.env` आपोआप लोड करत नाही. संपूर्ण Copilot Chat सहभागी चालवण्यासाठी [एक्सटेंशन README](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) पहा.

## REST

क्लाउड इन्फरन्ससाठी, डीफॉल्टने अल्पकालीन Entra टोकन वापरा. Azure CLI स्थापित आणि साइन इन केलेल्या bash मध्ये:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

बहु-फेऱ्यांच्या चॅटसाठी, संभाषणातील वापरकर्ता आणि सहाय्यक संदेश Python उदाहरणाप्रमाणे पाठवा. स्ट्रीमिंगसाठी JSON बॉडीमध्ये `"stream": true` जोडा आणि `curl --no-buffer` वापरा.

स्पष्टीकरणात्मक API-किचे पर्याय म्हणून, Bearer हेडरला `-H "api-key: $FOUNDRY_API_KEY"` ने बदला. टोकन्स छापू नका किंवा शेल ट्रेसिंग सक्षम करू नका. स्थानिक इन्फरन्ससाठी, `FOUNDRY_LOCAL_ENDPOINT` आणि `FOUNDRY_LOCAL_MODEL` वापरा आणि प्रमाणीकरण हेडर पूर्णपणे वगळा.

## जबाबदारीपूर्ण वापर आणि संदर्भ

मॉडेल आउटपुट चुकीचे असू शकते. तयार केलेली सामग्री तपासा आणि आपल्या गरजांसाठी क्लाउड डिप्लॉयमेंट्सच्या सामग्री फिल्टर्स कॉन्फिगर करा.

- [सध्याच्या OpenAI SDK स्थलांतर नमुने](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [एन्डपॉईंट, आवृत्तीकरण, टोकन स्कोप आणि RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Azure CLI टोकन आदेश](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Foundry Local आदेश](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->