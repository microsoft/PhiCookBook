# **צור סוכן Visual Studio Code Chat Copilot משלך עם Phi-3.5 של GitHub Models**

> [!IMPORTANT]
> **GitHub Models יצא משימוש ב-30 ביולי 2026** ([יומן שינויים של GitHub](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)), לכן נקודת הקצה `https://models.inference.ai.azure.com` והאסימונים של GitHub Models שהשתמשנו בהם במדריך זה כבר לא פעילים. SDK של Azure AI Inference בבטא, שההרחבה משתמשת בו דרך `@azure-rest/ai-inference`, גם הוא [יצא משימוש ב-26 באוגוסט 2026](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> כדי לעקוב אחרי המדריך היום, פרוס מודל Phi ב-[Microsoft Foundry](../../../01.Introduction/02/03.AzureAIFoundry.md) או הרץ אותו במכשיר המקומי עם [Foundry Local](../../../01.Introduction/02/07.FoundryLocal.md), וקרא לו דרך [OpenAI SDK](https://www.npmjs.com/package/openai) במקום `ModelClient` (ראה [מעבר מ-SDK של Azure AI Inference ל-SDK של OpenAI](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)). מחברות הדמו בפייתון שמקושרות למטה עודכנו כבר ל-SDK של OpenAI; קוד ההרחבה ב-TypeScript בדף זה עדיין לא עודכן.

האם אתה משתמש ב-Copilot של Visual Studio Code? במיוחד בצ'אט, אפשר להשתמש בסוכנים שונים כדי לשפר את היכולת ליצור, לכתוב ולתחזק פרויקטים ב-Visual Studio Code. Visual Studio Code מספק API המאפשר לחברות ואנשים פרטיים ליצור סוכנים שונים המבוססים על עסקיהם להרחבת היכולות בתחומים קנייניים שונים. במאמר זה נתמקד ב-**Phi-3.5-mini-instruct (128k)** ו-**Phi-3.5-vision-instruct (128k)** של GitHub Models ליצירת סוכן Visual Studio Code משלך.

## **על Phi-3.5 ב-GitHub Models**

ידוע כי Phi-3/3.5-mini-instruct במשפחת Phi-3/3.5 בעל יכולות חזקות להבנה וליצירת קוד, ויש לו יתרונות על פני Gemma-2-9b ו-Mistral-Nemo-12B-instruct-2407.

![codegen](../../../../../../translated_images/he/codegen.53be1150ee54d969.webp)

הגרסאות האחרונות של GitHub Models כבר מספקות גישה למודלים Phi-3.5-mini-instruct (128k) ו-Phi-3.5-vision-instruct (128k). מפתחים יכולים לגשת אליהם דרך OpenAI SDK, Azure AI Inference SDK ו-REST API.

![gh](../../../../../../translated_images/he/gh.459640c7ceba01d5.webp)

***הערה:*** SDK של Azure AI Inference שהומלץ בגרסה המקורית של המאמר יצא משימוש. השתמש ב-OpenAI SDK עם נקודת קצה של Microsoft Foundry או Foundry Local במקום זאת (ראה ההערה בראש העמוד).

להלן תוצאות של **Phi-3.5-mini-instruct (128k)** ו-**Phi-3.5-vision-instruct (128k)** בתרחיש יצירת קוד לאחר חיבור ל-GitHub Models, והן גם מוכנות לדוגמאות הבאות

**דמו: GitHub Models Phi-3.5-mini-instruct (128k) יצירת קוד מפורום** ([לחץ כאן](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb))

**דמו: GitHub Models Phi-3.5-vision-instruct (128k) יצירת קוד מתמונה** ([לחץ כאן](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb))


## **על סוכן צ'אט של GitHub Copilot**

סוכן צ'אט של GitHub Copilot יכול להשלים משימות שונות בתרחישי פרויקטים שונים על בסיס הקוד. במערכת קיימים ארבעה סוכנים: workspace, github, terminal, vscode

![agent](../../../../../../translated_images/he/agent.3dbb06228f9a6189.webp)

על ידי הוספת שם הסוכן עם '@', ניתן להשלים במהירות את העבודה המתאימה. עבור חברות, אם מוסיפים תוכן עסקי כגון דרישות, קידוד, מפרטי בדיקה ושחרור, ניתן לקבל פונקציות פרטיות ארגוניות מתקדמות יותר מבוססות GitHub Copilot.

סוכן הצ'אט של Visual Studio Code הוציא עכשיו רשמית את ה-API שלו, ומאפשר לחברות או מפתחי ארגונים לפתח סוכנים המבוססים על אקוסיסטמות עסקיות תוכנה שונות. בהתבסס על שיטת פיתוח הרחבות Visual Studio Code, ניתן לגשת בקלות לממשק ה-API של סוכן הצ'אט של Visual Studio Code. ניתן לפתח בהתבסס על תהליך זה

![diagram](../../../../../../translated_images/he/diagram.ca70d2866762f115.webp)

תרחיש הפיתוח תומך בגישה לממשקי API של מודלים צד שלישי (כגון GitHub Models, Azure Model Catalog, ושירותים עצמאיים המבוססים על מודלים בקוד פתוח) וכן בשימוש במודלים gpt-35-turbo, gpt-4 ו-gpt-4o המוצעים על ידי GitHub Copilot.

## **הוסף סוכן @phicoding מבוסס Phi-3.5**

אנו מנסים לשלב את יכולות התכנות של Phi-3.5 להשלים כתיבת קוד, יצירת קוד מתמונה ומשימות נוספות. השלם סוכן המבוסס על Phi-3.5 - @PHI, להלן חלק מהפונקציות

1. יצירת הצגת עצמי מבוססת על GPT-4o שמספק GitHub Copilot דרך הפקודה **@phicoding /help**

2. יצירת קוד לשפות תכנות שונות מבוסס על **Phi-3.5-mini-instruct (128k)** דרך הפקודה **@phicoding /gen**

3. יצירת קוד מבוסס על **Phi-3.5-vision-instruct (128k)** והשלמת תמונה דרך הפקודה **@phicoding /image**

![arch](../../../../../../translated_images/he/arch.5a58a0adfa959a2d.webp)

## **שלבים קשורים**

1. התקן את תמיכת הפיתוח של Visual Studio Code Extension באמצעות npm

```bash

npm install --global yo generator-code 

```
2. צור תוסף Visual Studio Code Extension (בשיטת פיתוח TypeScript, בשם phiext)


```bash

yo code 

```

3. פתח את הפרויקט שנוצר ושנה את package.json. להלן ההנחיות וההגדרות הקשורות, וכן הגדרת GitHub Models. שים לב שצריך להוסיף כאן את אסימון GitHub Models שלך.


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

4. שנה את src/extension.ts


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

6. הרצה

***/help***

![help](../../../../../../translated_images/he/help.04c134d2bf9a9541.webp)

***@phicoding /help***

![agenthelp](../../../../../../translated_images/he/agenthelp.60c68767c941a3fe.webp)

***@phicoding /gen***

![agentgen](../../../../../../translated_images/he/agentgen.a16e7735790f764b.webp)


***@phicoding /image***

![agentimage](../../../../../../translated_images/he/agentimage.f5cb52b45ab7d0d1.webp)


ניתן להוריד דוגמאות קוד: [לחץ כאן](../../../../../../code/09.UpdateSamples/Aug/vscode)

## **משאבים**

1. דגמי GitHub הוסרו משימוש. השתמש ב-[Microsoft Foundry](https://ai.azure.com) או ב-[Foundry Local](https://learn.microsoft.com/azure/foundry-local/) במקום

2. למדו פיתוח הרחבות ל-Visual Studio Code [https://code.visualstudio.com/api/get-started/your-first-extension](https://code.visualstudio.com/api/get-started/your-first-extension)

3. למדו על ממשק ה-API של Visual Studio Code Coilot Chat [https://code.visualstudio.com/api/extension-guides/chat](https://code.visualstudio.com/api/extension-guides/chat)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->