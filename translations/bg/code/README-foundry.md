# Изпълнете мигрираните Phi примери с Microsoft Foundry

Тези примери използват по подразбиране OpenAI SDK с Microsoft Foundry Models или Microsoft Foundry Local на вашето устройство. Този набор от примери преди това използваше GitHub Models, който беше прекратен през юли 2026 г.

## Настройте облачна обработка

1. Използвайте абонамент за Azure и създайте ресурс и проект в [Microsoft Foundry](https://ai.azure.com). Следвайте [Разгръщане на Foundry модели](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models), за да разположите чат модел. Разположете и модел с възможности за изображения за примерите за визия.
2. Помолете администратора на ресурса да предостави на вашата самоличност **Cognitive Services OpenAI User** на ресурса за OpenAI v1 крайна точка, както е описано в [предварителните изисквания за v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). Достъпът само до проекта не е достатъчен за изчисления на ниво ресурс.
3. Инсталирайте [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) и влезте с `az login`. Изберете абонамента, съдържащ вашия ресурс, с `az account set --subscription <subscription-id>`.
4. Копирайте OpenAI-съвместимата крайна точка на ресурса от неговите подробности за разгръщане. Използвайте `https://<resource>.openai.azure.com/openai/v1/` или `https://<resource>.services.ai.azure.com/openai/v1/`, а не URL на проект или остаряла крайна точка за изчисления.
5. В терминала, който ще стартира вашия сървър за ноутбук или VS Code, задайте следните променливи. Заменете заместителите с имената на вашия ресурс и разгръщане.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

В bash използвайте `export NAME="value"` за същите променливи. Помощните са базирани на `DefaultAzureCredential` и доставчик на обновяващ се токен с `https://ai.azure.com/.default`. [v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) включва своята версия в URL: не е необходим параметър за дата `api-version`.

Ако вашата среда изисква ключ, изрично задайте `FOUNDRY_AUTH=api-key` и подайте `FOUNDRY_API_KEY` чрез системните променливи или хранилище за тайни. Наличен ключ никога не презаписва автоматично Entra ID. Не поставяйте ключове в настройките на VS Code, ноутбуците, клетките за изход или системата за версии. [шаблонът за среда](../../../code/.env.sample) съдържа само заместители; Python чете системните променливи, а не автоматично `.env` файлове.

## Изберете еквивалентен модел

Имената на разгръщанията са избрани от вас, а не каталожни идентификатори. Наличността и видът на разгръщания варират според региона; проверете дали избраното разгръщане поддържа v1 Chat Completions API преди стартиране на пример.

| Предишен модел | Облачно разгръщане за конфигуриране | Местен избор |
|---|---|---|
| `Phi-3.5-mini-instruct` | Разгръщане на `Phi-4-mini-instruct` или еквивалентен чат модел с поддържан текст | Псевдоним на `phi-4-mini` |
| `Phi-3.5-vision-instruct` | Разгръщане на `Phi-4-multimodal-instruct` или еквивалентен с вход за изображения | Явно конфигуриран модел за визия, като например `qwen3.5-9b`, ако е посочен с поддръжка за визия |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Разгръщане на съответния модел за разсъждение | Каталожен модел за разсъждение; `phi-4-mini` е само основен instruct модел, не заместващ модел за разсъждение |

[Каталогът с модели на Microsoft](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) документира възможностите за входа на Phi. Моделите само с текст не могат да заменят модели за визия. Примерът Copilot няма инструменти за извикване на функции: `/gen` и `/image` изпращат чат заявки, докато `/help` продължава да използва API на езиковия модел на Copilot в VS Code.

> [!IMPORTANT]
> Проверете [графика за прекратяване на модели](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) преди да подготвите работилница. Към 4 декември 2026 г. изброените облачни оферти Phi-4 са планирани да се прекратят на 17 януари 2027 г. Тези съпоставки описват текущи възможности, не безкрайна наличност. Предложената замяна Managed Compute не е директна замяна за ресурсната v1 крайна точка на тази фабрика. Изберете налично, съвместимо облачно разгръщане или използвайте Foundry Local и валидирайте възможностите на модела преди работилницата.

## Настройте местна обработка

Следвайте [препратката за Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). В Windows инсталирайте с `winget install Microsoft.FoundryLocal` и след това отворете отново терминала. В macOS Apple Silicon използвайте `brew tap microsoft/foundrylocal` и след това `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Като алтернатива, `foundry run phi-4-mini` изтегля и стартира интерактивен чат. Текущият CLI използва `foundry model load` за сървърни изчисления; няма команда `foundry model run`. Копирайте публичния API URL и пълното заредено ID на модела, включително всякакви суфикси за версия, вместо да предавате псевдонима на OpenAI SDK.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Крайната точка трябва да е HTTP loopback. Местните заявки използват фиктивен SDK ключ и никога не изпращат облачни идентификационни данни или не превключват безшумно към облака. Не е необходим абонамент за Azure за местна обработка на модели.

За `/image` или ноутбук за визия първо проверете `foundry model info qwen3.5-9b`. Ако каталогът отчита поддръжка за визия и хардуерът ви може да го зареди, стартирайте `foundry model load qwen3.5-9b` и задайте `FOUNDRY_LOCAL_VISION_MODEL` на пълното му заредено ID. Без тази променлива заявките за изображения се провалят с грешка в конфигурацията. Моделът Phi само с текст не замества разбирането на изображения.

### Хардуер

Използвайте поддържано устройство с Windows x64/Arm64 или macOS Apple Silicon. Съвместима CPU версия не изисква специален GPU или NPU; вижте [предварителните изисквания за Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

За тази работилница планирайте **16 GB системна RAM** и достатъчно свободно дисково пространство за избрания модел и време за изпълнение. Това е препоръка за пример, не минимално изискване, сертифицирано от производителя. Преглежданият каталог изброява Phi-4-mini CPU изтегляне от около 4.8 GB и Qwen3.5-9B CUDA изтегляне от около 7 GB. За по-малък тест само с текст версията `qwen2.5-0.5b-instruct-generic-cpu:4` е около 822 MB и избягва зависимости от GPU драйвери; тя не е еквивалент на Phi или модел с качество на разсъждение. Размерът за изтегляне не е пиковата RAM или VRAM: дължината на контекста, входовете за изображения и доставчикът на изпълнение добавят допълнителна натовареност. Официалните страници не определят универсален минимален изискван капацитет на модел; проверете `foundry model info <alias>` и валидирайте зареждането на целевия хардуер.

Вариантът Qwen3.5-9B CUDA беше зареден на валидираната машина, но изчисленията се провалиха с грешка cuDNN Flash Attention. По-малка алтернатива от около 1 GB `qwen3.5-0.8b-generic-cpu:3` върна текст, но посочи, че не е подадено изображение, въпреки вградените данни за изображение в текста и заявката за URL на изображение от разширението. Нито един от двата пътя за визия не мина през инсталираното време за изпълнение Foundry Local. Използвайте проверено облачно разгръщане с възможности за изображения за визията, докато не валидирате местното разбиране на изображения на целевото време за изпълнение. Успешното зареждане на модел или HTTP 200 отговор не е доказателство за разбиране на изображенията.

## Стартирайте Python ноутбуците

От корена на хранилището създайте виртуална среда с Python 3.12 или по-нова, след което инсталирайте фиксираните зависимости за изчисление:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

В macOS или Linux активирайте с `source .venv/bin/activate`. Задайте променливите за доставчика преди да стартирате сървъра за ноутбуци. Отворете ноутбука от това изтегляне и изберете ядрото на тази среда. Всеки мигриран ноутбук намира [foundry_client.py](../../../code/foundry_client.py) в текущата си работна директория, която трябва да е в рамките на това изтегляне. Стартирайте клетките по ред. Допълнителни фиксирани пакети се инсталират чрез настройващата клетка на ноутбука, когато е необходимо.

Преглеждайте генерирания код преди изпълнение, особено `exec` клетката за демонстрация на визия. Тя не е изолирана в защитена среда.

За да стартирате офлайн фабриката и RAG регресионните проверки от корена на хранилището:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Тези проверки използват макети за облачна обработка и търсене. Те не заместват разглеждане на живо разгръщане или индекс.

## Codespaces и непрекъсната интеграция

Devcontainer на хранилището предоставя Python, но не всички инструменти за разработка на разширения. За TypeScript примера първо инсталирайте Node.js 22 LTS и Azure CLI в средата за разработка. Влезте с `az login` в Codespaces и конфигурирайте същите, несекретни променливи за крайна точка и разгръщане. Облачната обработка носи такси за Azure; Codespaces не предлага безплатна обработка на модели.

Foundry Local работи на машината, на която хоства разширението или ядрото на ноутбука, а не на компютъра на вашия браузър. Не задавайте `localhost` на Codespace към модел, който се изпълнява на вашия лаптоп. Използвайте поддържана локална ОС за пътя на устройството.

Нито един примерен работен процес не изисква таен ключ за модел. За неприсъствени облачни тестове използвайте федеративна самоличност на работно натоварване с подходящ RBAC и конфигурация на средата; не въвеждайте личен достъп токен. Дръжте офлайн тестовете отделно от опционалните платени живи тестове.

## Официални препратки към API

| Елемент | Проверена препратка |
|---|---|
| Миграция към OpenAI SDK, пакети за Python и JavaScript | [Ръководство за миграция](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Крайна точка, версии, обхват на токен и RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Имена на разгръщания Phi и потребление на ресурс-v1 | [Разгръщане на модели чрез Azure CLI или Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Текущ жизнен цикъл на облачните оферти | [График за прекратяване на модели](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` и JavaScript клиент | [Поддържани езици](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| Инсталиране на `foundry`, зареждане на модели, ID и локално API | [Препратка за CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Фабрика за Python клиент и фокусирани проверки | [Имплементация](../../../code/foundry_client.py), [тестове](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->