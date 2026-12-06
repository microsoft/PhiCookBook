# **Sklepanje s Phi-3 v Androidu**

Raziščimo, kako lahko izvajate sklepanje z modelom Phi-3-mini v napravah Android. Phi-3-mini je nova serija Microsoftovih modelov, ki omogoča uvedbo velikih jezikovnih modelov (LLM) v robnih napravah in napravah IoT.

## Semantic Kernel in sklepanje

[Semantic Kernel](https://github.com/microsoft/semantic-kernel) je ogrodje za aplikacije, ki omogoča ustvarjanje aplikacij, združljivih s storitvijo Azure OpenAI Service, modeli OpenAI in celo lokalnimi modeli. Če ste novi uporabnik orodja Semantic Kernel, vam priporočamo, da si ogledate [kuharsko knjigo Semantic Kernel](https://github.com/microsoft/SemanticKernelCookBook?WT.mc_id=aiml-138114-kinfeylo).

### Dostop do Phi-3-mini s Semantic Kernel

Uporabite ga lahko v kombinaciji s povezovalnikom Hugging Face v orodju Semantic Kernel. Oglejte si to [vzorčno kodo](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/semantickernel?WT.mc_id=aiml-138114-kinfeylo).

Privzeto ustreza ID-ju modela na Hugging Face. Lahko pa se povežete tudi z lokalno izdelanim strežnikom modela Phi-3-mini.

### Klicanje kvantiziranih modelov z Ollama ali LlamaEdge

Mnogi uporabniki za lokalno izvajanje modelov raje uporabljajo kvantizirane modele. [Ollama](https://ollama.com/) in [LlamaEdge](https://llamaedge.com) posameznim uporabnikom omogočata uporabo različnih kvantiziranih modelov:

#### Ollama

Neposredno lahko zaženete `ollama run Phi-3` ali ga konfigurirate za uporabo brez povezave tako, da ustvarite `Modelfile` s potjo do datoteke `.gguf`.

```gguf
FROM {Add your gguf file path}
TEMPLATE \"\"\"<|user|> .Prompt<|end|> <|assistant|>\"\"\"
PARAMETER stop <|end|>
PARAMETER num_ctx 4096
```

[Vzorčna koda](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/ollama?WT.mc_id=aiml-138114-kinfeylo)

#### LlamaEdge

Če želite datoteke `.gguf` hkrati uporabljati v oblaku in na robnih napravah, je LlamaEdge odlična izbira. Za začetek si lahko ogledate to [vzorčno kodo](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/wasm?WT.mc_id=aiml-138114-kinfeylo).

### Namestitev in zagon v telefonih Android

1. **Prenesite aplikacijo MLC Chat** (brezplačno) za telefone Android.
2. Prenesite datoteko APK (148 MB) in jo namestite v napravo.
3. Zaženite aplikacijo MLC Chat. Prikazal se bo seznam modelov UI, vključno s Phi-3-mini.

### Zagon Phi-4-mini-reasoning z LiteRT-LM

[Phi-4-mini-reasoning](https://huggingface.co/litert-community/Phi-4-mini-reasoning) je na voljo kot skupnostno pretvorjen paket int4 `.litertlm` za izvajalno okolje [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) podjetja Google, ki deluje v napravi. V sistemu Android se izvaja na procesorju ali grafičnem procesorju prek aplikacije [Google AI Edge Gallery](https://github.com/google-ai-edge/gallery) (paket uvozite iz Hugging Face znotraj aplikacije) ali prek API-ja LiteRT-LM Kotlin; isti paket deluje tudi v sistemih iOS, macOS, Linux in Windows. Na kartici modela so navedene izmerjene hitrosti in ukazi za zagon.

Če povzamemo, Phi-3 odpira vznemirljive možnosti za generativno UI v robnih napravah, njegove zmogljivosti pa lahko začnete raziskovati v sistemu Android.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->