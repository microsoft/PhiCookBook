# **Інференс Phi-3 на Android**

Розгляньмо, як можна виконувати інференс із Phi-3-mini на пристроях Android. Phi-3-mini — це нова серія моделей від Microsoft, яка дає змогу розгортати великі мовні моделі (LLM) на периферійних пристроях та пристроях IoT.

## Semantic Kernel та інференс

[Semantic Kernel](https://github.com/microsoft/semantic-kernel) — це платформа для розробки застосунків, яка дає змогу створювати застосунки, сумісні з Azure OpenAI Service, моделями OpenAI і навіть локальними моделями. Якщо ви вперше знайомитеся із Semantic Kernel, радимо переглянути [кулінарну книгу Semantic Kernel](https://github.com/microsoft/SemanticKernelCookBook?WT.mc_id=aiml-138114-kinfeylo).

### Доступ до Phi-3-mini за допомогою Semantic Kernel

Ви можете поєднати її з конектором Hugging Face у Semantic Kernel. Див. цей [приклад коду](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/semantickernel?WT.mc_id=aiml-138114-kinfeylo).

За замовчуванням він відповідає ідентифікатору моделі на Hugging Face. Однак можна також підключитися до локально створеного сервера моделі Phi-3-mini.

### Виклик квантованих моделей за допомогою Ollama або LlamaEdge

Багато користувачів надають перевагу квантованим моделям для локального запуску. [Ollama](https://ollama.com/) і [LlamaEdge](https://llamaedge.com) дають змогу окремим користувачам викликати різні квантовані моделі:

#### Ollama

Ви можете запустити `ollama run Phi-3` безпосередньо або налаштувати його для роботи офлайн, створивши `Modelfile` із шляхом до вашого файлу `.gguf`.

```gguf
FROM {Add your gguf file path}
TEMPLATE \"\"\"<|user|> .Prompt<|end|> <|assistant|>\"\"\"
PARAMETER stop <|end|>
PARAMETER num_ctx 4096
```

[Приклад коду](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/ollama?WT.mc_id=aiml-138114-kinfeylo)

#### LlamaEdge

Якщо ви хочете одночасно використовувати файли `.gguf` у хмарі та на периферійних пристроях, LlamaEdge — чудовий вибір. Щоб почати роботу, перегляньте цей [приклад коду](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/wasm?WT.mc_id=aiml-138114-kinfeylo).

### Встановлення та запуск на телефонах Android

1. **Завантажте застосунок MLC Chat** (безкоштовно) для телефонів Android.
2. Завантажте файл APK (148 МБ) і встановіть його на пристрій.
3. Запустіть застосунок MLC Chat. Ви побачите список моделей ШІ, серед яких Phi-3-mini.

### Запуск Phi-4-mini-reasoning за допомогою LiteRT-LM

[Phi-4-mini-reasoning](https://huggingface.co/litert-community/Phi-4-mini-reasoning) доступна як перетворений спільнотою пакет int4 `.litertlm` для локального середовища виконання [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) від Google. На Android вона працює на CPU або GPU через застосунок [Google AI Edge Gallery](https://github.com/google-ai-edge/gallery) (імпортуйте пакет із Hugging Face у застосунку) або через API LiteRT-LM для Kotlin; той самий пакет також працює на iOS, macOS, Linux і Windows. У картці моделі наведено виміряні швидкості та команди запуску.

Підсумовуючи, Phi-3-mini відкриває захопливі можливості для генеративного ШІ на периферійних пристроях, і ви можете почати досліджувати її можливості на Android.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->