# Краткое руководство по Phi с Microsoft Foundry и OpenAI SDK

Выполняйте базовые запросы чата, запросы с несколькими сообщениями и потоковой передачей с помощью Microsoft Foundry Models или используйте Microsoft Foundry Local на своем устройстве.

Ранее в этих примерах использовался GitHub Models, который был выведен из эксплуатации в июле 2026 года.

## Настройка поставщика

Сначала выполните действия из раздела [общей настройки Foundry](../../code/README-foundry.md). В нем описаны предварительные требования к подписке и проекту Azure, развертывания, RBAC **Cognitive Services OpenAI User**, `az login`, локальная установка и оборудование. Перед запуском примеров задайте `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` и переменные развертывания в среде процесса.

Для облачного вывода используйте конечную точку ресурса `/openai/v1/`. Версия API входит в URL; не добавляйте параметр запроса `api-version` с датой. Для локального вывода скопируйте общедоступную конечную точку `/v1/` и полный идентификатор загруженной модели из CLI.

## Python

В корне репозитория установите зависимости с зафиксированными версиями и настройте возможность импорта общей вспомогательной функции:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

В bash используйте `export PYTHONPATH="$PWD/code"`. Сохраните каждый фрагмент как `sample.py` и выполните `python sample.py` из этого терминала.

### Выполнение базового запроса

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

### Продолжение диалога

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

### Потоковая передача ответа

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

Используйте проверенную [фабрику клиентов TypeScript](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) для аналогичного выбора поставщика и проверки подлинности. В [папке расширения](../../../../code/09.UpdateSamples/Aug/vscode/phiext/) выполните:

```powershell
npm ci
npm run compile-tests
```

Сохраните этот пример JavaScript как `sample.cjs` в указанной папке и выполните `node sample.cjs` в терминале, где вы настроили переменные среды:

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

Фабрика использует пакеты `openai` и `@azure/identity` с зафиксированными версиями. Вне отладчика VS Code она не загружает `.env` автоматически. Инструкции по запуску полноценного участника Copilot Chat см. в [README расширения](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md).

## REST

Для облачного вывода по умолчанию используйте краткосрочный токен Entra. В bash с установленным Azure CLI и после входа выполните:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Для диалога с несколькими сообщениями отправьте сообщения пользователя и помощника, как показано в примере Python. Для потоковой передачи добавьте `"stream": true` в тело JSON и используйте `curl --no-buffer`.

Для явно задаваемого резервного варианта с ключом API замените заголовок bearer на `-H "api-key: $FOUNDRY_API_KEY"`. Не выводите токены и не включайте трассировку командной оболочки. Для локального вывода используйте `FOUNDRY_LOCAL_ENDPOINT` и `FOUNDRY_LOCAL_MODEL` и полностью исключите заголовок проверки подлинности.

## Ответственное использование и справочные материалы

Результат модели может быть неверным. Проверяйте сгенерированное содержимое и настройте фильтры содержимого облачного развертывания в соответствии с вашими требованиями.

- [Актуальные способы перехода на OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Конечная точка, управление версиями, область действия токена и RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Команда Azure CLI для получения токена](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Команды Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->