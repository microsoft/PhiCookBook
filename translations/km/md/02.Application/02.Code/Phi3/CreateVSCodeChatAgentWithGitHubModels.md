# **បង្កើតភ្នាក់ងារជជែក Visual Studio Code របស់អ្នកផ្ទាល់ជាមួយ Phi-3.5 ដោយ GitHub Models**

> [!IMPORTANT]
> **GitHub Models ត្រូវបានបញ្ឈប់នៅថ្ងៃទី ៣០ ខែកក្កដាឆ្នាំ ២០២៦** ([GitHub changelog](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)) ដូច្នេះចំណុចបញ្ចប់ `https://models.inference.ai.azure.com` និងស្លាបព្រិល GitHub Models ដែលបានប្រើក្នុងការបង្ហាញនេះមិនដំណើរការលើស។ កម្មវិធី Azure AI Inference beta SDK ដែលកំពុងត្រូវបានពង្រីកតាម `@azure-rest/ai-inference` ក៏ត្រូវបាន [បញ្ឈប់នៅថ្ងៃទី ២៦ ខែសីហា ឆ្នាំ ២០២៦](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages) ផងដែរ។
>
> ដើម្បីអនុវត្តតាមការបង្ហាញនេះឡើងវិញ បើកម៉ូឌែល Phi ក្នុង [Microsoft Foundry](../../../01.Introduction/02/03.AzureAIFoundry.md) ឬដំណើរការតាមឧបករណ៍ដោយ [Foundry Local](../../../01.Introduction/02/07.FoundryLocal.md) ហើយហៅវាតាម [OpenAI SDK](https://www.npmjs.com/package/openai) ជំនួស `ModelClient` (មើល [ផ្លាស់ប្តូរពី Azure AI Inference SDK ទៅ OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration))។ សៀវភៅ Python ដែលភ្ជាប់ខាងក្រោមនេះបានបច្ចុប្បន្នភាពទៅ OpenAI SDK រួចហើយ ខណៈពេលកូដបន្ថែម TypeScript នៅទំព័រនេះមិនទាន់បានបច្ចុប្បន្នភាពទេ។

តើអ្នកកំពុងប្រើ Visual Studio Code Copilot ទេ? ជាក់尤其 នៅក្នុងជជែក អ្នកអាចប្រើភ្នាក់ងារផ្សេងៗដើម្បីធ្វើឱ្យជំនាញបង្កើត សរសេរ និងថែរក្សា​គម្រោងនៅក្នុង Visual Studio Code បណ្ដើរកាន់តែប្រសើរ។ Visual Studio Code ផ្តល់ API ដែលអនុញ្ញាតឱ្យក្រុមហ៊ុននិងបុគ្គលបង្កើតភ្នាក់ងារផ្សេងៗផ្អែកលើអាជីវកម្មរបស់ពួកគេ ដើម្បីពង្រីកសមត្ថភាពក្នុងវិស័យផ្ទាល់ខ្លួនជាច្រើន។ ក្នុងអត្ថបទនេះ យើងនឹងផ្តោតលើ **Phi-3.5-mini-instruct (128k)** និង **Phi-3.5-vision-instruct (128k)** របស់ GitHub Models ដើម្បីបង្កើតភ្នាក់ងារ Visual Studio Code របស់អ្នកផ្ទាល់។

## **អំពី Phi-3.5 លើ GitHub Models**

យើងដឹងថា Phi-3/3.5-mini-instruct ក្នុងគ្រួសារប្រភេទ Phi-3/3.5 មានសមត្ថភាពយល់ដឹងនិងបង្កើតកូដបានខ្ពស់ ហើយមានអត្ថប្រយោជន៍លើ Gemma-2-9b និង Mistral-Nemo-12B-instruct-2407។

![codegen](../../../../../../translated_images/km/codegen.53be1150ee54d969.webp)

GitHub Models ថ្មីៗ បានផ្តល់សមត្ថភាពចូលដំណើរការម៉ូឌែល Phi-3.5-mini-instruct (128k) និង Phi-3.5-vision-instruct (128k) រួច។ អ្នកអភិវឌ្ឍន៍អាចចូលប្រើតាម OpenAI SDK, Azure AI Inference SDK, និង REST API។

![gh](../../../../../../translated_images/km/gh.459640c7ceba01d5.webp)

***សម្គាល់:*** Azure AI Inference SDK ដែលបានផ្តល់អនុសាសន៍ក្នុងការបោះពុម្ពដើមនៃអត្ថបទនេះ ត្រូវបានបញ្ឈប់រួចហើយ។ សូមប្រើ OpenAI SDK ជាមួយ Microsoft Foundry ឬ Foundry Local ជំនួស (មើលសម្គាល់នៅចំនុចខាងលើ)។

ខាងក្រោមនេះគឺជាលទ្ធផលនៃ **Phi-3.5-mini-instruct (128k)** និង **Phi-3.5-vision-instruct (128k)** ក្នុងសេណារីយ៉ូបង្កើតកូដ បន្ទាប់ពីភ្ជាប់ជាមួយ GitHub Models ហើយរក្សាសម្រាប់ឧទាហរណ៍ខាងក្រោម

**ដេមូ៖ GitHub Models Phi-3.5-mini-instruct (128k) បង្កើតកូដពី Prompt** ([ចុចតំណនេះ](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb))

**ដេមូ៖ GitHub Models Phi-3.5-vision-instruct (128k) បង្កើតកូដពីរូបភាព** ([ចុចតំណនេះ](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb))


## **អំពី GitHub Copilot Chat Agent**

GitHub Copilot Chat Agent អាចបញ្ចប់ភារកិច្ចផ្សេងៗក្នុងសេណារីយ៉ូគម្រោងផ្សេងៗដោយផ្អែកលើកូដ។ ប្រព័ន្ធមានភ្នាក់ងារបួនប្រភេទ: workspace, github, terminal, vscode

![agent](../../../../../../translated_images/km/agent.3dbb06228f9a6189.webp)

តាមការបន្ថែមឈ្មោះភ្នាក់ងារជាមួយ ‘@’ អ្នកអាចបញ្ចប់ការងារផ្នែកទាក់ទងបានយ៉ាងរហ័ស។ សម្រាប់ក្រុមហ៊ុន ប្រសិនបើអ្នកបន្ថែមមាតិការពាក់ព័ន្ធអាជីវកម្មរបស់អ្នកដូចជា ចំណាំ លេខកូដ បញ្ជាក់ការធ្វើតេស្ត និងការចេញផ្សាយ អ្នកអាចមានមុខងារឯកជនសម្បទានៅលើ GitHub Copilot ដែលមានសមត្ថភាពខ្លាំងជាង។

Visual Studio Code Chat Agent បានចេញផ្សាយ API ផ្លូវការហើយ បង្កើតឱកាសឱ្យក្រុមហ៊ុនឬអ្នកអភិវឌ្ឍន៍ក្រុមហ៊ុនអភិវឌ្ឍភ្នាក់ងារតាមប្រព័ន្ធអាជីវកម្មកម្មវិធីផ្សេងៗគ្នា។ ដោយផ្អែកលើវិធីអភិវឌ្ឍ Visual Studio Code Extension Development អ្នកអាចចូលប្រើផ្ទៃមុខ API Visual Studio Code Chat Agent បានយ៉ាងងាយស្រួល។ យើងអាចអភិវឌ្ឍតាមដំណើរនេះ

![diagram](../../../../../../translated_images/km/diagram.ca70d2866762f115.webp)

សេណារីយ៉ូអភិវឌ្ឍន៍អាចគាំទ្រការចូលប្រើ API ម៉ូឌែលបីភាគី (ដូចជា GitHub Models, Azure Model Catalog, និងសេវាកម្មសាងសង់ផ្ទាល់ខ្លួនដោយផ្អែកលើម៉ូឌែលអង្គការសាជីវកម្មទាំងមូល) និងអាចប្រើម៉ូឌែល gpt-35-turbo, gpt-4 និង gpt-4o ដែលផ្តល់ដោយ GitHub Copilot ផងដែរ។

## **បន្ថែមភ្នាក់ងារ @phicoding ដោយផ្អែកលើ Phi-3.5**

យើងព្យាយាមបញ្ចូលសមត្ថភាពកម្មវិធីរបស់ Phi-3.5 ដើម្បីបញ្ចប់ការសរសេរកូដ កូដបង្កើតរូបភាព និងភារកិច្ចផ្សេងៗ។ បញ្ចប់ភ្នាក់ងារដែលបានផលិតជុំវិញ Phi-3.5 - @PHI នៅខាងក្រោមជាអនុគមន៍ខ្លះៗ

1. បង្កើតការណែនាំខ្លួនដោយផ្អែកលើ GPT-4o ដែលផ្តល់ដោយ GitHub Copilot តាមរយៈពាក្យបញ្ជា **@phicoding /help**

2. បង្កើតកូដសម្រាប់ភាសាកម្មវិធីផ្សេងៗដោយផ្អែកលើ **Phi-3.5-mini-instruct (128k)** តាមរយៈពាក្យបញ្ជា **@phicoding /gen**

3. បង្កើតកូដដោយផ្អែកលើ **Phi-3.5-vision-instruct (128k)** និងបញ្ចប់រូបភាពតាមរយៈពាក្យបញ្ជា **@phicoding /image**

![arch](../../../../../../translated_images/km/arch.5a58a0adfa959a2d.webp)

## **ជំហានដែលទាក់ទង**

1. ដំឡើងការគាំទ្រអភិវឌ្ឍ Visual Studio Code Extension ដោយប្រើ npm

```bash

npm install --global yo generator-code 

```
2. បង្កើត plugin Visual Studio Code Extension (ប្រើម៉ូដអភិវឌ្ឍ Typescript, ឈ្មោះភ្លៀវ phiext)


```bash

yo code 

```

3. បើកគម្រោងដែលបានបង្កើតហើយកែប្រែ package.json។ នៅទីនេះមានកម្មវិធីនិងការកំណត់ទាក់ទង ដូចជាការកំណត់ GitHub Models។ សូមចំណាំថា អ្នកត្រូវបន្ថែមស្លាបព្រិល GitHub Models របស់អ្នកនៅទីនេះ។


```json

{
  "name": "phiext",
  "displayName": "phiext",
  "description": "",
  "version": "0.0.1",
  "engines": {
    "vscode": "^1.93.0"
  },
  "categories": [
    "AI",
    "Chat"
  ],
  "activationEvents": [],
  "enabledApiProposals": [
      "chatVariableResolver"
  ],
  "main": "./dist/extension.js",
  "contributes": {
    "chatParticipants": [
        {
            "id": "chat.phicoding",
            "name": "phicoding",
            "description": "Hey! I am Microsoft Phi-3.5, She can help me with coding problems, such as generation code with your natural language, or even generation code about chart from images. Just ask me anything!",
            "isSticky": true,
            "commands": [
                {
                    "name": "help",
                    "description": "Introduce myself to you"
                },
                {
                    "name": "gen",
                    "description": "Generate code for you with Microsoft Phi-3.5-mini-instruct"
                },
                {
                    "name": "image",
                    "description": "Generate code for chart from image(png or jpg) with Microsoft Phi-3.5-vision-instruct, please add image url like this : https://ajaytech.co/wp-content/uploads/2019/09/index.png"
                }
            ]
        }
    ],
    "commands": [
        {
            "command": "phicoding.namesInEditor",
            "title": "Use Microsoft Phi 3.5 in Editor"
        }
    ],
    "configuration": {
      "type": "object",
      "title": "githubmodels",
      "properties": {
        "githubmodels.endpoint": {
          "type": "string",
          "default": "https://models.inference.ai.azure.com",
          "description": "Your GitHub Models Endpoint",
          "order": 0
        },
        "githubmodels.api_key": {
          "type": "string",
          "default": "Your GitHub Models Token",
          "description": "Your GitHub Models Token",
          "order": 1
        },
        "githubmodels.phi35instruct": {
          "type": "string",
          "default": "Phi-3.5-mini-instruct",
          "description": "Your Phi-35-Instruct Model",
          "order": 2
        },
        "githubmodels.phi35vision": {
          "type": "string",
          "default": "Phi-3.5-vision-instruct",
          "description": "Your Phi-35-Vision Model",
          "order": 3
        }
      }
    }
  },
  "scripts": {
    "vscode:prepublish": "npm run package",
    "compile": "webpack",
    "watch": "webpack --watch",
    "package": "webpack --mode production --devtool hidden-source-map",
    "compile-tests": "tsc -p . --outDir out",
    "watch-tests": "tsc -p . -w --outDir out",
    "pretest": "npm run compile-tests && npm run compile && npm run lint",
    "lint": "eslint src",
    "test": "vscode-test"
  },
  "devDependencies": {
    "@types/vscode": "^1.93.0",
    "@types/mocha": "^10.0.7",
    "@types/node": "20.x",
    "@typescript-eslint/eslint-plugin": "^8.3.0",
    "@typescript-eslint/parser": "^8.3.0",
    "eslint": "^9.9.1",
    "typescript": "^5.5.4",
    "ts-loader": "^9.5.1",
    "webpack": "^5.94.0",
    "webpack-cli": "^5.1.4",
    "@vscode/test-cli": "^0.0.10",
    "@vscode/test-electron": "^2.4.1"
  },
  "dependencies": {
    "@types/node-fetch": "^2.6.11",
    "node-fetch": "^3.3.2",
    "@azure-rest/ai-inference": "latest",
    "@azure/core-auth": "latest",
    "@azure/core-sse": "latest"
  }
}


```

4. កែប្រែ src/extension.ts


```typescript

// The module 'vscode' contains the VS Code extensibility API
// Import the module and reference it with the alias vscode in your code below
import * as vscode from 'vscode';
import ModelClient from "@azure-rest/ai-inference";
import { AzureKeyCredential } from "@azure/core-auth";


interface IPhiChatResult extends vscode.ChatResult {
    metadata: {
        command: string;
    };
}


const MODEL_SELECTOR: vscode.LanguageModelChatSelector = { vendor: 'copilot', family: 'gpt-4o' };

function isValidImageUrl(url: string): boolean {
    const regex = /^(https?:\/\/.*\.(?:png|jpg))$/i;
    return regex.test(url);
}
  

// This method is called when your extension is activated
// Your extension is activated the very first time the command is executed
export function activate(context: vscode.ExtensionContext) {

    const codinghandler: vscode.ChatRequestHandler = async (request: vscode.ChatRequest, context: vscode.ChatContext, stream: vscode.ChatResponseStream, token: vscode.CancellationToken): Promise<IPhiChatResult> => {


        const config : any = vscode.workspace.getConfiguration('githubmodels');
        const endPoint: string = config.get('endpoint');
        const apiKey: string = config.get('api_key');
        const phi35instruct: string = config.get('phi35instruct');
        const phi35vision: string = config.get('phi35vision');
        
        if (request.command === 'help') {

            const content = "Welcome to Coding assistant with Microsoft Phi-3.5"; 
            stream.progress(content);


            try {
                const [model] = await vscode.lm.selectChatModels(MODEL_SELECTOR);
                if (model) {
                    const messages = [
                        vscode.LanguageModelChatMessage.User("Please help me express this content in a humorous way: I am a programming assistant who can help you convert natural language into code and generate code based on the charts in the images. output format like this : Hey I am Phi ......")
                    ];
                    const chatResponse = await model.sendRequest(messages, {}, token);
                    for await (const fragment of chatResponse.text) {
                        stream.markdown(fragment);
                    }
                }
            } catch(err) {
                console.log(err);
            }


            return { metadata: { command: 'help' } };

        }

        
        if (request.command === 'gen') {

            const content = "Welcome to use phi-3.5 to generate code";

            stream.progress(content);

            const client = new ModelClient(endPoint, new AzureKeyCredential(apiKey));

            const response = await client.path("/chat/completions").post({
              body: {
                messages: [
                  { role:"system", content: "You are a coding assistant.Help answer all code generation questions." },
                  { role:"user", content: request.prompt }
                ],
                model: phi35instruct,
                temperature: 0.4,
                max_tokens: 1000,
                top_p: 1.
              }
            });

            stream.markdown(response.body.choices[0].message.content);

            return { metadata: { command: 'gen' } };

        }



        
        if (request.command === 'image') {


            const content = "Welcome to use phi-3.5 to generate code from image(png or jpg),image url like this:https://ajaytech.co/wp-content/uploads/2019/09/index.png";

            stream.progress(content);

            if (!isValidImageUrl(request.prompt)) {
                stream.markdown('Please provide a valid image URL');
                return { metadata: { command: 'image' } };
            }
            else
            {

                const client = new ModelClient(endPoint, new AzureKeyCredential(apiKey));
    
                const response = await client.path("/chat/completions").post({
                    body: {
                      messages: [
                        { role: "system", content: "You are a helpful assistant that describes images in details." },
                        { role: "user", content: [
                            { type: "text", text: "Please generate code according to the chart in the picture according to the following requirements\n1. Keep all information in the chart, including data and text\n2. Do not generate additional information that is not included in the chart\n3. Please extract data from the picture, do not generate it from csv\n4. Please save the regenerated chart as a chart and save it to ./output/demo.png"},
                            { type: "image_url", image_url: {url: request.prompt}
                            }
                          ]
                        }
                      ],
                      model: phi35vision,
                      temperature: 0.4,
                      max_tokens: 2048,
                      top_p: 1.
                    }
                  });
    
                
                stream.markdown(response.body.choices[0].message.content);
    
                return { metadata: { command: 'image' } };
            }



        }


        return { metadata: { command: '' } };
    };


    const phi_ext = vscode.chat.createChatParticipant("chat.phicoding", codinghandler);

    phi_ext.iconPath = new vscode.ThemeIcon('sparkle');


    phi_ext.followupProvider = {
        provideFollowups(result: IPhiChatResult, context: vscode.ChatContext, token: vscode.CancellationToken) {
            return [{
                prompt: 'Let us coding with Phi-3.5 😋😋😋😋',
                label: vscode.l10n.t('Enjoy coding with Phi-3.5'),
                command: 'help'
            } satisfies vscode.ChatFollowup];
        }
    };

    context.subscriptions.push(phi_ext);
}

// This method is called when your extension is deactivated
export function deactivate() {}


```

6. ដំណើរការ

***/help***

![help](../../../../../../translated_images/km/help.04c134d2bf9a9541.webp)

***@phicoding /help***

![agenthelp](../../../../../../translated_images/km/agenthelp.60c68767c941a3fe.webp)

***@phicoding /gen***

![agentgen](../../../../../../translated_images/km/agentgen.a16e7735790f764b.webp)


***@phicoding /image***

![agentimage](../../../../../../translated_images/km/agentimage.f5cb52b45ab7d0d1.webp)


អ្នកអាចទាញយកកូដគំរូ៖ [ចុច](../../../../../../code/09.UpdateSamples/Aug/vscode)

## **ធនធាន**

1. GitHub Models ត្រូវបានបញ្ឈប់។ សូមប្រើ [Microsoft Foundry](https://ai.azure.com) ឬ [Foundry Local](https://learn.microsoft.com/azure/foundry-local/) ជំនួស

2. រៀនអភិវឌ្ឍ Visual Studio Code Extension [https://code.visualstudio.com/api/get-started/your-first-extension](https://code.visualstudio.com/api/get-started/your-first-extension)

3. រៀនអំពី Visual Studio Code Coilot Chat API [https://code.visualstudio.com/api/extension-guides/chat](https://code.visualstudio.com/api/extension-guides/chat)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->