# Брзи почетак рада са Phi-јем уз Microsoft Foundry и OpenAI SDK

Направите основне, вишеструке и стриминг захтеве за ћаскање помоћу Microsoft Foundry Models или користите Microsoft Foundry Local на свом уређају.

Ови примери су раније користили GitHub Models, који је укинут у јулу 2026.

## Подешавање добављача

Најпре довршите [заједничко подешавање услуге Foundry](../../code/README-foundry.md). Оно обухвата предуслове за Azure претплату и пројекат, примене, RBAC улогу **Cognitive Services OpenAI User**, `az login`, локалну инсталацију и хардвер. Подесите `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` и променљиве примене у окружењу процеса пре покретања примера.

Користите крајњу тачку ресурса `/openai/v1/` за закључивање у облаку. Ова верзија API-ја је део URL адресе; немојте додавати параметар упита `api-version` са датумом. За локално закључивање копирајте јавну крајњу тачку `/v1/` и пуни ID учитаног модела из CLI-ја.

## Python

Из основног директоријума спремишта инсталирајте закључане зависности и омогућите увоз заједничког помоћног модула:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

У bash-у користите `export PYTHONPATH="$PWD/code"`. Сачувајте сваки исечак као `sample.py` и покрените `python sample.py` из овог терминала.

### Слање основног захтева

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

### Наставак разговора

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

### Стримовање одговора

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

## JavaScript и TypeScript

За исти избор добављача и аутентификацију користите проверену [фабрику TypeScript клијента](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts). У [директоријуму проширења](../../../../code/09.UpdateSamples/Aug/vscode/phiext) покрените:

```powershell
npm ci
npm run compile-tests
```

Сачувајте овај пример за JavaScript као `sample.cjs` у том директоријуму и покрените `node sample.cjs` из терминала у ком сте подесили променљиве окружења:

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

Фабрика користи закључане пакете `openai` и `@azure/identity`. Не учитава аутоматски `.env` ван VS Code дебагера. Погледајте [README проширења](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) да бисте покренули целог учесника Copilot Chat.

## REST

За закључивање у облаку подразумевано користите краткотрајни Entra токен. У bash-у, када је Azure CLI инсталиран и пријављени сте:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

За разговор са више порука, пошаљите корисничке и асистентске поруке из разговора као што је приказано у примеру за Python. За стримовање додајте `"stream": true` у JSON тело и користите `curl --no-buffer`.

За резервну опцију са експлицитним API кључем, замените bearer заглавље са `-H "api-key: $FOUNDRY_API_KEY"`. Немојте исписивати токене нити омогућавати праћење команди у љусци. За локално закључивање користите `FOUNDRY_LOCAL_ENDPOINT` и `FOUNDRY_LOCAL_MODEL` и у потпуности изоставите заглавље за аутентификацију.

## Одговорна употреба и референце

Излаз модела може бити нетачан. Прегледајте генерисани садржај и конфигуришите филтере садржаја примене у облаку у складу са својим захтевима.

- [Актуелни обрасци миграције OpenAI SDK-а](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Крајња тачка, верзионисање, опсег токена и RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Команда Azure CLI за токен](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Команде за Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->