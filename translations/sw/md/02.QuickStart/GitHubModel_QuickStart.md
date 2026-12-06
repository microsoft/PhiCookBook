# Kuanzisha haraka kwa Phi na Microsoft Foundry na OpenAI SDK

Fanya ombi za mazungumzo za msingi, zenye mizunguko mingi na mfululizo kwa kutumia Modeli za Microsoft Foundry, au tumia Microsoft Foundry Local kwenye kifaa chako.

Mifano hii ilitumia awali Modeli za GitHub, ambazo zilisitishwa mwezi Julai 2026.

## Sanidi mtoa huduma

Kamilisha kwanza [usanidi wa pamoja wa Foundry](../../code/README-foundry.md). Inashughulikia mahitaji ya usajili wa Azure na mradi, uenezaji, **Cognitive Services OpenAI User** RBAC, `az login`, usakinishaji wa ndani na vifaa. Weka `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` na vigezo vya uenezaji katika mazingira ya mchakato kabla ya kuanza mifano.

Tumia kiunganishi cha rasilimali cha `/openai/v1/` kwa uamuzi wa wingu. Toleo hili la API ni sehemu ya URL; usiongeze kigezo cha taarifu `api-version`. Kwa uamuzi wa ndani, nakili kiunganishi cha umma cha `/v1/` na kitambulisho kamili cha mfano uliopakuliwa kutoka kwa CLI.

## Python

Kutoka kwenye mizizi ya hifadhidata, sanikisha utegemezi zilizo na matamko magumu na wezesha kuingiza msaidizi wa pamoja:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

Katika bash, tumia `export PYTHONPATH="$PWD/code"`. Hifadhi kila kipande kama `sample.py` na endesha `python sample.py` kutoka kwenye terminal hii.

### Fanya ombi la msingi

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

### Endelea mazungumzo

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

### Peleka jibu kwa mtiririko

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

## JavaScript na TypeScript

Tumia [kiwanda cha mteja cha TypeScript kilichojaribiwa](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) kwa uteuzi uleule wa mtoa huduma na uthibitishaji. Katika [folda ya kiendelezi](../../../../code/09.UpdateSamples/Aug/vscode/phiext/), endesha:

```powershell
npm ci
npm run compile-tests
```

Hifadhi mfano huu wa JavaScript kama `sample.cjs` kwenye folda hiyo na endesha `node sample.cjs` kutoka kwenye terminal uliyoweka vigezo vya mazingira:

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

Kiwanda hutumia vifurushi vilivyo na matamko magumu vya `openai` na `@azure/identity`. Hakipaki `.env` moja kwa moja nje ya mdhibiti wa VS Code. Tazama [README ya ugani](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) kuendesha mshiriki kamili wa Copilot Chat.

## REST

Kwa uamuzi wa wingu, tumia tokeni ya Entra yenye maisha mafupi kwa chaguo-msingi. Katika bash ukiwa na Azure CLI imewekwa na umeingia:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Kwa mazungumzo yenye mizunguko mingi, tuma ujumbe wa mtumiaji na msaidizi wa mazungumzo kama inavyoonyeshwa kwenye mfano wa Python. Ili kupitisha mfululizo, ongeza `"stream": true` kwenye mwili wa JSON na tumia `curl --no-buffer`.

Kwa mbadala wa wazi wa API-key, badilisha kichwa cha bearer na `-H "api-key: $FOUNDRY_API_KEY"`. Usichapishe tokeni au uwezeshe ufuatiliaji wa shell. Kwa uamuzi wa ndani, tumia `FOUNDRY_LOCAL_ENDPOINT` na `FOUNDRY_LOCAL_MODEL`, na rudisha kichwa cha uthibitishaji kabisa.

## Matumizi yanayowajibika na marejeleo

Matokeo ya mfano yanaweza kuwa si sahihi. Pitia yaliyotengenezwa na usanidi vichujio vya maudhui vya uenezaji wa wingu kulingana na mahitaji yako.

- [Mifumo ya sasa ya uhamishaji wa OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Kiunganishi, utoleo, wigo wa tokeni na RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Amri za tokeni za Azure CLI](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Amri za Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->