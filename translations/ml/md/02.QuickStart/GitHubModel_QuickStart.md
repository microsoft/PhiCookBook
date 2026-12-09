# Microsoft Foundry-യും OpenAI SDK-യും ഉപയോഗിച്ചുള്ള Phi ദ്രുതാരംഭം

Microsoft Foundry Models ഉപയോഗിച്ച് അടിസ്ഥാന ചാറ്റ് അഭ്യർത്ഥനകളോ ഒന്നിലധികം ടേണുകളുള്ള ചാറ്റ് അഭ്യർത്ഥനകളോ സ്ട്രീമിങ് ചാറ്റ് അഭ്യർത്ഥനകളോ നടത്തുക; അല്ലെങ്കിൽ നിങ്ങളുടെ ഉപകരണത്തിൽ Microsoft Foundry Local ഉപയോഗിക്കുക.

ഈ സാമ്പിളുകൾ മുമ്പ് GitHub Models ഉപയോഗിച്ചിരുന്നു; അത് 2026 ജൂലൈയിൽ നിർത്തലാക്കി.

## പ്രൊവൈഡർ സജ്ജമാക്കുക

ആദ്യം [പൊതുവായ Foundry സജ്ജീകരണം](../../code/README-foundry.md) പൂർത്തിയാക്കുക. അതിൽ Azure സബ്‌സ്‌ക്രിപ്‌ഷൻ, പ്രോജക്റ്റ് മുൻവ്യവസ്ഥകൾ, ഡിപ്ലോയ്‌മെന്റുകൾ, **Cognitive Services OpenAI User** RBAC, `az login`, ലോക്കൽ ഇൻസ്റ്റാളേഷൻ, ഹാർഡ്‌വെയർ എന്നിവ ഉൾപ്പെടുന്നു. ഉദാഹരണങ്ങൾ തുടങ്ങുന്നതിന് മുമ്പ് പ്രോസസ് പരിതസ്ഥിതിയിൽ `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT`, ഡിപ്ലോയ്‌മെന്റ് വേരിയബിളുകൾ എന്നിവ സജ്ജമാക്കുക.

ക്ലൗഡ് ഇൻഫറൻസിനായി `/openai/v1/` റിസോഴ്‌സ് എൻഡ്‌പോയിന്റ് ഉപയോഗിക്കുക. ഈ API പതിപ്പ് URL-ന്റെ ഭാഗമാണ്; തീയതിയുള്ള `api-version` ക്വറി പാരാമീറ്റർ ചേർക്കരുത്. ലോക്കൽ ഇൻഫറൻസിനായി CLI-യിൽ നിന്ന് പബ്ലിക് `/v1/` എൻഡ്‌പോയിന്റും ലോഡ് ചെയ്ത പൂർണ്ണ മോഡൽ ID-യും പകർത്തുക.

## Python

റിപ്പോസിറ്ററിയുടെ റൂട്ടിൽ നിന്ന് പതിപ്പ് നിശ്ചയിച്ച ഡിപെൻഡൻസികൾ ഇൻസ്റ്റാൾ ചെയ്ത് പൊതുവായ ഹെൽപ്പർ ഇംപോർട്ട് ചെയ്യാൻ ലഭ്യമാക്കുക:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

bash-ൽ `export PYTHONPATH="$PWD/code"` ഉപയോഗിക്കുക. ഓരോ കോഡ് ഭാഗവും `sample.py` ആയി സേവ് ചെയ്ത് ഈ ടെർമിനലിൽ നിന്ന് `python sample.py` പ്രവർത്തിപ്പിക്കുക.

### ഒരു അടിസ്ഥാന അഭ്യർത്ഥന നടത്തുക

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

### ഒരു സംഭാഷണം തുടരുക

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

### ഒരു പ്രതികരണം സ്ട്രീം ചെയ്യുക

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

## JavaScript, TypeScript

