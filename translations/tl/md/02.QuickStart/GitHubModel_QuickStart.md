# Phi quickstart gamit ang Microsoft Foundry at OpenAI SDK

Gumawa ng basic, multi-turn at streaming na chat request gamit ang Microsoft Foundry Models, o gamitin ang Microsoft Foundry Local sa iyong device.

Dati, GitHub Models ang gamit ng mga sample na ito, ngunit itinigil ito noong Hulyo 2026.

## I-set up ang provider

Kumpletuhin muna ang [nakabahaging Foundry setup](../../code/README-foundry.md). Sinasaklaw nito ang mga kinakailangan sa Azure subscription at project, mga deployment, **Cognitive Services OpenAI User** RBAC, `az login`, lokal na installation at hardware. Itakda ang `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` at mga deployment variable sa process environment bago simulan ang mga halimbawa.

Gamitin ang `/openai/v1/` resource endpoint para sa cloud inference. Bahagi ng URL ang bersyon ng API na ito; huwag magdagdag ng `api-version` query parameter na may petsa. Para sa lokal na inference, kopyahin ang public na `/v1/` endpoint at buong model ID matapos itong i-load mula sa CLI.

## Python

Mula sa root ng repository, i-install ang mga naka-pin na dependency at gawing importable ang nakabahaging helper:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

Sa bash, gamitin ang `export PYTHONPATH="$PWD/code"`. I-save ang bawat snippet bilang `sample.py` at patakbuhin ang `python sample.py` mula sa terminal na ito.

### Gumawa ng basic request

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

### Ipagpatuloy ang isang pag-uusap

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

### Mag-stream ng tugon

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

## JavaScript at TypeScript

Gamitin ang nasubukang [TypeScript client factory](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) para sa parehong pagpili ng provider at authentication. Sa [folder ng extension](../../../../code/09.UpdateSamples/Aug/vscode/phiext/), patakbuhin ang:

```powershell
npm ci
npm run compile-tests
```

I-save ang JavaScript example na ito bilang `sample.cjs` sa folder na iyon at patakbuhin ang `node sample.cjs` mula sa terminal kung saan mo na-configure ang mga environment variable:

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

Ginagamit ng factory ang mga naka-pin na `openai` at `@azure/identity` package. Hindi nito awtomatikong nilo-load ang `.env` sa labas ng VS Code debugger. Tingnan ang [README ng extension](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) para patakbuhin ang buong Copilot Chat participant.

## REST

Para sa cloud inference, gumamit bilang default ng Entra token na panandalian lamang ang bisa. Sa bash na may naka-install at naka-sign in na Azure CLI:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Para sa multi-turn na chat, ipadala ang mga mensahe ng user at assistant sa pag-uusap gaya ng ipinapakita sa Python example. Para mag-stream, idagdag ang `"stream": true` sa JSON body at gamitin ang `curl --no-buffer`.

Para sa tahasang API-key fallback, palitan ang bearer header ng `-H "api-key: $FOUNDRY_API_KEY"`. Huwag mag-print ng mga token o paganahin ang shell tracing. Para sa lokal na inference, gamitin ang `FOUNDRY_LOCAL_ENDPOINT` at `FOUNDRY_LOCAL_MODEL`, at ganap na alisin ang authentication header.

## Responsableng paggamit at mga reference

Maaaring mali ang output ng model. Suriin ang nabuong content at i-configure ang mga content filter ng cloud deployment ayon sa iyong mga kinakailangan.

- [Kasalukuyang mga pattern ng paglipat sa OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Endpoint, versioning, token scope at RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Azure CLI token command](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Mga command ng Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->