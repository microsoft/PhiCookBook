## Modèles GitHub (abandonnés) - Démarrage rapide Phi avec le SDK OpenAI

> [!IMPORTANT]
> **Les modèles GitHub ont été abandonnés le 30 juillet 2026** ([journal des modifications GitHub](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)). Le playground, le catalogue des modèles et l'API d'inférence ne sont plus disponibles, donc les anciens points de terminaison `https://models.inference.ai.azure.com` et `https://models.github.ai/inference` ne fonctionnent plus. Le SDK bêta Azure AI Inference (`azure-ai-inference`) utilisé dans les versions précédentes de cette page a également été [abandonné le 26 août 2026](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> Les exemples ci-dessous utilisent maintenant le [SDK OpenAI](https://github.com/openai/openai-python) avec un point de terminaison compatible OpenAI. Vous pouvez utiliser soit :
> - **Microsoft Foundry** (cloud, nécessite un abonnement Azure) : déployez un modèle Phi et utilisez `https://<resource>.openai.azure.com/openai/v1/`. Voir [Premiers pas avec Microsoft Foundry](./AzureAIFoundry_QuickStart.md) et [Migration du SDK Azure AI Inference vers SDK OpenAI](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
> - **Foundry Local** (fonctionne sur votre propre appareil, aucun abonnement Azure requis) : voir [Phi dans Foundry Local](../01.Introduction/02/07.FoundryLocal.md).

## Configuration

Les exemples lisent trois variables d'environnement :

| Variable | Microsoft Foundry | Foundry Local |
| --- | --- | --- |
| `OPENAI_BASE_URL` | `https://<resource>.openai.azure.com/openai/v1/` | `http://localhost:<port>/v1` (récupérez le port depuis `foundry server status`) |
| `OPENAI_API_KEY` | La clé API de votre ressource Foundry | Toute valeur non vide, par exemple `none` |
| `MODEL` | Le nom de votre déploiement, par exemple un déploiement de `Phi-4-mini-instruct` | L'ID du modèle affiché par `foundry model list --loaded --verbose`, après avoir démarré un modèle tel que `foundry run phi-4-mini` |

Si vous utilisez bash :
```
export OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
export OPENAI_API_KEY="<your-api-key>"
export MODEL="<your-phi-deployment-name>"
```
Si vous êtes dans powershell :

```
$Env:OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
$Env:OPENAI_API_KEY="<your-api-key>"
$Env:MODEL="<your-phi-deployment-name>"
```

Si vous utilisez l'invite de commandes Windows :

```
set OPENAI_BASE_URL=https://<resource>.openai.azure.com/openai/v1/
set OPENAI_API_KEY=<your-api-key>
set MODEL=<your-phi-deployment-name>
```

Pour utiliser Microsoft Entra ID au lieu d'une clé API avec Microsoft Foundry, consultez le [guide de migration](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).

## Exemple Python

### Installer les dépendances
Installez le SDK OpenAI avec pip :

```
pip install openai
```
### Exécuter un exemple de code basique

Cet exemple montre un appel basique à l'API de complétion de chat. L'appel est synchrone.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the capital of France?"},
    ],
    model=os.environ["MODEL"],
    temperature=1.,
    max_tokens=1000,
    top_p=1.
)

print(response.choices[0].message.content)
```

### Exécuter une conversation multi-tours

Cet exemple montre une conversation multi-tours avec l'API de complétion de chat. Lorsque vous utilisez le modèle pour une application de chat, vous devez gérer l'historique de cette conversation et envoyer les derniers messages au modèle.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is the capital of France?"},
    {"role": "assistant", "content": "The capital of France is Paris."},
    {"role": "user", "content": "What about Spain?"},
]

response = client.chat.completions.create(messages=messages, model=os.environ["MODEL"])

print(response.choices[0].message.content)
```

### Diffuser la sortie

Pour une meilleure expérience utilisateur, vous souhaiterez diffuser la réponse du modèle afin que le premier token apparaisse rapidement et pour éviter d'attendre des réponses longues.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

response = client.chat.completions.create(
    stream=True,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Give me 5 good reasons why I should exercise every day."},
    ],
    model=os.environ["MODEL"],
)

