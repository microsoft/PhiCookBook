## Модели GitHub (устаревшие) - Быстрый старт Phi с OpenAI SDK

> [!IMPORTANT]
> **Модели GitHub были устаревшими с 30 июля 2026 года** ([журнал изменений GitHub](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)). Песочница, каталог моделей и API для инференса больше не доступны, поэтому старые конечные точки `https://models.inference.ai.azure.com` и `https://models.github.ai/inference` больше не работают. Бета-версия SDK Azure AI Inference (`azure-ai-inference`), которая использовалась в ранних версиях этой страницы, также была [устаревшей с 26 августа 2026 года](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> Примеры ниже теперь используют [OpenAI SDK](https://github.com/openai/openai-python) с конечной точкой, совместимой с OpenAI. Вы можете использовать:
> - **Microsoft Foundry** (облачный сервис, требует подписку Azure): разверните модель Phi и используйте `https://<resource>.openai.azure.com/openai/v1/`. См. [Начало работы с Microsoft Foundry](./AzureAIFoundry_QuickStart.md) и [Миграция с Azure AI Inference SDK на OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
> - **Foundry Local** (работает на вашем устройстве, подписка Azure не нужна): см. [Phi в Foundry Local](../01.Introduction/02/07.FoundryLocal.md).

## Настройка

Примеры считывают три переменные окружения:

| Переменная | Microsoft Foundry | Foundry Local |
| --- | --- | --- |
| `OPENAI_BASE_URL` | `https://<resource>.openai.azure.com/openai/v1/` | `http://localhost:<port>/v1` (получите порт из `foundry server status`) |
| `OPENAI_API_KEY` | Ключ API вашего ресурса Foundry | Любое непустое значение, например `none` |
| `MODEL` | Имя вашего развертывания, например развертывание `Phi-4-mini-instruct` | Идентификатор модели, показанный `foundry model list --loaded --verbose`, после запуска модели, такой как `foundry run phi-4-mini` |

Если вы используете bash:
```
export OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
export OPENAI_API_KEY="<your-api-key>"
export MODEL="<your-phi-deployment-name>"
```
Если вы используете PowerShell:

```
$Env:OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
$Env:OPENAI_API_KEY="<your-api-key>"
$Env:MODEL="<your-phi-deployment-name>"
```

Если вы используете командную строку Windows:

```
set OPENAI_BASE_URL=https://<resource>.openai.azure.com/openai/v1/
set OPENAI_API_KEY=<your-api-key>
set MODEL=<your-phi-deployment-name>
```

Чтобы использовать Microsoft Entra ID вместо ключа API с Microsoft Foundry, см. [руководство по миграции](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).

## Пример на Python

### Установка зависимостей
Установите OpenAI SDK с помощью pip:

```
pip install openai
```
### Запуск базового примера кода

Этот пример демонстрирует базовый вызов API для чат-комплита. Вызов синхронный.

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

### Запуск многошагового диалога

Этот пример демонстрирует многошаговый диалог с API чат-комплита. При использовании модели для чат-приложения вам нужно управлять историей разговора и отправлять модели последние сообщения.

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

### Потоковая передача вывода

Для улучшения пользовательского опыта вы захотите потоково передавать ответ модели, чтобы первый токен появился как можно раньше и избежать длительного ожидания ответа.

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

### Установка зависимостей

Установите Node.js, затем откройте терминал в вашей папке и выполните:

```
npm install openai
```

Для каждого сниппета ниже скопируйте содержимое в файл sample.mjs и запустите node sample.mjs.

### Запуск базового примера кода

Этот пример демонстрирует базовый вызов API для чат-комплита.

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

### Запуск многошагового диалога

Этот пример демонстрирует многошаговый диалог с API чат-комплита. При использовании модели для чат-приложения вам нужно управлять историей разговора и отправлять модели последние сообщения.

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

### Потоковая передача вывода
Для улучшения пользовательского опыта вы захотите потоково передавать ответ модели, чтобы первый токен появился как можно раньше и избежать длительного ожидания ответа.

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

### Запуск базового примера кода

Вставьте следующее в bash терминал. Microsoft Foundry считывает ключ из заголовка `api-key`; Foundry Local игнорирует его.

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
### Запуск многошагового диалога

Вызовите API чат-комплита и передайте историю чата:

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
### Потоковая передача вывода

Это пример вызова конечной точки с потоковой передачей ответа.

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

### Отказ от ответственности

Помните, что при взаимодействии с моделью вы экспериментируете с ИИ, поэтому возможны ошибки в контенте.

Если вы используете Microsoft Foundry, настройте фильтры контента вашего развертывания в соответствии с вашими требованиями.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->