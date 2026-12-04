## Model GitHub (dihentikan) - Mulai Cepat Phi dengan OpenAI SDK

> [!IMPORTANT]
> **Model GitHub dihentikan pada 30 Juli 2026** ([catatan perubahan GitHub](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)). Playground, katalog model, dan API inferensi tidak lagi tersedia, jadi endpoint lama `https://models.inference.ai.azure.com` dan `https://models.github.ai/inference` tidak berfungsi lagi. SDK beta Azure AI Inference (`azure-ai-inference`) yang digunakan versi sebelumnya dari halaman ini juga [dihentikan pada 26 Agustus 2026](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> Contoh di bawah ini sekarang menggunakan [OpenAI SDK](https://github.com/openai/openai-python) terhadap endpoint yang kompatibel dengan OpenAI. Anda dapat menggunakan:
> - **Microsoft Foundry** (cloud, memerlukan langganan Azure): deploy model Phi dan gunakan `https://<resource>.openai.azure.com/openai/v1/`. Lihat [Memulai dengan Microsoft Foundry](./AzureAIFoundry_QuickStart.md) dan [Migrasi dari Azure AI Inference SDK ke OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
> - **Foundry Lokal** (dijalankan di perangkat Anda sendiri, tidak perlu langganan Azure): lihat [Phi di Foundry Lokal](../01.Introduction/02/07.FoundryLocal.md).

## Pengaturan

Contoh membaca tiga variabel lingkungan:

| Variabel | Microsoft Foundry | Foundry Lokal |
| --- | --- | --- |
| `OPENAI_BASE_URL` | `https://<resource>.openai.azure.com/openai/v1/` | `http://localhost:<port>/v1` (ambil port dari `foundry server status`) |
| `OPENAI_API_KEY` | Kunci API sumber daya Foundry Anda | Nilai apa saja yang tidak kosong, misalnya `none` |
| `MODEL` | Nama deployment Anda, misalnya deployment `Phi-4-mini-instruct` | ID model yang ditampilkan oleh `foundry model list --loaded --verbose`, setelah Anda memulai model seperti `foundry run phi-4-mini` |

Jika menggunakan bash:
```
export OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
export OPENAI_API_KEY="<your-api-key>"
export MODEL="<your-phi-deployment-name>"
```
Jika menggunakan powershell:

```
$Env:OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
$Env:OPENAI_API_KEY="<your-api-key>"
$Env:MODEL="<your-phi-deployment-name>"
```

Jika menggunakan command prompt Windows:

```
set OPENAI_BASE_URL=https://<resource>.openai.azure.com/openai/v1/
set OPENAI_API_KEY=<your-api-key>
set MODEL=<your-phi-deployment-name>
```

Untuk menggunakan Microsoft Entra ID alih-alih kunci API dengan Microsoft Foundry, lihat [panduan migrasi](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).

## Contoh Python

### Instal dependensi
Instal OpenAI SDK menggunakan pip:

```
pip install openai
```
### Jalankan contoh kode dasar

Contoh ini mendemonstrasikan panggilan dasar ke API chat completion. Panggilannya bersifat sinkron.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the capital of France?"},
    ],
    model=os.environ["MODEL"],
    temperature=1.,
    max_tokens=1000,
    top_p=1.
)

print(response.choices[0].message.content)
```

### Jalankan percakapan multi-gilir

Contoh ini mendemonstrasikan percakapan multi-gilir dengan API chat completion. Saat menggunakan model untuk aplikasi chat, Anda perlu mengelola riwayat percakapan dan mengirim pesan terbaru ke model.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is the capital of France?"},
    {"role": "assistant", "content": "The capital of France is Paris."},
    {"role": "user", "content": "What about Spain?"},
]

response = client.chat.completions.create(messages=messages, model=os.environ["MODEL"])

print(response.choices[0].message.content)
```

### Streaming output

Untuk pengalaman pengguna yang lebih baik, Anda ingin melakukan streaming respons model sehingga token pertama muncul lebih awal dan Anda terhindar dari menunggu respons yang lama.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

response = client.chat.completions.create(
    stream=True,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Give me 5 good reasons why I should exercise every day."},
    ],
    model=os.environ["MODEL"],
)

