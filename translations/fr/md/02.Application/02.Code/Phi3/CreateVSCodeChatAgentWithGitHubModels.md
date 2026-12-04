# **Créez votre propre agent Visual Studio Code Chat Copilot avec Phi-3.5 de GitHub Models**

> [!IMPORTANT]
> **GitHub Models a été retiré le 30 juillet 2026** ([journal des changements GitHub](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)), donc le point de terminaison `https://models.inference.ai.azure.com` et les jetons GitHub Models utilisés dans ce tutoriel ne fonctionnent plus. Le SDK bêta Azure AI Inference, que l’extension utilise via `@azure-rest/ai-inference`, a également été [retiré le 26 août 2026](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> Pour suivre ce tutoriel aujourd’hui, déployez un modèle Phi dans [Microsoft Foundry](../../../01.Introduction/02/03.AzureAIFoundry.md) ou exécutez-en un localement avec [Foundry Local](../../../01.Introduction/02/07.FoundryLocal.md), et appelez-le avec le [OpenAI SDK](https://www.npmjs.com/package/openai) au lieu de `ModelClient` (voir [Passer du SDK Azure AI Inference au SDK OpenAI](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)). Les notebooks de démonstration Python liés ci-dessous ont déjà été mis à jour au SDK OpenAI ; le code d’extension TypeScript sur cette page n’a pas encore été mis à jour.

Utilisez-vous Visual Studio Code Copilot ? Surtout dans Chat, vous pouvez utiliser différents agents pour améliorer la capacité à créer, écrire et maintenir des projets dans Visual Studio Code. Visual Studio Code offre une API permettant aux entreprises et aux particuliers de créer différents agents selon leur activité afin d'étendre leurs capacités dans différents domaines propriétaires. Dans cet article, nous allons nous concentrer sur **Phi-3.5-mini-instruct (128k)** et **Phi-3.5-vision-instruct (128k)** de GitHub Models pour créer votre propre agent Visual Studio Code.

## **À propos de Phi-3.5 sur GitHub Models**

Nous savons que Phi-3/3.5-mini-instruct dans la famille Phi-3/3.5 possède de fortes capacités de compréhension et de génération de code, et présente des avantages par rapport à Gemma-2-9b et Mistral-Nemo-12B-instruct-2407.

![codegen](../../../../../../translated_images/fr/codegen.53be1150ee54d969.webp)

Les derniers GitHub Models fournissent déjà l’accès aux modèles Phi-3.5-mini-instruct (128k) et Phi-3.5-vision-instruct (128k). Les développeurs peuvent y accéder via le SDK OpenAI, le SDK Azure AI Inference et l’API REST.

![gh](../../../../../../translated_images/fr/gh.459640c7ceba01d5.webp)

***Note :*** Le SDK Azure AI Inference recommandé dans la version originale de cet article a été retiré. Utilisez plutôt le SDK OpenAI avec un point de terminaison Microsoft Foundry ou Foundry Local (voir la note en haut de cette page).

Voici les résultats de **Phi-3.5-mini-instruct (128k)** et **Phi-3.5-vision-instruct (128k)** dans le scénario de génération de code après intégration avec GitHub Models, en préparation pour les exemples suivants.

**Démo : GitHub Models Phi-3.5-mini-instruct (128k) génère du code à partir d’un prompt** ([cliquez sur ce lien](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb))

**Démo : GitHub Models Phi-3.5-vision-instruct (128k) génère du code à partir d’une image** ([cliquez sur ce lien](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb))


## **À propos de GitHub Copilot Chat Agent**

GitHub Copilot Chat Agent peut accomplir différentes tâches dans différents scénarios de projet basés sur le code. Le système comprend quatre agents : workspace, github, terminal, vscode

![agent](../../../../../../translated_images/fr/agent.3dbb06228f9a6189.webp)

En ajoutant le nom de l’agent précédé de ‘@’, vous pouvez accomplir rapidement le travail correspondant. Pour les entreprises, si vous ajoutez vos contenus métier tels que exigences, codage, spécifications de test et déploiement, vous pouvez disposer de fonctions privées d’entreprise plus puissantes basées sur GitHub Copilot.

L’agent Visual Studio Code Chat a officiellement publié son API, permettant aux entreprises ou développeurs d’entreprise de développer des agents basés sur différents écosystèmes logiciels d’affaires. Selon la méthode de développement de Visual Studio Code Extension Development, vous pouvez accéder facilement à l’interface de l’API Visual Studio Code Chat Agent. Nous pouvons développer en suivant ce processus.

![diagram](../../../../../../translated_images/fr/diagram.ca70d2866762f115.webp)

Le scénario de développement supporte l’accès aux API de modèles tiers (comme GitHub Models, Azure Model Catalog et des services auto-hébergés basés sur des modèles open source) et peut aussi utiliser les modèles gpt-35-turbo, gpt-4, et gpt-4o fournis par GitHub Copilot.

## **Ajoutez un agent @phicoding basé sur Phi-3.5**

Nous tentons d’intégrer les capacités de programmation de Phi-3.5 pour accomplir des tâches d’écriture de code, de génération de code image et autres. Complétez un agent construit autour de Phi-3.5 - @PHI, voici quelques fonctions :

1. Générer une auto-présentation basée sur GPT-4o fournie par GitHub Copilot via la commande **@phicoding /help**

2. Générer du code pour différents langages de programmation basé sur **Phi-3.5-mini-instruct (128k)** via la commande **@phicoding /gen**

3. Générer du code basé sur **Phi-3.5-vision-instruct (128k)** et compléter image via la commande **@phicoding /image**

![arch](../../../../../../translated_images/fr/arch.5a58a0adfa959a2d.webp)

## **Étapes associées**

1. Installez le support de développement d’extension Visual Studio Code avec npm

```bash

npm install --global yo generator-code 

```
2. Créez un plugin d’extension Visual Studio Code (en mode développement Typescript, nommé phiext)


```bash

yo code 

```

3. Ouvrez le projet créé et modifiez package.json. Voici les instructions et configurations associées, ainsi que la configuration de GitHub Models. Notez que vous devez ajouter votre jeton GitHub Models ici.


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

4. Modifiez src/extension.ts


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

6. Exécution

***/help***

![help](../../../../../../translated_images/fr/help.04c134d2bf9a9541.webp)

***@phicoding /help***

![agenthelp](../../../../../../translated_images/fr/agenthelp.60c68767c941a3fe.webp)

***@phicoding /gen***

![agentgen](../../../../../../translated_images/fr/agentgen.a16e7735790f764b.webp)


***@phicoding /image***

![agentimage](../../../../../../translated_images/fr/agentimage.f5cb52b45ab7d0d1.webp)


Vous pouvez télécharger le code exemple :[cliquez ici](../../../../../../code/09.UpdateSamples/Aug/vscode)

## **Ressources**

1. GitHub Models a été retiré. Utilisez [Microsoft Foundry](https://ai.azure.com) ou [Foundry Local](https://learn.microsoft.com/azure/foundry-local/) à la place

2. Apprenez le développement d’extensions Visual Studio Code [https://code.visualstudio.com/api/get-started/your-first-extension](https://code.visualstudio.com/api/get-started/your-first-extension)

3. Découvrez l’API Visual Studio Code Copilot Chat [https://code.visualstudio.com/api/extension-guides/chat](https://code.visualstudio.com/api/extension-guides/chat)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->