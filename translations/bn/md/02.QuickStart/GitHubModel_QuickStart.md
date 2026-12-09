# মাইক্রোসফট Foundry এবং OpenAI SDK সহ Phi দ্রুত শুরুপর্ব

মাইক্রোসফট Foundry মডেল দিয়ে মৌলিক, বহু-বার্তা এবং স্ট্রিমিং চ্যাট অনুরোধ করুন, অথবা আপনার ডিভাইসে মাইক্রোসফট Foundry স্থানীয় ব্যবহার করুন।

এই নমুনাগুলো পূর্বে GitHub মডেল ব্যবহার করত, যা জুলাই 2026 এ বন্ধ হয়ে গেছে।

## প্রোভাইডার সেট আপ করুন

প্রথমে [শেয়ার করা Foundry সেটআপ](../../code/README-foundry.md) সম্পন্ন করুন। এতে Azure সাবস্ক্রিপশন এবং প্রকল্পের পূর্বশর্ত, ডিপ্লয়মেন্ট, **Cognitive Services OpenAI User** RBAC, `az login`, স্থানীয় ইনস্টলেশন এবং হার্ডওয়্যার অন্তর্ভুক্ত। উদাহরণ শুরু করার আগে প্রসেস পরিবেশে `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` এবং ডিপ্লয়মেন্ট ভ্যারিয়েবলগুলো সেট করুন।

ক্লাউড ইনফারেন্সের জন্য `/openai/v1/` রিসোর্স এন্ডপয়েন্ট ব্যবহার করুন। এই API সংস্করণ URL এর অংশ; একটি তারিখযুক্ত `api-version` কোয়েরি প্যারামিটার যোগ করবেন না। স্থানীয় ইনফারেন্সের জন্য, CLI থেকে পাবলিক `/v1/` এন্ডপয়েন্ট এবং সম্পূর্ণ লোড করা মডেল আইডি কপি করুন।

## পাইথন

রিপোজিটরি রুট থেকে, পিন করা ডিপেনডেন্সি ইনস্টল করুন এবং শেয়ার করা হেল্পার ইম্পোর্টযোগ্য করুন:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

বাশ-এ, `export PYTHONPATH="$PWD/code"` ব্যবহার করুন। প্রতিটি স্নিপেট `sample.py` হিসেবে সংরক্ষণ করুন এবং এই টার্মিনাল থেকে `python sample.py` চালান।

### একটি মৌলিক অনুরোধ করুন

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

### আলাপে অব্যাহত থাকুন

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

### একটি স্ট্রিম প্রতিক্রিয়া করুন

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

## জাভাস্ক্রিপ্ট এবং টাইপস্ক্রিপ্ট

একই প্রোভাইডার নির্বাচন এবং প্রমাণীকরণের জন্য পরীক্ষা করা [টাইপস্ক্রিপ্ট ক্লায়েন্ট ফ্যাক্টরি](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) ব্যবহার করুন। [এক্সটেনশন ফোল্ডারে](../../../../code/09.UpdateSamples/Aug/vscode/phiext/) চালান:

```powershell
npm ci
npm run compile-tests
```

এই জাভাস্ক্রিপ্ট উদাহরণটি ওই ফোল্ডারে `sample.cjs` হিসেবে সংরক্ষণ করুন এবং যেখানে আপনি পরিবেশ ভ্যারিয়েবল কনফিগার করেছেন সে টার্মিনাল থেকে `node sample.cjs` চালান:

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

ফ্যাক্টরি পিন করা `openai` এবং `@azure/identity` প্যাকেজ ব্যবহার করে। এটি VS Code ডিবাগারের বাইরে `.env` স্বয়ংক্রিয় লোড করে না। পূর্ণ Copilot Chat অংশগ্রহণকারী চালানোর জন্য [এক্সটেনশন README](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) দেখুন।

## REST

ক্লাউড ইনফারেন্সের জন্য, স্বাভাবিকভাবে একটি স্বল্প মেয়াদি Entra টোকেন ব্যবহার করুন। Azure CLI ইনস্টল ও লগইন হয়েছে এমন বাশ-এ:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

মাল্টি-টার্ন চ্যাটের জন্য, ব্যবহারকারী এবং সহকারী বার্তা পাঠান যেমন পাইথন উদাহরণে দেখানো হয়েছে। স্ট্রিম করার জন্য JSON বডিতে `"stream": true` যোগ করুন এবং `curl --no-buffer` ব্যবহার করুন।

স্পষ্ট API-কী ফ্যালব্যাকের জন্য, বেয়ারার হেডারটি `-H "api-key: $FOUNDRY_API_KEY"` দিয়ে পরিবর্তন করুন। টোকেন প্রিন্ট করবেন না বা শেল ট্রেইসিং চালু করবেন না। স্থানীয় ইনফারেন্সের জন্য, `FOUNDRY_LOCAL_ENDPOINT` এবং `FOUNDRY_LOCAL_MODEL` ব্যবহার করুন, এবং প্রমাণীকরণ হেডার সম্পূর্ণ বাদ দিন।

## দায়িত্বপূর্ণ ব্যবহার এবং রেফারেন্স

মডেল আউটপুট সঠিক না-ও হতে পারে। সৃষ্ট সামগ্রী পর্যালোচনা করুন এবং আপনার প্রয়োজন অনুযায়ী ক্লাউড ডিপ্লয়মেন্টের বিষয়বস্তু ফিল্টার কনফিগার করুন।

- [বর্তমান OpenAI SDK মাইগ্রেশন প্যাটার্ন](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)।
- [এন্ডপয়েন্ট, সংস্করণ, টোকেন স্কোপ এবং RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)।
- [Azure CLI টোকেন কমান্ড](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token)।
- [Foundry Local কমান্ড](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)।


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->