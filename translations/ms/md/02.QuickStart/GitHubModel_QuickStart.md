# Mula pantas Phi dengan Microsoft Foundry dan OpenAI SDK

Buat permintaan sembang asas, berbilang giliran dan penstriman dengan Microsoft Foundry Models, atau gunakan Microsoft Foundry Local pada peranti anda.

Sampel ini sebelum ini menggunakan GitHub Models, yang telah ditamatkan pada Julai 2026.

## Sediakan penyedia

Lengkapkan [persediaan Foundry bersama](../../code/README-foundry.md) terlebih dahulu. Panduan ini merangkumi prasyarat langganan dan projek Azure, penggunaan, RBAC **Cognitive Services OpenAI User**, `az login`, pemasangan setempat dan perkakasan. Tetapkan `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` dan pemboleh ubah penggunaan dalam persekitaran proses sebelum memulakan contoh.

Gunakan titik akhir sumber `/openai/v1/` untuk inferens awan. Versi API ini ialah sebahagian daripada URL; jangan tambah parameter pertanyaan `api-version` yang bertarikh. Untuk inferens setempat, salin titik akhir `/v1/` awam dan ID penuh model yang dimuatkan daripada CLI.

## Python

Dari akar repositori, pasang kebergantungan yang dipinkan dan jadikan fungsi pembantu bersama boleh diimport:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

Dalam bash, gunakan `export PYTHONPATH="$PWD/code"`. Simpan setiap cebisan kod sebagai `sample.py` dan jalankan `python sample.py` dari terminal ini.

### Buat permintaan asas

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

### Teruskan perbualan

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

### Strim respons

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

Gunakan [kilang klien TypeScript](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) yang telah diuji untuk pemilihan penyedia dan pengesahan yang sama. Dalam [folder sambungan](../../../../code/09.UpdateSamples/Aug/vscode/phiext/), jalankan:

```powershell
npm ci
npm run compile-tests
```

Simpan contoh JavaScript ini sebagai `sample.cjs` dalam folder tersebut dan jalankan `node sample.cjs` dari terminal tempat anda mengkonfigurasikan pemboleh ubah persekitaran:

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

Kilang menggunakan pakej `openai` dan `@azure/identity` yang dipinkan. Ia tidak memuatkan `.env` secara automatik di luar penyahpepijat VS Code. Lihat [README sambungan](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) untuk menjalankan peserta Copilot Chat yang lengkap.

## REST

Untuk inferens awan, gunakan token Entra jangka pendek secara lalai. Dalam bash dengan Azure CLI yang telah dipasang dan didaftarkan masuk:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Untuk sembang berbilang giliran, hantar mesej pengguna dan pembantu dalam perbualan seperti yang ditunjukkan dalam contoh Python. Untuk menstrim, tambah `"stream": true` pada isi JSON dan gunakan `curl --no-buffer`.

Untuk menggunakan kunci API sebagai pilihan sandaran secara eksplisit, gantikan pengepala bearer dengan `-H "api-key: $FOUNDRY_API_KEY"`. Jangan cetak token atau dayakan pengesanan shell. Untuk inferens setempat, gunakan `FOUNDRY_LOCAL_ENDPOINT` dan `FOUNDRY_LOCAL_MODEL`, dan abaikan pengepala pengesahan sepenuhnya.

## Penggunaan bertanggungjawab dan rujukan

Output model mungkin tidak tepat. Semak kandungan yang dijana dan konfigurasikan penapis kandungan penggunaan awan mengikut keperluan anda.

- [Corak migrasi OpenAI SDK semasa](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Titik akhir, pemversian, skop token dan RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Perintah token Azure CLI](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Perintah Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->