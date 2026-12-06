# Jalankan sampel Phi yang telah dimigrasikan dengan Microsoft Foundry

Sampel ini menggunakan OpenAI SDK dengan Microsoft Foundry Models secara lalai, atau Microsoft Foundry Local pada peranti anda. Koleksi sampel ini sebelum ini menggunakan GitHub Models, yang telah ditamatkan pada Julai 2026.

## Sediakan inferens awan

1. Gunakan langganan Azure dan cipta sumber serta projek dalam [Microsoft Foundry](https://ai.azure.com). Ikuti [Gunakan Foundry Models](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) untuk menggunakan model sembang. Gunakan juga model yang menyokong imej untuk contoh visi.
2. Minta pentadbir sumber anda memberikan identiti anda **Cognitive Services OpenAI User** pada sumber tersebut untuk titik akhir OpenAI v1, seperti yang diterangkan dalam [prasyarat v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). Akses projek sahaja tidak mencukupi untuk inferens pada peringkat sumber.
3. Pasang [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) dan daftar masuk dengan `az login`. Pilih langganan yang mengandungi sumber anda dengan `az account set --subscription <subscription-id>`.
4. Salin titik akhir sumber yang serasi dengan OpenAI daripada butiran penggunaannya. Gunakan `https://<resource>.openai.azure.com/openai/v1/` atau `https://<resource>.services.ai.azure.com/openai/v1/`, bukan URL projek atau titik akhir inferens lama.
5. Dalam terminal yang akan memulakan pelayan notebook atau VS Code anda, tetapkan pemboleh ubah berikut. Gantikan pemegang tempat dengan nama sumber dan penggunaan anda.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

Dalam bash, gunakan `export NAME="value"` untuk pemboleh ubah yang sama. Fungsi pembantu menggunakan `DefaultAzureCredential` dan penyedia token yang menyegarkan token dengan `https://ai.azure.com/.default`. [API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) menyertakan versinya dalam URL: parameter pertanyaan `api-version` yang bertarikh tidak diperlukan.

Jika persekitaran anda memerlukan kunci, tetapkan `FOUNDRY_AUTH=api-key` secara eksplisit dan berikan `FOUNDRY_API_KEY` melalui persekitaran proses atau stor rahsia. Kunci yang wujud tidak akan mengatasi Entra ID secara automatik. Jangan letakkan kunci dalam tetapan VS Code, notebook, sel output atau kawalan sumber. [Templat persekitaran](../../../code/.env.sample) mengandungi pemegang tempat sahaja; Python membaca pemboleh ubah proses dan tidak membaca fail `.env` secara automatik.

## Pilih model yang setara

Nama penggunaan ialah nama yang anda pilih, bukan ID katalog. Ketersediaan dan jenis penggunaan berbeza mengikut rantau; pastikan penggunaan yang anda pilih menyediakan API Chat Completions v1 sebelum menjalankan sampel.

| Model terdahulu | Penggunaan awan untuk dikonfigurasikan | Pilihan setempat |
|---|---|---|
| `Phi-3.5-mini-instruct` | Penggunaan `Phi-4-mini-instruct`, atau model sembang teks setara yang disokong | Alias `phi-4-mini` |
| `Phi-3.5-vision-instruct` | Penggunaan `Phi-4-multimodal-instruct`, atau model setara yang menyokong input imej dan disokong | Model visi yang dikonfigurasikan secara eksplisit, seperti `qwen3.5-9b` jika disenaraikan dengan sokongan visi |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Penggunaan model penaakulan yang sepadan | Model penaakulan dalam katalog; `phi-4-mini` hanyalah garis dasar instruct, bukan pengganti yang setara untuk penaakulan |

[Katalog model Microsoft](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) mendokumenkan keupayaan input Phi. Model teks sahaja tidak boleh menggantikan model visi. Sampel Copilot tidak mempunyai alat panggilan fungsi: `/gen` dan `/image` menghantar permintaan sembang, manakala `/help` terus menggunakan API model bahasa VS Code Copilot.

> [!IMPORTANT]
> Semak [jadual penamatan model](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) sebelum menyediakan bengkel. Berdasarkan semakan pada 4 Disember 2026, tawaran awan Phi-4 yang disenaraikan dijadualkan ditamatkan pada 17 Januari 2027. Pemetaan ini menerangkan keupayaan semasa, bukan ketersediaan tanpa had. Pengganti Managed Compute yang dicadangkan bukan titik akhir resource-v1 yang boleh terus menggantikan titik akhir untuk kilang ini. Pilih penggunaan awan yang tersedia dan serasi atau gunakan Foundry Local, dan sahkan semula keupayaan model sebelum bengkel.

<a id="set-up-local-inference"></a>

## Sediakan inferens setempat

Ikuti [rujukan CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). Pada Windows, pasang dengan `winget install Microsoft.FoundryLocal`, kemudian buka semula terminal anda. Pada macOS Apple Silicon, gunakan `brew tap microsoft/foundrylocal` diikuti oleh `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Sebagai alternatif, `foundry run phi-4-mini` memuat turun dan memulakan sembang interaktif. CLI semasa menggunakan `foundry model load` untuk inferens pelayan; tiada perintah `foundry model run`. Salin URL API awam dan ID penuh model yang dimuatkan, termasuk sebarang akhiran versi, dan bukannya menghantar alias kepada OpenAI SDK.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Titik akhir mestilah HTTP loopback. Permintaan setempat menggunakan kunci SDK tiruan dan tidak sekali-kali menghantar kelayakan awan atau beralih secara senyap kepada awan. Langganan Azure tidak diperlukan untuk inferens model setempat.

Untuk `/image` atau notebook visi, periksa `foundry model info qwen3.5-9b` dahulu. Jika katalog melaporkan sokongan visi dan perkakasan anda boleh memuatkannya, jalankan `foundry model load qwen3.5-9b` dan tetapkan `FOUNDRY_LOCAL_VISION_MODEL` kepada ID penuh model yang dimuatkan. Tanpa pemboleh ubah ini, permintaan imej akan gagal dengan ralat konfigurasi. Model Phi yang hanya menyokong teks bukan pengganti untuk pemahaman imej.

### Perkakasan

Gunakan peranti Windows x64/Arm64 atau macOS Apple Silicon yang disokong. Varian CPU yang serasi tidak memerlukan GPU atau NPU khusus; lihat [prasyarat Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Untuk bengkel ini, sediakan **16 GB RAM sistem** dan ruang cakera kosong yang mencukupi untuk model dan masa jalan yang dipilih. Ini ialah cadangan untuk sampel, bukan keperluan minimum yang diperakui pengeluar. Katalog yang diperiksa menyenaraikan muat turun CPU Phi-4-mini sekitar 4.8 GB dan muat turun CUDA Qwen3.5-9B sekitar 7 GB. Untuk ujian asap teks sahaja yang lebih kecil, varian `qwen2.5-0.5b-instruct-generic-cpu:4` bersaiz sekitar 822 MB dan tidak memerlukan pemacu GPU; varian ini bukan model Phi atau setara dari segi kualiti penaakulan. Saiz muat turun bukan penggunaan puncak RAM atau VRAM: panjang konteks, input imej dan penyedia pelaksanaan menambah penggunaan sumber. Halaman rasmi tidak menyatakan keperluan minimum universal bagi setiap model; periksa `foundry model info <alias>` dan sahkan bahawa model boleh dimuatkan pada perkakasan sasaran.

Varian CUDA Qwen3.5-9B berjaya dimuatkan pada mesin pengesahan tetapi inferens gagal dengan ralat cuDNN Flash Attention. Alternatif `qwen3.5-0.8b-generic-cpu:3` yang lebih kecil, sekitar 1 GB, mengembalikan teks tetapi menyatakan bahawa tiada imej dibekalkan, bagi kedua-dua data imej sebaris dan permintaan URL imej sambungan. Kedua-dua kaedah visi tidak lulus pada masa jalan Foundry Local yang dipasang. Gunakan penggunaan awan yang menyokong imej dan telah disahkan untuk panduan visi sehingga anda mengesahkan pemahaman imej setempat pada masa jalan sasaran anda. Model yang berjaya dimuatkan atau respons HTTP 200 bukan bukti pemahaman imej.

## Jalankan notebook Python

Dari akar repositori, cipta persekitaran maya Python 3.12 atau lebih baharu, kemudian pasang kebergantungan inferens yang dipinkan:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

Pada macOS atau Linux, aktifkan dengan `source .venv/bin/activate`. Tetapkan pemboleh ubah penyedia sebelum memulakan pelayan notebook. Buka notebook daripada salinan repositori ini dan pilih kernel persekitaran tersebut. Setiap notebook yang dimigrasikan mencari [foundry_client.py](../../../code/foundry_client.py) dari direktori kerja semasanya, yang mesti berada dalam salinan repositori. Jalankan sel mengikut urutan. Pakej tambahan yang dipinkan dipasang oleh sel persediaan notebook apabila diperlukan.

Semak kod yang dijana sebelum melaksanakannya, terutamanya sel `exec` dalam demonstrasi visi. Sel tersebut tidak dijalankan dalam kotak pasir.

Untuk menjalankan semakan regresi kilang dan RAG luar talian dari akar repositori:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Semakan ini menggunakan objek olok-olok untuk inferens awan dan carian. Semakan ini tidak menggantikan panduan penggunaan atau indeks secara langsung.

## Codespaces dan penyepaduan berterusan

Devcontainer repositori menyediakan Python, tetapi bukan semua alat pembangunan sambungan. Untuk sampel TypeScript, pasang Node.js 22 LTS dan Azure CLI dalam persekitaran pembangunan terlebih dahulu. Daftar masuk dengan `az login` dalam Codespaces, dan konfigurasikan pemboleh ubah titik akhir dan penggunaan yang sama tanpa rahsia. Inferens awan dikenakan caj Azure; Codespaces tidak menyediakan inferens model secara percuma.

Foundry Local berjalan pada mesin yang mengehoskan sambungan atau kernel notebook, bukan pada komputer yang menjalankan pelayar anda. Jangan halakan `localhost` Codespace kepada model yang berjalan pada komputer riba anda. Gunakan OS setempat yang disokong untuk pilihan pada peranti.

Tiada aliran kerja sampel yang memerlukan rahsia model. Untuk ujian awan tanpa pengawasan, gunakan identiti beban kerja bersekutu dengan konfigurasi RBAC dan persekitaran yang sesuai; jangan gunakan token akses peribadi. Asingkan ujian luar talian daripada ujian langsung bercaj yang dipilih secara sukarela.

## Rujukan API rasmi

| Item | Rujukan yang disemak |
|---|---|
| Migrasi OpenAI SDK, pakej Python dan JavaScript | [Panduan migrasi](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Titik akhir, pemversian, skop token dan RBAC | [API OpenAI v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Nama penggunaan Phi dan penggunaan resource-v1 | [Gunakan model dengan Azure CLI atau Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Kitaran hayat tawaran awan semasa | [Jadual penamatan model](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` dan klien JavaScript | [Bahasa yang disokong](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| Pemasangan `foundry`, pemuatan model, ID dan API setempat | [Rujukan CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Kilang klien Python dan semakan khusus | [Pelaksanaan](../../../code/foundry_client.py), [ujian](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**: Terjemahan ini disediakan dengan bantuan AI. Jika terdapat perbezaan, rujuk dokumen asal dalam bahasa Inggeris.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->