for update in response:
    if update.choices:
        print(update.choices[0].delta.content or "", end="")

client.close()
```
## JavaScript 

### Instal dependensi

Instal Node.js, lalu buka terminal di folder Anda dan jalankan:

```
npm install openai
```

Untuk setiap potongan kode di bawah ini, salin konten ke file sample.mjs dan jalankan dengan node sample.mjs.

### Jalankan contoh kode dasar

Contoh ini mendemonstrasikan panggilan dasar ke API chat completion.

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env["OPENAI_BASE_URL"],
  apiKey: process.env["OPENAI_API_KEY"],
});

const response = await client.chat.completions.create({
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "What is the capital of France?" }
  ],
  model: process.env["MODEL"],
  temperature: 1.,
  max_tokens: 1000,
  top_p: 1.
});

console.log(response.choices[0].message.content);
```

### Jalankan percakapan multi-gilir

Contoh ini mendemonstrasikan percakapan multi-gilir dengan API chat completion. Saat menggunakan model untuk aplikasi chat, Anda perlu mengelola riwayat percakapan dan mengirim pesan terbaru ke model.

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env["OPENAI_BASE_URL"],
  apiKey: process.env["OPENAI_API_KEY"],
});

const response = await client.chat.completions.create({
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "What is the capital of France?" },
    { role: "assistant", content: "The capital of France is Paris." },
    { role: "user", content: "What about Spain?" },
  ],
  model: process.env["MODEL"],
});

for (const choice of response.choices) {
  console.log(choice.message.content);
}
```

### Streaming output
Untuk pengalaman pengguna yang lebih baik, Anda ingin melakukan streaming respons model sehingga token pertama muncul lebih awal dan Anda terhindar dari menunggu respons yang lama.

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env["OPENAI_BASE_URL"],
  apiKey: process.env["OPENAI_API_KEY"],
});

const stream = await client.chat.completions.create({
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Give me 5 good reasons why I should exercise every day." },
  ],
  model: process.env["MODEL"],
  stream: true
});

for await (const chunk of stream) {
  process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
}
```

## REST 

### Jalankan contoh kode dasar

Tempelkan berikut ini di shell bash. Microsoft Foundry membaca kunci dari header `api-key`; Foundry Lokal mengabaikannya.

```
curl -X POST "${OPENAI_BASE_URL%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "api-key: $OPENAI_API_KEY" \
    -d '{
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "What is the capital of France?"
            }
        ],
        "model": "'"$MODEL"'"
    }'
```
### Jalankan percakapan multi-gilir

Panggil API chat completion dan kirim riwayat chat:

```
curl -X POST "${OPENAI_BASE_URL%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "api-key: $OPENAI_API_KEY" \
    -d '{
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "What is the capital of France?"
            },
            {
                "role": "assistant",
                "content": "The capital of France is Paris."
            },
            {
                "role": "user",
                "content": "What about Spain?"
            }
        ],
        "model": "'"$MODEL"'"
    }'
```
### Streaming output

Ini adalah contoh panggilan endpoint dan streaming respons.

```
curl -X POST "${OPENAI_BASE_URL%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "api-key: $OPENAI_API_KEY" \
    -d '{
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "Give me 5 good reasons why I should exercise every day."
            }
        ],
        "stream": true,
        "model": "'"$MODEL"'"
    }'
```

### Pengungkapan

Ingat saat berinteraksi dengan model Anda sedang bereksperimen dengan AI, sehingga kesalahan konten mungkin saja terjadi.

Jika Anda menggunakan Microsoft Foundry, konfigurasikan filter konten deployment Anda sesuai kebutuhan Anda.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->