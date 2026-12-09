# Phi асистент за програмирање за Visual Studio Code

Направите учесника за Copilot Chat који генерише код на основу текста или слике графикона. Microsoft Foundry Models је подразумевани добављач; Microsoft Foundry Local је опциони добављач који ради на уређају.

Овај пример је раније користио GitHub Models, који је повучен из употребе у јулу 2026.

## Предуслови

Инсталирајте Node.js 22 LTS, npm и Visual Studio Code 1.102 или новију верзију са приступом GitHub Copilot Chat-у. За закачене SDK-ове потребан је Node.js 22, укључујући и у хосту екстензије. Команда `/help` користи Copilot модел; команде `/gen` и `/image` користе изабраног добављача Foundry услуге.

За закључивање у облаку потребни су Azure претплата, Foundry ресурс и пројекат, компатибилне имплементације текстуалног и визуелног модела, Azure CLI и приступ **Cognitive Services OpenAI User** на ресурсу. Пратите [заједничка упутства за подешавање Foundry-ја](../../../../README-foundry.md) за упутства о имплементацији, RBAC-у, потврди идентитета помоћу Entra ID-а, мапирању модела, локалној инсталацији, хардверу и Codespaces-у.

## Конфигурисање и покретање

1. У терминалу отворите ову фасциклу из свог локалног спремишта:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Уредите `.env` тако да садржи крајњу тачку ресурса и називе имплементација. Задржите `MODEL_PROVIDER=foundry` и `FOUNDRY_AUTH=entra`. Пријавите се помоћу `az login` у овом окружењу. Дебагер чита `.env`; кључеви се не чувају у подешавањима VS Code-а. За крајњу тачку v1 није потребно подешавање API верзије са датумом.
3. Отворите ову фасциклу у VS Code-у. Покрените `npm run compile`, а затим притисните **F5** да бисте покренули Extension Development Host.
4. У новом прозору отворите Copilot Chat и испробајте `@phicoding /help`, `@phicoding /gen Write a Python sorting function` и `@phicoding /image https://YOUR-HOST/chart.png`. Користите доступан URL PNG или JPG слике који садржи узорке података који нису осетљиви.

Ако је за потврду идентитета кључем изричито потребна, подесите `FOUNDRY_AUTH=api-key` и `FOUNDRY_API_KEY` у занемареној датотеци `.env`. Никада не урезујте ту датотеку у спремиште.

## Коришћење Foundry Local-а

Инсталирајте CLI и прегледајте каталог као што је описано у [упутствима за локално подешавање](../../../../README-foundry.md#set-up-local-inference). Покрените `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` и `foundry model list --loaded --verbose`. Ажурирајте `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Замените `PORT` и ID модела излазом CLI-ја, а затим поново покрените Extension Development Host. Phi-4-mini подржава само текст. За `/image` учитајте модел чији излаз `foundry model info` потврђује подршку за вид, на пример `qwen3.5-9b` ако је доступан, и подесите `FOUNDRY_LOCAL_VISION_MODEL` на његов пун учитани ID. Без тога, команда пријављује недостатак конфигурације уместо да шаље слике текстуалном моделу или у облак.

## Провера примера

```powershell
npm run test:unit
npm run lint
npm run package
```

Јединични тестови проверавају фабрику и сва три руковаоца командама помоћу лажне локалне HTTP крајње тачке и лажног VS Code API-ја. Они не доказују стварно закључивање модела нити стварну Copilot сесију. Ручно покрените све три горенаведене команде са својим имплементацијама и локалним моделима да бисте проверили генерисани излаз. `/gen` и `/image` враћају код; не извршавају генерисане функције.

[ПОТРЕБАН СНИМАК ЕКРАНА: Конфигурација Foundry-ја потврђена преко Entra-е и излаз команде /gen.]

[ПОТРЕБАН СНИМАК ЕКРАНА: Конфигурација модела за вид Foundry Local-а и излаз команде /image.]

## Имплементација и референце

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) задржава команде и упите. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) обједињује избор добављача, акредитиве и називе модела. Стара подешавања токена су уклоњена.

Погледајте [водич за миграцију OpenAI SDK-а](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [референцу за потврду идентитета v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [референцу за CLI Foundry Local-а](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) и [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->