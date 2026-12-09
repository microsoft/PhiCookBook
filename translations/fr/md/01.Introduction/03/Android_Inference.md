# **Inférence de Phi-3 sur Android**

Découvrons comment effectuer une inférence avec Phi-3-mini sur des appareils Android. Phi-3-mini est une nouvelle série de modèles de Microsoft qui permet de déployer des grands modèles de langage (LLM) sur des appareils en périphérie et des appareils IoT.

## Semantic Kernel et l’inférence

[Semantic Kernel](https://github.com/microsoft/semantic-kernel) est un framework d’application qui vous permet de créer des applications compatibles avec Azure OpenAI Service, les modèles OpenAI et même les modèles locaux. Si vous découvrez Semantic Kernel, nous vous suggérons de consulter le [livre de recettes Semantic Kernel](https://github.com/microsoft/SemanticKernelCookBook?WT.mc_id=aiml-138114-kinfeylo).

### Accéder à Phi-3-mini avec Semantic Kernel

Vous pouvez le combiner avec le connecteur Hugging Face de Semantic Kernel. Consultez cet [exemple de code](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/semantickernel?WT.mc_id=aiml-138114-kinfeylo).

Par défaut, il correspond à l’ID du modèle sur Hugging Face. Vous pouvez toutefois également vous connecter à un serveur de modèle Phi-3-mini créé localement.

### Appeler des modèles quantifiés avec Ollama ou LlamaEdge

De nombreux utilisateurs préfèrent utiliser des modèles quantifiés pour exécuter des modèles localement. [Ollama](https://ollama.com/) et [LlamaEdge](https://llamaedge.com) permettent aux utilisateurs d’appeler différents modèles quantifiés :

#### Ollama

Vous pouvez exécuter directement `ollama run Phi-3` ou le configurer hors ligne en créant un `Modelfile` contenant le chemin vers votre fichier `.gguf`.

```gguf
FROM {Add your gguf file path}
TEMPLATE \"\"\"<|user|> .Prompt<|end|> <|assistant|>\"\"\"
PARAMETER stop <|end|>
PARAMETER num_ctx 4096
```

[Exemple de code](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/ollama?WT.mc_id=aiml-138114-kinfeylo)

#### LlamaEdge

Si vous souhaitez utiliser des fichiers `.gguf` simultanément dans le cloud et sur des appareils en périphérie, LlamaEdge est un excellent choix. Vous pouvez consulter cet [exemple de code](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/wasm?WT.mc_id=aiml-138114-kinfeylo) pour commencer.

### Installer et exécuter sur des téléphones Android

1. **Téléchargez l’application MLC Chat** (gratuite) pour les téléphones Android.
2. Téléchargez le fichier APK (148 Mo) et installez-le sur votre appareil.
3. Lancez l’application MLC Chat. Vous verrez une liste de modèles d’IA, dont Phi-3-mini.

### Exécuter Phi-4-mini-reasoning avec LiteRT-LM

[Phi-4-mini-reasoning](https://huggingface.co/litert-community/Phi-4-mini-reasoning) est disponible sous la forme d’un bundle int4 `.litertlm` converti par la communauté pour l’environnement d’exécution sur appareil [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) de Google. Sur Android, il s’exécute sur le processeur ou le processeur graphique via l’application [Google AI Edge Gallery](https://github.com/google-ai-edge/gallery) (importez le bundle depuis Hugging Face dans l’application) ou via l’API Kotlin LiteRT-LM ; le même bundle fonctionne également sur iOS, macOS, Linux et Windows. La fiche du modèle indique les vitesses mesurées et les commandes d’exécution.

En résumé, Phi-3-mini ouvre des possibilités passionnantes pour l’IA générative sur les appareils en périphérie, et vous pouvez commencer à explorer ses capacités sur Android.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->