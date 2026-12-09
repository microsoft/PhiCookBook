# Membuat agen Visual Studio Code Copilot Chat dengan Phi dan Microsoft Foundry

Perluas Copilot Chat dengan `@phicoding`, peserta yang menghasilkan kode dari prompt bahasa alami atau gambar bagan. Gunakan Microsoft Foundry Models untuk inferensi cloud, atau Microsoft Foundry Local untuk inferensi di perangkat.

Contoh ini sebelumnya menggunakan GitHub Models, yang dihentikan pada Juli 2026.

## Jelajahi perintah

| Perintah | Perilaku |
|---|---|
| `@phicoding /help` | Memperkenalkan asisten melalui API model bahasa VS Code Copilot. Memerlukan akses Copilot. |
| `@phicoding /gen <prompt>` | Menghasilkan kode menggunakan model teks yang dikonfigurasi. |
| `@phicoding /image <url>` | Menghasilkan kode untuk membuat ulang bagan menggunakan model yang mendukung vision dan URL PNG atau JPG. |

Pendaftaran peserta, prompt, dan parameter generasi tetap berada di [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). Perintah ini mengembalikan teks yang dihasilkan, bukan pemanggilan alat yang dapat dieksekusi. Tinjau kode yang dihasilkan sebelum menjalankannya.

## Siapkan model

Ikuti [panduan penyiapan Foundry dan pemetaan model](../../../../code/README-foundry.md). Prasyarat cloud mencakup langganan Azure, sumber daya dan proyek Foundry, deployment model teks dan gambar yang kompatibel, serta akses **Cognitive Services OpenAI User** pada sumber daya untuk endpoint OpenAI v1. Masuk dengan `az login`. Entra ID adalah default; kunci API adalah opsi cadangan yang ditetapkan secara eksplisit.

Model `Phi-3.5-mini-instruct` sebelumnya dipetakan ke deployment teks seperti `Phi-4-mini-instruct`. Model `Phi-3.5-vision-instruct` sebelumnya dipetakan ke deployment yang mendukung gambar seperti `Phi-4-multimodal-instruct`. Periksa ketersediaan regional dan dukungan endpoint v1 untuk deployment yang Anda pilih; nilai yang dikonfigurasi adalah nama deployment Anda, bukan ID model dengan awalan penyedia.

Untuk penggunaan lokal, instal Foundry Local dan periksa katalognya. Mulai dengan `foundry model load phi-4-mini` untuk teks. Untuk gambar, pilih model yang secara eksplisit menyatakan dukungan vision, seperti `qwen3.5-9b` jika tersedia. Persyaratan perangkat keras dan unduhan dijelaskan dalam panduan penyiapan bersama; jangan gunakan model yang hanya mendukung teks sebagai pengganti untuk `/image`.

## Jalankan ekstensi

1. Kloning repositori ini dan buka [folder ekstensi](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) di Visual Studio Code.
2. Instal Node.js 22 LTS dan npm. Di folder ekstensi, jalankan `npm ci`.
3. Salin `.env.sample` ke `.env`. Tetapkan `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT`, dan `FOUNDRY_VISION_DEPLOYMENT`, atau pilih `MODEL_PROVIDER=foundry-local` dan konfigurasikan endpoint lokal serta ID lengkap model yang dimuat.
4. Jalankan `npm run compile`, lalu tekan **F5**. Di Extension Development Host, buka Copilot Chat dan coba ketiga perintah di atas.

[README contoh](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) berisi langkah konfigurasi dan validasi lengkap. Debugger membaca `.env` yang diabaikan oleh kontrol versi; rahasia tidak lagi disimpan dalam pengaturan VS Code.

## Memahami klien

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) adalah satu-satunya factory penyedia. Factory ini menggunakan OpenAI SDK dan `DefaultAzureCredential` dengan penyedia token yang diperbarui untuk inferensi cloud. Inferensi lokal menggunakan endpoint loopback yang kompatibel dengan OpenAI tanpa kredensial cloud. Factory menolak pengaturan yang tidak lengkap dan tidak pernah beralih antarpenyedia secara diam-diam.

Endpoint cloud v1 berakhir dengan `/openai/v1/`; parameter `api-version` bertanggal tidak diperlukan. Lihat [panduan migrasi resmi](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) dan [referensi autentikasi v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Coba demonstrasi Python terkait:

- [Menghasilkan kode dari prompt](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Menghasilkan kode dari gambar bagan](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Tangkapan layar dan referensi

Tangkapan layar penyedia lama tidak lagi menggambarkan konfigurasi saat ini dan tidak ditampilkan di sini.

[TANGKAPAN LAYAR DIPERLUKAN: Endpoint deployment Foundry dan konfigurasi ekstensi dengan autentikasi Entra.]

[TANGKAPAN LAYAR DIPERLUKAN: @phicoding /help dan /gen di Extension Development Host.]

[TANGKAPAN LAYAR DIPERLUKAN: @phicoding /image menggunakan model Foundry Local yang mendukung vision.]

- [Referensi CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Membuat ekstensi VS Code](https://code.visualstudio.com/api/get-started/your-first-extension).
- [API Chat VS Code](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->