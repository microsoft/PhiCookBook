# Jalankan contoh Phi yang telah dimigrasikan dengan Microsoft Foundry

Contoh-contoh ini secara default menggunakan OpenAI SDK dengan Microsoft Foundry Models, atau Microsoft Foundry Local di perangkat Anda. Kumpulan contoh ini sebelumnya menggunakan GitHub Models, yang dihentikan pada Juli 2026.

## Siapkan inferensi cloud

1. Gunakan langganan Azure dan buat sumber daya serta proyek di [Microsoft Foundry](https://ai.azure.com). Ikuti [Deploy Foundry Models](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) untuk melakukan deployment model chat. Lakukan juga deployment model yang mendukung gambar untuk contoh vision.
2. Minta administrator sumber daya memberikan identitas Anda akses **Cognitive Services OpenAI User** pada sumber daya untuk endpoint OpenAI v1, seperti dijelaskan dalam [prasyarat v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). Akses proyek saja tidak cukup untuk inferensi pada tingkat sumber daya.
3. Instal [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) dan masuk dengan `az login`. Pilih langganan yang berisi sumber daya Anda dengan `az account set --subscription <subscription-id>`.
4. Salin endpoint yang kompatibel dengan OpenAI milik sumber daya dari detail deployment-nya. Gunakan `https://<resource>.openai.azure.com/openai/v1/` atau `https://<resource>.services.ai.azure.com/openai/v1/`, bukan URL proyek atau endpoint inferensi lama.
5. Di terminal yang akan digunakan untuk memulai server notebook atau VS Code, tetapkan variabel berikut. Ganti placeholder dengan nama sumber daya dan deployment Anda.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

Di bash, gunakan `export NAME="value"` untuk variabel yang sama. Fungsi pembantu menggunakan `DefaultAzureCredential` dan penyedia token yang diperbarui dengan `https://ai.azure.com/.default`. [API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) menyertakan versinya dalam URL: parameter kueri `api-version` bertanggal tidak diperlukan.

Jika lingkungan Anda memerlukan kunci, tetapkan `FOUNDRY_AUTH=api-key` secara eksplisit dan berikan `FOUNDRY_API_KEY` melalui lingkungan proses atau penyimpanan rahasia. Keberadaan kunci tidak pernah secara otomatis menggantikan Entra ID. Jangan letakkan kunci dalam pengaturan VS Code, notebook, sel output, atau kontrol sumber. [Templat lingkungan](../../../code/.env.sample) hanya berisi placeholder; Python membaca variabel proses, bukan file `.env` secara otomatis.

## Pilih model yang setara

Nama deployment adalah nama yang Anda pilih, bukan ID katalog. Ketersediaan dan jenis deployment berbeda menurut wilayah; pastikan deployment yang Anda pilih menyediakan API Chat Completions v1 sebelum menjalankan contoh.

| Model sebelumnya | Deployment cloud yang akan dikonfigurasi | Pilihan lokal |
|---|---|---|
| `Phi-3.5-mini-instruct` | Deployment `Phi-4-mini-instruct`, atau model chat teks setara yang didukung | Alias `phi-4-mini` |
| `Phi-3.5-vision-instruct` | Deployment `Phi-4-multimodal-instruct`, atau model setara yang mendukung input gambar | Model vision yang dikonfigurasi secara eksplisit, seperti `qwen3.5-9b` jika tercantum mendukung vision |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Deployment model penalaran yang sesuai | Model penalaran dalam katalog; `phi-4-mini` hanya merupakan model dasar instruct, bukan pengganti yang setara untuk penalaran |

[Katalog model Microsoft](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) mendokumentasikan kemampuan input Phi. Model yang hanya mendukung teks tidak dapat menggantikan model vision. Contoh Copilot tidak memiliki alat pemanggilan fungsi: `/gen` dan `/image` mengirim permintaan chat, sedangkan `/help` tetap menggunakan API model bahasa VS Code Copilot.

> [!IMPORTANT]
> Periksa [jadwal penghentian model](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) sebelum menyiapkan lingkungan lokakarya. Berdasarkan pemeriksaan pada 4 Desember 2026, penawaran Phi-4 cloud yang tercantum dijadwalkan dihentikan pada 17 Januari 2027. Pemetaan ini menjelaskan kemampuan saat ini, bukan ketersediaan tanpa batas waktu. Pengganti Managed Compute yang disarankan bukan endpoint resource-v1 yang dapat langsung menggantikan endpoint untuk factory ini. Pilih deployment cloud yang tersedia dan kompatibel atau gunakan Foundry Local, lalu validasi kembali kemampuan model sebelum lokakarya.

<a id="set-up-local-inference"></a>

## Siapkan inferensi lokal

Ikuti [referensi CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). Di Windows, instal dengan `winget install Microsoft.FoundryLocal`, lalu buka kembali terminal Anda. Di macOS Apple Silicon, gunakan `brew tap microsoft/foundrylocal` diikuti `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Sebagai alternatif, `foundry run phi-4-mini` mengunduh dan memulai chat interaktif. CLI saat ini menggunakan `foundry model load` untuk inferensi server; tidak ada perintah `foundry model run`. Salin URL API publik dan ID lengkap model yang dimuat, termasuk akhiran versi jika ada, alih-alih meneruskan alias ke OpenAI SDK.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Endpoint harus berupa HTTP loopback. Permintaan lokal menggunakan kunci SDK dummy dan tidak pernah mengirim kredensial cloud atau beralih ke cloud secara diam-diam. Langganan Azure tidak diperlukan untuk inferensi model lokal.

Untuk `/image` atau notebook vision, periksa `foundry model info qwen3.5-9b` terlebih dahulu. Jika katalog menyatakan model mendukung vision dan perangkat keras Anda dapat memuatnya, jalankan `foundry model load qwen3.5-9b` dan tetapkan `FOUNDRY_LOCAL_VISION_MODEL` ke ID lengkap model yang dimuat. Tanpa variabel ini, permintaan gambar akan gagal dengan kesalahan konfigurasi. Model Phi yang hanya mendukung teks tidak dapat menggantikan model untuk memahami gambar.

### Perangkat keras

Gunakan perangkat Windows x64/Arm64 atau macOS Apple Silicon yang didukung. Varian CPU yang kompatibel tidak memerlukan GPU atau NPU khusus; lihat [prasyarat Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Untuk lokakarya ini, siapkan **RAM sistem 16 GB** dan ruang disk kosong yang cukup untuk model dan runtime yang dipilih. Ini adalah rekomendasi untuk contoh, bukan persyaratan minimum yang disertifikasi produsen. Katalog yang diperiksa mencantumkan unduhan Phi-4-mini CPU sekitar 4,8 GB dan unduhan Qwen3.5-9B CUDA sekitar 7 GB. Untuk pengujian awal yang lebih kecil dan hanya menggunakan teks, varian `qwen2.5-0.5b-instruct-generic-cpu:4` berukuran sekitar 822 MB dan tidak memerlukan dependensi driver GPU; varian ini tidak setara dengan Phi atau kualitas penalarannya. Ukuran unduhan bukanlah kebutuhan RAM atau VRAM puncak: panjang konteks, input gambar, dan penyedia eksekusi menambah kebutuhan sumber daya. Halaman resmi tidak menetapkan persyaratan minimum universal untuk setiap model; periksa `foundry model info <alias>` dan pastikan model dapat dimuat pada perangkat keras target.

Varian Qwen3.5-9B CUDA berhasil dimuat pada mesin validasi, tetapi inferensi gagal dengan kesalahan cuDNN Flash Attention. Alternatif `qwen3.5-0.8b-generic-cpu:3` yang lebih kecil, sekitar 1 GB, mengembalikan teks tetapi menyatakan bahwa tidak ada gambar yang diberikan, baik dengan data gambar inline maupun permintaan URL gambar dari ekstensi. Kedua jalur vision tersebut tidak lolos pada runtime Foundry Local yang terinstal. Gunakan deployment cloud yang telah diverifikasi mendukung gambar untuk panduan vision hingga Anda memvalidasi kemampuan memahami gambar secara lokal pada runtime target. Model yang berhasil dimuat atau respons HTTP 200 bukanlah bukti bahwa model memahami gambar.

## Jalankan notebook Python

Dari direktori akar repositori, buat lingkungan virtual Python 3.12 atau yang lebih baru, lalu instal dependensi inferensi yang versinya ditetapkan:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

Di macOS atau Linux, aktifkan dengan `source .venv/bin/activate`. Tetapkan variabel penyedia sebelum memulai server notebook. Buka notebook dari salinan repositori ini dan pilih kernel lingkungan tersebut. Setiap notebook yang dimigrasikan mencari [foundry_client.py](../../../code/foundry_client.py) dari direktori kerja saat ini, yang harus berada di dalam salinan repositori. Jalankan sel secara berurutan. Paket tambahan yang versinya ditetapkan akan diinstal oleh sel penyiapan notebook jika diperlukan.

Tinjau kode yang dihasilkan sebelum menjalankannya, terutama sel `exec` pada demonstrasi vision. Sel tersebut tidak berjalan dalam sandbox.

Untuk menjalankan pemeriksaan regresi factory dan RAG secara offline dari direktori akar repositori:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Pemeriksaan ini menggunakan tiruan untuk inferensi cloud dan pencarian. Pemeriksaan ini tidak menggantikan penelusuran deployment atau indeks langsung.

## Codespaces dan integrasi berkelanjutan

Devcontainer repositori menyediakan Python, tetapi tidak semua alat pengembangan ekstensi. Untuk contoh TypeScript, instal Node.js 22 LTS dan Azure CLI di lingkungan pengembangan terlebih dahulu. Masuk dengan `az login` di dalam Codespaces, lalu konfigurasikan variabel endpoint dan deployment yang sama dan tidak bersifat rahasia. Inferensi cloud dikenai biaya Azure; Codespaces tidak menyediakan inferensi model gratis.

Foundry Local berjalan pada mesin yang menjadi host ekstensi atau kernel notebook, bukan pada komputer yang menjalankan browser Anda. Jangan arahkan `localhost` milik Codespace ke model yang berjalan di laptop Anda. Gunakan OS lokal yang didukung untuk menjalankan model di perangkat.

Tidak ada alur kerja contoh yang memerlukan rahasia model. Untuk pengujian cloud tanpa pengawasan, gunakan identitas beban kerja federasi dengan RBAC dan konfigurasi lingkungan yang sesuai; jangan gunakan token akses pribadi. Pisahkan pengujian offline dari pengujian langsung berbayar yang dijalankan atas pilihan pengguna.

## Referensi API resmi

| Item | Referensi yang diperiksa |
|---|---|
| Migrasi OpenAI SDK, paket Python dan JavaScript | [Panduan migrasi](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Endpoint, pengelolaan versi, cakupan token, dan RBAC | [API OpenAI v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Nama deployment Phi dan penggunaan resource-v1 | [Melakukan deployment model dengan Azure CLI atau Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Siklus hidup penawaran cloud saat ini | [Jadwal penghentian model](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider`, dan klien JavaScript | [Bahasa yang didukung](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| Instalasi `foundry`, pemuatan model, ID, dan API lokal | [Referensi CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Factory klien Python dan pemeriksaan terarah | [Implementasi](../../../code/foundry_client.py), [pengujian](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**: Terjemahan ini dibuat dengan bantuan AI. Jika ada perbedaan, gunakan naskah asli berbahasa Inggris.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->