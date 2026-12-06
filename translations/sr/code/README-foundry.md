# Покрените мигриране Phi примере уз Microsoft Foundry

Ови примери подразумевано користе OpenAI SDK са Microsoft Foundry Models или Microsoft Foundry Local на вашем уређају. Ова колекција примера је раније користила GitHub Models, који је повучен из употребе у јулу 2026.

## Подешавање закључивања у облаку

1. Користите Azure претплату и креирајте ресурс и пројекат у услузи [Microsoft Foundry](https://ai.azure.com). Пратите упутство [Deploy Foundry Models](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) да бисте применили модел за ћаскање. За примере са видом примените и модел који може да обрађује слике.
2. Замолите администратора ресурса да вашој идентификацији додели улогу **Cognitive Services OpenAI User** на ресурсу за OpenAI v1 крајњу тачку, као што је описано у [предусловима за v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). Сам приступ пројекту није довољан за закључивање на нивоу ресурса.
3. Инсталирајте [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) и пријавите се командом `az login`. Изаберите претплату која садржи ваш ресурс командом `az account set --subscription <subscription-id>`.
4. Копирајте крајњу тачку компатибилну са OpenAI из детаља о примени ресурса. Користите `https://<resource>.openai.azure.com/openai/v1/` или `https://<resource>.services.ai.azure.com/openai/v1/`, а не URL пројекта или застарелу крајњу тачку за закључивање.
5. У терминалу из ког ћете покренути сервер свеске или VS Code подесите следеће променљиве. Замените чуваре места именима свог ресурса и примене.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

У bash-у користите `export NAME="value"` за исте променљиве. Помоћне функције користе `DefaultAzureCredential` и добављач токена који се освежава помоћу `https://ai.azure.com/.default`. [v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) садржи своју верзију у URL-у: није потребан датирани параметар упита `api-version`.

Ако ваше окружење захтева кључ, изричито подесите `FOUNDRY_AUTH=api-key` и доставите `FOUNDRY_API_KEY` преко окружења процеса или складишта тајни. Присуство кључа никада аутоматски не замењује Entra ID. Не стављајте кључеве у поставке VS Code-а, свеске, излазне ћелије или систем контроле верзија. [Шаблон окружења](../../../code/.env.sample) садржи само чуваре места; Python чита променљиве процеса, а не датотеке `.env` аутоматски.

## Избор одговарајућег модела

Називи примена су називи које сами бирате, а не ID-ови из каталога. Доступност и типови примене разликују се по регионима; проверите да ли изабрана примена подржава v1 Chat Completions API пре покретања примера.

| Претходни модел | Примена у облаку коју треба подесити | Локални избор |
|---|---|---|
| `Phi-3.5-mini-instruct` | Примена модела `Phi-4-mini-instruct` или подржани еквивалент за текстуално ћаскање | Псеудоним `phi-4-mini` |
| `Phi-3.5-vision-instruct` | Примена модела `Phi-4-multimodal-instruct` или подржани еквивалент који прихвата слике | Изричито конфигурисан модел за вид, као што је `qwen3.5-9b` ако је наведен са подршком за вид |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Примена одговарајућег модела за резоновање | Модел за резоновање из каталога; `phi-4-mini` је само основни instruct модел, а не одговарајућа замена за модел за резоновање |

[Каталог модела Microsoft-а](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) документује могућности Phi модела у погледу улаза. Модели који подржавају само текст не могу да замене моделе за вид. Copilot пример нема алате за позивање функција: `/gen` и `/image` шаљу захтеве за ћаскање, док `/help` наставља да користи VS Code Copilot API за језичке моделе.

> [!IMPORTANT]
> Пре обезбеђивања ресурса за радионицу проверите [распоред повлачења модела из употребе](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community). Према провери обављеној 4. децембра 2026, наведене Phi-4 понуде у облаку треба да буду повучене из употребе 17. јануара 2027. Ова мапирања описују тренутне могућности, а не трајну доступност. Предложена Managed Compute замена није непосредна замена за ову крајњу тачку resource-v1. Изаберите доступну и компатибилну примену у облаку или користите Foundry Local, па поново проверите могућности модела пре радионице.

## Подешавање локалног закључивања

Пратите [референтни водич за Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). У оперативном систему Windows инсталирајте помоћу `winget install Microsoft.FoundryLocal`, а затим поново отворите терминал. На уређају Mac са Apple Silicon чипом користите `brew tap microsoft/foundrylocal`, а затим `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Уместо тога, `foundry run phi-4-mini` преузима и покреће интерактивно ћаскање. Тренутни CLI користи `foundry model load` за закључивање на серверу; команда `foundry model run` не постоји. Копирајте јавни URL API-ја и пуни ID учитаног модела, укључујући суфикс верзије, уместо да проследите псеудоним OpenAI SDK-у.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Крајња тачка мора бити loopback HTTP. Локални захтеви користе лажни SDK кључ и никада не шаљу акредитиве за облак нити нечујно прелазе на облак. За локално закључивање модела није потребна Azure претплата.

За `/image` или свеску за вид, најпре прегледајте `foundry model info qwen3.5-9b`. Ако каталог пријављује подршку за вид и ваш хардвер може да учита модел, покрените `foundry model load qwen3.5-9b` и подесите `FOUNDRY_LOCAL_VISION_MODEL` на његов пуни ID учитаног модела. Без ове променљиве, захтеви за слике не успевају уз грешку у конфигурацији. Phi модел који подржава само текст није замена за разумевање слика.

### Хардвер

Користите подржани уређај са Windows x64/Arm64 или macOS и Apple Silicon чипом. Компатибилна варијанта за CPU не захтева наменски GPU или NPU; погледајте [предуслове за Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

За ову радионицу планирајте **16 GB системске RAM меморије** и довољно слободног простора на диску за изабрани модел и окружење за извршавање. Ово је препорука за пример, а не минимум који је потврдио произвођач. У прегледаном каталогу је наведено да је преузимање Phi-4-mini CPU модела велико око 4.8 GB, а Qwen3.5-9B CUDA модела око 7 GB. За мањи, искључиво текстуални тест основне исправности, варијанта `qwen2.5-0.5b-instruct-generic-cpu:4` заузима око 822 MB и не зависи од управљачких програма за GPU; она није еквивалент Phi моделу нити моделу истог квалитета резоновања. Величина преузимања није исто што и највећа потребна количина RAM или VRAM меморије: дужина контекста, улазне слике и добављач за извршавање додају додатно оптерећење. На званичним страницама није наведена универзална минимална конфигурација по моделу; прегледајте `foundry model info <alias>` и проверите учитавање на циљном хардверу.

Qwen3.5-9B CUDA варијанта се учитала на машини за валидацију, али закључивање није успело због грешке cuDNN Flash Attention. Мања алтернатива `qwen3.5-0.8b-generic-cpu:3`, величине приближно 1 GB, вратила је текст, али је пријавила да није достављена слика, и са уграђеним подацима слике и са захтевом за URL слике из екстензије. Ниједан од та два пута за обраду вида није успео у инсталираном окружењу за извршавање Foundry Local. Користите проверену примену у облаку која подржава слике за упутство о виду док не проверите локално разумевање слика у циљном окружењу за извршавање. Успешно учитавање модела или одговор HTTP 200 не доказују да модел разуме слике.

## Покретање Python свески

У корену репозиторијума креирајте виртуелно окружење са Python 3.12 или новијом верзијом, а затим инсталирајте закључане зависности за закључивање:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

У macOS-у или Linux-у активирајте окружење помоћу `source .venv/bin/activate`. Подесите променљиве добављача пре покретања сервера свеске. Отворите свеску из ове радне копије и изаберите језгро овог окружења. Свака мигрирана свеска проналази [foundry_client.py](../../../code/foundry_client.py) на основу тренутног радног директоријума, који мора бити унутар радне копије. Покрећите ћелије редом. Додатни закључани пакети се инсталирају у ћелији за подешавање свеске када је то потребно.

Прегледајте генерисани код пре извршавања, посебно ћелију `exec` у демонстрацији вида. Она није у изолованом окружењу.

Да бисте покренули офлајн провере фабрике и RAG регресије из корена репозиторијума:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Ове провере користе подметнуте објекте за закључивање у облаку и претрагу. Оне не замењују упутство за активну примену или индекс.

## Codespaces и континуирана интеграција

Devcontainer репозиторијума обезбеђује Python, али не и све алате за развој екстензија. За TypeScript пример најпре инсталирајте Node.js 22 LTS и Azure CLI у развојном окружењу. Пријавите се командом `az login` унутар Codespaces-а и конфигуришите исте променљиве за крајњу тачку и примену које не садрже тајне. Закључивање у облаку се наплаћује у Azure-у; Codespaces не обезбеђује бесплатно закључивање модела.

Foundry Local ради на машини на којој је смештена екстензија или језгро свеске, а не на рачунару који користите за прегледач. Немојте усмеравати `localhost` из Codespaces-а ка моделу који ради на вашем лаптопу. За обраду на уређају користите подржани локални оперативни систем.

Ниједан пример не захтева тајну модела. За ненадгледане тестове у облаку користите федеративни идентитет радног оптерећења са одговарајућим RBAC-ом и конфигурацијом окружења; немојте уводити лични приступни токен. Држите офлајн тестове одвојено од опционалних тестова уживо који се наплаћују.

## Званичне API референце

| Ставка | Проверена референца |
|---|---|
| Миграција OpenAI SDK-а, Python и JavaScript пакети | [Водич за миграцију](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Крајња тачка, верзионисање, опсег токена и RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Називи Phi примена и коришћење resource-v1 | [Примена модела помоћу Azure CLI-а или Bicep-а](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Тренутни животни циклус понуда у облаку | [Распоред повлачења модела из употребе](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` и JavaScript клијент | [Подржани језици](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| Инсталирање `foundry`, учитавање модела, ID-ови и локални API | [Референтни водич за CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Фабрика Python клијента и циљане провере | [Имплементација](../../../code/foundry_client.py), [тестови](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->