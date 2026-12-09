# **Pagpapatakbo ng inference ng Phi-3 sa Android**

Tuklasin natin kung paano ka makakapagsagawa ng inference gamit ang Phi-3-mini sa mga Android device. Ang Phi-3-mini ay isang bagong serye ng mga modelo mula sa Microsoft na nagbibigay-daan sa pag-deploy ng mga Large Language Model (LLM) sa mga edge device at IoT device.

## Semantic Kernel at Inference

Ang [Semantic Kernel](https://github.com/microsoft/semantic-kernel) ay isang framework para sa mga application na nagbibigay-daan sa iyong gumawa ng mga application na tugma sa Azure OpenAI Service, mga modelo ng OpenAI, at maging sa mga lokal na modelo. Kung bago ka sa Semantic Kernel, iminumungkahi naming tingnan mo ang [Cookbook ng Semantic Kernel](https://github.com/microsoft/SemanticKernelCookBook?WT.mc_id=aiml-138114-kinfeylo).

### Pag-access sa Phi-3-mini Gamit ang Semantic Kernel

Maaari mo itong pagsamahin sa Hugging Face Connector sa Semantic Kernel. Sumangguni sa [Halimbawang Code](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/semantickernel?WT.mc_id=aiml-138114-kinfeylo) na ito.

Bilang default, tumutugma ito sa ID ng modelo sa Hugging Face. Gayunpaman, maaari ka ring kumonekta sa isang lokal na binuong server ng modelo ng Phi-3-mini.

### Pagtawag sa mga Quantized na Modelo gamit ang Ollama o LlamaEdge

Mas gustong gumamit ng mga quantized na modelo ang maraming user para magpatakbo ng mga modelo nang lokal. Nagbibigay-daan ang [Ollama](https://ollama.com/) at [LlamaEdge](https://llamaedge.com) sa mga indibidwal na user na tumawag sa iba't ibang quantized na modelo:

#### Ollama

Maaari mong direktang patakbuhin ang `ollama run Phi-3` o i-configure ito para sa offline na paggamit sa pamamagitan ng paggawa ng `Modelfile` na may path papunta sa iyong file na `.gguf`.

```gguf
FROM {Add your gguf file path}
TEMPLATE \"\"\"<|user|> .Prompt<|end|> <|assistant|>\"\"\"
PARAMETER stop <|end|>
PARAMETER num_ctx 4096
```

[Halimbawang Code](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/ollama?WT.mc_id=aiml-138114-kinfeylo)

#### LlamaEdge

Kung gusto mong gumamit ng mga file na `.gguf` sa cloud at sa mga edge device nang sabay, mainam na piliin ang LlamaEdge. Sumangguni sa [halimbawang code](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/wasm?WT.mc_id=aiml-138114-kinfeylo) na ito para makapagsimula.

### Mag-install at Magpatakbo sa mga Android Phone

1. **I-download ang MLC Chat app** (Libre) para sa mga Android phone.
2. I-download ang APK file (148MB) at i-install ito sa iyong device.
3. Buksan ang MLC Chat app. Makakakita ka ng listahan ng mga AI model, kabilang ang Phi-3-mini.

### Patakbuhin ang Phi-4-mini-reasoning gamit ang LiteRT-LM

Available ang [Phi-4-mini-reasoning](https://huggingface.co/litert-community/Phi-4-mini-reasoning) bilang community-converted na int4 `.litertlm` bundle para sa on-device runtime ng [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) ng Google. Sa Android, tumatakbo ito sa CPU o GPU sa pamamagitan ng app na [Google AI Edge Gallery](https://github.com/google-ai-edge/gallery) (i-import ang bundle mula sa Hugging Face sa loob ng app) o sa pamamagitan ng LiteRT-LM Kotlin API; tumatakbo rin ang parehong bundle sa iOS, macOS, Linux at Windows. Nakalista sa model card ang mga nasukat na bilis at ang mga command para patakbuhin ito.

Sa kabuuan, nagbubukas ang Phi-3-mini ng mga kapana-panabik na posibilidad para sa generative AI sa mga edge device, at maaari mo nang simulang tuklasin ang mga kakayahan nito sa Android.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->