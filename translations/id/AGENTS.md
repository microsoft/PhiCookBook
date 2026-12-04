# AGENTS.md

## Ikhtisar Proyek

PhiCookBook adalah repositori buku masak komprehensif yang berisi contoh praktis, tutorial, dan dokumentasi untuk bekerja dengan keluarga Small Language Models (SLM) Phi dari Microsoft. Repositori ini menunjukkan berbagai kasus penggunaan termasuk inferensi, fine-tuning, kuantisasi, implementasi RAG, dan aplikasi multimodal di berbagai platform dan kerangka kerja.

**Teknologi Utama:**
- **Bahasa:** Python, C#/.NET, JavaScript/Node.js
- **Kerangka Kerja:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Platform:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Tipe Model:** Phi-3, Phi-3.5, Phi-4 (varian teks, visi, multimodal, penalaran)

**Struktur Repositori:**
- `/code/` - Contoh kode kerja dan implementasi sampel
- `/md/` - Dokumentasi terperinci, tutorial, dan panduan cara
- `/translations/` - Terjemahan multi-bahasa (50+ bahasa melalui workflow otomatis)
- `/.devcontainer/` - Konfigurasi dev container (Python 3.12 dengan Ollama)

## Setup Lingkungan Pengembangan

### Menggunakan GitHub Codespaces atau Dev Containers (Direkomendasikan)

1. Buka di GitHub Codespaces (paling cepat):
   - Klik lencana "Open in GitHub Codespaces" di README
   - Container otomatis dikonfigurasi dengan Python 3.12 dan Ollama dengan Phi-3

2. Buka di VS Code Dev Containers:
   - Gunakan lencana "Open in Dev Containers" dari README
   - Container membutuhkan memori host minimal 16GB

### Pengaturan Lokal

