# Assistant de programmation Phi pour Visual Studio Code

Créez un participant Copilot Chat qui génère du code à partir de texte ou d’une image de graphique. Microsoft Foundry Models est le fournisseur par défaut ; Microsoft Foundry Local est le fournisseur facultatif sur l’appareil.

Cet exemple utilisait auparavant GitHub Models, qui a été retiré en juillet 2026.

## Prérequis

Installez Node.js 22 LTS, npm et Visual Studio Code 1.102 ou une version ultérieure, avec un accès à GitHub Copilot Chat. Les versions épinglées des SDK nécessitent Node.js 22, y compris dans l’hôte d’extension. La commande `/help` utilise un modèle Copilot ; les commandes `/gen` et `/image` utilisent le fournisseur Foundry sélectionné.

Pour l’inférence dans le cloud, vous avez besoin d’un abonnement Azure, d’une ressource et d’un projet Foundry, de déploiements de modèles compatibles pour le texte et la vision, de Azure CLI et d’un accès **Cognitive Services OpenAI User** à la ressource. Suivez la [configuration commune de Foundry](../../../../README-foundry.md) pour obtenir les instructions relatives au déploiement, à RBAC, à l’authentification Entra ID, aux correspondances entre modèles, à l’installation locale, au matériel et à Codespaces.

## Configurer et exécuter

1. Dans un terminal, ouvrez ce dossier à partir de votre copie locale du dépôt :

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Modifiez `.env` avec le point de terminaison de votre ressource et les noms de vos déploiements. Conservez `MODEL_PROVIDER=foundry` et `FOUNDRY_AUTH=entra`. Connectez-vous avec `az login` dans cet environnement. Le débogueur lit `.env` ; les clés ne sont pas stockées dans les paramètres VS Code. Le point de terminaison v1 ne nécessite pas de paramètre de version d’API daté.
3. Ouvrez ce dossier dans VS Code. Exécutez `npm run compile`, puis appuyez sur **F5** pour lancer Extension Development Host.
4. Dans la nouvelle fenêtre, ouvrez Copilot Chat et essayez `@phicoding /help`, `@phicoding /gen Write a Python sorting function` et `@phicoding /image https://YOUR-HOST/chart.png`. Utilisez une URL PNG ou JPG accessible contenant des données d’exemple non sensibles.

Pour utiliser l’authentification par clé uniquement lorsqu’elle est requise, définissez explicitement `FOUNDRY_AUTH=api-key` et `FOUNDRY_API_KEY` dans votre fichier `.env` ignoré par Git. Ne validez jamais ce fichier dans le dépôt.

## Utiliser Foundry Local

Installez l’interface CLI et consultez le catalogue comme décrit dans la [configuration locale](../../../../README-foundry.md#set-up-local-inference). Exécutez `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` et `foundry model list --loaded --verbose`. Mettez à jour `.env` :

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Remplacez `PORT` et l’ID du modèle par les valeurs renvoyées par l’interface CLI, puis redémarrez Extension Development Host. Phi-4-mini prend uniquement en charge le texte. Pour `/image`, chargez un modèle dont la sortie de `foundry model info` confirme la prise en charge de la vision, par exemple `qwen3.5-9b` lorsqu’il est disponible, et définissez `FOUNDRY_LOCAL_VISION_MODEL` sur son ID complet une fois chargé. Sans cette configuration, la commande signale une configuration manquante au lieu d’envoyer des images à un modèle textuel ou au cloud.

## Vérifier l’exemple

```powershell
npm run test:unit
npm run lint
npm run package
```

Les tests unitaires vérifient la fabrique et les gestionnaires des trois commandes à l’aide d’un point de terminaison HTTP local simulé et d’une API VS Code simulée. Ils ne prouvent pas qu’une inférence réelle ou une session Copilot réelle a eu lieu. Exécutez manuellement les trois commandes ci-dessus avec vos déploiements et vos modèles locaux pour vérifier les résultats générés. `/gen` et `/image` renvoient du code ; ils n’exécutent pas les fonctions générées.

[CAPTURE D’ÉCRAN NÉCESSAIRE : configuration Foundry avec authentification Entra et sortie de /gen.]

[CAPTURE D’ÉCRAN NÉCESSAIRE : configuration du modèle de vision Foundry Local et sortie de /image.]

## Implémentation et références

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) conserve les commandes et les prompts. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) centralise la sélection du fournisseur, les informations d’identification et les noms des modèles. Les anciens paramètres de jeton ont été supprimés.

Consultez le [guide de migration du SDK OpenAI](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), la [référence sur l’authentification v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), la [référence de l’interface CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) et l’[API Chat de VS Code](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** : Cette traduction a été réalisée avec l’aide de l’IA. En cas de divergence, l’original anglais fait foi.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->