അതേ പ്രൊവൈഡർ തിരഞ്ഞെടുപ്പിനും പ്രാമാണീകരണത്തിനും പരിശോധിച്ച [TypeScript ക്ലയന്റ് ഫാക്ടറി](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) ഉപയോഗിക്കുക. [എക്സ്റ്റൻഷൻ ഫോൾഡറിൽ](../../../../code/09.UpdateSamples/Aug/vscode/phiext/) ഇത് പ്രവർത്തിപ്പിക്കുക:

```powershell
npm ci
npm run compile-tests
```

ഈ JavaScript ഉദാഹരണം ആ ഫോൾഡറിൽ `sample.cjs` ആയി സേവ് ചെയ്ത്, പരിതസ്ഥിതി വേരിയബിളുകൾ കോൺഫിഗർ ചെയ്ത ടെർമിനലിൽ നിന്ന് `node sample.cjs` പ്രവർത്തിപ്പിക്കുക:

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

ഫാക്ടറി പതിപ്പ് നിശ്ചയിച്ച `openai`, `@azure/identity` പാക്കേജുകൾ ഉപയോഗിക്കുന്നു. VS Code ഡീബഗ്ഗറിന് പുറത്ത് അത് `.env` സ്വയമേവ ലോഡ് ചെയ്യുന്നില്ല. പൂർണ്ണ Copilot Chat പങ്കാളിയെ പ്രവർത്തിപ്പിക്കാൻ [എക്സ്റ്റൻഷൻ README](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) കാണുക.

## REST

ക്ലൗഡ് ഇൻഫറൻസിനായി ഡിഫോൾട്ടായി ഹ്രസ്വകാലത്തേക്ക് സാധുവായ Entra ടോക്കൺ ഉപയോഗിക്കുക. Azure CLI ഇൻസ്റ്റാൾ ചെയ്ത് സൈൻ ഇൻ ചെയ്തിരിക്കുന്ന bash-ൽ:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

ഒന്നിലധികം ടേണുകളുള്ള ചാറ്റിനായി, Python ഉദാഹരണത്തിൽ കാണിച്ചിരിക്കുന്നതുപോലെ സംഭാഷണത്തിലെ ഉപയോക്തൃ, അസിസ്റ്റന്റ് സന്ദേശങ്ങൾ അയയ്ക്കുക. സ്ട്രീം ചെയ്യാൻ JSON ബോഡിയിലേക്ക് `"stream": true` ചേർത്ത് `curl --no-buffer` ഉപയോഗിക്കുക.

API കീ വ്യക്തമായി പകരം ഉപയോഗിക്കാൻ, bearer ഹെഡറിനു പകരം `-H "api-key: $FOUNDRY_API_KEY"` നൽകുക. ടോക്കണുകൾ പ്രിന്റ് ചെയ്യുകയോ ഷെൽ ട്രേസിങ് പ്രവർത്തനക്ഷമമാക്കുകയോ ചെയ്യരുത്. ലോക്കൽ ഇൻഫറൻസിനായി `FOUNDRY_LOCAL_ENDPOINT`, `FOUNDRY_LOCAL_MODEL` എന്നിവ ഉപയോഗിക്കുകയും പ്രാമാണീകരണ ഹെഡർ പൂർണ്ണമായും ഒഴിവാക്കുകയും ചെയ്യുക.

## ഉത്തരവാദിത്തത്തോടെയുള്ള ഉപയോഗവും അവലംബങ്ങളും

മോഡൽ ഔട്ട്പുട്ട് തെറ്റായിരിക്കാം. സൃഷ്ടിച്ച ഉള്ളടക്കം പരിശോധിച്ച് നിങ്ങളുടെ ആവശ്യങ്ങൾക്കനുസരിച്ച് ക്ലൗഡ് ഡിപ്ലോയ്‌മെന്റിന്റെ ഉള്ളടക്ക ഫിൽട്ടറുകൾ കോൺഫിഗർ ചെയ്യുക.

- [നിലവിലെ OpenAI SDK മൈഗ്രേഷൻ രീതികൾ](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [എൻഡ്‌പോയിന്റ്, പതിപ്പ് നിയന്ത്രണം, ടോക്കൺ സ്കോപ്പ്, RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Azure CLI ടോക്കൺ കമാൻഡ്](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Foundry Local കമാൻഡുകൾ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->