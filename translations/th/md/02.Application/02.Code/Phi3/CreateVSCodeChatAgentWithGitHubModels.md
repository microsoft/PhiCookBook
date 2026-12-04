# **สร้าง Visual Studio Code Chat Copilot Agent ของคุณเองด้วย Phi-3.5 โดย GitHub Models**

> [!IMPORTANT]
> **GitHub Models ถูกยกเลิกในวันที่ 30 กรกฎาคม 2026** ([GitHub changelog](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)) ดังนั้น endpoint `https://models.inference.ai.azure.com` และโทเค็น GitHub Models ที่ใช้ในบทแนะนำนี้จะไม่สามารถใช้งานได้อีกต่อไป SDK รุ่นเบต้า Azure AI Inference ซึ่งส่วนขยายใช้ผ่าน `@azure-rest/ai-inference` ก็ถูก [ยกเลิกในวันที่ 26 สิงหาคม 2026](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages) ด้วยเช่นกัน
>
> เพื่อทำตามบทแนะนำนี้ได้ในปัจจุบัน ให้ปรับใช้โมเดล Phi ใน [Microsoft Foundry](../../../01.Introduction/02/03.AzureAIFoundry.md) หรือรันบนอุปกรณ์โดยใช้ [Foundry Local](../../../01.Introduction/02/07.FoundryLocal.md) และเรียกใช้ด้วย [OpenAI SDK](https://www.npmjs.com/package/openai) แทน `ModelClient` (ดูที่ [ย้ายจาก Azure AI Inference SDK ไปเป็น OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)) ไฟล์โน้ตบุ๊คตัวอย่าง Python ที่ลิงก์ด้านล่างนี้ได้รับการอัปเดตเป็น OpenAI SDK แล้ว ส่วนโค้ดส่วนขยาย TypeScript บนหน้านี้ยังไม่ได้อัปเดต

คุณใช้ Visual Studio Code Copilot อยู่หรือไม่? โดยเฉพาะใน Chat คุณสามารถใช้เอเจนต์หลายแบบเพื่อเพิ่มความสามารถในการสร้าง เขียน และดูแลรักษาโปรเจกต์ใน Visual Studio Code Visual Studio Code มี API ที่ช่วยให้องค์กรและบุคคลสร้างเอเจนต์ต่าง ๆ ตามธุรกิจของพวกเขาเพื่อขยายความสามารถในสาขาเฉพาะด้านต่าง ๆ ในบทความนี้ เราจะเน้นที่ **Phi-3.5-mini-instruct (128k)** และ **Phi-3.5-vision-instruct (128k)** ของ GitHub Models เพื่อสร้าง Visual Studio Code Agent ของคุณเอง

## **เกี่ยวกับ Phi-3.5 บน GitHub Models**

เราทราบว่า Phi-3/3.5-mini-instruct ในตระกูล Phi-3/3.5 มีความเข้าใจและสร้างโค้ดได้อย่างแข็งแกร่ง และเหนือกว่า Gemma-2-9b และ Mistral-Nemo-12B-instruct-2407

![codegen](../../../../../../translated_images/th/codegen.53be1150ee54d969.webp)

GitHub Models รุ่นล่าสุดเปิดให้เข้าถึงโมเดล Phi-3.5-mini-instruct (128k) และ Phi-3.5-vision-instruct (128k) แล้ว นักพัฒนาสามารถเข้าถึงผ่าน OpenAI SDK, Azure AI Inference SDK, และ REST API

![gh](../../../../../../translated_images/th/gh.459640c7ceba01d5.webp)

***หมายเหตุ:*** SDK Azure AI Inference ที่แนะนำในเวอร์ชันเดิมของบทความนี้ถูกยกเลิกแล้ว ให้ใช้ OpenAI SDK ร่วมกับ Microsoft Foundry หรือ Foundry Local แทน (ดูหมายเหตุบนสุดของหน้านี้)

ต่อไปนี้เป็นผลลัพธ์ของ **Phi-3.5-mini-instruct (128k)** และ **Phi-3.5-vision-instruct (128k)** ในสถานการณ์การสร้างโค้ดหลังจากเชื่อมต่อกับ GitHub Models และยังจัดเตรียมสำหรับตัวอย่างต่อไปนี้

**สาธิต: GitHub Models Phi-3.5-mini-instruct (128k) สร้างโค้ดจาก Prompt** ([คลิกที่นี่](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb))

**สาธิต: GitHub Models Phi-3.5-vision-instruct (128k) สร้างโค้ดจากรูปภาพ** ([คลิกที่นี่](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb))


## **เกี่ยวกับ GitHub Copilot Chat Agent**

GitHub Copilot Chat Agent สามารถทำงานต่าง ๆ ให้สำเร็จตามสถานการณ์โปรเจกต์ที่ต่างกันบนพื้นฐานของโค้ด ระบบมีเอเจนต์สี่ตัว: workspace, github, terminal, vscode

![agent](../../../../../../translated_images/th/agent.3dbb06228f9a6189.webp)

โดยการเพิ่มชื่อเอเจนต์ด้วย ‘@’ คุณสามารถทำงานที่เกี่ยวข้องได้อย่างรวดเร็ว สำหรับองค์กร หากเพิ่มเนื้อหาที่เกี่ยวข้องกับธุรกิจของคุณ เช่น ความต้องการ การเขียนโค้ด ข้อกำหนดการทดสอบ และการปล่อย คุณจะมีฟังก์ชันส่วนตัวแบบองค์กรที่ทรงพลังขึ้นตาม GitHub Copilot

Visual Studio Code Chat Agent ได้เปิดตัว API อย่างเป็นทางการแล้ว ทำให้องค์กรหรือผู้พัฒนาระดับองค์กรสามารถพัฒนาเอเจนต์บนระบบนิเวศธุรกิจซอฟต์แวร์ที่แตกต่างกัน ตามวิธีการพัฒนา Visual Studio Code Extension Development คุณสามารถเข้าถึงอินเทอร์เฟซของ Visual Studio Code Chat Agent API ได้อย่างง่ายดาย เราสามารถพัฒนาตามกระบวนการนี้

![diagram](../../../../../../translated_images/th/diagram.ca70d2866762f115.webp)

สถานการณ์การพัฒนาสามารถรองรับการเข้าถึง API โมเดลของบุคคลที่สาม (เช่น GitHub Models, Azure Model Catalog, และบริการที่สร้างเองบนฐานโมเดลโอเพนซอร์ส) และยังสามารถใช้โมเดล gpt-35-turbo, gpt-4, และ gpt-4o ที่ GitHub Copilot ให้บริการ

## **เพิ่ม Agent @phicoding บนพื้นฐาน Phi-3.5**

เราพยายามรวมความสามารถการเขียนโปรแกรมของ Phi-3.5 เพื่อทำงานเขียนโค้ด สร้างโค้ดจากภาพ และงานอื่น ๆ ให้สำเร็จ สร้าง Agent ที่อาศัย Phi-3.5 - @PHI ต่อไปนี้เป็นบางฟังก์ชัน

1. สร้างการแนะนำตัวเองตาม GPT-4o ที่ GitHub Copilot ให้บริการ ผ่านคำสั่ง **@phicoding /help**

2. สร้างโค้ดสำหรับภาษาโปรแกรมต่าง ๆ ตาม **Phi-3.5-mini-instruct (128k)** ผ่านคำสั่ง **@phicoding /gen**

3. สร้างโค้ดด้วย **Phi-3.5-vision-instruct (128k)** และการทำงานเสร็จภาพผ่านคำสั่ง **@phicoding /image**

![arch](../../../../../../translated_images/th/arch.5a58a0adfa959a2d.webp)

## **ขั้นตอนที่เกี่ยวข้อง**

1. ติดตั้งเครื่องมือสนับสนุนการพัฒนา Visual Studio Code Extension โดยใช้ npm

```bash

npm install --global yo generator-code 

```
2. สร้างปลั๊กอิน Visual Studio Code Extension (ใช้โหมดพัฒนา Typescript ชื่อ phiext)


```bash

yo code 

```

3. เปิดโปรเจกต์ที่สร้างขึ้นและแก้ไข package.json นี่คือคำแนะนำและการตั้งค่าที่เกี่ยวข้อง รวมถึงการตั้งค่า GitHub Models โปรดทราบว่าคุณต้องเพิ่มโทเค็น GitHub Models ของคุณที่นี่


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

4. แก้ไข src/extension.ts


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

6. การรัน

***/help***

![help](../../../../../../translated_images/th/help.04c134d2bf9a9541.webp)

***@phicoding /help***

![agenthelp](../../../../../../translated_images/th/agenthelp.60c68767c941a3fe.webp)

***@phicoding /gen***

![agentgen](../../../../../../translated_images/th/agentgen.a16e7735790f764b.webp)


***@phicoding /image***

![agentimage](../../../../../../translated_images/th/agentimage.f5cb52b45ab7d0d1.webp)


คุณสามารถดาวน์โหลดโค้ดตัวอย่างได้ที่ :[คลิก](../../../../../../code/09.UpdateSamples/Aug/vscode)

## **แหล่งข้อมูล**

1. GitHub Models ถูกยกเลิกแล้ว ให้ใช้ [Microsoft Foundry](https://ai.azure.com) หรือ [Foundry Local](https://learn.microsoft.com/azure/foundry-local/) แทน

2. เรียนรู้การพัฒนา Visual Studio Code Extension [https://code.visualstudio.com/api/get-started/your-first-extension](https://code.visualstudio.com/api/get-started/your-first-extension)

3. เรียนรู้เกี่ยวกับ Visual Studio Code Coilot Chat API [https://code.visualstudio.com/api/extension-guides/chat](https://code.visualstudio.com/api/extension-guides/chat)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->