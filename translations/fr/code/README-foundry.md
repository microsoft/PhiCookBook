# Exécuter les exemples Phi migrés avec Microsoft Foundry

Ces exemples utilisent par défaut le SDK OpenAI avec Microsoft Foundry Models, ou Microsoft Foundry Local sur votre appareil. Cette collection d’exemples utilisait auparavant GitHub Models, qui a été retiré en juillet 2026.

## Configurer l’inférence dans le cloud

1. Utilisez un abonnement Azure et créez une ressource et un projet dans [Microsoft Foundry](https://ai.azure.com). Suivez les instructions de [Déployer des modèles Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) pour déployer un modèle de conversation. Déployez également un modèle prenant en charge les images pour les exemples de vision.
2. Demandez à l’administrateur de votre ressource d’accorder à votre identité le rôle **Cognitive Services OpenAI User** sur la ressource pour le point de terminaison OpenAI v1, comme indiqué dans les [prérequis v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). L’accès au projet seul ne suffit pas pour l’inférence au niveau de la ressource.
3. Installez l’[interface Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) et connectez-vous avec `az login`. Sélectionnez l’abonnement contenant votre ressource avec `az account set --subscription <subscription-id>`.
4. Copiez le point de terminaison compatible avec OpenAI de la ressource depuis les détails de son déploiement. Utilisez `https://<resource>.openai.azure.com/openai/v1/` ou `https://<resource>.services.ai.azure.com/openai/v1/`, et non une URL de projet ou un ancien point de terminaison d’inférence.
5. Dans le terminal qui servira à démarrer votre serveur de notebooks ou VS Code, définissez les variables suivantes. Remplacez les espaces réservés par les noms de votre ressource et de vos déploiements.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

Dans bash, utilisez `export NAME="value"` pour définir les mêmes variables. Les fonctions auxiliaires utilisent `DefaultAzureCredential` et un fournisseur de jetons avec actualisation via `https://ai.azure.com/.default`. L’[API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) intègre sa version dans l’URL : aucun paramètre de requête `api-version` daté n’est nécessaire.

Si votre environnement exige une clé, définissez explicitement `FOUNDRY_AUTH=api-key` et fournissez `FOUNDRY_API_KEY` par le biais de l’environnement du processus ou d’un magasin de secrets. La présence d’une clé ne remplace jamais automatiquement Entra ID. Ne placez pas de clés dans les paramètres VS Code, les notebooks, les cellules de sortie ou le contrôle de code source. Le [modèle d’environnement](../../../code/.env.sample) ne contient que des espaces réservés ; Python lit les variables du processus et ne lit pas automatiquement les fichiers `.env`.

## Choisir le modèle équivalent

Les noms de déploiement sont des noms que vous choisissez, et non des ID de catalogue. La disponibilité et les types de déploiement varient selon la région ; vérifiez que le déploiement sélectionné expose l’API Chat Completions v1 avant d’exécuter un exemple.

| Modèle précédent | Déploiement cloud à configurer | Choix local |
|---|---|---|
| `Phi-3.5-mini-instruct` | Un déploiement de `Phi-4-mini-instruct` ou un modèle de conversation textuelle équivalent pris en charge | Alias `phi-4-mini` |
| `Phi-3.5-vision-instruct` | Un déploiement de `Phi-4-multimodal-instruct` ou un modèle équivalent prenant en charge les images en entrée | Un modèle de vision configuré explicitement, tel que `qwen3.5-9b` s’il est répertorié comme prenant en charge la vision |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Un déploiement du modèle de raisonnement correspondant | Un modèle de raisonnement du catalogue ; `phi-4-mini` est uniquement une référence de base de type instruct, et non un remplacement équivalent pour le raisonnement |

Le [catalogue de modèles Microsoft](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) décrit les capacités d’entrée de Phi. Les modèles purement textuels ne peuvent pas remplacer les modèles de vision. L’exemple Copilot ne comporte aucun outil d’appel de fonction : `/gen` et `/image` envoient des requêtes de conversation, tandis que `/help` continue d’utiliser l’API de modèle de langage Copilot de VS Code.

> [!IMPORTANT]
> Consultez le [calendrier de retrait des modèles](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) avant de préparer un atelier. Selon la vérification effectuée le 4 décembre 2026, le retrait des offres cloud Phi-4 répertoriées est prévu pour le 17 janvier 2027. Ces correspondances décrivent les capacités actuelles et ne garantissent pas une disponibilité illimitée. Le remplacement Managed Compute suggéré ne constitue pas un point de terminaison resource-v1 directement interchangeable pour cette fabrique. Sélectionnez un déploiement cloud disponible et compatible ou utilisez Foundry Local, puis vérifiez à nouveau les capacités du modèle avant l’atelier.

<a id="set-up-local-inference"></a>

## Configurer l’inférence locale

Suivez la [référence de l’interface CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). Sous Windows, installez avec `winget install Microsoft.FoundryLocal`, puis rouvrez votre terminal. Sur macOS avec Apple Silicon, utilisez `brew tap microsoft/foundrylocal`, puis `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Vous pouvez également utiliser `foundry run phi-4-mini` pour télécharger un modèle et démarrer une conversation interactive. La version actuelle de l’interface CLI utilise `foundry model load` pour l’inférence via un serveur ; il n’existe pas de commande `foundry model run`. Copiez l’URL de l’API publique et l’ID complet du modèle chargé, y compris tout suffixe de version, au lieu de transmettre l’alias au SDK OpenAI.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Le point de terminaison doit utiliser HTTP sur l’interface de bouclage. Les requêtes locales utilisent une clé SDK fictive et n’envoient jamais d’informations d’identification cloud ni ne basculent silencieusement vers le cloud. Aucun abonnement Azure n’est nécessaire pour l’inférence avec un modèle local.

Pour `/image` ou un notebook de vision, examinez d’abord `foundry model info qwen3.5-9b`. Si le catalogue indique que le modèle prend en charge la vision et que votre matériel peut le charger, exécutez `foundry model load qwen3.5-9b` et définissez `FOUNDRY_LOCAL_VISION_MODEL` sur son ID complet une fois chargé. Sans cette variable, les requêtes d’image échouent avec une erreur de configuration. Un modèle Phi purement textuel ne remplace pas un modèle capable de comprendre les images.

### Matériel

Utilisez un appareil Windows x64/Arm64 ou macOS Apple Silicon pris en charge. Une variante CPU compatible ne nécessite ni GPU ni NPU dédié ; consultez les [prérequis de Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Pour cet atelier, prévoyez **16 Go de RAM système** et suffisamment d’espace disque libre pour le modèle et l’environnement d’exécution sélectionnés. Il s’agit d’une recommandation pour cet exemple, et non d’un minimum certifié par le fabricant. Le catalogue consulté indique un téléchargement Phi-4-mini CPU d’environ 4,8 Go et un téléchargement Qwen3.5-9B CUDA d’environ 7 Go. Pour un test rapide purement textuel plus léger, la variante `qwen2.5-0.5b-instruct-generic-cpu:4` représente environ 822 Mo et évite les dépendances aux pilotes GPU ; elle n’est équivalente ni à Phi ni à un modèle de même qualité pour le raisonnement. La taille du téléchargement ne correspond pas au pic d’utilisation de la RAM ou de la VRAM : la longueur du contexte, les images en entrée et le fournisseur d’exécution augmentent les besoins. Les pages officielles ne précisent pas de minimum universel par modèle ; examinez `foundry model info <alias>` et vérifiez que le chargement fonctionne sur le matériel cible.

La variante Qwen3.5-9B CUDA a été chargée sur la machine de validation, mais l’inférence a échoué avec une erreur cuDNN Flash Attention. Une autre variante plus légère, `qwen3.5-0.8b-generic-cpu:3`, d’environ 1 Go, a renvoyé du texte mais a indiqué qu’aucune image n’avait été fournie, aussi bien avec des données d’image intégrées qu’avec la requête d’URL d’image de l’extension. Aucun des deux scénarios de vision n’a réussi avec l’environnement Foundry Local installé. Utilisez un déploiement cloud vérifié prenant en charge les images pour la démonstration de vision, jusqu’à ce que vous ayez validé la compréhension locale des images sur votre environnement d’exécution cible. Le chargement réussi d’un modèle ou une réponse HTTP 200 ne prouvent pas que le modèle comprend les images.

## Exécuter les notebooks Python

À partir de la racine du dépôt, créez un environnement virtuel Python 3.12 ou ultérieur, puis installez les versions épinglées des dépendances d’inférence :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

Sur macOS ou Linux, activez l’environnement avec `source .venv/bin/activate`. Définissez les variables du fournisseur avant de démarrer le serveur de notebooks. Ouvrez le notebook depuis cette copie locale du dépôt et sélectionnez le noyau de cet environnement. Chaque notebook migré recherche [foundry_client.py](../../../code/foundry_client.py) à partir de son répertoire de travail actuel, qui doit se trouver dans la copie locale du dépôt. Exécutez les cellules dans l’ordre. Si nécessaire, la cellule de configuration du notebook installe des packages supplémentaires dans des versions épinglées.

Examinez le code généré avant de l’exécuter, en particulier la cellule `exec` de la démonstration de vision. Elle n’est pas exécutée dans un bac à sable.

Pour exécuter les vérifications de régression hors ligne de la fabrique et du RAG depuis la racine du dépôt :

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Ces vérifications utilisent des objets simulés pour l’inférence dans le cloud et la recherche. Elles ne remplacent pas une démonstration avec un déploiement ou un index réel.

## Codespaces et intégration continue

Le conteneur de développement du dépôt fournit Python, mais pas tous les outils de développement d’extensions. Pour l’exemple TypeScript, installez d’abord Node.js 22 LTS et Azure CLI dans l’environnement de développement. Connectez-vous avec `az login` dans Codespaces et configurez les mêmes variables non secrètes pour le point de terminaison et les déploiements. L’inférence dans le cloud entraîne des frais Azure ; Codespaces ne fournit pas d’inférence de modèle gratuite.

Foundry Local s’exécute sur la machine qui héberge l’extension ou le noyau du notebook, et non sur l’ordinateur où s’exécute votre navigateur. Ne faites pas pointer le `localhost` d’un Codespace vers un modèle exécuté sur votre ordinateur portable. Utilisez un système d’exploitation local pris en charge pour l’exécution sur l’appareil.

Aucun flux de travail des exemples ne nécessite de secret de modèle. Pour les tests cloud sans surveillance, utilisez une identité de charge de travail fédérée avec une configuration RBAC et des variables d’environnement adaptées ; n’introduisez pas de jeton d’accès personnel. Séparez les tests hors ligne des tests réels facturables exécutés sur demande.

## Références officielles des API

| Élément | Référence vérifiée |
|---|---|
| Migration du SDK OpenAI, packages Python et JavaScript | [Guide de migration](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Point de terminaison, gestion des versions, portée du jeton et RBAC | [API OpenAI v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Noms des déploiements Phi et utilisation de resource-v1 | [Déployer des modèles avec Azure CLI ou Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Cycle de vie actuel des offres cloud | [Calendrier de retrait des modèles](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` et client JavaScript | [Langages pris en charge](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| Installation de `foundry`, chargement des modèles, ID et API locale | [Référence de l’interface CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Fabrique de clients Python et vérifications ciblées | [Implémentation](../../../code/foundry_client.py), [tests](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** : Cette traduction a été réalisée avec l’aide de l’IA. En cas de divergence, l’original anglais fait foi.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->