# ការចាប់ផ្តើមរហ័ស Phi ជាមួយ Microsoft Foundry និង OpenAI SDK

ផ្ញើសំណើជជែកមូលដ្ឋាន ច្រើនវេន និងបែបផ្សាយលទ្ធផលជាបន្តបន្ទាប់ជាមួយ Microsoft Foundry Models ឬប្រើ Microsoft Foundry Local លើឧបករណ៍របស់អ្នក។

គំរូទាំងនេះធ្លាប់ប្រើ GitHub Models ដែលត្រូវបានបញ្ឈប់នៅខែកក្កដា ឆ្នាំ 2026។

## ដំឡើងអ្នកផ្តល់សេវា

បំពេញ [ការដំឡើង Foundry រួម](../../code/README-foundry.md) ជាមុន។ វាគ្របដណ្តប់លើតម្រូវការជាមុនសម្រាប់ការជាវ និងគម្រោង Azure ការដាក់ពង្រាយ RBAC **Cognitive Services OpenAI User**, `az login`, ការដំឡើងក្នុងម៉ាស៊ីន និងផ្នែករឹង។ កំណត់ `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` និងអថេរការដាក់ពង្រាយក្នុងបរិស្ថានដំណើរការមុនពេលចាប់ផ្តើមឧទាហរណ៍។

ប្រើចំណុចចុងធនធាន `/openai/v1/` សម្រាប់ការដំណើរការម៉ូដែលលើពពក។ កំណែ API នេះជាផ្នែកមួយនៃ URL; កុំបន្ថែមប៉ារ៉ាម៉ែត្រសំណួរ `api-version` ដែលមានកាលបរិច្ឆេទ។ សម្រាប់ការដំណើរការក្នុងម៉ាស៊ីន ចម្លងចំណុចចុង `/v1/` សាធារណៈ និងលេខសម្គាល់ពេញលេញរបស់ម៉ូដែលដែលបានផ្ទុកពី CLI។

## Python

ពីថតឫសនៃឃ្លាំងកូដ ដំឡើងកញ្ចប់ដែលបានកំណត់កំណែ និងធ្វើឱ្យអាចនាំចូលកម្មវិធីជំនួយរួមបាន៖

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

ក្នុង bash សូមប្រើ `export PYTHONPATH="$PWD/code"`។ រក្សាទុកកូដនីមួយៗជា `sample.py` ហើយដំណើរការ `python sample.py` ពីស្ថានីយនេះ។

### ផ្ញើសំណើមូលដ្ឋាន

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

### បន្តការសន្ទនា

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

### ផ្សាយការឆ្លើយតបជាបន្តបន្ទាប់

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

## JavaScript និង TypeScript

ប្រើ [រោងចក្របង្កើតម៉ាស៊ីនភ្ញៀវ TypeScript](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) ដែលបានសាកល្បង សម្រាប់ការជ្រើសរើសអ្នកផ្តល់សេវា និងការផ្ទៀងផ្ទាត់ដូចគ្នា។ នៅក្នុង [ថតផ្នែកបន្ថែម](../../../../code/09.UpdateSamples/Aug/vscode/phiext/) ដំណើរការ៖

```powershell
npm ci
npm run compile-tests
```

រក្សាទុកឧទាហរណ៍ JavaScript នេះជា `sample.cjs` ក្នុងថតនោះ ហើយដំណើរការ `node sample.cjs` ពីស្ថានីយដែលអ្នកបានកំណត់អថេរបរិស្ថាន៖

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

រោងចក្រនេះប្រើកញ្ចប់ `openai` និង `@azure/identity` ដែលបានកំណត់កំណែ។ វាមិនផ្ទុក `.env` ដោយស្វ័យប្រវត្តិនៅក្រៅកម្មវិធីបំបាត់កំហុស VS Code ទេ។ សូមមើល [README របស់ផ្នែកបន្ថែម](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) ដើម្បីដំណើរការអ្នកចូលរួម Copilot Chat ពេញលេញ។

## REST

សម្រាប់ការដំណើរការម៉ូដែលលើពពក តាមលំនាំដើមសូមប្រើថូខិន Entra ដែលមានអាយុកាលខ្លី។ ក្នុង bash ដែលបានដំឡើង Azure CLI និងបានចូលរួច៖

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

សម្រាប់ការជជែកច្រើនវេន ផ្ញើសាររបស់អ្នកប្រើ និងជំនួយការក្នុងការសន្ទនា ដូចដែលបានបង្ហាញក្នុងឧទាហរណ៍ Python។ ដើម្បីផ្សាយលទ្ធផលជាបន្តបន្ទាប់ បន្ថែម `"stream": true` ទៅក្នុងតួ JSON ហើយប្រើ `curl --no-buffer`។

សម្រាប់ជម្រើសបម្រុងប្រើសោ API ដែលត្រូវកំណត់ឱ្យច្បាស់លាស់ សូមជំនួសបឋមកថា bearer ដោយ `-H "api-key: $FOUNDRY_API_KEY"`។ កុំបង្ហាញថូខិន ឬបើកការតាមដានពាក្យបញ្ជា shell។ សម្រាប់ការដំណើរការក្នុងម៉ាស៊ីន ប្រើ `FOUNDRY_LOCAL_ENDPOINT` និង `FOUNDRY_LOCAL_MODEL` ហើយលុបបឋមកថាផ្ទៀងផ្ទាត់ចេញទាំងស្រុង។

## ការប្រើប្រាស់ប្រកបដោយការទទួលខុសត្រូវ និងឯកសារយោង

លទ្ធផលរបស់ម៉ូដែលអាចមិនត្រឹមត្រូវ។ ពិនិត្យមាតិកាដែលបានបង្កើត និងកំណត់តម្រងមាតិការបស់ការដាក់ពង្រាយលើពពកឱ្យសមនឹងតម្រូវការរបស់អ្នក។

- [លំនាំបច្ចុប្បន្នសម្រាប់ការផ្ទេរទៅ OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)។
- [ចំណុចចុង ការកំណត់កំណែ វិសាលភាពថូខិន និង RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)។
- [ពាក្យបញ្ជាថូខិន Azure CLI](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token)។
- [ពាក្យបញ្ជា Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->