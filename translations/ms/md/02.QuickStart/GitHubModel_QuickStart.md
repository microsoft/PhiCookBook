## Model GitHub (bersara) - Mula Cepat Phi dengan SDK OpenAI

> [!IMPORTANT]
> **Model GitHub telah bersara pada 30 Julai 2026** ([log perubahan GitHub](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)). Playground, katalog model dan API inferens tidak lagi tersedia, jadi titik akhir `https://models.inference.ai.azure.com` dan `https://models.github.ai/inference` lama tidak lagi berfungsi. SDK beta Azure AI Inference (`azure-ai-inference`) yang digunakan oleh versi terdahulu halaman ini juga [bersara pada 26 Ogos 2026](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> Sampel di bawah kini menggunakan [SDK OpenAI](https://github.com/openai/openai-python) terhadap titik akhir yang serasi dengan OpenAI. Anda boleh menggunakan sama ada:
> - **Microsoft Foundry** (awan, memerlukan langganan Azure): lancarkan model Phi dan gunakan `https://<resource>.openai.azure.com/openai/v1/`. Lihat [Memulakan dengan Microsoft Foundry](./AzureAIFoundry_QuickStart.md) dan [Migrasi dari SDK Azure AI Inference ke OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
> - **Foundry Tempatan** (berjalan pada peranti anda sendiri, tidak memerlukan langganan Azure): lihat [Phi di Foundry Tempatan](../01.Introduction/02/07.FoundryLocal.md).

## Persediaan

Sampel ini membaca tiga pembolehubah persekitaran:

| Pembolehubah | Microsoft Foundry | Foundry Tempatan |
| --- | --- | --- |
| `OPENAI_BASE_URL` | `https://<resource>.openai.azure.com/openai/v1/` | `http://localhost:<port>/v1` (dapatkan port dari `foundry server status`) |
| `OPENAI_API_KEY` | Kunci API sumber Foundry anda | Apa-apa nilai tidak kosong, contohnya `none` |
| `MODEL` | Nama pelancaran anda, contohnya pelancaran `Phi-4-mini-instruct` | ID model yang dipaparkan oleh `foundry model list --loaded --verbose`, selepas anda memulakan model seperti `foundry run phi-4-mini` |

Jika anda menggunakan bash:
```
export OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
export OPENAI_API_KEY="<your-api-key>"
export MODEL="<your-phi-deployment-name>"
```
Jika anda dalam powershell:

```
$Env:OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
$Env:OPENAI_API_KEY="<your-api-key>"
$Env:MODEL="<your-phi-deployment-name>"
```

Jika anda menggunakan command prompt Windows:

```
set OPENAI_BASE_URL=https://<resource>.openai.azure.com/openai/v1/
set OPENAI_API_KEY=<your-api-key>
set MODEL=<your-phi-deployment-name>
```

Untuk menggunakan Microsoft Entra ID sebagai ganti kunci API dengan Microsoft Foundry, lihat [panduan migrasi](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).

## Sampel Python

### Pasang kebergantungan
Pasang SDK OpenAI menggunakan pip:

```
pip install openai
```
### Jalankan sampel kod asas

Sampel ini menunjukkan panggilan asas ke API pelengkapan chat. Panggilan ini adalah segerak.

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

### Jalankan perbualan bergilir-gilir

Sampel ini menunjukkan perbualan bergilir-gilir dengan API pelengkapan chat. Apabila menggunakan model untuk aplikasi chat, anda perlu mengurus sejarah perbualan itu dan menghantar mesej terkini kepada model.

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

### Alirkan output

Untuk pengalaman pengguna yang lebih baik, anda ingin menstrim respons model supaya token pertama muncul lebih awal dan anda mengelak menunggu respons yang panjang.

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

### Pasang kebergantungan

Pasang Node.js, kemudian buka terminal dalam folder anda dan jalankan:

```
npm install openai
```

Untuk setiap petikan kod di bawah, salin kandungan ke dalam fail sample.mjs dan jalankan dengan node sample.mjs.

### Jalankan sampel kod asas

Sampel ini menunjukkan panggilan asas ke API pelengkapan chat.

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

### Jalankan perbualan bergilir-gilir

Sampel ini menunjukkan perbualan bergilir-gilir dengan API pelengkapan chat. Apabila menggunakan model untuk aplikasi chat, anda perlu mengurus sejarah perbualan itu dan menghantar mesej terkini kepada model.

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

### Alirkan output
Untuk pengalaman pengguna yang lebih baik, anda ingin menstrim respons model supaya token pertama muncul lebih awal dan anda mengelak menunggu respons yang panjang.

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

### Jalankan sampel kod asas

Tampal berikut ke dalam shell bash. Microsoft Foundry membaca kunci dari header `api-key`; Foundry Tempatan mengabaikannya.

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
### Jalankan perbualan bergilir-gilir

Panggil API pelengkapan chat dan serahkan sejarah chat:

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
### Alirkan output

Ini adalah contoh memanggil titik akhir dan menstrim respons.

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

### Pendedahan

Ingat apabila berinteraksi dengan model anda sedang bereksperimen dengan AI, jadi kesilapan kandungan mungkin berlaku.

Jika anda menggunakan Microsoft Foundry, konfigurasikan penapis kandungan pelancaran anda mengikut keperluan anda.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->