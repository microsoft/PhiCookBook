# ជំនួយការ Phi សម្រាប់សរសេរកូដក្នុង Visual Studio Code

បង្កើតអ្នកចូលរួម Copilot Chat ដែលបង្កើតកូដពីអត្ថបទ ឬរូបភាពគំនូសតាង។ Microsoft Foundry Models ជាអ្នកផ្តល់សេវាលំនាំដើម ហើយ Microsoft Foundry Local ជាអ្នកផ្តល់សេវាស្រេចចិត្តនៅលើឧបករណ៍។

គំរូនេះធ្លាប់ប្រើ GitHub Models ដែលត្រូវបានបញ្ឈប់នៅខែកក្កដា ឆ្នាំ 2026។

## តម្រូវការជាមុន

ដំឡើង Node.js 22 LTS, npm និង Visual Studio Code 1.102 ឬកំណែថ្មីជាងនេះ ដោយមានសិទ្ធិចូលប្រើ GitHub Copilot Chat។ SDK ដែលបានកំណត់កំណែត្រូវការ Node.js 22 រួមទាំងនៅក្នុងម៉ាស៊ីនដំណើរការផ្នែកបន្ថែមផងដែរ។ ពាក្យបញ្ជា `/help` ប្រើម៉ូដែល Copilot ចំណែកពាក្យបញ្ជា `/gen` និង `/image` ប្រើអ្នកផ្តល់សេវា Foundry ដែលអ្នកបានជ្រើស។

សម្រាប់ការដំណើរការម៉ូដែលលើពពក អ្នកត្រូវមានការជាវ Azure, ធនធាន និងគម្រោង Foundry, ការដាក់ពង្រាយម៉ូដែលអត្ថបទ និងម៉ូដែលចក្ខុវិស័យដែលត្រូវគ្នា, Azure CLI និងសិទ្ធិចូលប្រើ **Cognitive Services OpenAI User** លើធនធាន។ អនុវត្តតាម [ការដំឡើង Foundry រួម](../../../../README-foundry.md) សម្រាប់ការណែនាំអំពីការដាក់ពង្រាយ, RBAC, ការផ្ទៀងផ្ទាត់ Entra ID, ការផ្គូផ្គងម៉ូដែល, ការដំឡើងក្នុងម៉ាស៊ីន, ផ្នែករឹង និង Codespaces។

## កំណត់រចនាសម្ព័ន្ធ និងដំណើរការ

1. នៅក្នុងស្ថានីយ សូមបើកថតនេះពីច្បាប់ចម្លងឃ្លាំងកូដរបស់អ្នក៖

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. កែសម្រួល `.env` ដោយបញ្ចូលចំណុចចុងធនធាន និងឈ្មោះការដាក់ពង្រាយរបស់អ្នក។ រក្សា `MODEL_PROVIDER=foundry` និង `FOUNDRY_AUTH=entra`។ ចូលដោយប្រើ `az login` ក្នុងបរិស្ថាននេះ។ កម្មវិធីបំបាត់កំហុសអាន `.env`; សោមិនត្រូវបានរក្សាទុកក្នុងការកំណត់ VS Code ទេ។ ចំណុចចុង v1 មិនត្រូវការការកំណត់កំណែ API ដែលមានកាលបរិច្ឆេទទេ។
3. បើកថតនេះក្នុង VS Code។ ដំណើរការ `npm run compile` រួចចុច **F5** ដើម្បីបើក Extension Development Host។
4. នៅក្នុងបង្អួចថ្មី បើក Copilot Chat ហើយសាកល្បង `@phicoding /help`, `@phicoding /gen Write a Python sorting function` និង `@phicoding /image https://YOUR-HOST/chart.png`។ ប្រើ URL រូបភាព PNG ឬ JPG ដែលអាចចូលប្រើបាន និងមានទិន្នន័យគំរូដែលមិនរសើប។

សម្រាប់ការផ្ទៀងផ្ទាត់ដោយសោ តែនៅពេលចាំបាច់ប៉ុណ្ណោះ ត្រូវកំណត់ `FOUNDRY_AUTH=api-key` និង `FOUNDRY_API_KEY` ឱ្យច្បាស់លាស់ក្នុង `.env` ដែលត្រូវបានមិនអើពើដោយ Git។ កុំ commit ឯកសារនេះជាដាច់ខាត។

## ប្រើ Foundry Local

