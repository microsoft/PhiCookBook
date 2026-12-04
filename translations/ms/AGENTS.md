# AGENTS.md

## Gambaran Projek

PhiCookBook adalah repositori buku masak yang komprehensif yang mengandungi contoh praktikal, tutorial, dan dokumentasi untuk bekerja dengan keluarga Model Bahasa Kecil (SLM) Phi milik Microsoft. Repositori ini menunjukkan pelbagai kes penggunaan termasuk inferens, penalaan halus, kuantisasi, pelaksanaan RAG, dan aplikasi multimodal di pelbagai platform dan rangka kerja.

**Teknologi Utama:**
- **Bahasa:** Python, C#/.NET, JavaScript/Node.js
- **Rangka Kerja:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Platform:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Jenis Model:** Phi-3, Phi-3.5, Phi-4 (varian teks, visi, multimodal, penalaran)

**Struktur Repositori:**
- `/code/` - Contoh kod yang berfungsi dan pelaksanaan sampel
- `/md/` - Dokumentasi terperinci, tutorial, dan panduan cara
- `/translations/` - Terjemahan pelbagai bahasa (50+ bahasa melalui aliran kerja automatik)
- `/.devcontainer/` - Konfigurasi bekas pembangunan (Python 3.12 dengan Ollama)

## Persediaan Persekitaran Pembangunan

### Menggunakan GitHub Codespaces atau Dev Containers (Disyorkan)

1. Buka di GitHub Codespaces (paling cepat):
   - Klik lencana "Open in GitHub Codespaces" dalam README
   - Bekas secara automatik dikonfigurasikan dengan Python 3.12 dan Ollama dengan Phi-3

2. Buka dalam VS Code Dev Containers:
   - Gunakan lencana "Open in Dev Containers" dari README
   - Bekas memerlukan memori hos minimum 16GB

### Persediaan Tempatan

