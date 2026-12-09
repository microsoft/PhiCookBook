# **Androidలో ఇన్ఫర్‌మెంట్ Phi-3**

Android పరికరాలపై Phi-3-mini తో ఇన్ఫర్‌మెంట్ ఎలా చేయచ్చో తెలుసుకుందాం. Phi-3-mini అనేది Microsoft నుండి ఒక కొత్త సిరీస్ మోడల్స్, ఇది Large Language Models (LLMs) ను ఎడ్జ్ పరికరాలు మరియు IoT పరికరాలలో డిప్లాయ్ చేయడానికి అనుమతిస్తుంది.

## సేమాంటిక్ కర్నల్ మరియు ఇన్ఫర్‌మెంట్

[సేమాంటిక్ కర్నల్](https://github.com/microsoft/semantic-kernel) అనేది Azure OpenAI సేవ, OpenAI మోడల్స్ మరియు ప్రాంతీయ మోడల్స్‌కు సరిగ్గా అనుకూలమైన అప్లికేషన్ ఫ్రేమ్‌వర్క్. మీరు సేమాంటిక్ కర్నల్ కొత్తవారు అయితే, మేము మీకు [సేమాంటిక్ కర్నల్ కుక్బుక్](https://github.com/microsoft/SemanticKernelCookBook?WT.mc_id=aiml-138114-kinfeylo) చూడాలని సూచిస్తాము.

### సేమాంటిక్ కర్నల్ ఉపయోగించి Phi-3-mini యాక్సెస్ చేయడం

మీరు దీన్ని సేమాంటిక్ కర్నల్‌లో Hugging Face కనెక్టర్‌తో కలిపి ఉపయోగించవచ్చు. దీని కోసం ఈ [సాంపిల్ కోడ్](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/semantickernel?WT.mc_id=aiml-138114-kinfeylo) చూడండి.

డిఫాల్ట్‌గా, ఇది Hugging Face పై మోడల్ ID కు అనుగుణంగా ఉంటుంది. అయితే, మీరు స్థానికంగా నిర్మించిన Phi-3-mini మోడల్ సర్వర్‌కి కూడా కనెక్ట్ కావచ్చు.

### Ollama లేదా LlamaEdge తో క్వాంటైజ్డ్ మోడల్స్ కాల్ చేయడం

చాలా మంది యూజర్లకు మోడల్స్‌ను స్థానికంగా నడపడానికి క్వాంటైజ్డ్ మోడల్స్ ఉపయోగించడం ఇష్టమే. [Ollama](https://ollama.com/) మరియు [LlamaEdge](https://llamaedge.com) వ్యక్తిగత యూజర్లకు వివిధ క్వాంటైజ్డ్ మోడల్స్‌ను కాల్ చేయడానికి అనుమతిస్తాయి:

#### Ollama

మీరు నేరుగా `ollama run Phi-3` ను నడుపొచ్చు లేదా మీ `.gguf` ఫైల్ పాత్ అనుసరించి `Modelfile` క్రియేట్ చేసి ఆఫ్లైన్‌లో కాన్ఫిగర్ చేయొచ్చు.

```gguf
FROM {Add your gguf file path}
TEMPLATE \"\"\"<|user|> .Prompt<|end|> <|assistant|>\"\"\"
PARAMETER stop <|end|>
PARAMETER num_ctx 4096
```

[సాంపిల్ కోడ్](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/ollama?WT.mc_id=aiml-138114-kinfeylo)

#### LlamaEdge

మీరు ఒకేసారి క్లౌడ్ మరియు ఎడ్జ్ పరికరాలలో `.gguf` ఫైళ్ళను ఉపయోగించాలనుకుంటే, LlamaEdge ఒక గొప్ప ఎంపిక. ప్రారంభించడానికి ఈ [సాంపిల్ కోడ్](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/wasm?WT.mc_id=aiml-138114-kinfeylo) చూడండి.

### Android ఫోన్లపై ఇన్‌స్టాల్ చేసి నడపండి

1. **MLC చాట్ యాప్ డౌన్‌లోడ్ చేయండి** (ఉచితం) Android ఫోన్ల కోసం.
2. APK ఫైల్ (148MB) ను డౌన్‌లోడ్ చేసి మీ పరికరం లో ఇన్‌స్టాల్ చేయండి.
3. MLC చాట్ యాప్ ను ప్రారంభించండి. మీరు Phi-3-mini సహా AI మోడల్స్ జాబితాను చూడగలుగుతారు.

### LiteRT-LM తో Phi-4-mini-reasoning నడపడం

[Phi-4-mini-reasoning](https://huggingface.co/litert-community/Phi-4-mini-reasoning) భారతీయ సమాజం మార్చిన int4 `.litertlm` బండిల్ గూగుల్ యొక్క [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) ఆన్-డివైస్ రన్‌టైమ్ కోసం అందుబాటులో ఉంది. ఆండ్రాయిడ్‌లో CPU లేదా GPUపై [Google AI Edge Gallery](https://github.com/google-ai-edge/gallery) యాప్ ద్వారా (యాప్ లోపల హగ్గింగ్ ఫేస్ నుండి బండిల్ దిగుమతి చేసుకోండి) లేదా LiteRT-LM కోట్లిన్ API ద్వారా నడుస్తుంది; అదే బండిల్ iOS, macOS, లినక్స్ మరియు విండోస్‌పై కూడా నడుస్తుంది. మోడల్ కార్డ్ కొలిచిన వేగాలు మరియు రన్ ఆదేశాలను జాబితా చేస్తుంది.

సంగ్రహంగా, Phi-3-mini ఎడ్జ్ పరికరాలలో జనరేటివ్ AI కోసం ఉత్సాహకరమైన అవకాశాలను తెరుస్తుంది, మరియు మీరు ఆండ్రాయిడ్‌లో దాని సామర్థ్యాలను అన్వేషించడం ప్రారంభించవచ్చు.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->