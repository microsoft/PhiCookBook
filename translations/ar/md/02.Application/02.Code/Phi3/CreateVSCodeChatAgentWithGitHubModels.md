# **أنشئ وكيل دردشة مساعد Visual Studio Code الخاص بك باستخدام Phi-3.5 من نماذج GitHub**

> [!IMPORTANT]
> **تم إنهاء خدمة GitHub Models في 30 يوليو 2026** ([سجل التغييرات في GitHub](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/))، لذا فإن نقطة النهاية `https://models.inference.ai.azure.com` ورموز GitHub Models المستخدمة في هذا الشرح لم تعد تعمل. كما تم إيقاف بيتا SDK الخاص بـ Azure AI Inference، والذي يستخدمه الامتداد من خلال `@azure-rest/ai-inference`، في [26 أغسطس 2026](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> لمتابعة هذا الشرح اليوم، قم بنشر نموذج Phi في [Microsoft Foundry](../../../01.Introduction/02/03.AzureAIFoundry.md) أو تشغيله على الجهاز باستخدام [Foundry Local](../../../01.Introduction/02/07.FoundryLocal.md)، واستدعائه باستخدام [OpenAI SDK](https://www.npmjs.com/package/openai) بدلاً من `ModelClient` (انظر [الترحيل من Azure AI Inference SDK إلى OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)). تم تحديث دفاتر ملاحظات العروض التوضيحية بلغة بايثون المرتبطة أدناه بالفعل إلى OpenAI SDK؛ أما كود الامتداد بلغة TypeScript على هذه الصفحة فلم يتم تحديثه بعد.

هل تستخدم Visual Studio Code Copilot؟ خاصة في الدردشة، يمكنك استخدام وكلاء مختلفين لتحسين القدرة على إنشاء وكتابة وصيانة المشاريع في Visual Studio Code. توفر Visual Studio Code واجهة برمجة تطبيقات تسمح للشركات والأفراد بإنشاء وكلاء مختلفين بناءً على أعمالهم لتوسيع قدراتهم في مجالات حصرية مختلفة. في هذه المقالة، سنركز على **Phi-3.5-mini-instruct (128k)** و **Phi-3.5-vision-instruct (128k)** من GitHub Models لإنشاء وكيل Visual Studio Code الخاص بك.

## **حول Phi-3.5 على GitHub Models**

نعلم أن Phi-3/3.5-mini-instruct في عائلة Phi-3/3.5 يمتلك قدرات قوية في فهم وتوليد الأكواد، وله ميزات مقارنة بـ Gemma-2-9b و Mistral-Nemo-12B-instruct-2407.

![codegen](../../../../../../translated_images/ar/codegen.53be1150ee54d969.webp)

توفر أحدث نماذج GitHub بالفعل الوصول إلى نماذج Phi-3.5-mini-instruct (128k) وPhi-3.5-vision-instruct (128k). يمكن للمطورين الوصول إليها من خلال OpenAI SDK وAzure AI Inference SDK وREST API.

![gh](../../../../../../translated_images/ar/gh.459640c7ceba01d5.webp)

***ملاحظة:*** تم تقاعد Azure AI Inference SDK الموصى به في النسخة الأصلية من هذه المقالة. استخدم OpenAI SDK مع نقطة النهاية Microsoft Foundry أو Foundry Local بدلاً من ذلك (انظر الملاحظة في أعلى هذه الصفحة).

فيما يلي نتائج **Phi-3.5-mini-instruct (128k)** و **Phi-3.5-vision-instruct (128k)** في سيناريو توليد الأكواد بعد الربط مع نماذج GitHub، وكذلك التحضير للأمثلة التالية

**عرض توضيحي: نماذج GitHub Phi-3.5-mini-instruct (128k) تولد الكود من موجه** ([انقر هذا الرابط](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb))

**عرض توضيحي: نماذج GitHub Phi-3.5-vision-instruct (128k) تولد الكود من صورة** ([انقر هذا الرابط](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb))


## **حول وكيل دردشة GitHub Copilot**

يمكن لوكيل محادثة GitHub Copilot إكمال مهام مختلفة في سيناريوهات مشاريع مختلفة بناءً على الشفرة. يمتلك النظام أربعة وكلاء: مساحة العمل، github، الطرفية، vscode

![agent](../../../../../../translated_images/ar/agent.3dbb06228f9a6189.webp)

بإضافة اسم الوكيل مع ‘@’، يمكنك إكمال العمل المقابل بسرعة. بالنسبة للمؤسسات، إذا أضفت محتوى متعلق بأعمالك مثل المتطلبات، الترميز، مواصفات الاختبار، والإصدار، يمكنك الحصول على وظائف خاصة مؤسسية أكثر قوة بناءً على GitHub Copilot.

تم الآن إصدار واجهة برمجة التطبيقات لوكيل محادثة Visual Studio Code رسميًا، مما يسمح للمؤسسات أو مطوري المؤسسات بتطوير وكلاء استنادًا إلى أنظمة بيئة الأعمال البرمجية المختلفة. بناءً على طريقة تطوير امتداد Visual Studio Code، يمكنك الوصول بسهولة إلى واجهة تطبيق API لوكيل محادثة Visual Studio Code. يمكننا التطوير اعتمادًا على هذه العملية

![diagram](../../../../../../translated_images/ar/diagram.ca70d2866762f115.webp)

يمكن لسيناريو التطوير دعم الوصول إلى واجهات برمجة تطبيقات نماذج الطرف الثالث (مثل نماذج GitHub، كتالوج نماذج Azure، والخدمات المبنية ذاتيًا استنادًا إلى النماذج مفتوحة المصدر) كما يمكنه أيضًا استخدام نماذج gpt-35-turbo، gpt-4، و gpt-4o المقدمة من GitHub Copilot.

## **إضافة وكيل @phicoding بناءً على Phi-3.5**

نحاول دمج قدرات البرمجة لـ Phi-3.5 لإكمال كتابة الشفرة، شفرة توليد الصور، ومهام أخرى. إكمال وكيل مبني حول Phi-3.5 - @PHI، فيما يلي بعض الوظائف

1. توليد مقدمة ذاتية استنادًا إلى GPT-4o المقدمة من GitHub Copilot عبر الأمر **@phicoding /help**

2. توليد شفرة بلغات برمجة مختلفة استنادًا إلى **Phi-3.5-mini-instruct (128k)** عبر الأمر **@phicoding /gen**

3. توليد الشفرة استنادًا إلى **Phi-3.5-vision-instruct (128k)** وإكمال الصور عبر الأمر **@phicoding /image**

![arch](../../../../../../translated_images/ar/arch.5a58a0adfa959a2d.webp)

## **الخطوات المتعلقة**

1. تثبيت دعم تطوير امتداد Visual Studio Code باستخدام npm

```bash

npm install --global yo generator-code 

```
2. إنشاء مكوّن امتداد Visual Studio Code (باستخدام وضع تطوير Typescript، باسم phiext)


```bash

yo code 

```

3. فتح المشروع الذي تم إنشاؤه وتعديل package.json. هنا توجد التعليمات والتكوينات المتعلقة، بالإضافة إلى تكوين نماذج GitHub. لاحظ أنه يجب إضافة رمز نماذج GitHub الخاص بك هنا.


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

4. تعديل src/extension.ts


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

6. التشغيل

***/help***

![help](../../../../../../translated_images/ar/help.04c134d2bf9a9541.webp)

***@phicoding /help***

![agenthelp](../../../../../../translated_images/ar/agenthelp.60c68767c941a3fe.webp)

***@phicoding /gen***

![agentgen](../../../../../../translated_images/ar/agentgen.a16e7735790f764b.webp)


***@phicoding /image***

![agentimage](../../../../../../translated_images/ar/agentimage.f5cb52b45ab7d0d1.webp)


يمكنك تحميل شفرة النموذج :[انقر](../../../../../../code/09.UpdateSamples/Aug/vscode)

## **الموارد**

1. تم تقاعد نماذج GitHub. استخدم [Microsoft Foundry](https://ai.azure.com) أو [Foundry Local](https://learn.microsoft.com/azure/foundry-local/) بدلاً من ذلك

٢. تعلم تطوير امتدادات Visual Studio Code [https://code.visualstudio.com/api/get-started/your-first-extension](https://code.visualstudio.com/api/get-started/your-first-extension)

٣. تعرّف على واجهة برمجة تطبيقات Visual Studio Code Coilot Chat [https://code.visualstudio.com/api/extension-guides/chat](https://code.visualstudio.com/api/extension-guides/chat)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->