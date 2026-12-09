# Помощник за кодиране Phi за Visual Studio Code

Създайте Copilot Chat участник, който генерира код от текст или изображение на диаграма. Microsoft Foundry Models е по подразбиране; Microsoft Foundry Local е опционален доставчик на устройството.

Този пример преди това използваше GitHub Models, която беше прекратена през юли 2026.

## Предварителни изисквания

Инсталирайте Node.js 22 LTS, npm и Visual Studio Code 1.102 или по-нова версия с достъп до GitHub Copilot Chat. Закованите SDK изискват Node.js 22, включително в хоста на разширението. Командата `/help` използва модел Copilot; командите `/gen` и `/image` използват избрания от вас доставчик Foundry.

За облачно изчисление е необходим абонамент за Azure, ресурс и проект Foundry, съвместими внедрявания на модели за текст и визия, Azure CLI и достъп **Cognitive Services OpenAI User** на ресурса. Следвайте [споделената настройка на Foundry](../../../../README-foundry.md) за внедряване, RBAC, удостоверяване Entra ID, съпоставки на модели, локална инсталация, хардуер и инструкции за Codespaces.

## Конфигуриране и стартиране

1. В терминал отворете тази папка от вашата локална версия:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Редактирайте `.env` с крайна точка на ресурса и имена на внедрявания. Запазете `MODEL_PROVIDER=foundry` и `FOUNDRY_AUTH=entra`. Впишете се с `az login` в тази среда. Отстраняващият грешки чете `.env`; ключовете не се съхраняват в настройките на VS Code. Крайната точка v1 не изисква зададена версия на API с дата.
3. Отворете тази папка в VS Code. Стартирайте `npm run compile`, след това натиснете **F5**, за да стартирате Extension Development Host.
4. В новия прозорец отворете Copilot Chat и изпробвайте `@phicoding /help`, `@phicoding /gen Write a Python sorting function` и `@phicoding /image https://YOUR-HOST/chart.png`. Използвайте достъпен PNG или JPG URL с неповърхностни примерни данни.

За автентикация с ключ само когато е необходима, изрично задайте `FOUNDRY_AUTH=api-key` и `FOUNDRY_API_KEY` в пренебрегвания от вас `.env`. Никога не качвайте файла в хранилището.

## Използване на Foundry Local

Инсталирайте CLI и проучете каталога според [локалната настройка](../../../../README-foundry.md#настройте-местна-обработка). Стартирайте `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` и `foundry model list --loaded --verbose`. Актуализирайте `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Заменете `PORT` и ID на модела с изхода от CLI, след което рестартирайте Extension Development Host. Phi-4-mini е само за текст. За `/image`, заредете модел, чийто изход `foundry model info` потвърждава поддръжка на визия, например `qwen3.5-9b` където е наличен, и задайте `FOUNDRY_LOCAL_VISION_MODEL` на пълния му зареден ID. Без него командата докладва липсваща конфигурация, вместо да изпраща изображения към текстов модел или облака.

## Проверка на примерния код

```powershell
npm run test:unit
npm run lint
npm run package
```

Юнит тестовете тестват фабриката и всички три обработващи команди с мок локален HTTP крайна точка и мок VS Code API. Те не доказват реално моделиране или реална Copilot сесия. Стартирайте ръчно трите команди срещу вашите внедрявания и локални модели, за да проверите генерирания изход. `/gen` и `/image` връщат код; не изпълняват генерираните функции.

[НУЖЕН Е ЕКРАННА СНИМКА: Конфигурация Foundry с удостоверяване чрез Entra и изходът на /gen.]

[НУЖЕН Е ЕКРАННА СНИМКА: Конфигурация на модел за визия Foundry Local и изходът на /image.]

## Изпълнение и препратки

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) запазва командите и подканите. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) централно управлява избора на доставчик, удостоверяване и имена на модели. Старите настройки за токени са премахнати.

Вижте [ръководството за миграция на OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [референция за удостоверяване v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [референция на Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) и [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->