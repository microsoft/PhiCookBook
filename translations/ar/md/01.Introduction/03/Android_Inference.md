# **استدلال Phi-3 على Android**

لنستكشف كيفية إجراء الاستدلال باستخدام Phi-3-mini على أجهزة Android. Phi-3-mini سلسلة جديدة من النماذج من Microsoft تتيح نشر نماذج اللغة الكبيرة (LLMs) على الأجهزة الطرفية وأجهزة إنترنت الأشياء.

## Semantic Kernel والاستدلال

[Semantic Kernel](https://github.com/microsoft/semantic-kernel) هو إطار عمل للتطبيقات يتيح لك إنشاء تطبيقات متوافقة مع Azure OpenAI Service ونماذج OpenAI وحتى النماذج المحلية. إذا كنت جديدًا على Semantic Kernel، فنقترح عليك الاطلاع على [كتاب وصفات Semantic Kernel](https://github.com/microsoft/SemanticKernelCookBook?WT.mc_id=aiml-138114-kinfeylo).

### الوصول إلى Phi-3-mini باستخدام Semantic Kernel

يمكنك دمجه مع موصل Hugging Face في Semantic Kernel. راجع [نموذج التعليمات البرمجية](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/semantickernel?WT.mc_id=aiml-138114-kinfeylo).

يتوافق افتراضيًا مع معرّف النموذج على Hugging Face. ومع ذلك، يمكنك أيضًا الاتصال بخادم نموذج Phi-3-mini مُنشأ محليًا.

### استدعاء النماذج المُكمَّمة باستخدام Ollama أو LlamaEdge

يفضّل كثير من المستخدمين استخدام النماذج المُكمَّمة لتشغيل النماذج محليًا. تتيح [Ollama](https://ollama.com/) و[LlamaEdge](https://llamaedge.com) للمستخدمين استدعاء نماذج مُكمَّمة مختلفة:

#### Ollama

يمكنك تشغيل `ollama run Phi-3` مباشرةً أو إعدادها دون اتصال بالإنترنت عن طريق إنشاء `Modelfile` يتضمن المسار إلى ملف `.gguf`.

```gguf
FROM {Add your gguf file path}
TEMPLATE \"\"\"<|user|> .Prompt<|end|> <|assistant|>\"\"\"
PARAMETER stop <|end|>
PARAMETER num_ctx 4096
```

[نموذج التعليمات البرمجية](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/ollama?WT.mc_id=aiml-138114-kinfeylo)

#### LlamaEdge

إذا كنت تريد استخدام ملفات `.gguf` على السحابة والأجهزة الطرفية في الوقت نفسه، فإن LlamaEdge خيار رائع. يمكنك الرجوع إلى [نموذج التعليمات البرمجية](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/wasm?WT.mc_id=aiml-138114-kinfeylo) هذا للبدء.

### التثبيت والتشغيل على هواتف Android

1. **نزّل تطبيق MLC Chat** (مجانًا) لهواتف Android.
2. نزّل ملف APK (148MB) وثبّته على جهازك.
3. شغّل تطبيق MLC Chat. ستظهر لك قائمة بنماذج الذكاء الاصطناعي، بما في ذلك Phi-3-mini.

### تشغيل Phi-4-mini-reasoning باستخدام LiteRT-LM

يتوفر [Phi-4-mini-reasoning](https://huggingface.co/litert-community/Phi-4-mini-reasoning) كحزمة `.litertlm` بصيغة int4 حوّلها المجتمع لتعمل مع وقت التشغيل على الجهاز [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) من Google. على Android، يعمل على وحدة المعالجة المركزية أو وحدة معالجة الرسومات عبر تطبيق [Google AI Edge Gallery](https://github.com/google-ai-edge/gallery) (استورد الحزمة من Hugging Face داخل التطبيق) أو عبر واجهة Kotlin البرمجية لـ LiteRT-LM؛ كما تعمل الحزمة نفسها على iOS وmacOS وLinux وWindows. تعرض بطاقة النموذج السرعات المقاسة وأوامر التشغيل.

باختصار، يتيح Phi-3-mini إمكانات مثيرة للاهتمام للذكاء الاصطناعي التوليدي على الأجهزة الطرفية، ويمكنك البدء باستكشاف إمكاناته على Android.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->