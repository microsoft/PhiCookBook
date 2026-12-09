# **Инференс Phi-3 на Android**

Давайте рассмотрим, как выполнять инференс с Phi-3-mini на устройствах Android. Phi-3-mini — это новая серия моделей от Microsoft, позволяющая развертывать большие языковые модели (LLM) на периферийных устройствах и устройствах IoT.

## Semantic Kernel и инференс

[Semantic Kernel](https://github.com/microsoft/semantic-kernel) — это платформа для разработки приложений, позволяющая создавать приложения, совместимые с Azure OpenAI Service, моделями OpenAI и даже локальными моделями. Если вы ещё не знакомы с Semantic Kernel, рекомендуем ознакомиться с [поваренной книгой Semantic Kernel](https://github.com/microsoft/SemanticKernelCookBook?WT.mc_id=aiml-138114-kinfeylo).

### Доступ к Phi-3-mini с помощью Semantic Kernel

Вы можете использовать её вместе с коннектором Hugging Face в Semantic Kernel. См. этот [пример кода](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/semantickernel?WT.mc_id=aiml-138114-kinfeylo).

По умолчанию в качестве идентификатора модели используется её ID на Hugging Face. Однако также можно подключиться к локально собранному серверу модели Phi-3-mini.

### Вызов квантованных моделей с помощью Ollama или LlamaEdge

Многие пользователи предпочитают запускать модели локально в квантованном виде. [Ollama](https://ollama.com/) и [LlamaEdge](https://llamaedge.com) позволяют отдельным пользователям вызывать различные квантованные модели:

#### Ollama

Вы можете запустить `ollama run Phi-3` напрямую или настроить его для работы в автономном режиме, создав `Modelfile` с путём к файлу `.gguf`.

```gguf
FROM {Add your gguf file path}
TEMPLATE \"\"\"<|user|> .Prompt<|end|> <|assistant|>\"\"\"
PARAMETER stop <|end|>
PARAMETER num_ctx 4096
```

[Пример кода](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/ollama?WT.mc_id=aiml-138114-kinfeylo)

#### LlamaEdge

Если вы хотите одновременно использовать файлы `.gguf` в облаке и на периферийных устройствах, LlamaEdge — отличный выбор. Чтобы начать работу, ознакомьтесь с этим [примером кода](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/wasm?WT.mc_id=aiml-138114-kinfeylo).

### Установка и запуск на телефонах Android

1. **Скачайте приложение MLC Chat** (бесплатно) для телефонов Android.
2. Скачайте файл APK (148 МБ) и установите его на устройство.
3. Запустите приложение MLC Chat. Вы увидите список моделей ИИ, включая Phi-3-mini.

### Запуск Phi-4-mini-reasoning с LiteRT-LM

[Phi-4-mini-reasoning](https://huggingface.co/litert-community/Phi-4-mini-reasoning) доступна в виде набора `.litertlm` формата int4, преобразованного сообществом для локальной среды выполнения [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) от Google. На Android модель работает на CPU или GPU через приложение [Google AI Edge Gallery](https://github.com/google-ai-edge/gallery) (импортируйте набор с Hugging Face в приложении) либо через Kotlin API LiteRT-LM; тот же набор работает и на iOS, macOS, Linux и Windows. В карточке модели указаны измеренные скорости и команды запуска.

В заключение, Phi-3-mini открывает захватывающие возможности для генеративного ИИ на периферийных устройствах, и вы можете начать изучать её возможности на Android.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->