ដំឡើង CLI និងពិនិត្យបញ្ជីម៉ូដែលតាមការពិពណ៌នាក្នុង [ការដំឡើងក្នុងម៉ាស៊ីន](../../../../README-foundry.md#set-up-local-inference)។ ដំណើរការ `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` និង `foundry model list --loaded --verbose`។ ធ្វើបច្ចុប្បន្នភាព `.env`៖

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

ជំនួស `PORT` និងលេខសម្គាល់ម៉ូដែលដោយលទ្ធផលពី CLI រួចចាប់ផ្តើម Extension Development Host ឡើងវិញ។ Phi-4-mini គាំទ្រតែអត្ថបទប៉ុណ្ណោះ។ សម្រាប់ `/image` សូមផ្ទុកម៉ូដែលដែលលទ្ធផល `foundry model info` របស់វាបញ្ជាក់ថាគាំទ្រចក្ខុវិស័យ ឧទាហរណ៍ `qwen3.5-9b` នៅកន្លែងដែលមាន ហើយកំណត់ `FOUNDRY_LOCAL_VISION_MODEL` ជាលេខសម្គាល់ពេញលេញរបស់ម៉ូដែលដែលបានផ្ទុក។ ប្រសិនបើគ្មានវា ពាក្យបញ្ជានឹងរាយការណ៍ថាខ្វះការកំណត់រចនាសម្ព័ន្ធ ជំនួសឱ្យការផ្ញើរូបភាពទៅម៉ូដែលអត្ថបទ ឬពពក។

## ពិនិត្យគំរូ

```powershell
npm run test:unit
npm run lint
npm run package
```

ការធ្វើតេស្តឯកតាសាកល្បងរោងចក្របង្កើតម៉ាស៊ីនភ្ញៀវ និងឧបករណ៍ដោះស្រាយពាក្យបញ្ជាទាំងបី ដោយប្រើចំណុចចុង HTTP ក្នុងម៉ាស៊ីនក្លែងក្លាយ និង API VS Code ក្លែងក្លាយ។ ការធ្វើតេស្តទាំងនេះមិនមែនជាភស្តុតាងនៃការដំណើរការម៉ូដែលពិត ឬសម័យ Copilot ពិតទេ។ ដំណើរការពាក្យបញ្ជាទាំងបីខាងលើដោយផ្ទាល់ជាមួយការដាក់ពង្រាយ និងម៉ូដែលក្នុងម៉ាស៊ីនរបស់អ្នក ដើម្បីពិនិត្យលទ្ធផលដែលបានបង្កើត។ `/gen` និង `/image` ត្រឡប់កូដ ប៉ុន្តែមិនប្រតិបត្តិអនុគមន៍ដែលបានបង្កើតទេ។

[ត្រូវការរូបថតអេក្រង់៖ ការកំណត់រចនាសម្ព័ន្ធ Foundry ដែលផ្ទៀងផ្ទាត់ដោយ Entra និងលទ្ធផល /gen។]

[ត្រូវការរូបថតអេក្រង់៖ ការកំណត់រចនាសម្ព័ន្ធម៉ូដែលចក្ខុវិស័យ Foundry Local និងលទ្ធផល /image។]

## ការអនុវត្ត និងឯកសារយោង

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) រក្សាទុកពាក្យបញ្ជា និងប្រអប់បញ្ចូល។ [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) ប្រមូលផ្តុំការជ្រើសរើសអ្នកផ្តល់សេវា ព័ត៌មានសម្គាល់ និងឈ្មោះម៉ូដែលនៅកន្លែងតែមួយ។ ការកំណត់ថូខិនចាស់ត្រូវបានដកចេញហើយ។

សូមមើល [មគ្គុទ្ទេសក៍ផ្ទេរទៅ OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [ឯកសារយោងការផ្ទៀងផ្ទាត់ v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [ឯកសារយោង Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) និង [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat)។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**៖  
ឯកសារនេះត្រូវបានបំលែងភាសាដោយប្រើសេវាកម្មបបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះបីយើងខិតខំប្រឹងប្រែងក៏ដោយ សូមចងចាំថាការបបម្លែងដោយស្វ័យប្រវត្តិក៏មានអាចមានកំហុស ឬការខុសត្រូវបាន។ ឯកសារដើមនៅក្នុងភាសាដើមគួរត្រូវបានគេយោងជាធាតុកំណត់។ សម្រាប់ព័ត៌មានសំខាន់ៗ គួរត្រូវបានបបម្លែងដោយអ្នកជំនាញមនុស្សជាផ្លូវការជាង។ យើងមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកបច្ឆេទខុស បណ្តាលមកពីការប្រើប្រាស់ការបបម្លែងនេះឡើយ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->