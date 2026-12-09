# **Inferencia de Phi-3 en Android**

Exploremos cómo puedes realizar inferencias con Phi-3-mini en dispositivos Android. Phi-3-mini es una nueva serie de modelos de Microsoft que permite implementar modelos de lenguaje grandes (LLM) en dispositivos perimetrales y dispositivos IoT.

## Semantic Kernel e inferencia

[Semantic Kernel](https://github.com/microsoft/semantic-kernel) es un marco de trabajo para aplicaciones que te permite crear aplicaciones compatibles con Azure OpenAI Service, los modelos de OpenAI e incluso modelos locales. Si no conoces Semantic Kernel, te sugerimos que consultes el [recetario de Semantic Kernel](https://github.com/microsoft/SemanticKernelCookBook?WT.mc_id=aiml-138114-kinfeylo).

### Cómo acceder a Phi-3-mini con Semantic Kernel

Puedes combinarlo con el conector de Hugging Face en Semantic Kernel. Consulta este [código de ejemplo](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/semantickernel?WT.mc_id=aiml-138114-kinfeylo).

De forma predeterminada, corresponde al ID del modelo en Hugging Face. Sin embargo, también puedes conectarte a un servidor de modelos Phi-3-mini creado localmente.

### Llamar a modelos cuantizados con Ollama o LlamaEdge

Muchos usuarios prefieren usar modelos cuantizados para ejecutar modelos localmente. [Ollama](https://ollama.com/) y [LlamaEdge](https://llamaedge.com) permiten a los usuarios llamar a distintos modelos cuantizados:

#### Ollama

Puedes ejecutar `ollama run Phi-3` directamente o configurarlo sin conexión creando un `Modelfile` con la ruta a tu archivo `.gguf`.

```gguf
FROM {Add your gguf file path}
TEMPLATE \"\"\"<|user|> .Prompt<|end|> <|assistant|>\"\"\"
PARAMETER stop <|end|>
PARAMETER num_ctx 4096
```

[Código de ejemplo](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/ollama?WT.mc_id=aiml-138114-kinfeylo)

#### LlamaEdge

Si quieres usar archivos `.gguf` tanto en la nube como en dispositivos perimetrales, LlamaEdge es una excelente opción. Puedes consultar este [código de ejemplo](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/wasm?WT.mc_id=aiml-138114-kinfeylo) para empezar.

### Instalar y ejecutar en teléfonos Android

1. **Descarga la aplicación MLC Chat** (gratis) para teléfonos Android.
2. Descarga el archivo APK (148 MB) e instálalo en tu dispositivo.
3. Inicia la aplicación MLC Chat. Verás una lista de modelos de IA, incluido Phi-3-mini.

### Ejecutar Phi-4-mini-reasoning con LiteRT-LM

[Phi-4-mini-reasoning](https://huggingface.co/litert-community/Phi-4-mini-reasoning) está disponible como un paquete `.litertlm` int4 convertido por la comunidad para el entorno de ejecución en el dispositivo [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) de Google. En Android se ejecuta en la CPU o la GPU a través de la aplicación [Google AI Edge Gallery](https://github.com/google-ai-edge/gallery) (importa el paquete desde Hugging Face dentro de la aplicación) o mediante la API de Kotlin de LiteRT-LM; el mismo paquete también se ejecuta en iOS, macOS, Linux y Windows. La tarjeta del modelo incluye las velocidades medidas y los comandos de ejecución.

En resumen, Phi-3-mini abre posibilidades emocionantes para la IA generativa en dispositivos perimetrales, y puedes empezar a explorar sus capacidades en Android.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->