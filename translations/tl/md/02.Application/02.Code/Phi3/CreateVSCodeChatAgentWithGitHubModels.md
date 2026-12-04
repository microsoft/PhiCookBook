# **Gumawa ng sarili mong Visual Studio Code Chat Copilot Agent gamit ang Phi-3.5 ng GitHub Models**

> [!IMPORTANT]
> **Ang GitHub Models ay na-retire noong Hulyo 30, 2026** ([GitHub changelog](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)), kaya ang `https://models.inference.ai.azure.com` endpoint at mga token ng GitHub Models na ginamit sa walkthrough na ito ay hindi na gumagana. Ang Azure AI Inference beta SDK, na ginagamit ng extension sa pamamagitan ng `@azure-rest/ai-inference`, ay [na-retire din noong Agosto 26, 2026](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> Upang sundan ang walkthrough na ito ngayon, mag-deploy ng Phi model sa [Microsoft Foundry](../../../01.Introduction/02/03.AzureAIFoundry.md) o magpatakbo nito on-device gamit ang [Foundry Local](../../../01.Introduction/02/07.FoundryLocal.md), at tawagan ito gamit ang [OpenAI SDK](https://www.npmjs.com/package/openai) sa halip na `ModelClient` (tingnan ang [Migrate from Azure AI Inference SDK to OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)). Ang mga Python demo notebook na nakalink sa ibaba ay na-update na sa OpenAI SDK; ang TypeScript extension code sa pahinang ito ay hindi pa na-update.

Ginagamit mo ba ang Visual Studio Code Copilot? Lalo na sa Chat, maaari kang gumamit ng iba't ibang mga agent upang mapabuti ang kakayahan sa paggawa, pagsusulat, at pangangalaga ng mga proyekto sa Visual Studio Code. Nagbibigay ang Visual Studio Code ng API na nagpapahintulot sa mga kumpanya at indibidwal na gumawa ng iba't ibang mga agent batay sa kanilang negosyo upang mapalawak ang kanilang mga kakayahan sa iba't ibang natatanging larangan. Sa artikulong ito, tututok tayo sa **Phi-3.5-mini-instruct (128k)** at **Phi-3.5-vision-instruct (128k)** ng GitHub Models upang gumawa ng sarili mong Visual Studio Code Agent.

## **Tungkol sa Phi-3.5 sa GitHub Models**

Alam natin na ang Phi-3/3.5-mini-instruct sa Phi-3/3.5 Family ay may malakas na kakayahan sa pag-unawa at pagbuo ng code, at may mga kalamangan kumpara sa Gemma-2-9b at Mistral-Nemo-12B-instruct-2407.

![codegen](../../../../../../translated_images/tl/codegen.53be1150ee54d969.webp)

Ang pinakabagong GitHub Models ay nagbibigay na ng access sa Phi-3.5-mini-instruct (128k) at Phi-3.5-vision-instruct (128k) na mga modelo. Maaaring ma-access ng mga developer ang mga ito sa pamamagitan ng OpenAI SDK, Azure AI Inference SDK, at REST API.

![gh](../../../../../../translated_images/tl/gh.459640c7ceba01d5.webp)

***Tandaan: *** Ang Azure AI Inference SDK na inirerekomenda sa orihinal na bersyon ng artikulong ito ay na-retire na. Gumamit na sa halip ng OpenAI SDK kasama ang Microsoft Foundry o Foundry Local endpoint (tingnan ang tala sa itaas ng pahinang ito).

Ang mga sumusunod ay mga resulta ng **Phi-3.5-mini-instruct (128k)** at **Phi-3.5-vision-instruct (128k)** sa senaryong pagbuo ng code matapos ma-dock sa GitHub Models, at bilang paghahanda sa mga sumusunod na halimbawa

**Demo: GitHub Models Phi-3.5-mini-instruct (128k) na bumubuo ng code mula sa Prompt** ([i-click ang link na ito](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb))

**Demo: GitHub Models Phi-3.5-vision-instruct (128k) na bumubuo ng code mula sa Imahe** ([i-click ang link na ito](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb))


## **Tungkol sa GitHub Copilot Chat Agent**

Ang GitHub Copilot Chat Agent ay maaaring tumapos ng iba't ibang gawain sa iba't ibang scenario ng proyekto batay sa code. Ang sistema ay may apat na agent: workspace, github, terminal, vscode

![agent](../../../../../../translated_images/tl/agent.3dbb06228f9a6189.webp)

Sa pamamagitan ng pagdagdag ng pangalan ng agent gamit ang ‘@’, maaari mong mabilis na matapos ang kaukulang trabaho. Para sa mga kumpanya, kung magdadagdag ka ng nilalaman na may kaugnayan sa iyong negosyo tulad ng mga pangangailangan, coding, test specifications, at release, maaari kang magkaroon ng mas makapangyarihang enterprise private functions batay sa GitHub Copilot.

Ang Visual Studio Code Chat Agent ay opisyal nang naglabas ng API nito, na nagpapahintulot sa mga kumpanya o mga enterprise developer na bumuo ng mga agent base sa iba't ibang ekosistema ng software sa negosyo. Batay sa paraan ng pag-develop gamit ang Visual Studio Code Extension Development, madali nating ma-access ang interface ng Visual Studio Code Chat Agent API. Maaari tayong magdevelop base sa prosesong ito

![diagram](../../../../../../translated_images/tl/diagram.ca70d2866762f115.webp)

Ang senaryo ng pag-develop ay maaaring suportahan ang pag-access sa mga API ng third-party na modelo (tulad ng GitHub Models, Azure Model Catalog, at sariling serbisyo na nakabase sa open source models) at maaari ring gamitin ang gpt-35-turbo, gpt-4, at gpt-4o na mga modelo na ibinigay ng GitHub Copilot.

## **Magdagdag ng Agent @phicoding base sa Phi-3.5**

Sinusubukan naming isama ang mga kakayahan sa programming ng Phi-3.5 para tapusin ang pagsusulat ng code, paggawa ng code mula sa imahe at iba pang mga gawain. Gumawa ng isang Agent na nakasentro sa Phi-3.5 - @PHI, ang mga sumusunod ay ilan sa mga function

1. Gumawa ng self-introduction gamit ang GPT-4o na ibinigay ng GitHub Copilot sa pamamagitan ng **@phicoding /help** na command

2. Gumawa ng code para sa iba't ibang programming language batay sa **Phi-3.5-mini-instruct (128k)** sa pamamagitan ng **@phicoding /gen** na command

3. Gumawa ng code batay sa **Phi-3.5-vision-instruct (128k)** at kumpletuhin ang imahe gamit ang **@phicoding /image** na command

![arch](../../../../../../translated_images/tl/arch.5a58a0adfa959a2d.webp)

## **Mga Kaugnay na Hakbang**

1. Mag-install ng suporta para sa Visual Studio Code Extension development gamit ang npm

```bash

npm install --global yo generator-code 

```
2. Gumawa ng Visual Studio Code Extension plugin (gamit ang Typescript development mode, pinangalanang phiext)


```bash

yo code 

```

3. Buksan ang nagawang proyekto at baguhin ang package.json. Narito ang mga kaugnay na tagubilin at mga configuration, pati na rin ang configuration para sa GitHub Models. Tandaan na kailangan mong ilagay ang iyong GitHub Models token dito.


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

4. Baguhin ang src/extension.ts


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

6. Pagpapatakbo

***/help***

![help](../../../../../../translated_images/tl/help.04c134d2bf9a9541.webp)

***@phicoding /help***

![agenthelp](../../../../../../translated_images/tl/agenthelp.60c68767c941a3fe.webp)

***@phicoding /gen***

![agentgen](../../../../../../translated_images/tl/agentgen.a16e7735790f764b.webp)


***@phicoding /image***

![agentimage](../../../../../../translated_images/tl/agentimage.f5cb52b45ab7d0d1.webp)


Maaari mong i-download ang sample na code :[i-click](../../../../../../code/09.UpdateSamples/Aug/vscode)

## **Mga Resources**

1. Na-retire na ang GitHub Models. Gumamit ng [Microsoft Foundry](https://ai.azure.com) o [Foundry Local](https://learn.microsoft.com/azure/foundry-local/) sa halip

2. Matutunan ang Visual Studio Code Extension Development [https://code.visualstudio.com/api/get-started/your-first-extension](https://code.visualstudio.com/api/get-started/your-first-extension)

3. Matutunan tungkol sa Visual Studio Code Coilot Chat API [https://code.visualstudio.com/api/extension-guides/chat](https://code.visualstudio.com/api/extension-guides/chat)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->