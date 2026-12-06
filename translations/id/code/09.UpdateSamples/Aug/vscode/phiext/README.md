# Asisten pemrograman Phi untuk Visual Studio Code

Buat peserta Copilot Chat yang menghasilkan kode dari teks atau gambar bagan. Microsoft Foundry Models adalah penyedia default; Microsoft Foundry Local adalah penyedia opsional di perangkat.

Contoh ini sebelumnya menggunakan GitHub Models, yang dihentikan pada Juli 2026.

## Prasyarat

Instal Node.js 22 LTS, npm, dan Visual Studio Code 1.102 atau yang lebih baru dengan akses GitHub Copilot Chat. SDK yang versinya ditetapkan memerlukan Node.js 22, termasuk di host ekstensi. Perintah `/help` menggunakan model Copilot; perintah `/gen` dan `/image` menggunakan penyedia Foundry yang Anda pilih.

Untuk inferensi cloud, Anda memerlukan langganan Azure, sumber daya dan proyek Foundry, deployment model teks dan vision yang kompatibel, Azure CLI, serta akses **Cognitive Services OpenAI User** pada sumber daya tersebut. Ikuti [panduan penyiapan Foundry bersama](../../../../README-foundry.md) untuk petunjuk deployment, RBAC, autentikasi Entra ID, pemetaan model, instalasi lokal, perangkat keras, dan Codespaces.

## Konfigurasi dan jalankan

1. Di terminal, buka folder ini dari salinan repositori Anda:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Edit `.env` dengan endpoint sumber daya dan nama deployment Anda. Pertahankan `MODEL_PROVIDER=foundry` dan `FOUNDRY_AUTH=entra`. Masuk dengan `az login` di lingkungan ini. Debugger membaca `.env`; kunci tidak disimpan dalam pengaturan VS Code. Endpoint v1 tidak memerlukan pengaturan versi API bertanggal.
3. Buka folder ini di VS Code. Jalankan `npm run compile`, lalu tekan **F5** untuk memulai Extension Development Host.
4. Di jendela baru, buka Copilot Chat dan coba `@phicoding /help`, `@phicoding /gen Write a Python sorting function`, dan `@phicoding /image https://YOUR-HOST/chart.png`. Gunakan URL PNG atau JPG yang dapat diakses dan berisi data contoh yang tidak sensitif.

Hanya jika autentikasi kunci diperlukan, tetapkan `FOUNDRY_AUTH=api-key` dan `FOUNDRY_API_KEY` secara eksplisit dalam `.env` yang diabaikan oleh kontrol versi. Jangan pernah memasukkan file tersebut ke commit.

## Gunakan Foundry Local

Instal CLI dan periksa katalog seperti yang dijelaskan dalam [panduan penyiapan lokal](../../../../README-foundry.md#set-up-local-inference). Jalankan `foundry server start`, `foundry model load phi-4-mini`, `foundry server status`, dan `foundry model list --loaded --verbose`. Perbarui `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Ganti `PORT` dan ID model dengan output CLI, lalu mulai ulang Extension Development Host. Phi-4-mini hanya mendukung teks. Untuk `/image`, muat model yang output `foundry model info`-nya mengonfirmasi dukungan vision, misalnya `qwen3.5-9b` jika tersedia, lalu tetapkan `FOUNDRY_LOCAL_VISION_MODEL` ke ID lengkap model yang dimuat. Tanpa konfigurasi tersebut, perintah akan melaporkan konfigurasi yang belum ada alih-alih mengirim gambar ke model teks atau cloud.

## Periksa contoh

```powershell
npm run test:unit
npm run lint
npm run package
```

Pengujian unit menguji factory dan ketiga penangan perintah menggunakan endpoint HTTP lokal tiruan dan API VS Code tiruan. Pengujian ini bukan bukti inferensi model nyata atau sesi Copilot nyata. Jalankan ketiga perintah di atas secara manual terhadap deployment dan model lokal Anda untuk memeriksa output yang dihasilkan. `/gen` dan `/image` mengembalikan kode; keduanya tidak menjalankan fungsi yang dihasilkan.

[TANGKAPAN LAYAR DIPERLUKAN: Konfigurasi Foundry dengan autentikasi Entra dan output /gen.]

[TANGKAPAN LAYAR DIPERLUKAN: Konfigurasi model vision Foundry Local dan output /image.]

## Implementasi dan referensi

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) tetap menyimpan perintah dan prompt. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) memusatkan pemilihan penyedia, kredensial, dan nama model. Pengaturan token lama telah dihapus.

Lihat [panduan migrasi OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [referensi autentikasi v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [referensi CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), dan [API Chat VS Code](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**: Terjemahan ini dibuat dengan bantuan AI. Jika ada perbedaan, gunakan naskah asli berbahasa Inggris.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->