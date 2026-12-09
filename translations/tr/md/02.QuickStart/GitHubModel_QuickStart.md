# Microsoft Foundry ve OpenAI SDK ile Phi hızlı başlangıç

Microsoft Foundry Modelleri ile temel, çok adımlı ve akışlı sohbet istekleri yapın veya cihazınızda Microsoft Foundry Local kullanın.

Bu örnekler daha önce Temmuz 2026'da kullanımdan kaldırılan GitHub Modellerini kullanıyordu.

## Sağlayıcıyı ayarlayın

Öncelikle paylaşılan [Foundry kurulumunu](../../code/README-foundry.md) tamamlayın. Bu, Azure aboneliği ve proje önkoşullarını, dağıtımları, **Cognitive Services OpenAI User** RBAC, `az login`, yerel kurulumu ve donanımı kapsar. Örnekleri başlatmadan önce süreç ortamında `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` ve dağıtım değişkenlerini ayarlayın.

Bulut çıkarımı için `/openai/v1/` kaynak uç noktasını kullanın. Bu API sürümü URL'nin parçasıdır; tarihli `api-version` sorgu parametresi eklemeyin. Yerel çıkarım için CLI'den herkese açık `/v1/` uç noktasını ve tam yüklü model kimliğini kopyalayın.

## Python

Depo kökünden, sabitlenen bağımlılıkları yükleyin ve paylaşılan yardımcıyı içe aktarılabilir yapın:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

bash'te `export PYTHONPATH="$PWD/code"` kullanın. Her snippet'i `sample.py` olarak kaydedin ve bu terminalde `python sample.py` komutunu çalıştırın.

### Temel bir istek yapın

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

### Bir konuşmaya devam edin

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

### Bir yanıtı akışla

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

## JavaScript ve TypeScript

Aynı sağlayıcı seçimi ve kimlik doğrulama için test edilmiş [TypeScript istemci fabrikasını](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) kullanın. [uzantı klasöründe](../../../../code/09.UpdateSamples/Aug/vscode/phiext/) şu komutu çalıştırın:

```powershell
npm ci
npm run compile-tests
```

Bu JavaScript örneğini o klasöre `sample.cjs` olarak kaydedin ve ortam değişkenlerini yapılandırdığınız terminalde `node sample.cjs` komutunu çalıştırın:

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

Fabrika sabitlenen `openai` ve `@azure/identity` paketlerini kullanır. VS Code hata ayıklayıcısı dışında `.env` otomatik olarak yüklenmez. Tam Copilot Chat katılımcısını çalıştırmak için [uzantı README dosyasına](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) bakın.

## REST

Bulut çıkarımı için varsayılan olarak kısa ömürlü bir Entra belirteci kullanın. Azure CLI yüklü ve oturum açmış bash'te:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Çok adımlı sohbet için, Python örneğinde gösterildiği gibi konuşmanın kullanıcı ve asistan mesajlarını gönderin. Akış için JSON gövdesine `"stream": true` ekleyin ve `curl --no-buffer` kullanın.

Açık API anahtarı yedekleme için yetki başlığını `-H "api-key: $FOUNDRY_API_KEY"` ile değiştirin. Jetonları yazdırmayın veya kabuk izlemeyi etkinleştirmeyin. Yerel çıkarım için `FOUNDRY_LOCAL_ENDPOINT` ve `FOUNDRY_LOCAL_MODEL` kullanın; kimlik doğrulama başlığını tamamen atlayın.

## Sorumlu kullanım ve referanslar

Model çıktısı yanlış olabilir. Oluşturulan içeriği inceleyin ve ihtiyaçlarınıza göre bulut dağıtımının içerik filtrelerini yapılandırın.

- [Güncel OpenAI SDK geçiş desenleri](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Uç nokta, sürümleme, belirteç kapsamı ve RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Azure CLI belirteç komutu](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Foundry Local komutları](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->