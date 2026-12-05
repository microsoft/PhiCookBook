# **Krijat Your Own Visual Studio Code Chat Copilot Agent Wit Phi-3.5 by GitHub Models**

> [!IMPORTANT]
> **GitHub Models don stop for July 30, 2026** ([GitHub changelog](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)), so dat `https://models.inference.ai.azure.com` endpoint and GitHub Models tokens wey we dey use for dis walkthrough no dey work again. The Azure AI Inference beta SDK, wey di extension dey use thru `@azure-rest/ai-inference`, e too don [stop for August 26, 2026](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> If you wan follow dis walkthrough today, you fit deploy Phi model for [Microsoft Foundry](../../../01.Introduction/02/03.AzureAIFoundry.md) or run am for your device wit [Foundry Local](../../../01.Introduction/02/07.FoundryLocal.md), then call am wit the [OpenAI SDK](https://www.npmjs.com/package/openai) instead of `ModelClient` (see [Migrate from Azure AI Inference SDK to OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)). The Python demo notebooks wey dey linked below don already change to OpenAI SDK; but di TypeScript extension code for dis page never update yet.

You dey use Visual Studio Code Copilot? Especially for Chat, you fit use different agents to make your ability to create, write, and maintain projects for Visual Studio Code beta well well. Visual Studio Code get API wey companies and individuals fit use to create different agents based on their business so them fit expand their powers for different special fields. For dis article, we go focus on **Phi-3.5-mini-instruct (128k)** and **Phi-3.5-vision-instruct (128k)** of GitHub Models to help you create your own Visual Studio Code Agent.

## **About Phi-3.5 for GitHub Models**

We sabi sey Phi-3/3.5-mini-instruct for Phi-3/3.5 Family get strong power for understanding code and also to create code, and e dey pass Gemma-2-9b and Mistral-Nemo-12B-instruct-2407 for some areas.

![codegen](../../../../../../translated_images/pcm/codegen.53be1150ee54d969.webp)

Di latest GitHub Models don already give us access to Phi-3.5-mini-instruct (128k) and Phi-3.5-vision-instruct (128k) models. Developers fit reach dem thru OpenAI SDK, Azure AI Inference SDK, and REST API.

![gh](../../../../../../translated_images/pcm/gh.459640c7ceba01d5.webp)

***Note: *** The Azure AI Inference SDK wey dem recommend for original article don stop. Use OpenAI SDK wit Microsoft Foundry or Foundry Local endpoint instead (see di note for top of dis page).

Here na di results for **Phi-3.5-mini-instruct (128k)** and **Phi-3.5-vision-instruct (128k)** for code generation after dem join di GitHub Models, plus e go help wit di example wey follow.

**Demo: GitHub Models Phi-3.5-mini-instruct (128k) generate code from Prompt** ([click dis link](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb))

**Demo: GitHub Models Phi-3.5-vision-instruct (128k) generate code from Image** ([click dis link](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb))


## **About GitHub Copilot Chat Agent**

GitHub Copilot Chat Agent fit finish different work for different project scenario based on di code. Di system get four agents: workspace, github, terminal, vscode

![agent](../../../../../../translated_images/pcm/agent.3dbb06228f9a6189.webp)

If you add di name of di agent wit '@', you fit quickly complete di work wey e suppose do. For companies, if you add your own business content like requirements, coding, test specs, and release, your company fit get more powerful private functions based on GitHub Copilot.

Visual Studio Code Chat Agent don officially release im API so companies or developers for companies fit develop agents based on different software business systems. Based on how dem dey develop Visual Studio Code Extension, e easy to use Visual Studio Code Chat Agent API. We fit dey build based on dis process

![diagram](../../../../../../translated_images/pcm/diagram.ca70d2866762f115.webp)

Di development fit support access to third-party model APIs (like GitHub Models, Azure Model Catalog, and self-built services wey dey use open source models) and fit also use gpt-35-turbo, gpt-4, and gpt-4o models wey GitHub Copilot provide.

## **Add Agent @phicoding based on Phi-3.5**

We try to put together programming skills of Phi-3.5 to finish code writing, image generation code and other work. We complete one Agent about Phi-3.5 - @PHI, below na some functions

1. Generate self-introduction based on GPT-4o wey GitHub Copilot provide using **@phicoding /help** command

2. Generate code for different programming languages based on **Phi-3.5-mini-instruct (128k)** using **@phicoding /gen** command

3. Generate code using **Phi-3.5-vision-instruct (128k)** and image complete work thru **@phicoding /image** command

![arch](../../../../../../translated_images/pcm/arch.5a58a0adfa959a2d.webp)

## **Related steps**

1. Install Visual Studio Code Extension development support using npm

```bash

npm install --global yo generator-code 

```
2. Create Visual Studio Code Extension plugin (use Typescript development mode, name na phiext)


```bash

yo code 

```

3. Open the project wey you create and change package.json. Here na instructions and configurations wey relate, plus configuration for GitHub Models. Make sure say you add your GitHub Models token here.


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

4. Change src/extension.ts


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

6. To run am

***/help***

![help](../../../../../../translated_images/pcm/help.04c134d2bf9a9541.webp)

***@phicoding /help***

![agenthelp](../../../../../../translated_images/pcm/agenthelp.60c68767c941a3fe.webp)

***@phicoding /gen***

![agentgen](../../../../../../translated_images/pcm/agentgen.a16e7735790f764b.webp)


***@phicoding /image***

![agentimage](../../../../../../translated_images/pcm/agentimage.f5cb52b45ab7d0d1.webp)


You fit download sample code :[click](../../../../../../code/09.UpdateSamples/Aug/vscode)

## **Resources**

1. GitHub Models don stop. Use [Microsoft Foundry](https://ai.azure.com) or [Foundry Local](https://learn.microsoft.com/azure/foundry-local/) instead

2. Learn Visual Studio Code Extension Development [https://code.visualstudio.com/api/get-started/your-first-extension](https://code.visualstudio.com/api/get-started/your-first-extension)

3. Learn about Visual Studio Code Coilot Chat API [https://code.visualstudio.com/api/extension-guides/chat](https://code.visualstudio.com/api/extension-guides/chat)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->