# **ការអនុវត្ត Inference Phi-3 នៅលើ Android**

តោះស្វែងយល់ពីរបៀបដែលអ្នកអាចអនុវត្ត inference ជាមួយ Phi-3-mini នៅលើឧបករណ៍ Android។ Phi-3-mini គឺជាស៊េរីម៉ូដែលថ្មីពី Microsoft ដែលអនុញ្ញាតឱ្យដាក់ឱ្យប្រើប្រាស់ Large Language Models (LLMs) នៅលើឧបករណ៍ edge និងឧបករណ៍ IoT។

## Semantic Kernel និង Inference

[Semantic Kernel](https://github.com/microsoft/semantic-kernel) គឺជាក្របខ័ណ្ឌកម្មវិធីដែលអនុញ្ញាតឱ្យអ្នកបង្កើតកម្មវិធីដែលឆបគ្នាជាមួយ Azure OpenAI Service ម៉ូដែល OpenAI និងសូម្បីតែម៉ូដែលក្នុងម៉ាស៊ីនផ្ទាល់។ ប្រសិនបើអ្នកទើបចាប់ផ្តើមប្រើ Semantic Kernel យើងសូមណែនាំឱ្យអ្នកមើល [សៀវភៅរូបមន្ត Semantic Kernel](https://github.com/microsoft/SemanticKernelCookBook?WT.mc_id=aiml-138114-kinfeylo)។

### របៀបចូលប្រើ Phi-3-mini ដោយប្រើ Semantic Kernel

អ្នកអាចភ្ជាប់វាជាមួយ Hugging Face Connector នៅក្នុង Semantic Kernel។ សូមយោងទៅ [កូដគំរូ](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/semantickernel?WT.mc_id=aiml-138114-kinfeylo) នេះ។

តាមលំនាំដើម វាត្រូវនឹងលេខសម្គាល់ម៉ូដែលនៅលើ Hugging Face។ ទោះយ៉ាងណា អ្នកក៏អាចភ្ជាប់ទៅម៉ាស៊ីនមេម៉ូដែល Phi-3-mini ដែលបានបង្កើតនៅក្នុងម៉ាស៊ីនផ្ទាល់បានដែរ។

### ហៅប្រើម៉ូដែលដែលបាន quantize ជាមួយ Ollama ឬ LlamaEdge

អ្នកប្រើប្រាស់ជាច្រើនចូលចិត្តប្រើម៉ូដែលដែលបាន quantize ដើម្បីដំណើរការម៉ូដែលក្នុងម៉ាស៊ីនផ្ទាល់។ [Ollama](https://ollama.com/) និង [LlamaEdge](https://llamaedge.com) អនុញ្ញាតឱ្យអ្នកប្រើប្រាស់ម្នាក់ៗហៅប្រើម៉ូដែលដែលបាន quantize ផ្សេងៗគ្នា៖

#### Ollama

អ្នកអាចដំណើរការ `ollama run Phi-3` ដោយផ្ទាល់ ឬកំណត់រចនាសម្ព័ន្ធវាសម្រាប់ប្រើក្រៅបណ្ដាញ ដោយបង្កើត `Modelfile` ដែលមានផ្លូវទៅកាន់ឯកសារ `.gguf` របស់អ្នក។

```gguf
FROM {Add your gguf file path}
TEMPLATE \"\"\"<|user|> .Prompt<|end|> <|assistant|>\"\"\"
PARAMETER stop <|end|>
PARAMETER num_ctx 4096
```

[កូដគំរូ](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/ollama?WT.mc_id=aiml-138114-kinfeylo)

#### LlamaEdge

ប្រសិនបើអ្នកចង់ប្រើឯកសារ `.gguf` ទាំងនៅលើ cloud និងឧបករណ៍ edge ក្នុងពេលតែមួយ LlamaEdge គឺជាជម្រើសដ៏ល្អ។ អ្នកអាចយោងទៅ [កូដគំរូ](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/wasm?WT.mc_id=aiml-138114-kinfeylo) នេះ ដើម្បីចាប់ផ្តើម។

### ដំឡើង និងដំណើរការលើទូរស័ព្ទ Android

1. **ទាញយកកម្មវិធី MLC Chat** (ឥតគិតថ្លៃ) សម្រាប់ទូរស័ព្ទ Android។
2. ទាញយកឯកសារ APK (148MB) ហើយដំឡើងវានៅលើឧបករណ៍របស់អ្នក។
3. បើកដំណើរការកម្មវិធី MLC Chat។ អ្នកនឹងឃើញបញ្ជីម៉ូដែល AI រួមទាំង Phi-3-mini។

### ដំណើរការ Phi-4-mini-reasoning ជាមួយ LiteRT-LM

[Phi-4-mini-reasoning](https://huggingface.co/litert-community/Phi-4-mini-reasoning) មានជាកញ្ចប់ `.litertlm` int4 ដែលបម្លែងដោយសហគមន៍ សម្រាប់ runtime លើឧបករណ៍ [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) របស់ Google។ នៅលើ Android វាដំណើរការលើ CPU ឬ GPU តាមរយៈកម្មវិធី [Google AI Edge Gallery](https://github.com/google-ai-edge/gallery) (នាំចូលកញ្ចប់ពី Hugging Face នៅក្នុងកម្មវិធី) ឬតាមរយៈ LiteRT-LM Kotlin API; កញ្ចប់ដូចគ្នានេះក៏ដំណើរការលើ iOS, macOS, Linux និង Windows ផងដែរ។ ទំព័រព័ត៌មានម៉ូដែលរាយបញ្ជីល្បឿនដែលបានវាស់វែង និងពាក្យបញ្ជាដំណើរការ។

សរុបមក Phi-3-mini បើកឱកាសដ៏គួរឱ្យរំភើបសម្រាប់ generative AI នៅលើឧបករណ៍ edge ហើយអ្នកអាចចាប់ផ្តើមស្វែងយល់ពីសមត្ថភាពរបស់វានៅលើ Android។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->