# Помощник по программированию Phi для Visual Studio Code

Создайте участника Copilot Chat, который генерирует код по тексту или изображению диаграммы. По умолчанию используется поставщик Microsoft Foundry Models; Microsoft Foundry Local — необязательный поставщик для работы на устройстве.

Ранее в этом примере использовался GitHub Models, который был выведен из эксплуатации в июле 2026 года.

## Предварительные требования

Установите Node.js 22 LTS, npm и Visual Studio Code версии 1.102 или более поздней с доступом к GitHub Copilot Chat. Для зафиксированных версий SDK требуется Node.js 22, в том числе в узле расширения. Команда `/help` использует модель Copilot; команды `/gen` и `/image` используют выбранного поставщика Foundry.

Для облачного вывода вам потребуются подписка Azure, ресурс и проект Foundry, развертывания совместимых текстовой и визуальной моделей, Azure CLI и доступ **Cognitive Services OpenAI User** к ресурсу. Инструкции по развертыванию, RBAC, проверке подлинности через Entra ID, сопоставлению моделей, локальной установке, оборудованию и Codespaces приведены в разделе [общей настройки Foundry](../../../../README-foundry.md).

## Настройка и запуск

1. В терминале откройте эту папку из локальной копии репозитория:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Измените `.env`, указав конечную точку ресурса и имена развертываний. Сохраните `MODEL_PROVIDER=foundry` и `FOUNDRY_AUTH=entra`. Войдите в этой среде с помощью `az login`. Отладчик считывает `.env`; ключи не хранятся в настройках VS Code. Для конечной точки v1 не требуется задавать версию API с датой.
3. Откройте эту папку в VS Code. Выполните `npm run compile`, затем нажмите **F5**, чтобы запустить Extension Development Host.
4. В новом окне откройте Copilot Chat и попробуйте команды `@phicoding /help`, `@phicoding /gen Write a Python sorting function` и `@phicoding /image https://YOUR-HOST/chart.png`. Используйте доступный URL изображения PNG или JPG с примером данных, не содержащих конфиденциальной информации.

Только если требуется проверка подлинности по ключу, явно задайте `FOUNDRY_AUTH=api-key` и `FOUNDRY_API_KEY` в игнорируемом файле `.env`. Никогда не добавляйте этот файл в коммит.

## Использование Foundry Local

Установите CLI и изучите каталог, как описано в разделе [локальной настройки](../../../../README-foundry.md#set-up-local-inference). Выполните `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` и `foundry model list --loaded --verbose`. Обновите `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Замените `PORT` и идентификатор модели значениями из вывода CLI, затем перезапустите Extension Development Host. Phi-4-mini работает только с текстом. Для `/image` загрузите модель, для которой вывод `foundry model info` подтверждает поддержку изображений, например `qwen3.5-9b`, если она доступна, и задайте для `FOUNDRY_LOCAL_VISION_MODEL` ее полный идентификатор после загрузки. Без него команда сообщит об отсутствии конфигурации и не будет отправлять изображения текстовой модели или в облако.

## Проверка примера

```powershell
npm run test:unit
npm run lint
npm run package
```

Модульные тесты проверяют фабрику и обработчики всех трех команд с помощью имитации локальной конечной точки HTTP и API VS Code. Они не подтверждают работу реального вывода модели или реального сеанса Copilot. Вручную выполните все три команды выше с вашими развертываниями и локальными моделями, чтобы проверить сгенерированный результат. Команды `/gen` и `/image` возвращают код, но не выполняют сгенерированные функции.

[ТРЕБУЕТСЯ СНИМОК ЭКРАНА: конфигурация Foundry с проверкой подлинности через Entra и вывод /gen.]

[ТРЕБУЕТСЯ СНИМОК ЭКРАНА: конфигурация визуальной модели Foundry Local и вывод /image.]

## Реализация и справочные материалы

В [extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) по-прежнему находятся команды и промпты. В [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) централизованы выбор поставщика, учетные данные и имена моделей. Старые настройки токенов удалены.

См. [руководство по переходу на OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [справочник по проверке подлинности v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [справочник по Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) и [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**: Перевод подготовлен с помощью ИИ. При расхождениях обращайтесь к оригиналу на английском языке.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->