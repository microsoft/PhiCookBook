# Короткий посібник із Phi за допомогою Microsoft Foundry та OpenAI SDK

Виконуйте базові, багатокрокові й потокові запити чату за допомогою Microsoft Foundry Models або використовуйте Microsoft Foundry Local на своєму пристрої.

Раніше в цих прикладах використовувався GitHub Models, роботу якого було припинено в липні 2026 року.

## Налаштування постачальника

Спочатку виконайте [загальні інструкції з налаштування Foundry](../../../../code/README-foundry.md). Вони охоплюють вимоги до підписки та проєкту Azure, розгортання, RBAC **Cognitive Services OpenAI User**, `az login`, локальне встановлення й обладнання. Перед запуском прикладів установіть `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` і змінні розгортання в середовищі процесу.

Для хмарного інференсу використовуйте кінцеву точку ресурсу `/openai/v1/`. Ця версія API є частиною URL-адреси; не додавайте параметр запиту `api-version` із датою. Для локального інференсу скопіюйте публічну кінцеву точку `/v1/` і повний ідентифікатор завантаженої моделі з CLI.

## Python

У кореневій папці репозиторію встановіть залежності зафіксованих версій і зробіть спільний допоміжний модуль доступним для імпорту:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

У bash використовуйте `export PYTHONPATH="$PWD/code"`. Збережіть кожен фрагмент як `sample.py` і виконайте `python sample.py` із цього термінала.

### Виконання базового запиту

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

### Продовження розмови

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

### Потокове передавання відповіді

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

## JavaScript і TypeScript

Використовуйте перевірену [фабрику клієнта TypeScript](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) для такого самого вибору постачальника й автентифікації. У [папці розширення](../../../../code/09.UpdateSamples/Aug/vscode/phiext/) виконайте:

```powershell
npm ci
npm run compile-tests
```

Збережіть цей приклад JavaScript як `sample.cjs` у цій папці та виконайте `node sample.cjs` у терміналі, де ви налаштували змінні середовища:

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

Фабрика використовує пакети `openai` і `@azure/identity` зафіксованих версій. Вона не завантажує `.env` автоматично поза налагоджувачем VS Code. Щоб запустити повного учасника Copilot Chat, див. [README розширення](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md).

## REST

Для хмарного інференсу за замовчуванням використовуйте короткочасний токен Entra. У bash із встановленим Azure CLI після входу:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Для багатокрокового чату надсилайте повідомлення користувача й асистента з розмови, як показано в прикладі Python. Для потокового передавання додайте `"stream": true` до тіла JSON і використовуйте `curl --no-buffer`.

Для явно заданого резервного варіанта з ключем API замініть заголовок bearer на `-H "api-key: $FOUNDRY_API_KEY"`. Не виводьте токени й не вмикайте трасування оболонки. Для локального інференсу використовуйте `FOUNDRY_LOCAL_ENDPOINT` і `FOUNDRY_LOCAL_MODEL` та повністю пропустіть заголовок автентифікації.

## Відповідальне використання та довідкові матеріали

Вивід моделі може бути неправильним. Перевіряйте згенерований вміст і налаштовуйте фільтри вмісту хмарного розгортання відповідно до своїх вимог.

- [Поточні шаблони переходу на OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Кінцева точка, версії, область дії токена та RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Команда Azure CLI для отримання токена](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Команди Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->