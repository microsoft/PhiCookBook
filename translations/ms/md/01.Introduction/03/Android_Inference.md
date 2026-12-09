# **Inferens Phi-3 pada Android**

Mari kita terokai cara anda boleh melakukan inferens dengan Phi-3-mini pada peranti Android. Phi-3-mini ialah siri model baharu daripada Microsoft yang membolehkan penggunaan Model Bahasa Besar (LLM) pada peranti pinggir dan peranti IoT.

## Semantic Kernel dan Inferens

[Semantic Kernel](https://github.com/microsoft/semantic-kernel) ialah rangka kerja aplikasi yang membolehkan anda mencipta aplikasi yang serasi dengan Azure OpenAI Service, model OpenAI dan juga model setempat. Jika anda masih baharu dengan Semantic Kernel, kami mencadangkan anda melihat [Buku Masakan Semantic Kernel](https://github.com/microsoft/SemanticKernelCookBook?WT.mc_id=aiml-138114-kinfeylo).

### Mengakses Phi-3-mini Menggunakan Semantic Kernel

Anda boleh menggabungkannya dengan Penyambung Hugging Face dalam Semantic Kernel. Rujuk [Kod Contoh](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/semantickernel?WT.mc_id=aiml-138114-kinfeylo) ini.

Secara lalai, ia sepadan dengan ID model di Hugging Face. Walau bagaimanapun, anda juga boleh menyambung kepada pelayan model Phi-3-mini yang dibina secara setempat.

### Memanggil Model Terkuantum dengan Ollama atau LlamaEdge

Ramai pengguna lebih suka menggunakan model terkuantum untuk menjalankan model secara setempat. [Ollama](https://ollama.com/) dan [LlamaEdge](https://llamaedge.com) membolehkan pengguna individu memanggil pelbagai model terkuantum:

#### Ollama

Anda boleh menjalankan `ollama run Phi-3` secara terus atau mengkonfigurasikannya di luar talian dengan mencipta `Modelfile` yang mengandungi laluan ke fail `.gguf` anda.

```gguf
FROM {Add your gguf file path}
TEMPLATE \"\"\"<|user|> .Prompt<|end|> <|assistant|>\"\"\"
PARAMETER stop <|end|>
PARAMETER num_ctx 4096
```

[Kod Contoh](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/ollama?WT.mc_id=aiml-138114-kinfeylo)

#### LlamaEdge

Jika anda mahu menggunakan fail `.gguf` dalam awan dan pada peranti pinggir secara serentak, LlamaEdge ialah pilihan yang bagus. Anda boleh merujuk [kod contoh](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/wasm?WT.mc_id=aiml-138114-kinfeylo) ini untuk bermula.

### Pasang dan Jalankan pada Telefon Android

1. **Muat turun aplikasi MLC Chat** (Percuma) untuk telefon Android.
2. Muat turun fail APK (148MB) dan pasangkannya pada peranti anda.
3. Lancarkan aplikasi MLC Chat. Anda akan melihat senarai model AI, termasuk Phi-3-mini.

### Jalankan Phi-4-mini-reasoning dengan LiteRT-LM

[Phi-4-mini-reasoning](https://huggingface.co/litert-community/Phi-4-mini-reasoning) tersedia sebagai himpunan `.litertlm` int4 yang ditukar oleh komuniti untuk masa jalan pada peranti [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) Google. Pada Android, ia berjalan pada CPU atau GPU melalui aplikasi [Google AI Edge Gallery](https://github.com/google-ai-edge/gallery) (import himpunan tersebut daripada Hugging Face dalam aplikasi) atau melalui API Kotlin LiteRT-LM; himpunan yang sama juga berjalan pada iOS, macOS, Linux dan Windows. Kad model menyenaraikan kelajuan yang diukur dan arahan untuk menjalankannya.

Ringkasnya, Phi-3-mini membuka peluang menarik untuk AI generatif pada peranti pinggir, dan anda boleh mula meneroka keupayaannya pada Android.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->