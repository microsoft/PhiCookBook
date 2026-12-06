# Cipta ejen Visual Studio Code Copilot Chat dengan Phi dan Microsoft Foundry

Perluas Copilot Chat dengan `@phicoding`, peserta yang menjana kod daripada gesaan bahasa semula jadi atau imej carta. Gunakan Microsoft Foundry Models untuk inferens awan, atau Microsoft Foundry Local untuk inferens pada peranti.

Sampel ini sebelum ini menggunakan GitHub Models, yang telah ditamatkan pada Julai 2026.

## Terokai perintah

| Perintah | Tingkah laku |
|---|---|
| `@phicoding /help` | Memperkenalkan pembantu melalui API model bahasa VS Code Copilot. Memerlukan akses Copilot. |
| `@phicoding /gen <prompt>` | Menjana kod menggunakan model teks yang dikonfigurasikan. |
| `@phicoding /image <url>` | Menjana kod untuk mencipta semula carta menggunakan model yang menyokong visi dan URL PNG atau JPG. |

Pendaftaran peserta, gesaan dan parameter penjanaan kekal dalam [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). Perintah ini mengembalikan teks yang dijana, bukan panggilan alat yang boleh dilaksanakan. Semak kod yang dijana sebelum menjalankannya.

## Sediakan model

Ikuti [panduan persediaan Foundry dan pemetaan model](../../../../code/README-foundry.md). Prasyarat awan ialah langganan Azure, sumber dan projek Foundry, penggunaan model teks dan imej yang serasi, serta akses **Cognitive Services OpenAI User** pada sumber untuk titik akhir OpenAI v1. Daftar masuk dengan `az login`. Entra ID ialah pilihan lalai; kunci API ialah pilihan sandaran yang ditetapkan secara eksplisit.

Model `Phi-3.5-mini-instruct` yang terdahulu dipetakan kepada penggunaan teks seperti `Phi-4-mini-instruct`. Model `Phi-3.5-vision-instruct` yang terdahulu dipetakan kepada penggunaan yang menyokong imej seperti `Phi-4-multimodal-instruct`. Semak ketersediaan mengikut rantau dan sokongan titik akhir v1 untuk penggunaan yang anda pilih; nilai yang dikonfigurasikan ialah nama penggunaan anda, bukan ID model dengan awalan penyedia.

Untuk kegunaan setempat, pasang Foundry Local dan periksa katalognya. Mulakan dengan `foundry model load phi-4-mini` untuk teks. Untuk imej, pilih model yang menyatakan sokongan visi secara jelas, seperti `qwen3.5-9b` jika tersedia. Keperluan perkakasan dan muat turun diterangkan dalam panduan persediaan bersama; jangan gantikan model untuk `/image` dengan model yang hanya menyokong teks.

## Jalankan sambungan

1. Klon repositori ini dan buka [folder sambungan](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) dalam Visual Studio Code.
2. Pasang Node.js 22 LTS dan npm. Dalam folder sambungan, jalankan `npm ci`.
3. Salin `.env.sample` ke `.env`. Tetapkan `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` dan `FOUNDRY_VISION_DEPLOYMENT`, atau pilih `MODEL_PROVIDER=foundry-local` dan konfigurasikan titik akhir setempat serta ID penuh model yang dimuatkan.
4. Jalankan `npm run compile`, kemudian tekan **F5**. Dalam Extension Development Host, buka Copilot Chat dan cuba tiga perintah di atas.

[README sampel](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) mengandungi langkah konfigurasi dan pengesahan yang lengkap. Penyahpepijat membaca `.env` yang diabaikan oleh kawalan sumber; rahsia tidak lagi disimpan dalam tetapan VS Code.

## Fahami klien

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) ialah satu-satunya kilang penyedia. Ia menggunakan OpenAI SDK dan `DefaultAzureCredential` dengan penyedia token yang menyegarkan token untuk inferens awan. Inferens setempat menggunakan titik akhir loopback yang serasi dengan OpenAI dan tidak menggunakan kelayakan awan. Kilang menolak tetapan yang tidak lengkap dan tidak sekali-kali beralih antara penyedia secara senyap.

Titik akhir awan v1 berakhir dengan `/openai/v1/`; parameter `api-version` yang bertarikh tidak diperlukan. Lihat [panduan migrasi rasmi](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) dan [rujukan pengesahan v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Cuba demonstrasi Python yang berkaitan:

- [Jana kod daripada gesaan](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Jana kod daripada imej carta](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Tangkapan layar dan rujukan

Tangkapan layar penyedia lama tidak lagi menerangkan persediaan semasa dan tidak dipaparkan di sini.

[TANGKAP LAYAR DIPERLUKAN: Titik akhir penggunaan Foundry dan konfigurasi sambungan yang disahkan dengan Entra.]

[TANGKAP LAYAR DIPERLUKAN: @phicoding /help dan /gen dalam Extension Development Host.]

[TANGKAP LAYAR DIPERLUKAN: @phicoding /image menggunakan model Foundry Local yang menyokong visi.]

- [Rujukan CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Cipta sambungan VS Code](https://code.visualstudio.com/api/get-started/your-first-extension).
- [API Chat VS Code](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->