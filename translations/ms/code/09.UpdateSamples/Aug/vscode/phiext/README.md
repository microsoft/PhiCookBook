# Pembantu pengekodan Phi untuk Visual Studio Code

Cipta peserta Copilot Chat yang menjana kod daripada teks atau imej carta. Microsoft Foundry Models ialah penyedia lalai; Microsoft Foundry Local ialah penyedia pilihan pada peranti.

Sampel ini sebelum ini menggunakan GitHub Models, yang telah ditamatkan pada Julai 2026.

## Prasyarat

Pasang Node.js 22 LTS, npm dan Visual Studio Code 1.102 atau lebih baharu dengan akses GitHub Copilot Chat. SDK yang dipinkan memerlukan Node.js 22, termasuk dalam hos sambungan. Perintah `/help` menggunakan model Copilot; perintah `/gen` dan `/image` menggunakan penyedia Foundry yang anda pilih.

Untuk inferens awan, anda memerlukan langganan Azure, sumber dan projek Foundry, penggunaan model teks dan visi yang serasi, Azure CLI, serta akses **Cognitive Services OpenAI User** pada sumber tersebut. Ikuti [panduan persediaan Foundry bersama](../../../../README-foundry.md) untuk arahan penggunaan, RBAC, pengesahan Entra ID, pemetaan model, pemasangan setempat, perkakasan dan Codespaces.

## Konfigurasikan dan jalankan

1. Dalam terminal, buka folder ini daripada salinan repositori anda:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Edit `.env` dengan titik akhir sumber dan nama penggunaan anda. Kekalkan `MODEL_PROVIDER=foundry` dan `FOUNDRY_AUTH=entra`. Daftar masuk dengan `az login` dalam persekitaran ini. Penyahpepijat membaca `.env`; kunci tidak disimpan dalam tetapan VS Code. Titik akhir v1 tidak memerlukan tetapan versi API bertarikh.
3. Buka folder ini dalam VS Code. Jalankan `npm run compile`, kemudian tekan **F5** untuk melancarkan Extension Development Host.
4. Dalam tetingkap baharu, buka Copilot Chat dan cuba `@phicoding /help`, `@phicoding /gen Write a Python sorting function` dan `@phicoding /image https://YOUR-HOST/chart.png`. Gunakan URL PNG atau JPG yang boleh dicapai dan mengandungi data sampel yang tidak sensitif.

Untuk pengesahan kunci hanya apabila diperlukan, tetapkan `FOUNDRY_AUTH=api-key` dan `FOUNDRY_API_KEY` secara eksplisit dalam `.env` anda yang diabaikan oleh kawalan sumber. Jangan sekali-kali membuat komit fail tersebut.

## Gunakan Foundry Local

Pasang CLI dan periksa katalog seperti yang diterangkan dalam [panduan persediaan setempat](../../../../README-foundry.md#set-up-local-inference). Jalankan `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` dan `foundry model list --loaded --verbose`. Kemas kini `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Gantikan `PORT` dan ID model dengan output CLI, kemudian mulakan semula Extension Development Host. Phi-4-mini hanya menyokong teks. Untuk `/image`, muatkan model yang output `foundry model info`-nya mengesahkan sokongan visi, contohnya `qwen3.5-9b` jika tersedia, dan tetapkan `FOUNDRY_LOCAL_VISION_MODEL` kepada ID penuh model yang dimuatkan. Tanpanya, perintah akan melaporkan konfigurasi yang tiada dan bukannya menghantar imej kepada model teks atau ke awan.

## Semak sampel

```powershell
npm run test:unit
npm run lint
npm run package
```

Ujian unit menguji kilang dan ketiga-tiga pengendali perintah dengan titik akhir HTTP setempat olok-olok dan API VS Code olok-olok. Ujian ini bukan bukti inferens model sebenar atau sesi Copilot sebenar. Jalankan ketiga-tiga perintah di atas secara manual terhadap penggunaan dan model setempat anda untuk menyemak output yang dijana. `/gen` dan `/image` mengembalikan kod; kedua-duanya tidak melaksanakan fungsi yang dijana.

[TANGKAP LAYAR DIPERLUKAN: Konfigurasi Foundry yang disahkan dengan Entra dan output /gen.]

[TANGKAP LAYAR DIPERLUKAN: Konfigurasi model visi Foundry Local dan output /image.]

## Pelaksanaan dan rujukan

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) mengekalkan perintah dan gesaan. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) memusatkan pemilihan penyedia, kelayakan dan nama model. Tetapan token lama telah dialih keluar.

Lihat [panduan migrasi OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [rujukan pengesahan v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [rujukan CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) dan [API Chat VS Code](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**: Terjemahan ini disediakan dengan bantuan AI. Jika terdapat perbezaan, rujuk dokumen asal dalam bahasa Inggeris.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->