# Panduan mulai cepat Phi dengan Microsoft Foundry dan OpenAI SDK

Buat permintaan chat dasar, multi-giliran, dan streaming dengan Microsoft Foundry Models, atau gunakan Microsoft Foundry Local di perangkat Anda.

Contoh-contoh ini sebelumnya menggunakan GitHub Models, yang dihentikan pada Juli 2026.

## Siapkan penyedia

Selesaikan [penyiapan Foundry bersama](../../code/README-foundry.md) terlebih dahulu. Panduan tersebut mencakup prasyarat langganan dan proyek Azure, deployment, RBAC **Cognitive Services OpenAI User**, `az login`, instalasi lokal, dan perangkat keras. Tetapkan `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT`, dan variabel deployment dalam lingkungan proses sebelum memulai contoh.

Gunakan endpoint sumber daya `/openai/v1/` untuk inferensi cloud. Versi API ini merupakan bagian dari URL; jangan tambahkan parameter kueri `api-version` bertanggal. Untuk inferensi lokal, salin endpoint `/v1/` publik dan ID lengkap model yang dimuat dari CLI.

## Python

Dari direktori akar repositori, instal dependensi yang versinya ditetapkan dan buat fungsi pembantu bersama dapat diimpor:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

Di bash, gunakan `export PYTHONPATH="$PWD/code"`. Simpan setiap cuplikan sebagai `sample.py` dan jalankan `python sample.py` dari terminal ini.

### Buat permintaan dasar

```python
from foundry_client import create_model_client

client, model = create_model_client()
response = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the capital of France?"},
    ],
    temperature=1.0,
    max_tokens=1000,
    top_p=1.0,
)
print(response.choices[0].message.content)
client.close()
```

### Lanjutkan percakapan

```python
from foundry_client import create_model_client

client, model = create_model_client()
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is the capital of France?"},
    {"role": "assistant", "content": "The capital of France is Paris."},
    {"role": "user", "content": "What about Spain?"},
]
response = client.chat.completions.create(model=model, messages=messages)
print(response.choices[0].message.content)
client.close()
```

### Terima respons secara streaming

```python
from foundry_client import create_model_client

client, model = create_model_client()
response = client.chat.completions.create(
    model=model,
    stream=True,
    messages=[{"role": "user", "content": "Give me 5 good reasons why I should exercise every day."}],
)
for update in response:
    if update.choices:
        print(update.choices[0].delta.content or "", end="")
client.close()
```

## JavaScript dan TypeScript

Gunakan [factory klien TypeScript](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) yang telah diuji untuk pemilihan penyedia dan autentikasi yang sama. Di [folder ekstensi](../../../../code/09.UpdateSamples/Aug/vscode/phiext/), jalankan:

```powershell
npm ci
npm run compile-tests
```

Simpan contoh JavaScript ini sebagai `sample.cjs` di folder tersebut dan jalankan `node sample.cjs` dari terminal tempat Anda mengonfigurasi variabel lingkungan:

```javascript
const { createModelClient } = require("./out/modelClient.js");

async function main() {
    const { client, model } = createModelClient();
    const messages = [
        { role: "system", content: "You are a helpful assistant." },
        { role: "user", content: "What is the capital of France?" },
    ];
    const response = await client.chat.completions.create({ model, messages });
    const answer = response.choices[0]?.message.content;
    if (!answer) {
        throw new Error("The model returned no answer.");
    }
    console.log(answer);

    messages.push({ role: "assistant", content: answer });
    messages.push({ role: "user", content: "What about Spain?" });
    const stream = await client.chat.completions.create({ model, messages, stream: true });
    for await (const chunk of stream) {
        process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
    }
}

main().catch(error => {
    console.error(error);
    process.exitCode = 1;
});
```

Factory menggunakan paket `openai` dan `@azure/identity` yang versinya ditetapkan. Factory tidak memuat `.env` secara otomatis di luar debugger VS Code. Lihat [README ekstensi](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) untuk menjalankan peserta Copilot Chat secara lengkap.

## REST

Untuk inferensi cloud, gunakan token Entra berumur pendek secara default. Di bash dengan Azure CLI yang telah diinstal dan digunakan untuk masuk:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Untuk chat multi-giliran, kirim pesan pengguna dan asisten dalam percakapan seperti yang ditunjukkan pada contoh Python. Untuk streaming, tambahkan `"stream": true` ke isi JSON dan gunakan `curl --no-buffer`.

Untuk menggunakan kunci API sebagai opsi cadangan secara eksplisit, ganti header bearer dengan `-H "api-key: $FOUNDRY_API_KEY"`. Jangan cetak token atau aktifkan pelacakan shell. Untuk inferensi lokal, gunakan `FOUNDRY_LOCAL_ENDPOINT` dan `FOUNDRY_LOCAL_MODEL`, dan hilangkan seluruh header autentikasi.

## Penggunaan yang bertanggung jawab dan referensi

Output model dapat keliru. Tinjau konten yang dihasilkan dan konfigurasikan filter konten deployment cloud sesuai kebutuhan Anda.

- [Pola migrasi OpenAI SDK saat ini](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Endpoint, pengelolaan versi, cakupan token, dan RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Perintah token Azure CLI](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Perintah Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->