**Prasyarat:**
- Python 3.12 atau lebih baru
- .NET 8.0 SDK (untuk contoh C#)
- Node.js 18+ dan npm (untuk contoh JavaScript)
- Direkomendasikan RAM minimum 16GB

**Instalasi:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Untuk Contoh Python:**
Arahkan ke direktori contoh spesifik dan pasang dependensi:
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

### Contoh Kode (`/code/`)

- **01.Introduce/** - Pengenalan dasar dan contoh memulai
- **03.Finetuning/** dan **04.Finetuning/** - Contoh fine-tuning dengan berbagai metode
- **03.Inference/** - Contoh inferensi di perangkat keras berbeda (AIPC, MLX)
- **06.E2E/** - Contoh aplikasi end-to-end
- **07.Lab/** - Implementasi laboratorium/eksperimen
- **08.RAG/** - Contoh Retrieval-Augmented Generation
- **09.UpdateSamples/** - Contoh terbaru yang diperbarui

### Dokumentasi (`/md/`)

- **01.Introduction/** - Panduan pengantar, setup lingkungan, panduan platform
- **02.Application/** - Contoh aplikasi diatur menurut tipe (Teks, Kode, Visi, Audio, dll.)
- **02.QuickStart/** - Panduan cepat untuk Microsoft Foundry dan SDK OpenAI (`GitHubModel_QuickStart.md` dipindahkan setelah GitHub Models dihentikan)
- **03.FineTuning/** - Dokumentasi dan tutorial fine-tuning
- **04.HOL/** - Laboratorium praktik (termasuk contoh .NET)

### Format Berkas

- **Jupyter Notebooks (`.ipynb`)** - Tutorial Python interaktif dengan tanda 📓 di README
- **Python Scripts (`.py`)** - Contoh Python mandiri
- **C# Projects (`.csproj`, `.sln`)** - Aplikasi dan contoh .NET
- **JavaScript (`.js`, `package.json`)** - Contoh berbasis web dan Node.js
- **Markdown (`.md`)** - Dokumentasi dan panduan

## Bekerja dengan Contoh

### Menjalankan Jupyter Notebooks

Sebagian besar contoh disediakan sebagai Jupyter notebooks:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Menjalankan Python Scripts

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

Atau bangun solusi secara keseluruhan:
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

## Pengujian

Repositori ini berisi kode contoh dan tutorial daripada proyek perangkat lunak tradisional dengan unit test. Validasi biasanya dilakukan dengan:

1. **Menjalankan contoh** - Setiap contoh harus dieksekusi tanpa error
2. **Memverifikasi keluaran** - Periksa bahwa respons model sesuai
3. **Mengikuti tutorial** - Panduan langkah demi langkah harus bekerja seperti yang didokumentasikan

**Pendekatan validasi umum:**
- Uji eksekusi contoh di lingkungan target
- Verifikasi instalasi dependensi berjalan dengan benar
- Periksa bahwa model dapat diunduh/dimuat dengan sukses
- Konfirmasi perilaku yang diharapkan sesuai dokumentasi

## Gaya dan Konvensi Kode

### Panduan Umum

- Contoh harus jelas, diberi komentar dengan baik, dan bersifat edukatif
- Ikuti konvensi spesifik bahasa (PEP 8 untuk Python, standar C# untuk .NET)
- Jaga contoh fokus pada demonstrasi kemampuan model Phi tertentu
- Sertakan komentar yang menjelaskan konsep kunci dan parameter spesifik model

### Standar Dokumentasi

**Format URL:**
- Gunakan format `[text](../../url)` tanpa spasi tambahan
- Tautan relatif: Gunakan `./` untuk direktori saat ini, `../` untuk induk
- Tidak menggunakan lokal khusus negara dalam URL (hindari `/en-us/`, `/en/`)

**Gambar:**
- Simpan semua gambar di direktori `/imgs/`
- Gunakan nama deskriptif dengan karakter Inggris, angka, dan tanda hubung
- Contoh: `phi-3-architecture.png`

**Berkas Markdown:**
- Referensi contoh kerja aktual di direktori `/code/`
- Jaga dokumentasi agar sinkron dengan perubahan kode
- Gunakan emoji 📓 untuk menandai tautan notebook Jupyter di README

### Organisasi Berkas

- Contoh kode di `/code/` diatur menurut topik/fungsi
- Dokumentasi di `/md/` mencerminkan struktur kode bila memungkinkan
- Simpan berkas terkait (notebook, skrip, konfigurasi) bersama di subdirektori

## Pedoman Pull Request

### Sebelum Mengirimkan

1. **Fork repositori** ke akun Anda
2. **Pisahkan PR berdasarkan tipe:**
   - Perbaikan bug dalam satu PR
   - Pembaruan dokumentasi di PR lain
   - Contoh baru dalam PR terpisah
   - Perbaikan typo bisa digabungkan

3. **Tangani konflik merge:**
   - Perbarui cabang `main` lokal Anda sebelum melakukan perubahan
   - Sinkronkan dengan upstream secara rutin

4. **PR Terjemahan:**
   - Harus menyertakan terjemahan untuk SEMUA berkas di folder
   - Pertahankan struktur konsisten dengan bahasa asli

### Pemeriksaan Wajib

PR secara otomatis menjalankan workflow GitHub untuk memvalidasi:

1. **Validasi jalur relatif** - Semua tautan internal harus berfungsi
   - Uji tautan secara lokal: Ctrl+Click di VS Code
   - Gunakan saran jalur dari VS Code (`./` atau `../`)

2. **Cek lokal URL** - URL web tidak boleh mengandung lokal negara
   - Hapus `/en-us/`, `/en/`, atau kode bahasa lain
   - Gunakan URL internasional generik

3. **Cek URL rusak** - Semua URL harus mengembalikan status 200
   - Verifikasi tautan dapat diakses sebelum mengirim
   - Catatan: Beberapa kegagalan mungkin karena pembatasan jaringan

### Format Judul PR

```
[component] Brief description
```

Contoh:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Pola Pengembangan Umum

### Bekerja dengan Model Phi

**Memuat Model:**
- Contoh menggunakan berbagai kerangka kerja: Transformers, ONNX Runtime, MLX, OpenVINO
- Model biasanya diunduh dari Hugging Face atau Azure, atau dijalankan secara lokal dengan Foundry Local
- Periksa kompatibilitas model dengan perangkat keras Anda (CPU, GPU, NPU)

**Pola Inferensi:**
- Generasi teks: Sebagian besar contoh menggunakan varian chat/instruct
- Visi: Phi-3-vision dan Phi-4-multimodal untuk pemahaman gambar
- Audio: Phi-4-multimodal mendukung input audio
- Penalaran: varian Phi-4-reasoning untuk tugas penalaran tingkat lanjut

### Catatan Khusus Platform

**Microsoft Foundry:**
- Membutuhkan langganan Azure dan kunci API
- Lihat `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (dihentikan):**
- GitHub Models dihentikan pada 30 Juli 2026, dan beta SDK `azure-ai-inference` pada 26 Agustus 2026; jangan tambahkan contoh baru yang menggunakannya
- Gunakan SDK `openai` dengan endpoint Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) atau Foundry Local sebagai gantinya
- Lihat `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Inferensi Lokal:**
- ONNX Runtime: Inferensi lintas platform yang dioptimalkan
- Ollama: Manajemen model lokal mudah (pra-konfigurasi di dev container)
- Apple MLX: Dioptimalkan untuk Apple Silicon

## Pemecahan Masalah

### Masalah Umum

**Masalah Memori:**
- Model Phi membutuhkan RAM signifikan (khususnya varian visi/multimodal)
- Gunakan model kuantisasi untuk lingkungan dengan sumber daya terbatas
- Lihat `/md/01.Introduction/04/QuantifyingPhi.md`

**Konflik Dependensi:**
- Contoh Python mungkin memiliki persyaratan versi spesifik
- Gunakan virtual environment untuk setiap contoh
- Periksa berkas `requirements.txt` masing-masing

**Kegagalan Unduh Model:**
- Model besar mungkin mengalami timeout pada koneksi lambat
- Pertimbangkan menggunakan lingkungan cloud (Codespaces, Azure)
- Periksa cache Hugging Face: `~/.cache/huggingface/`

**Masalah Proyek .NET:**
- Pastikan .NET 8.0 SDK terpasang
- Gunakan `dotnet restore` sebelum membangun
- Beberapa proyek memiliki konfigurasi khusus CUDA (Debug_Cuda)

**Contoh JavaScript/Web:**
- Gunakan Node.js 18+ untuk kompatibilitas
- Bersihkan `node_modules` dan pasang ulang jika masalah masih ada
- Periksa konsol browser untuk masalah kompatibilitas WebGPU

### Mendapatkan Bantuan

- **Discord:** Bergabung dengan Microsoft Foundry Community Discord
- **GitHub Issues:** Laporkan bug dan masalah di repositori
- **GitHub Discussions:** Ajukan pertanyaan dan berbagi pengetahuan

## Konteks Tambahan

### AI yang Bertanggung Jawab

Semua penggunaan model Phi harus mengikuti prinsip AI Bertanggung Jawab dari Microsoft:
- Keadilan, keandalan, keselamatan
- Privasi dan keamanan
- Inklusivitas, transparansi, akuntabilitas
- Gunakan Azure AI Content Safety untuk aplikasi produksi
- Lihat `/md/01.Introduction/01/01.AISafety.md`

### Terjemahan

- Mendukung 50+ bahasa melalui GitHub Action otomatis
- Terjemahan di direktori `/translations/`
- Dikelola oleh workflow co-op-translator
- Jangan sunting manual berkas terjemahan (dibuat otomatis)

### Kontribusi

- Ikuti pedoman di `CONTRIBUTING.md`
- Setujui Perjanjian Lisensi Kontributor (CLA)
- Patuhi Kode Etik Open Source Microsoft
- Jaga keamanan dan kredensial tidak dimasukkan dalam commit

### Dukungan Multi Bahasa

Ini adalah repositori poliglot dengan contoh dalam:
- **Python** - Alur kerja ML/AI, notebook Jupyter, fine-tuning
- **C#/.NET** - Aplikasi enterprise, integrasi ONNX Runtime
- **JavaScript** - AI berbasis web, inferensi browser dengan WebGPU

Pilih bahasa yang paling sesuai dengan kasus penggunaan dan target penyebaran Anda.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->