for update in response:
    if update.choices:
        print(update.choices[0].delta.content or "", end="")

client.close()
```
## JavaScript 

### Installer les dépendances

Installez Node.js, puis ouvrez un terminal dans votre dossier et exécutez :

```
npm install openai
```

Pour chacun des extraits de code ci-dessous, copiez le contenu dans un fichier sample.mjs et exécutez avec node sample.mjs.

### Exécuter un exemple de code basique

Cet exemple montre un appel basique à l'API de complétion de chat.

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env["OPENAI_BASE_URL"],
  apiKey: process.env["OPENAI_API_KEY"],
});

const response = await client.chat.completions.create({
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "What is the capital of France?" }
  ],
  model: process.env["MODEL"],
  temperature: 1.,
  max_tokens: 1000,
  top_p: 1.
});

console.log(response.choices[0].message.content);
```

### Exécuter une conversation multi-tours

Cet exemple montre une conversation multi-tours avec l'API de complétion de chat. Lorsque vous utilisez le modèle pour une application de chat, vous devez gérer l'historique de cette conversation et envoyer les derniers messages au modèle.

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env["OPENAI_BASE_URL"],
  apiKey: process.env["OPENAI_API_KEY"],
});

const response = await client.chat.completions.create({
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "What is the capital of France?" },
    { role: "assistant", content: "The capital of France is Paris." },
    { role: "user", content: "What about Spain?" },
  ],
  model: process.env["MODEL"],
});

for (const choice of response.choices) {
  console.log(choice.message.content);
}
```

### Diffuser la sortie
Pour une meilleure expérience utilisateur, vous souhaiterez diffuser la réponse du modèle afin que le premier token apparaisse rapidement et pour éviter d'attendre des réponses longues.

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env["OPENAI_BASE_URL"],
  apiKey: process.env["OPENAI_API_KEY"],
});

const stream = await client.chat.completions.create({
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Give me 5 good reasons why I should exercise every day." },
  ],
  model: process.env["MODEL"],
  stream: true
});

for await (const chunk of stream) {
  process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
}
```

## REST 

### Exécuter un exemple de code basique

Collez ce qui suit dans un shell bash. Microsoft Foundry lit la clé depuis l'en-tête `api-key` ; Foundry Local l'ignore.

```
curl -X POST "${OPENAI_BASE_URL%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "api-key: $OPENAI_API_KEY" \
    -d '{
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "What is the capital of France?"
            }
        ],
        "model": "'"$MODEL"'"
    }'
```
### Exécuter une conversation multi-tours

Appelez l'API de complétion de chat et passez l'historique du chat :

```
curl -X POST "${OPENAI_BASE_URL%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "api-key: $OPENAI_API_KEY" \
    -d '{
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "What is the capital of France?"
            },
            {
                "role": "assistant",
                "content": "The capital of France is Paris."
            },
            {
                "role": "user",
                "content": "What about Spain?"
            }
        ],
        "model": "'"$MODEL"'"
    }'
```
### Diffuser la sortie

Ceci est un exemple d'appel du point de terminaison avec diffusion en continu de la réponse.

```
curl -X POST "${OPENAI_BASE_URL%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "api-key: $OPENAI_API_KEY" \
    -d '{
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "Give me 5 good reasons why I should exercise every day."
            }
        ],
        "stream": true,
        "model": "'"$MODEL"'"
    }'
```

### Avertissements

Rappelez-vous qu'en interagissant avec un modèle, vous expérimentez avec l'IA, donc des erreurs de contenu sont possibles.

Si vous utilisez Microsoft Foundry, configurez les filtres de contenu de votre déploiement afin de répondre à vos exigences.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->