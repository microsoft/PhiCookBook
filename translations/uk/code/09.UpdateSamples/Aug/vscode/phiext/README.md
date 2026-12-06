# Асистент програмування Phi для Visual Studio Code

Створіть учасника Copilot Chat, який генерує код із тексту або зображення діаграми. Microsoft Foundry Models є постачальником за замовчуванням; Microsoft Foundry Local — необов’язковим постачальником для роботи на пристрої.

Раніше в цьому прикладі використовувався GitHub Models, роботу якого було припинено в липні 2026 року.

## Необхідні умови

Установіть Node.js 22 LTS, npm і Visual Studio Code 1.102 або новішої версії з доступом до GitHub Copilot Chat. Зафіксовані версії SDK вимагають Node.js 22, зокрема у вузлі розширення. Команда `/help` використовує модель Copilot; команди `/gen` і `/image` використовують вибраного постачальника Foundry.

Для хмарного інференсу потрібні підписка Azure, ресурс і проєкт Foundry, сумісні розгортання текстової моделі та моделі з підтримкою зору, Azure CLI і доступ **Cognitive Services OpenAI User** до ресурсу. Див. [загальні інструкції з налаштування Foundry](../../../../../../../code/README-foundry.md) щодо розгортання, RBAC, автентифікації Entra ID, зіставлення моделей, локального встановлення, обладнання та Codespaces.

## Налаштування та запуск

1. У терміналі відкрийте цю папку з локальної копії репозиторію:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. У файлі `.env` вкажіть кінцеву точку ресурсу й назви розгортань. Залиште `MODEL_PROVIDER=foundry` і `FOUNDRY_AUTH=entra`. Увійдіть за допомогою `az login` у цьому середовищі. Налагоджувач читає `.env`; ключі не зберігаються в налаштуваннях VS Code. Кінцева точка v1 не потребує параметра версії API з датою.
3. Відкрийте цю папку у VS Code. Виконайте `npm run compile`, а потім натисніть **F5**, щоб запустити Extension Development Host.
4. У новому вікні відкрийте Copilot Chat і спробуйте `@phicoding /help`, `@phicoding /gen Write a Python sorting function` і `@phicoding /image https://YOUR-HOST/chart.png`. Використовуйте доступну URL-адресу PNG або JPG із прикладом даних, що не є конфіденційними.

Лише якщо потрібна автентифікація за ключем, явно встановіть `FOUNDRY_AUTH=api-key` і `FOUNDRY_API_KEY` в ігнорованому файлі `.env`. Ніколи не додавайте цей файл до комітів.

## Використання Foundry Local

Установіть CLI і перегляньте каталог, як описано в [інструкціях з локального налаштування](../../../../../../../code/README-foundry.md#set-up-local-inference). Виконайте `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` і `foundry model list --loaded --verbose`. Оновіть `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Замініть `PORT` та ідентифікатор моделі значеннями з виводу CLI, а потім перезапустіть Extension Development Host. Phi-4-mini працює лише з текстом. Для `/image` завантажте модель, підтримка зору якою підтверджується виводом `foundry model info`, наприклад `qwen3.5-9b`, де вона доступна, і задайте `FOUNDRY_LOCAL_VISION_MODEL` як її повний ідентифікатор завантаженої моделі. Без цього команда повідомить про відсутню конфігурацію замість надсилання зображень текстовій моделі або в хмару.

## Перевірка прикладу

```powershell
npm run test:unit
npm run lint
npm run package
```

Модульні тести перевіряють фабрику та всі три обробники команд за допомогою імітованої локальної кінцевої точки HTTP та імітованого API VS Code. Вони не підтверджують фактичний інференс моделі або реальний сеанс Copilot. Виконайте всі три наведені вище команди вручну зі своїми розгортаннями та локальними моделями, щоб перевірити згенерований результат. `/gen` і `/image` повертають код; вони не виконують згенеровані функції.

[ПОТРІБЕН ЗНІМОК ЕКРАНА: конфігурація Foundry з автентифікацією Entra і результат /gen.]

[ПОТРІБЕН ЗНІМОК ЕКРАНА: конфігурація моделі Foundry Local з підтримкою зору і результат /image.]

## Реалізація та довідкові матеріали

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) зберігає команди й промпти. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) централізує вибір постачальника, облікові дані та назви моделей. Старі налаштування токенів видалено.

Див. [посібник із переходу на OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [довідник з автентифікації v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [довідник Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) та [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->