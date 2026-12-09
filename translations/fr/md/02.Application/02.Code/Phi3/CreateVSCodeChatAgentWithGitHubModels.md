# Créer un agent Copilot Chat pour Visual Studio Code avec Phi et Microsoft Foundry

Étendez Copilot Chat avec `@phicoding`, un participant qui génère du code à partir d’un prompt en langage naturel ou d’une image de graphique. Utilisez Microsoft Foundry Models pour l’inférence dans le cloud ou Microsoft Foundry Local pour l’inférence sur l’appareil.

Cet exemple utilisait auparavant GitHub Models, qui a été retiré en juillet 2026.

## Découvrir les commandes

| Commande | Comportement |
|---|---|
| `@phicoding /help` | Présente l’assistant via l’API de modèle de langage Copilot de VS Code. Nécessite un accès à Copilot. |
| `@phicoding /gen <prompt>` | Génère du code à l’aide du modèle textuel configuré. |
| `@phicoding /image <url>` | Génère du code pour recréer un graphique à l’aide d’un modèle prenant en charge la vision et d’une URL PNG ou JPG. |

L’enregistrement du participant, les prompts et les paramètres de génération restent dans [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). Ces commandes renvoient du texte généré, et non des appels d’outils exécutables. Examinez le code généré avant de l’exécuter.

## Configurer les modèles

Suivez les instructions de [configuration de Foundry et de correspondance entre les modèles](../../../../code/README-foundry.md). Les prérequis pour le cloud sont un abonnement Azure, une ressource et un projet Foundry, des déploiements de modèles compatibles pour le texte et les images, ainsi qu’un accès **Cognitive Services OpenAI User** à la ressource pour le point de terminaison OpenAI v1. Connectez-vous avec `az login`. Entra ID est utilisé par défaut ; une clé API constitue une solution de secours explicite.

L’ancien modèle `Phi-3.5-mini-instruct` correspond à un déploiement textuel tel que `Phi-4-mini-instruct`. L’ancien modèle `Phi-3.5-vision-instruct` correspond à un déploiement prenant en charge les images tel que `Phi-4-multimodal-instruct`. Vérifiez la disponibilité régionale et la prise en charge du point de terminaison v1 pour le déploiement choisi ; la valeur configurée est le nom de votre déploiement, et non un ID de modèle préfixé par le fournisseur.

Pour une utilisation locale, installez Foundry Local et consultez son catalogue. Commencez par `foundry model load phi-4-mini` pour le texte. Pour les images, sélectionnez un modèle qui indique explicitement prendre en charge la vision, tel que `qwen3.5-9b` lorsqu’il est disponible. Les besoins en matériel et en téléchargement sont décrits dans la configuration commune ; ne remplacez pas le modèle de `/image` par un modèle purement textuel.

## Exécuter l’extension

1. Clonez ce dépôt et ouvrez [le dossier de l’extension](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) dans Visual Studio Code.
2. Installez Node.js 22 LTS et npm. Dans le dossier de l’extension, exécutez `npm ci`.
3. Copiez `.env.sample` dans `.env`. Définissez `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` et `FOUNDRY_VISION_DEPLOYMENT`, ou sélectionnez `MODEL_PROVIDER=foundry-local` et configurez le point de terminaison local ainsi que les ID complets des modèles chargés.
4. Exécutez `npm run compile`, puis appuyez sur **F5**. Dans l’hôte de développement d’extension, ouvrez Copilot Chat et essayez les trois commandes ci-dessus.

Le [README de l’exemple](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) contient les étapes complètes de configuration et de validation. Le débogueur lit le fichier `.env` ignoré par Git ; les secrets ne doivent plus figurer dans les paramètres VS Code.

## Comprendre le client

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) est l’unique fabrique de fournisseurs. Elle utilise le SDK OpenAI et `DefaultAzureCredential` avec un fournisseur de jetons avec actualisation pour l’inférence dans le cloud. L’inférence locale utilise un point de terminaison compatible avec OpenAI sur l’interface de bouclage et aucune information d’identification cloud. La fabrique rejette les configurations incomplètes et ne bascule jamais silencieusement d’un fournisseur à l’autre.

Le point de terminaison cloud v1 se termine par `/openai/v1/` ; aucun paramètre `api-version` daté n’est nécessaire. Consultez le [guide de migration officiel](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) et la [référence sur l’authentification v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Essayez les démonstrations Python associées :

- [Générer du code à partir d’un prompt](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Générer du code à partir d’une image de graphique](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Captures d’écran et références

Les anciennes captures d’écran du fournisseur ne décrivent plus la configuration et ne sont pas affichées ici.

[CAPTURE D’ÉCRAN NÉCESSAIRE : point de terminaison du déploiement Foundry et configuration de l’extension avec authentification Entra.]

[CAPTURE D’ÉCRAN NÉCESSAIRE : @phicoding /help et /gen dans l’hôte de développement d’extension.]

[CAPTURE D’ÉCRAN NÉCESSAIRE : @phicoding /image avec un modèle Foundry Local prenant en charge la vision.]

- [Référence de l’interface CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Créer une extension VS Code](https://code.visualstudio.com/api/get-started/your-first-extension).
- [API Chat de VS Code](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->