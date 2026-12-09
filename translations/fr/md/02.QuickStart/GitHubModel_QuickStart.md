# Démarrage rapide de Phi avec Microsoft Foundry et le SDK OpenAI

Effectuez des requêtes de conversation simples, à plusieurs tours et en continu avec Microsoft Foundry Models, ou utilisez Microsoft Foundry Local sur votre appareil.

Ces exemples utilisaient auparavant GitHub Models, qui a été retiré en juillet 2026.

## Configurer le fournisseur

Commencez par suivre la [configuration commune de Foundry](../../code/README-foundry.md). Elle couvre les prérequis relatifs à l’abonnement et au projet Azure, les déploiements, le contrôle RBAC **Cognitive Services OpenAI User**, `az login`, l’installation locale et le matériel. Définissez `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` et les variables de déploiement dans l’environnement du processus avant de démarrer les exemples.

Utilisez le point de terminaison de ressource `/openai/v1/` pour l’inférence dans le cloud. Cette version de l’API fait partie de l’URL ; n’ajoutez pas de paramètre de requête `api-version` daté. Pour l’inférence locale, copiez le point de terminaison public `/v1/` et l’ID complet du modèle chargé depuis l’interface CLI.

## Python

À partir de la racine du dépôt, installez les versions épinglées des dépendances et rendez le module auxiliaire commun importable :

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

Dans bash, utilisez `export PYTHONPATH="$PWD/code"`. Enregistrez chaque extrait sous le nom `sample.py` et exécutez `python sample.py` depuis ce terminal.

### Effectuer une requête simple

```python
from foundry_client import create_model_client

client, model = create_model_client()
response = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the capital of France?"},
    ],
    temperature=1.0,
    max_tokens=1000,
    top_p=1.0,
)
print(response.choices[0].message.content)
client.close()
```

### Poursuivre une conversation

```python
from foundry_client import create_model_client

client, model = create_model_client()
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is the capital of France?"},
    {"role": "assistant", "content": "The capital of France is Paris."},
    {"role": "user", "content": "What about Spain?"},
]
response = client.chat.completions.create(model=model, messages=messages)
print(response.choices[0].message.content)
client.close()
```

### Recevoir une réponse en continu

```python
from foundry_client import create_model_client

client, model = create_model_client()
response = client.chat.completions.create(
    model=model,
    stream=True,
    messages=[{"role": "user", "content": "Give me 5 good reasons why I should exercise every day."}],
)
for update in response:
    if update.choices:
        print(update.choices[0].delta.content or "", end="")
client.close()
```

## JavaScript et TypeScript

Utilisez la [fabrique de clients TypeScript](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) testée pour bénéficier de la même sélection de fournisseur et de la même authentification. Dans le [dossier de l’extension](../../../../code/09.UpdateSamples/Aug/vscode/phiext/), exécutez :

```powershell
npm ci
npm run compile-tests
```

Enregistrez cet exemple JavaScript sous le nom `sample.cjs` dans ce dossier et exécutez `node sample.cjs` depuis le terminal où vous avez configuré les variables d’environnement :

```javascript
const { createModelClient } = require("./out/modelClient.js");

async function main() {
    const { client, model } = createModelClient();
    const messages = [
        { role: "system", content: "You are a helpful assistant." },
        { role: "user", content: "What is the capital of France?" },
    ];
    const response = await client.chat.completions.create({ model, messages });
    const answer = response.choices[0]?.message.content;
    if (!answer) {
        throw new Error("The model returned no answer.");
    }
    console.log(answer);

    messages.push({ role: "assistant", content: answer });
    messages.push({ role: "user", content: "What about Spain?" });
    const stream = await client.chat.completions.create({ model, messages, stream: true });
    for await (const chunk of stream) {
        process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
    }
}

main().catch(error => {
    console.error(error);
    process.exitCode = 1;
});
```

La fabrique utilise les versions épinglées des packages `openai` et `@azure/identity`. Elle ne charge pas automatiquement `.env` en dehors du débogueur VS Code. Consultez le [README de l’extension](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) pour exécuter le participant Copilot Chat complet.

## REST

Pour l’inférence dans le cloud, utilisez par défaut un jeton Entra de courte durée. Dans bash, avec Azure CLI installé et une session ouverte :

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Pour une conversation à plusieurs tours, envoyez les messages de l’utilisateur et de l’assistant de la conversation comme indiqué dans l’exemple Python. Pour recevoir la réponse en continu, ajoutez `"stream": true` au corps JSON et utilisez `curl --no-buffer`.

Pour utiliser explicitement une clé API comme solution de secours, remplacez l’en-tête de jeton Bearer par `-H "api-key: $FOUNDRY_API_KEY"`. N’affichez pas les jetons et n’activez pas le traçage du shell. Pour l’inférence locale, utilisez `FOUNDRY_LOCAL_ENDPOINT` et `FOUNDRY_LOCAL_MODEL`, et omettez entièrement l’en-tête d’authentification.

## Utilisation responsable et références

Les résultats du modèle peuvent être incorrects. Examinez le contenu généré et configurez les filtres de contenu du déploiement cloud selon vos besoins.

- [Méthodes actuelles de migration vers le SDK OpenAI](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Point de terminaison, gestion des versions, portée du jeton et RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Commande Azure CLI pour les jetons](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Commandes Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->