**Prasyarat:**
- Python 3.12 atau lebih baru
- SDK .NET 8.0 (untuk contoh C#)
- Node.js 18+ dan npm (untuk contoh JavaScript)
- RAM minimum 16GB disyorkan

**Pemasangan:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Untuk Contoh Python:**
Navigasi ke direktori contoh tertentu dan pasang kebergantungan:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**Untuk Contoh .NET:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**Untuk Contoh JavaScript/Web:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## Organisasi Repositori

### Contoh Kod (`/code/`)

- **01.Introduce/** - Pengenalan asas dan sampel permulaan
- **03.Finetuning/** dan **04.Finetuning/** - Contoh penalaan halus dengan pelbagai kaedah
- **03.Inference/** - Contoh inferens pada perkakasan berbeza (AIPC, MLX)
- **06.E2E/** - Sampel aplikasi hujung ke hujung
- **07.Lab/** - Pelaksanaan makmal/eksperimen
- **08.RAG/** - Sampel Penjanaan Beraugmenkan Pengambilan (RAG)
- **09.UpdateSamples/** - Sampel terkini yang telah dikemas kini

### Dokumentasi (`/md/`)

- **01.Introduction/** - Panduan pengenalan, persediaan persekitaran, panduan platform
- **02.Application/** - Sampel aplikasi yang disusun mengikut jenis (Teks, Kod, Visi, Audio, dll.)
- **02.QuickStart/** - Panduan mula cepat untuk Microsoft Foundry dan SDK OpenAI (`GitHubModel_QuickStart.md` telah dipindahkan selepas GitHub Models dihentikan)
- **03.FineTuning/** - Dokumentasi dan tutorial penalaan halus
- **04.HOL/** - Makmal praktikal (termasuk contoh .NET)

### Format Fail

- **Jupyter Notebooks (`.ipynb`)** - Tutorial Python interaktif bertanda 📓 dalam README
- **Skrip Python (`.py`)** - Contoh Python berdiri sendiri
- **Projek C# (`.csproj`, `.sln`)** - Aplikasi dan sampel .NET
- **JavaScript (`.js`, `package.json`)** - Contoh berasaskan web dan Node.js
- **Markdown (`.md`)** - Dokumentasi dan panduan

## Bekerja dengan Contoh

### Menjalankan Jupyter Notebooks

Kebanyakan contoh disediakan sebagai buku nota Jupyter:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Menjalankan Skrip Python

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### Menjalankan Contoh .NET

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Atau bina keseluruhan penyelesaian:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### Menjalankan Contoh JavaScript/Web

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Ujian

Repositori ini mengandungi contoh kod dan tutorial dan bukannya projek perisian tradisional dengan ujian unit. Pengesahan biasanya dilakukan dengan:

1. **Menjalankan contoh** - Setiap contoh harus berjalan tanpa ralat
2. **Memeriksa output** - Semak bahawa respons model adalah sesuai
3. **Mengikuti tutorial** - Panduan langkah demi langkah harus berfungsi seperti yang didokumentasikan

**Pendekatan pengesahan biasa:**
- Uji pelaksanaan contoh dalam persekitaran sasaran
- Sahkan kebergantungan dipasang dengan betul
- Periksa bahawa muat turun/pemuatan model berjaya
- Sahkan tingkah laku yang dijangka sepadan dengan dokumentasi

## Gaya Kod dan Konvensyen

### Garis Panduan Umum

- Contoh harus jelas, berkomentar dengan baik, dan bersifat pendidikan
- Ikuti konvensyen spesifik bahasa (PEP 8 untuk Python, piawaian C# untuk .NET)
- Fokuskan contoh pada menunjukkan kemampuan model Phi tertentu
- Sertakan komen yang menerangkan konsep utama dan parameter spesifik model

### Piawaian Dokumentasi

**Format URL:**
- Gunakan format `[text](../../url)` tanpa ruang tambahan
- Pautan relatif: Gunakan `./` untuk direktori semasa, `../` untuk induk
- Tiada lokal negara khusus dalam URL (elakkan `/en-us/`, `/en/`)

**Imej:**
- Simpan semua imej dalam direktori `/imgs/`
- Gunakan nama deskriptif dengan aksara Inggeris, nombor, dan das
- Contoh: `phi-3-architecture.png`

**Fail Markdown:**
- Rujuk contoh kerja sebenarnya dalam direktori `/code/`
- Kekalkan dokumentasi selaras dengan perubahan kod
- Gunakan emoji 📓 untuk menandakan pautan buku nota Jupyter dalam README

### Pengorganisasian Fail

- Contoh kod dalam `/code/` disusun mengikut topik/ciri
- Dokumentasi dalam `/md/` mencerminkan struktur kod apabila berkenaan
- Simpan fail berkaitan (buku nota, skrip, konfigurasi) bersama dalam subdirektori

## Garis Panduan Permintaan Tarik

### Sebelum Menghantar

1. **Fork repositori** ke akaun anda
2. **Pisahkan PR mengikut jenis:**
   - Pembetulan bug dalam satu PR
   - Kemas kini dokumentasi dalam PR berasingan
   - Contoh baru dalam PR berasingan
   - Pembetulan typo boleh digabungkan

3. **Tangani konflik penggabungan:**
   - Kemas kini cawangan `main` tempatan anda sebelum membuat perubahan
   - Selaraskan dengan arus atas dengan kerap

4. **PR Terjemahan:**
   - Mesti termasuk terjemahan untuk SEMUA fail dalam folder
   - Kekalkan struktur yang konsisten dengan bahasa asal

### Semakan Diperlukan

PR secara automatik menjalankan aliran kerja GitHub untuk mengesahkan:

1. **Pengesahan laluan relatif** - Semua pautan dalaman mesti berfungsi
   - Uji pautan secara tempatan: Ctrl+Klik dalam VS Code
   - Gunakan cadangan laluan dari VS Code (`./` atau `../`)

2. **Pemeriksaan lokal URL** - URL web mesti tiada lokal negara
   - Keluarkan `/en-us/`, `/en/`, atau kod bahasa lain
   - Gunakan URL antarabangsa generik

3. **Pemeriksaan URL rosak** - Semua URL mesti memulangkan status 200
   - Sahkan pautan boleh diakses sebelum menghantar
   - Nota: Beberapa kegagalan mungkin disebabkan sekatan rangkaian

### Format Tajuk PR

```
[component] Brief description
```

Contoh:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Corak Pembangunan Lazim

### Bekerja dengan Model Phi

**Muat Model:**
- Contoh menggunakan pelbagai rangka kerja: Transformers, ONNX Runtime, MLX, OpenVINO
- Model biasanya dimuat turun dari Hugging Face atau Azure, atau dijalankan secara tempatan dengan Foundry Local
- Semak keserasian model dengan perkakasan anda (CPU, GPU, NPU)

**Corak Inferens:**
- Penjanaan teks: Kebanyakan contoh menggunakan varian sembang/arahan
- Visi: Phi-3-vision dan Phi-4-multimodal untuk pemahaman imej
- Audio: Phi-4-multimodal menyokong input audio
- Penalaran: varian Phi-4-reasoning untuk tugas penalaran lanjutan

### Nota Spesifik Platform

**Microsoft Foundry:**
- Memerlukan langganan Azure dan kekunci API
- Lihat `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (dihentikan):**
- GitHub Models dihentikan pada 30 Julai 2026, dan SDK beta `azure-ai-inference` pada 26 Ogos 2026; jangan tambah sampel baru yang menggunakannya
- Gunakan SDK `openai` dengan titik akhir Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) atau Foundry Local sebagai gantinya
- Lihat `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Inferens Tempatan:**
- ONNX Runtime: Inferens rentas platform yang dioptimumkan
- Ollama: Pengurusan model tempatan mudah (pra-konfigurasikan dalam bekas pembangunan)
- Apple MLX: Dioptimumkan untuk Apple Silicon

## Penyelesaian Masalah

### Isu Lazim

**Isu Memori:**
- Model Phi memerlukan RAM yang besar (terutamanya varian visi/multimodal)
- Gunakan model berkuantisasi untuk persekitaran yang berhad sumber
- Lihat `/md/01.Introduction/04/QuantifyingPhi.md`

**Konflik Kebergantungan:**
- Contoh Python mungkin mempunyai keperluan versi khusus
- Gunakan persekitaran maya untuk setiap contoh
- Semak fail individu `requirements.txt`

**Kegagalan Muat Turun Model:**
- Model besar mungkin tamat masa pada sambungan perlahan
- Pertimbangkan menggunakan persekitaran awan (Codespaces, Azure)
- Semak cache Hugging Face: `~/.cache/huggingface/`

**Isu Projek .NET:**
- Pastikan SDK .NET 8.0 dipasang
- Gunakan `dotnet restore` sebelum bina
- Beberapa projek mempunyai konfigurasi khusus CUDA (Debug_Cuda)

**Contoh JavaScript/Web:**
- Gunakan Node.js 18+ untuk keserasian
- Kosongkan `node_modules` dan pasang semula jika isu berterusan
- Semak konsol penyemak imbas untuk isu keserasian WebGPU

### Mendapatkan Bantuan

- **Discord:** Sertai Komuniti Microsoft Foundry Discord
- **GitHub Issues:** Laporkan pepijat dan isu dalam repositori
- **GitHub Discussions:** Tanyakan soalan dan kongsi pengetahuan

## Konteks Tambahan

### AI Bertanggungjawab

Semua penggunaan model Phi harus mengikut prinsip AI Bertanggungjawab Microsoft:
- Keadilan, kebolehpercayaan, keselamatan
- Privasi dan keselamatan
- Inklusiviti, ketelusan, akauntabiliti
- Gunakan Azure AI Content Safety untuk aplikasi produksi
- Lihat `/md/01.Introduction/01/01.AISafety.md`

### Terjemahan

- 50+ bahasa disokong melalui GitHub Action automatik
- Terjemahan dalam direktori `/translations/`
- Diselenggara oleh aliran kerja co-op-translator
- Jangan sunting fail terjemahan secara manual (auto-dihasilkan)

### Menyumbang

- Ikuti garis panduan dalam `CONTRIBUTING.md`
- Setuju pada Perjanjian Lesen Penyumbang (CLA)
- Patuhi Kod Etik Sumber Terbuka Microsoft
- Jangan masukkan keselamatan dan kelayakan dalam komit

### Sokongan Pelbagai Bahasa

Ini adalah repositori pelbagai bahasa dengan contoh dalam:
- **Python** - Aliran kerja ML/AI, buku nota Jupyter, penalaan halus
- **C#/.NET** - Aplikasi perusahaan, integrasi ONNX Runtime
- **JavaScript** - AI berasaskan web, inferens pelayar dengan WebGPU

Pilih bahasa yang paling sesuai dengan kes penggunaan dan sasaran pelaksanaan anda.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->