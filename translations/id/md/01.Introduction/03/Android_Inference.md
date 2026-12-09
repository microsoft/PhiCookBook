# **Inferensi Phi-3 di Android**

Mari kita jelajahi cara melakukan inferensi dengan Phi-3-mini di perangkat Android. Phi-3-mini adalah seri model baru dari Microsoft yang memungkinkan penerapan Model Bahasa Besar (LLM) di perangkat edge dan perangkat IoT.

## Semantic Kernel dan Inferensi

[Semantic Kernel](https://github.com/microsoft/semantic-kernel) adalah kerangka kerja aplikasi yang memungkinkan Anda membuat aplikasi yang kompatibel dengan Azure OpenAI Service, model OpenAI, dan bahkan model lokal. Jika Anda baru mengenal Semantic Kernel, kami menyarankan Anda melihat [Buku Resep Semantic Kernel](https://github.com/microsoft/SemanticKernelCookBook?WT.mc_id=aiml-138114-kinfeylo).

### Mengakses Phi-3-mini Menggunakan Semantic Kernel

Anda dapat menggabungkannya dengan Hugging Face Connector di Semantic Kernel. Lihat [Kode Contoh](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/semantickernel?WT.mc_id=aiml-138114-kinfeylo) ini.

Secara default, model ini menggunakan ID model di Hugging Face. Namun, Anda juga dapat terhubung ke server model Phi-3-mini yang dibuat secara lokal.

### Memanggil Model Terkuantisasi dengan Ollama atau LlamaEdge

Banyak pengguna lebih memilih menggunakan model terkuantisasi untuk menjalankan model secara lokal. [Ollama](https://ollama.com/) dan [LlamaEdge](https://llamaedge.com) memungkinkan pengguna menjalankan berbagai model terkuantisasi:

#### Ollama

Anda dapat langsung menjalankan `ollama run Phi-3` atau mengonfigurasinya secara offline dengan membuat `Modelfile` yang berisi jalur ke file `.gguf` Anda.

```gguf
FROM {Add your gguf file path}
TEMPLATE \"\"\"<|user|> .Prompt<|end|> <|assistant|>\"\"\"
PARAMETER stop <|end|>
PARAMETER num_ctx 4096
```

[Kode Contoh](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/ollama?WT.mc_id=aiml-138114-kinfeylo)

#### LlamaEdge

Jika Anda ingin menggunakan file `.gguf` di cloud dan perangkat edge secara bersamaan, LlamaEdge adalah pilihan yang tepat. Anda dapat melihat [kode contoh](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/wasm?WT.mc_id=aiml-138114-kinfeylo) ini untuk memulai.

### Instal dan Jalankan di Ponsel Android

1. **Unduh aplikasi MLC Chat** (Gratis) untuk ponsel Android.
2. Unduh file APK (148 MB) dan instal di perangkat Anda.
3. Buka aplikasi MLC Chat. Anda akan melihat daftar model AI, termasuk Phi-3-mini.

### Jalankan Phi-4-mini-reasoning dengan LiteRT-LM

[Phi-4-mini-reasoning](https://huggingface.co/litert-community/Phi-4-mini-reasoning) tersedia sebagai bundel `.litertlm` int4 yang dikonversi oleh komunitas untuk runtime di perangkat [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) milik Google. Di Android, model ini berjalan menggunakan CPU atau GPU melalui aplikasi [Google AI Edge Gallery](https://github.com/google-ai-edge/gallery) (impor bundel dari Hugging Face di dalam aplikasi) atau melalui LiteRT-LM Kotlin API; bundel yang sama juga berjalan di iOS, macOS, Linux, dan Windows. Kartu model mencantumkan kecepatan yang diukur dan perintah untuk menjalankannya.

Singkatnya, Phi-3-mini membuka berbagai kemungkinan menarik untuk AI generatif di perangkat edge, dan Anda dapat mulai menjelajahi kemampuannya di Android.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->