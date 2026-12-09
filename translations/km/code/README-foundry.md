# ដំណើរការគំរូ Phi ដែលបានផ្ទេរជាមួយ Microsoft Foundry

តាមលំនាំដើម គំរូទាំងនេះប្រើ OpenAI SDK ជាមួយ Microsoft Foundry Models ឬប្រើ Microsoft Foundry Local នៅលើឧបករណ៍របស់អ្នក។ បណ្តុំគំរូនេះធ្លាប់ប្រើ GitHub Models ដែលត្រូវបានបញ្ឈប់នៅខែកក្កដា ឆ្នាំ 2026។

## ដំឡើងសម្រាប់ការដំណើរការម៉ូដែលលើពពក

1. ប្រើការជាវ Azure ហើយបង្កើតធនធាន និងគម្រោងក្នុង [Microsoft Foundry](https://ai.azure.com)។ អនុវត្តតាម [ដាក់ពង្រាយ Foundry Models](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) ដើម្បីដាក់ពង្រាយម៉ូដែលជជែក។ ដាក់ពង្រាយម៉ូដែលដែលអាចទទួលរូបភាពបានផងដែរ សម្រាប់ឧទាហរណ៍ចក្ខុវិស័យ។
2. ស្នើឱ្យអ្នកគ្រប់គ្រងធនធានផ្តល់សិទ្ធិ **Cognitive Services OpenAI User** ដល់អត្តសញ្ញាណរបស់អ្នកលើធនធាន សម្រាប់ចំណុចចុង OpenAI v1 ដូចដែលបានពិពណ៌នាក្នុង [តម្រូវការជាមុនសម្រាប់ v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)។ សិទ្ធិចូលប្រើគម្រោងតែមួយមុខមិនគ្រប់គ្រាន់សម្រាប់ការដំណើរការម៉ូដែលកម្រិតធនធានទេ។
3. ដំឡើង [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) ហើយចូលដោយប្រើ `az login`។ ជ្រើសរើសការជាវដែលមានធនធានរបស់អ្នកដោយប្រើ `az account set --subscription <subscription-id>`។
4. ចម្លងចំណុចចុងដែលត្រូវគ្នាជាមួយ OpenAI របស់ធនធានពីព័ត៌មានលម្អិតនៃការដាក់ពង្រាយ។ ប្រើ `https://<resource>.openai.azure.com/openai/v1/` ឬ `https://<resource>.services.ai.azure.com/openai/v1/` មិនមែន URL គម្រោង ឬចំណុចចុងសម្រាប់ដំណើរការម៉ូដែលជំនាន់ចាស់ទេ។
5. នៅក្នុងស្ថានីយដែលនឹងចាប់ផ្តើមម៉ាស៊ីនមេ notebook ឬ VS Code របស់អ្នក សូមកំណត់អថេរខាងក្រោម។ ជំនួសតួជំនួសដោយឈ្មោះធនធាន និងការដាក់ពង្រាយរបស់អ្នក។

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

ក្នុង bash សូមប្រើ `export NAME="value"` សម្រាប់អថេរដូចគ្នា។ កម្មវិធីជំនួយប្រើ `DefaultAzureCredential` និងអ្នកផ្តល់ថូខិនដែលបន្តសុពលភាពដោយប្រើ `https://ai.azure.com/.default`។ [API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) បញ្ចូលកំណែរបស់វាក្នុង URL៖ មិនត្រូវការប៉ារ៉ាម៉ែត្រសំណួរ `api-version` ដែលមានកាលបរិច្ឆេទទេ។

ប្រសិនបើបរិស្ថានរបស់អ្នកត្រូវការសោ សូមកំណត់ `FOUNDRY_AUTH=api-key` ឱ្យច្បាស់លាស់ និងផ្តល់ `FOUNDRY_API_KEY` តាមរយៈបរិស្ថានដំណើរការ ឬឃ្លាំងរក្សាទុកអាថ៌កំបាំង។ សោដែលមានស្រាប់មិនជំនួស Entra ID ដោយស្វ័យប្រវត្តិទេ។ កុំដាក់សោក្នុងការកំណត់ VS Code, notebook, ក្រឡាលទ្ធផល ឬប្រព័ន្ធគ្រប់គ្រងកូដ។ [គំរូបរិស្ថាន](../../../code/.env.sample) មានតែតួជំនួសប៉ុណ្ណោះ; Python អានអថេរដំណើរការ ហើយមិនអានឯកសារ `.env` ដោយស្វ័យប្រវត្តិទេ។

## ជ្រើសរើសម៉ូដែលដែលសមមូល

ឈ្មោះការដាក់ពង្រាយជាឈ្មោះដែលអ្នកជ្រើសរើស មិនមែនជាលេខសម្គាល់ក្នុងបញ្ជីម៉ូដែលទេ។ ភាពអាចរកបាន និងប្រភេទការដាក់ពង្រាយខុសគ្នាតាមតំបន់; សូមផ្ទៀងផ្ទាត់ថាការដាក់ពង្រាយដែលអ្នកជ្រើសផ្តល់ v1 Chat Completions API មុនពេលដំណើរការគំរូ។

| ម៉ូដែលមុន | ការដាក់ពង្រាយលើពពកដែលត្រូវកំណត់រចនាសម្ព័ន្ធ | ជម្រើសក្នុងម៉ាស៊ីន |
|---|---|---|
| `Phi-3.5-mini-instruct` | ការដាក់ពង្រាយ `Phi-4-mini-instruct` ឬម៉ូដែលជជែកជាអត្ថបទសមមូលដែលគាំទ្រ | ឈ្មោះហៅក្រៅ `phi-4-mini` |
| `Phi-3.5-vision-instruct` | ការដាក់ពង្រាយ `Phi-4-multimodal-instruct` ឬម៉ូដែលសមមូលដែលគាំទ្រការបញ្ចូលរូបភាព | ម៉ូដែលចក្ខុវិស័យដែលបានកំណត់រចនាសម្ព័ន្ធយ៉ាងច្បាស់ ដូចជា `qwen3.5-9b` ប្រសិនបើមានក្នុងបញ្ជីថាគាំទ្រចក្ខុវិស័យ |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | ការដាក់ពង្រាយម៉ូដែលហេតុផលដែលត្រូវគ្នា | ម៉ូដែលហេតុផលក្នុងបញ្ជីម៉ូដែល; `phi-4-mini` គ្រាន់តែជាម៉ូដែលមូលដ្ឋានសម្រាប់ធ្វើតាមការណែនាំប៉ុណ្ណោះ មិនមែនជាម៉ូដែលជំនួសដែលសមមូលនឹងម៉ូដែលហេតុផលទេ |

[បញ្ជីម៉ូដែល Microsoft](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) ពិពណ៌នាអំពីសមត្ថភាពទទួលទិន្នន័យបញ្ចូលរបស់ Phi។ ម៉ូដែលដែលគាំទ្រតែអត្ថបទមិនអាចជំនួសម៉ូដែលចក្ខុវិស័យបានទេ។ គំរូ Copilot មិនមានឧបករណ៍ហៅអនុគមន៍ទេ៖ `/gen` និង `/image` ផ្ញើសំណើជជែក ខណៈដែល `/help` បន្តប្រើ API ម៉ូដែលភាសា VS Code Copilot។

> [!IMPORTANT]
> ពិនិត្យ [កាលវិភាគបញ្ឈប់ម៉ូដែល](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) មុនពេលរៀបចំធនធានសម្រាប់សិក្ខាសាលា។ តាមការពិនិត្យនៅថ្ងៃទី 4 ខែធ្នូ ឆ្នាំ 2026 សេវា Phi-4 លើពពកដែលមានក្នុងបញ្ជីគ្រោងនឹងបញ្ឈប់នៅថ្ងៃទី 17 ខែមករា ឆ្នាំ 2027។ ការផ្គូផ្គងទាំងនេះពិពណ៌នាអំពីសមត្ថភាពបច្ចុប្បន្ន មិនមែនការធានាថាមានជារៀងរហូតទេ។ Managed Compute ដែលត្រូវបានស្នើឱ្យជំនួស មិនមែនជាចំណុចចុង resource-v1 ដែលអាចដាក់ជំនួសដោយផ្ទាល់សម្រាប់រោងចក្រនេះទេ។ ជ្រើសរើសការដាក់ពង្រាយលើពពកដែលមាន និងត្រូវគ្នា ឬប្រើ Foundry Local ហើយផ្ទៀងផ្ទាត់សមត្ថភាពម៉ូដែលឡើងវិញមុនសិក្ខាសាលា។

<a id="set-up-local-inference"></a>

## ដំឡើងសម្រាប់ការដំណើរការម៉ូដែលក្នុងម៉ាស៊ីន

អនុវត្តតាម [ឯកសារយោង Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)។ នៅលើ Windows ដំឡើងដោយប្រើ `winget install Microsoft.FoundryLocal` រួចបើកស្ថានីយរបស់អ្នកឡើងវិញ។ នៅលើ macOS Apple Silicon ប្រើ `brew tap microsoft/foundrylocal` បន្ទាប់មក `brew install foundrylocal`។

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

ជាជម្រើស `foundry run phi-4-mini` ទាញយក និងចាប់ផ្តើមការជជែកអន្តរកម្ម។ CLI បច្ចុប្បន្នប្រើ `foundry model load` សម្រាប់ការដំណើរការម៉ូដែលតាមម៉ាស៊ីនមេ; មិនមានពាក្យបញ្ជា `foundry model run` ទេ។ ចម្លង URL API សាធារណៈ និងលេខសម្គាល់ពេញលេញរបស់ម៉ូដែលដែលបានផ្ទុក រួមទាំងបច្ច័យកំណែប្រសិនបើមាន ជំនួសឱ្យការបញ្ជូនឈ្មោះហៅក្រៅទៅ OpenAI SDK។

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

ចំណុចចុងត្រូវតែជា HTTP loopback។ សំណើក្នុងម៉ាស៊ីនប្រើសោ SDK ក្លែងក្លាយ ហើយមិនដែលផ្ញើព័ត៌មានសម្គាល់ពពក ឬប្តូរទៅពពកដោយស្ងាត់ៗទេ។ ការដំណើរការម៉ូដែលក្នុងម៉ាស៊ីនមិនត្រូវការការជាវ Azure ទេ។

សម្រាប់ `/image` ឬ notebook ចក្ខុវិស័យ សូមពិនិត្យ `foundry model info qwen3.5-9b` ជាមុន។ ប្រសិនបើបញ្ជីម៉ូដែលរាយការណ៍ថាគាំទ្រចក្ខុវិស័យ ហើយផ្នែករឹងរបស់អ្នកអាចផ្ទុកវាបាន សូមដំណើរការ `foundry model load qwen3.5-9b` ហើយកំណត់ `FOUNDRY_LOCAL_VISION_MODEL` ជាលេខសម្គាល់ពេញលេញរបស់ម៉ូដែលដែលបានផ្ទុក។ ប្រសិនបើគ្មានអថេរនេះ សំណើរូបភាពនឹងបរាជ័យដោយមានកំហុសការកំណត់រចនាសម្ព័ន្ធ។ ម៉ូដែល Phi ដែលគាំទ្រតែអត្ថបទមិនអាចជំនួសសមត្ថភាពយល់រូបភាពបានទេ។

### ផ្នែករឹង

ប្រើឧបករណ៍ Windows x64/Arm64 ឬ macOS Apple Silicon ដែលគាំទ្រ។ ម៉ូដែលកំណែ CPU ដែលត្រូវគ្នាមិនត្រូវការ GPU ឬ NPU ដាច់ដោយឡែកទេ; សូមមើល [តម្រូវការជាមុនសម្រាប់ Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites)។

សម្រាប់សិក្ខាសាលានេះ សូមគ្រោងមាន **RAM ប្រព័ន្ធ 16 GB** និងទំហំផ្ទុកទំនេរគ្រប់គ្រាន់សម្រាប់ម៉ូដែល និងបរិស្ថានដំណើរការដែលបានជ្រើស។ នេះជាការណែនាំសម្រាប់គំរូ មិនមែនជាតម្រូវការអប្បបរមាដែលក្រុមហ៊ុនផលិតបានបញ្ជាក់ទេ។ បញ្ជីម៉ូដែលដែលបានពិនិត្យបង្ហាញថាកំណែ Phi-4-mini CPU មានទំហំទាញយកប្រហែល 4.8 GB និងកំណែ Qwen3.5-9B CUDA ប្រហែល 7 GB។ សម្រាប់ការសាកល្បងបឋមដែលតូចជាង និងប្រើតែអត្ថបទ កំណែ `qwen2.5-0.5b-instruct-generic-cpu:4` មានទំហំប្រហែល 822 MB និងមិនពឹងផ្អែកលើកម្មវិធីបញ្ជា GPU ទេ; វាមិនសមមូលនឹង Phi ឬគុណភាពហេតុផលរបស់វាទេ។ ទំហំទាញយកមិនមែនជាការប្រើប្រាស់ RAM ឬ VRAM អតិបរមាទេ៖ ប្រវែងបរិបទ រូបភាពបញ្ចូល និងអ្នកផ្តល់បរិស្ថានប្រតិបត្តិ បន្ថែមតម្រូវការធនធាន។ ទំព័រផ្លូវការមិនបញ្ជាក់អប្បបរមាទូទៅសម្រាប់ម៉ូដែលនីមួយៗទេ; សូមពិនិត្យ `foundry model info <alias>` និងផ្ទៀងផ្ទាត់ការផ្ទុកលើផ្នែករឹងគោលដៅ។

កំណែ Qwen3.5-9B CUDA បានផ្ទុកលើម៉ាស៊ីនផ្ទៀងផ្ទាត់ ប៉ុន្តែការដំណើរការម៉ូដែលបានបរាជ័យដោយមានកំហុស cuDNN Flash Attention។ ជម្រើស `qwen3.5-0.8b-generic-cpu:3` ដែលតូចជាង មានទំហំប្រហែល 1 GB បានត្រឡប់អត្ថបទ ប៉ុន្តែបាននិយាយថាមិនមានរូបភាពផ្តល់ឱ្យទេ ទាំងពេលប្រើទិន្នន័យរូបភាពបង្កប់ និងសំណើ URL រូបភាពរបស់ផ្នែកបន្ថែម។ វិធីចក្ខុវិស័យទាំងពីរមិនបានឆ្លងកាត់ការសាកល្បងលើបរិស្ថានដំណើរការ Foundry Local ដែលបានដំឡើងទេ។ ប្រើការដាក់ពង្រាយលើពពកដែលបានផ្ទៀងផ្ទាត់ថាអាចទទួលរូបភាពបានសម្រាប់ការបង្ហាញចក្ខុវិស័យ រហូតដល់អ្នកផ្ទៀងផ្ទាត់សមត្ថភាពយល់រូបភាពក្នុងម៉ាស៊ីនលើបរិស្ថានដំណើរការគោលដៅរបស់អ្នក។ ការផ្ទុកម៉ូដែលដោយជោគជ័យ ឬការឆ្លើយតប HTTP 200 មិនមែនជាភស្តុតាងថាម៉ូដែលយល់រូបភាពទេ។

## ដំណើរការ Python notebook

ពីថតឫសនៃឃ្លាំងកូដ បង្កើតបរិស្ថាននិម្មិត Python 3.12 ឬកំណែថ្មីជាងនេះ រួចដំឡើងកញ្ចប់ដែលបានកំណត់កំណែសម្រាប់ការដំណើរការម៉ូដែល៖

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

នៅលើ macOS ឬ Linux បើកដំណើរការដោយប្រើ `source .venv/bin/activate`។ កំណត់អថេរអ្នកផ្តល់សេវាមុនពេលចាប់ផ្តើមម៉ាស៊ីនមេ notebook។ បើក notebook ពីច្បាប់ចម្លងឃ្លាំងកូដនេះ ហើយជ្រើសរើស kernel របស់បរិស្ថាននេះ។ notebook ដែលបានផ្ទេរនីមួយៗស្វែងរក [foundry_client.py](../../../code/foundry_client.py) ពីថតធ្វើការបច្ចុប្បន្នរបស់វា ដែលត្រូវស្ថិតនៅក្នុងច្បាប់ចម្លងឃ្លាំងកូដ។ ដំណើរការក្រឡាតាមលំដាប់។ ក្រឡាដំឡើងរបស់ notebook នឹងដំឡើងកញ្ចប់បន្ថែមដែលបានកំណត់កំណែនៅពេលចាំបាច់។

ពិនិត្យកូដដែលបានបង្កើតមុនពេលប្រតិបត្តិ ជាពិសេសក្រឡា `exec` ក្នុងការបង្ហាញចក្ខុវិស័យ។ វាមិនត្រូវបានដំណើរការក្នុងបរិស្ថានឯកោទេ។

ដើម្បីដំណើរការការត្រួតពិនិត្យរោងចក្របង្កើតម៉ាស៊ីនភ្ញៀវ និងការធ្វើតេស្តតំរែតំរង់ RAG ដោយគ្មានអ៊ីនធឺណិតពីថតឫសនៃឃ្លាំងកូដ៖

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

ការត្រួតពិនិត្យទាំងនេះប្រើវត្ថុក្លែងក្លាយសម្រាប់ការដំណើរការម៉ូដែលលើពពក និងការស្វែងរក។ វាមិនជំនួសការសាកល្បងផ្ទាល់ជាមួយការដាក់ពង្រាយ ឬលិបិក្រមពិតទេ។

## Codespaces និងការរួមបញ្ចូលជាបន្តបន្ទាប់

devcontainer របស់ឃ្លាំងកូដផ្តល់ Python ប៉ុន្តែមិនផ្តល់ឧបករណ៍អភិវឌ្ឍផ្នែកបន្ថែមទាំងអស់ទេ។ សម្រាប់គំរូ TypeScript សូមដំឡើង Node.js 22 LTS និង Azure CLI ក្នុងបរិស្ថានអភិវឌ្ឍជាមុន។ ចូលដោយប្រើ `az login` នៅក្នុង Codespaces ហើយកំណត់អថេរចំណុចចុង និងការដាក់ពង្រាយដែលមិនមែនជាអាថ៌កំបាំងដូចគ្នា។ ការដំណើរការម៉ូដែលលើពពកមានការគិតថ្លៃ Azure; Codespaces មិនផ្តល់ការដំណើរការម៉ូដែលដោយឥតគិតថ្លៃទេ។

Foundry Local ដំណើរការលើម៉ាស៊ីនដែលផ្ទុកផ្នែកបន្ថែម ឬ kernel របស់ notebook មិនមែនលើកុំព្យូទ័រដែលប្រើកម្មវិធីរុករករបស់អ្នកទេ។ កុំកំណត់ `localhost` របស់ Codespace ឱ្យចង្អុលទៅម៉ូដែលដែលដំណើរការលើកុំព្យូទ័រយួរដៃរបស់អ្នក។ ប្រើប្រព័ន្ធប្រតិបត្តិការក្នុងម៉ាស៊ីនដែលគាំទ្រសម្រាប់ការដំណើរការលើឧបករណ៍។

គ្មានលំហូរការងារគំរូណាមួយត្រូវការអាថ៌កំបាំងរបស់ម៉ូដែលទេ។ សម្រាប់ការធ្វើតេស្តលើពពកដោយគ្មានអ្នកត្រួតពិនិត្យ សូមប្រើអត្តសញ្ញាណបន្ទុកការងារដែលបានភ្ជាប់សហព័ន្ធ ជាមួយ RBAC និងការកំណត់បរិស្ថានសមស្រប; កុំបញ្ចូលថូខិនចូលប្រើផ្ទាល់ខ្លួន។ រក្សាការធ្វើតេស្តក្រៅបណ្ដាញឱ្យដាច់ពីការធ្វើតេស្តផ្ទាល់ដែលត្រូវជ្រើសរើសចូលរួម និងមានការគិតថ្លៃ។

## ឯកសារយោង API ផ្លូវការ

| ធាតុ | ឯកសារយោងដែលបានពិនិត្យ |
|---|---|
| ការផ្ទេរទៅ OpenAI SDK និងកញ្ចប់ Python និង JavaScript | [មគ្គុទ្ទេសក៍ផ្ទេរ](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| ចំណុចចុង ការកំណត់កំណែ វិសាលភាពថូខិន និង RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| ឈ្មោះការដាក់ពង្រាយ Phi និងការប្រើប្រាស់ resource-v1 | [ដាក់ពង្រាយម៉ូដែលដោយប្រើ Azure CLI ឬ Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| វដ្តជីវិតសេវាពពកបច្ចុប្បន្ន | [កាលវិភាគបញ្ឈប់ម៉ូដែល](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` និងម៉ាស៊ីនភ្ញៀវ JavaScript | [ភាសាដែលគាំទ្រ](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| ការដំឡើង `foundry`, ការផ្ទុកម៉ូដែល លេខសម្គាល់ និង API ក្នុងម៉ាស៊ីន | [ឯកសារយោង CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| រោងចក្របង្កើតម៉ាស៊ីនភ្ញៀវ Python និងការត្រួតពិនិត្យជាក់លាក់ | [ការអនុវត្ត](../../../code/foundry_client.py), [ការធ្វើតេស្ត](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**: ការបកប្រែនេះត្រូវបានរៀបចំដោយមានជំនួយពីបញ្ញាសិប្បនិម្មិត។ បើមានភាពខុសគ្នា សូមយោងតាមឯកសារដើមជាភាសាអង់គ្លេស។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->