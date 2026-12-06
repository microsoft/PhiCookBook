# Бърз старт на Phi с Microsoft Foundry и OpenAI SDK

Извършвайте основни, многократни и поточни чат заявки с моделите на Microsoft Foundry или използвайте Microsoft Foundry Local на вашето устройство.

Тези примери преди това използваха GitHub модели, които бяха спрени през юли 2026 г.

## Настройване на доставчика

Първо завършете [общата настройка на Foundry](../../code/README-foundry.md). Тя обхваща изискванията за абонамент в Azure и проект, внедряване, **Cognitive Services OpenAI User** RBAC, `az login`, локална инсталация и хардуер. Задайте `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` и променливите за внедряване в средата на процеса преди да започнете с примерите.

Използвайте крайна точка `/openai/v1/` за изчисления в облака. Тази версия на API е част от URL адреса; не добавяйте параметър за заявка `api-version` с дата. За локални изчисления копирайте публичната крайна точка `/v1/` и пълния ID на заредения модел от CLI.

## Python

От основната директория на хранилището инсталирайте фиксираните зависимости и направете общия помощник импортабелен:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

В bash използвайте `export PYTHONPATH="$PWD/code"`. Запазете всеки фрагмент като `sample.py` и изпълнете `python sample.py` от този терминал.

### Направете основна заявка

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

### Продължете разговор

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

### Поточно предаване на отговор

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

Използвайте тестваната [фабрика на клиент за TypeScript](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) за същия избор на доставчик и удостоверяване. В [папката с разширението](../../../../code/09.UpdateSamples/Aug/vscode/phiext/), изпълнете:

```powershell
npm ci
npm run compile-tests
```

Запазете този JavaScript пример като `sample.cjs` в тази папка и стартирайте `node sample.cjs` от терминала, в който сте конфигурирали променливите на средата:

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

Фабриката използва фиксираните пакети `openai` и `@azure/identity`. Тя не зарежда автоматично `.env` извън отладчика на VS Code. Вижте [README на разширението](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md), за да стартирате пълния участник Copilot Chat.

## REST

За изчисления в облака по подразбиране използвайте краткосрочен токен Entra. В bash с инсталиран и влязъл в Azure CLI:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

За многократно чатене, изпращайте съобщенията от потребител и асистент, както е показано в примера с Python. За поточно предаване добавете `"stream": true` в JSON тялото и използвайте `curl --no-buffer`.

За изричния резервен вариант с API ключ, заменете Bearer заглавката с `-H "api-key: $FOUNDRY_API_KEY"`. Не извеждайте токени или включвайте проследяване на обвивката. За локално изчисление използвайте `FOUNDRY_LOCAL_ENDPOINT` и `FOUNDRY_LOCAL_MODEL`, като пропуснете заглавката за удостоверяване изцяло.

## Отговорна употреба и препратки

Изходът на модела може да е неправилен. Преглеждайте генерираното съдържание и конфигурирайте филтрите за съдържание в облачното внедряване съгласно изискванията ви.

- [Текущи модели за миграция към OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Крайна точка, версиониране, обхват на токена и RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Команда за токен на Azure CLI](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Команди на Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->