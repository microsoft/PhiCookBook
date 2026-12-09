# **ആൻഡ്രോയിഡിൽ Phi-3 ഉപയോഗിച്ചുള്ള ഇൻഫറൻസ്**

ആൻഡ്രോയിഡ് ഉപകരണങ്ങളിൽ Phi-3-mini ഉപയോഗിച്ച് എങ്ങനെ ഇൻഫറൻസ് നടത്താമെന്ന് നമുക്ക് പരിശോധിക്കാം. Large Language Models വിന്യസിക്കാൻ സഹായിക്കുന്ന പുതിയ മോഡൽ ശ്രേണിയാണ് Microsoft-ൽ നിന്നുള്ള Phi-3-mini (LLM-കൾ) എഡ്ജ് ഉപകരണങ്ങളിലും IoT ഉപകരണങ്ങളിലും.

## Semantic Kernel-ഉം ഇൻഫറൻസും

[Semantic Kernel](https://github.com/microsoft/semantic-kernel) Azure OpenAI Service, OpenAI മോഡലുകൾ, പ്രാദേശിക മോഡലുകൾ എന്നിവയുമായി പൊരുത്തപ്പെടുന്ന ആപ്ലിക്കേഷനുകൾ സൃഷ്ടിക്കാൻ നിങ്ങളെ അനുവദിക്കുന്ന ഒരു ആപ്ലിക്കേഷൻ ഫ്രെയിംവർക്കാണ്. Semantic Kernel നിങ്ങൾക്ക് പുതിയതാണെങ്കിൽ, ഇത് പരിശോധിക്കാൻ ഞങ്ങൾ നിർദ്ദേശിക്കുന്നു [Semantic Kernel പാചകക്കുറിപ്പുകൾ](https://github.com/microsoft/SemanticKernelCookBook?WT.mc_id=aiml-138114-kinfeylo).

### Semantic Kernel ഉപയോഗിച്ച് Phi-3-mini ആക്‌സസ് ചെയ്യാൻ

Semantic Kernel-ലെ Hugging Face Connector-ുമായി ഇത് സംയോജിപ്പിക്കാം. ഇത് പരിശോധിക്കുക [സാമ്പിൾ കോഡ്](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/semantickernel?WT.mc_id=aiml-138114-kinfeylo).

സ്ഥിരസ്ഥിതിയായി, ഇത് Hugging Face-ലെ മോഡൽ ID-യുമായി ബന്ധപ്പെട്ടിരിക്കുന്നു. എന്നാൽ, പ്രാദേശികമായി നിർമ്മിച്ച Phi-3-mini മോഡൽ സെർവറിലേക്കും നിങ്ങൾക്ക് കണക്റ്റുചെയ്യാം.

### Ollama അല്ലെങ്കിൽ LlamaEdge ഉപയോഗിച്ച് ക്വാണ്ടൈസ് ചെയ്ത മോഡലുകൾ വിളിക്കൽ

മോഡലുകൾ പ്രാദേശികമായി പ്രവർത്തിപ്പിക്കാൻ ക്വാണ്ടൈസ് ചെയ്ത മോഡലുകൾ ഉപയോഗിക്കാനാണ് പല ഉപയോക്താക്കളും ഇഷ്ടപ്പെടുന്നത്. [Ollama](https://ollama.com/) കൂടാതെ [LlamaEdge](https://llamaedge.com) വിവിധ ക്വാണ്ടൈസ് ചെയ്ത മോഡലുകൾ വിളിക്കാൻ വ്യക്തിഗത ഉപയോക്താക്കളെ അനുവദിക്കുന്നു:

#### Ollama

നിങ്ങൾക്ക് നേരിട്ട് പ്രവർത്തിപ്പിക്കാം `ollama run Phi-3` അല്ലെങ്കിൽ ഒരു സൃഷ്ടിച്ച് ഓഫ്‌ലൈനായി ക്രമീകരിക്കാം `Modelfile` നിങ്ങളുടെ പാതയുള്ള `.gguf` ഫയൽ.

```gguf
FROM {Add your gguf file path}
TEMPLATE \"\"\"<|user|> .Prompt<|end|> <|assistant|>\"\"\"
PARAMETER stop <|end|>
PARAMETER num_ctx 4096
```

[സാമ്പിൾ കോഡ്](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/ollama?WT.mc_id=aiml-138114-kinfeylo)

#### LlamaEdge

ഉപയോഗിക്കാൻ നിങ്ങൾ ആഗ്രഹിക്കുന്നുവെങ്കിൽ `.gguf` ക്ലൗഡിലും എഡ്ജ് ഉപകരണങ്ങളിലും ഒരേസമയം ഫയലുകൾ, LlamaEdge ഒരു മികച്ച തിരഞ്ഞെടുപ്പാണ്. ആരംഭിക്കാൻ ഇത് പരിശോധിക്കാം [സാമ്പിൾ കോഡ്](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/wasm?WT.mc_id=aiml-138114-kinfeylo) ആരംഭിക്കുന്നതിന്.

### ആൻഡ്രോയിഡ് ഫോണുകളിൽ ഇൻസ്റ്റാൾ ചെയ്ത് പ്രവർത്തിപ്പിക്കുക

1. **MLC Chat ആപ്പ് ഡൗൺലോഡ് ചെയ്യുക** (സൗജന്യം) ആൻഡ്രോയിഡ് ഫോണുകൾക്കായി.
2. APK ഫയൽ ഡൗൺലോഡ് ചെയ്യുക (148MB) അത് നിങ്ങളുടെ ഉപകരണത്തിൽ ഇൻസ്റ്റാൾ ചെയ്യുക.
3. MLC Chat ആപ്പ് തുറക്കുക. Phi-3-mini ഉൾപ്പെടെയുള്ള AI മോഡലുകളുടെ ഒരു പട്ടിക നിങ്ങൾക്ക് കാണാം.

### LiteRT-LM ഉപയോഗിച്ച് Phi-4-mini-reasoning പ്രവർത്തിപ്പിക്കുക

[Phi-4-mini-reasoning](https://huggingface.co/litert-community/Phi-4-mini-reasoning) കമ്മ്യൂണിറ്റി പരിവർത്തനം ചെയ്ത int4 ആയി ലഭ്യമാണ് `.litertlm` Google-ന്റെ [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) ഓൺ-ഡിവൈസ് റൺടൈമിനുള്ള ബണ്ടിൽ. ആൻഡ്രോയിഡിൽ, ഇത് CPU-യിലോ GPU-യിലോ പ്രവർത്തിക്കുന്നു; അതിന് ഉപയോഗിക്കുന്നത് [Google AI Edge Gallery](https://github.com/google-ai-edge/gallery) ആപ്പ് (ആപ്പിനുള്ളിൽ Hugging Face-ൽ നിന്ന് ബണ്ടിൽ ഇംപോർട്ട് ചെയ്യുക) അല്ലെങ്കിൽ LiteRT-LM Kotlin API വഴി; അതേ ബണ്ടിൽ iOS, macOS, Linux, Windows എന്നിവയിലും പ്രവർത്തിക്കുന്നു. അളന്ന വേഗതകളും പ്രവർത്തിപ്പിക്കാനുള്ള കമാൻഡുകളും മോഡൽ കാർഡിൽ നൽകിയിട്ടുണ്ട്.

ചുരുക്കത്തിൽ, Phi-3-mini എഡ്ജ് ഉപകരണങ്ങളിൽ ജനറേറ്റീവ് AI-ക്കായി ആവേശകരമായ സാധ്യതകൾ തുറക്കുന്നു; ആൻഡ്രോയിഡിൽ അതിന്റെ കഴിവുകൾ നിങ്ങൾക്ക് ഇപ്പോൾത്തന്നെ പരിശോധിച്ചു തുടങ്ങാം.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->