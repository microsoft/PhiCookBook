# Microsoft Foundry اور OpenAI SDK کے ساتھ Phi کا تیز آغاز

Microsoft Foundry Models کے ساتھ بنیادی، کثیر مرحلوں والی اور اسٹریمنگ چیٹ درخواستیں بنائیں، یا اپنے آلے پر Microsoft Foundry Local استعمال کریں۔

یہ نمونے پہلے GitHub Models استعمال کرتے تھے، جسے جولائی 2026 میں بند کر دیا گیا تھا۔

## پروائیڈر سیٹ اپ کریں

پہلے [مشترکہ Foundry ترتیب](../../code/README-foundry.md) مکمل کریں۔ یہ Azure سبسکرپشن اور پروجیکٹ کی ضروریات، تعیناتی، **Cognitive Services OpenAI User** RBAC، `az login`، مقامی انسٹالیشن اور ہارڈویئر کو شامل کرتا ہے۔ مثالوں کو شروع کرنے سے پہلے عمل کے ماحول میں `MODEL_PROVIDER`، `FOUNDRY_ENDPOINT` اور تعیناتی کے متغیرات سیٹ کریں۔

کلاؤڈ تشخیص کے لیے `/openai/v1/` ریسورس اینڈپوائنٹ استعمال کریں۔ یہ API ورژن URL کا حصہ ہے؛ کسی بھی تاریخ دار `api-version` کوئری پیرامیٹر کو شامل نہ کریں۔ مقامی تشخیص کے لیے CLI سے عوامی `/v1/` اینڈپوائنٹ اور مکمل لوڈ شدہ ماڈل ID کو کاپی کریں۔

## پائتھون

ریپوزٹری روٹ سے، پن شدہ dependencies انسٹال کریں اور مشترکہ ہیلپر کو امپورٹ کے قابل بنائیں:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

بش میں، `export PYTHONPATH="$PWD/code"` استعمال کریں۔ ہر کوڈ ٹکرے کو `sample.py` کے طور پر محفوظ کریں اور اس ٹرمینل سے `python sample.py` چلائیں۔

### بنیادی درخواست کریں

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

### بات چیت جاری رکھیں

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

### جواب کو اسٹریمنگ کریں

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

## جاوا اسکرپٹ اور ٹائپ اسکرپٹ

اسی پروائیڈر کے انتخاب اور تصدیق کے لیے آزمودہ [TypeScript کلائنٹ فیکٹری](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) استعمال کریں۔ [توسیعی فولڈر](../../../../code/09.UpdateSamples/Aug/vscode/phiext/) میں، یہ چلائیں:

```powershell
npm ci
npm run compile-tests
```

اس جاوا اسکرپٹ مثال کو اسی فولڈر میں `sample.cjs` کے طور پر محفوظ کریں اور جہاں آپ نے ماحول کے متغیرات سیٹ کیے ہیں وہاں سے `node sample.cjs` چلائیں:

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

فیکٹری پن شدہ `openai` اور `@azure/identity` پیکجز استعمال کرتی ہے۔ یہ VS Code ڈی بگر کے باہر `.env` کو خودکار طور پر لوڈ نہیں کرتی۔ مکمل Copilot Chat شریک چلانے کے لیے [توسیع کا README](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) دیکھیں۔

## REST

کلاؤڈ تشخیص کے لیے، بطور ڈیفالٹ ایک عارضی Entra ٹوکن استعمال کریں۔ Azure CLI انسٹال اور سائن ان شدہ بش میں:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

کثیر مرحلوں والی بات چیت کے لیے، گفتگو کے صارف اور معاون پیغامات Python کی مثال کی طرح بھیجیں۔ اسٹریمنگ کے لیے JSON باڈی میں `"stream": true` شامل کریں اور `curl --no-buffer` استعمال کریں۔

واضح API-کلیدی فیل بیک کے لیے، bearer ہیڈر کو `-H "api-key: $FOUNDRY_API_KEY"` سے بدلیں۔ ٹوکن پرنٹ نہ کریں یا شیل ٹریسنگ نہ فعال کریں۔ مقامی تشخیص کے لیے `FOUNDRY_LOCAL_ENDPOINT` اور `FOUNDRY_LOCAL_MODEL` استعمال کریں اور تصدیقی ہیڈر کو مکمل طور پر ترک کر دیں۔

## ذمہ دارانہ استعمال اور حوالہ جات

ماڈل کا آؤٹ پٹ غلط ہو سکتا ہے۔ پیدا شدہ مواد کا جائزہ لیں اور اپنی ضروریات کے لیے کلاؤڈ تعیناتی کے مواد فلٹرز کو ترتیب دیں۔

- [موجودہ OpenAI SDK مائیگریشن کے نمونے](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [اینڈپوائنٹ، ورژنز، ٹوکن اسکوپ اور RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Azure CLI ٹوکن کمانڈ](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Foundry Local کمانڈز](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->