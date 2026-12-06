# Endesha sampuli za Phi zilizohamishwa na Microsoft Foundry

Sampuli hizi hutumia SDK ya OpenAI na Microsoft Foundry Models kwa chaguo-msingi, au Microsoft Foundry Local kwenye kifaa chako. Mkusanyiko huu wa sampuli awali ulitumia GitHub Models, ambayo ilisitishwa Julai 2026.

## Anzisha utambuzi wa wingu

1. Tumia usajili wa Azure na unda rasilimali na mradi ndani ya [Microsoft Foundry](https://ai.azure.com). Fuata [Toa Modeli za Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) kuweka mfano wa mazungumzo. Pia toa mfano unaoweza kutumia picha kwa mifano ya kuona.
2. Muombe msimamizi wa rasilimali yako akupe utambulisho wako **Cognitive Services OpenAI User** kwenye rasilimali kwa ajili ya kiunganishi cha OpenAI v1, kama ilivyoelezwa katika [mahitaji ya v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). Ufikiaji wa mradi pekee haukutoshi kwa utambuzi wa kiwango cha rasilimali.
3. Sakinisha [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) na ingia kwa kutumia `az login`. Chagua usajili unaohusisha rasilimali yako kwa kutumia `az account set --subscription <subscription-id>`.
4. Nakili kiunganishi cha OpenAI kinachoendana na rasilimali kutoka maelezo ya utoaji wake. Tumia `https://<resource>.openai.azure.com/openai/v1/` au `https://<resource>.services.ai.azure.com/openai/v1/`, si URL ya mradi au kiunganishi cha zamani cha utambuzi.
5. Katika terminal itakayozindua seva yako ya daftari au VS Code, weka vigezo vifuatavyo. Badilisha viashiria na majina ya rasilimali na utoaji wako.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

Katika bash, tumia `export NAME="value"` kwa vigezo sawa. Wasaidizi hutumia `DefaultAzureCredential` na mtoaji wa tokeni ya kuhuisha kwa `https://ai.azure.com/.default`. [API ya v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) inaweka toleo lake ndani ya URL: hakuna kesi ya kuleta kipengele cha kuuliza `api-version` yenye tarehe inahitajika.

Ikiwa mazingira yako yanahitaji ufunguo, weka `FOUNDRY_AUTH=api-key` wazi na toa `FOUNDRY_API_KEY` kupitia mazingira ya mchakato au hifadhi ya siri. Ufunguo uliopo hauzidi bileti la Entra ID moja kwa moja. Usihifadhi funguo katika mipangilio ya VS Code, daftari, seli za utokezi au udhibiti wa chanzo. [kiolezo cha mazingira](../../../code/.env.sample) kina viashiria tu; Python husoma vigezo vya mchakato, si faili za `.env` moja kwa moja.

## Chagua mfano wa sawa

Majina ya utoaji ni majina unayochagua, sio vitambulisho vya orodha. Upatikanaji na aina za utoaji hutofautiana kanda kwa kanda; hakikisha utoaji uliyochagua unaonyesha API ya v1 Chat Completions kabla ya kuendesha sampuli.

| Mfano uliopita | Utoaji wa wingu wa kusanidi | Chaguo la kwenye kifaa |
|---|---|---|
| `Phi-3.5-mini-instruct` | Utoaji wa `Phi-4-mini-instruct`, au sawa la mazungumzo ya maandishi linaloungwa mkono | Jina la uongo la `phi-4-mini` |
| `Phi-3.5-vision-instruct` | Utoaji wa `Phi-4-multimodal-instruct`, au mfano unaoingiza picha unaoungwa mkono | Mfano wa kuona uliosanidiwa wazi, kama `qwen3.5-9b` ikiwa umeorodheshwa na msaada wa kuona |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Utoaji wa mfano wa mantiki unaolingana | Mfano wa mantiki wa orodha; `phi-4-mini` ni msingi tu wa maelekezo, si mbadala wa mantiki |

[Orodha rasmi ya Microsoft](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) ina karatasi za uwezo wa kuingiza Phi. Miundo ya maandishi pekee haiwezi kubadilisha miundo ya kuona. Sampuli ya Copilot haina zana za kuitisha kazi: `/gen` na `/image` hutuma maombi ya mazungumzo, wakati `/help` bado hutumia API ya mfano wa lugha ya Copilot ya VS Code.

> [!IMPORTANT]
> Kabla ya kutayarisha warsha, angalia [ratiba ya kusitishwa kwa modeli](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community). Taarifa zilizokaguliwa tarehe 4 Desemba 2026 zinaonyesha kuwa huduma za wingu za Phi-4 zilizoorodheshwa zinatarajiwa kusitishwa tarehe 17 Januari 2027. Ulinganisho huu unaonyesha uwezo wa sasa wa modeli, na upatikanaji wake unaweza kubadilika. Chaguo linalopendekezwa la Managed Compute halitumiki moja kwa moja kama endpoint ya resource-v1 ya kijenzi hiki. Chagua uwekaji unaopatikana na unaooana wa wingu, au tumia Foundry Local. Hakiki tena uwezo wa modeli kabla ya warsha.

## Anzisha utambuzi wa ndani

Fuata [marejeleo ya Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). Kwenye Windows, sakinisha kwa kutumia `winget install Microsoft.FoundryLocal`, kisha fungua tena terminal yako. Kwenye macOS Apple Silicon, tumia `brew tap microsoft/foundrylocal` na kisha `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Kwa njia nyingine, `foundry run phi-4-mini` hupakua na kuanzisha mazungumzo ya kuingiliana. CLI ya sasa hutumia `foundry model load` kwa utambuzi wa seva; hakuna amri ya `foundry model run`. Nakili URL ya API ya umma na kitambulisho kamili cha mfano uliopakuliwa, ikiwa ni pamoja na kifuatiliaji chochote cha toleo, badala ya kupeleka jina la uongo kwa SDK ya OpenAI.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Kiunganishi lazima kiwe HTTP loopback. Maombi ya ndani hutumia ufunguo wa ukiukaji wa SDK na kamwe hatusambazi nyaraka za wingu wala kurudi kimyendo kwenye wingu. Hakuna usajili wa Azure unaohitajika kwa utambuzi wa mfano wa ndani.

Kwa `/image` au daftari la kuona, kwanza angalia `foundry model info qwen3.5-9b`. Ikiwa orodha inaonyesha msaada wa kuona na vifaa vyako vinaweza kuiload, endesha `foundry model load qwen3.5-9b` na weka `FOUNDRY_LOCAL_VISION_MODEL` kwa kitambulisho kamili cha mzigo wake. Bila mabadiliko haya, maombi ya picha yatashindwa kutokana na hitilafu ya usanidi. Mfano wa Phi wa maandishi pekee sio mbadala wa uelewa wa picha.

### Vifaa

Tumia kifaa kinachoungwa mkono cha Windows x64/Arm64 au macOS Apple Silicon. Toa CPU inayolingana haina haja ya GPU au NPU maalum; tazama [mahitaji ya Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Kwa warsha hii, panga kwa **RAM ya mfumo 16 GB** na nafasi ya kutosha ya disk kwa mfano na runtime uliyochagua. Hii ni pendekezo la mfano, si kiwango cha chini kilichoidhinishwa na mtengenezaji. Orodha iliyochunguzwa inaorodhesha pakilia CPU ya Phi-4-mini takriban 4.8 GB na pakilia CUDA ya Qwen3.5-9B takriban 7 GB. Kwa jaribio dogo la maandishi pekee, toleo la `qwen2.5-0.5b-instruct-generic-cpu:4` ni karibu 822 MB na linaepuka utegemezi wa dereva wa GPU; si sawa na Phi au ubora wa mantiki. Ukubwa wa pakilia si RAM kuu au VRAM: urefu wa muktadha, pembejeo za picha na muuzaji wa utekelezaji huongeza mzigo. Kurasa rasmi hazitaji kiwango cha chini cha mfano kwa ujumla; chunguza `foundry model info <alias>` na kudhibitisha mzigo kwenye vifaa lengwa.

Toleo la Qwen3.5-9B CUDA lililoimbwa kwenye mashine ya uthibitisho lilifanya mzigo lakini utambuzi ulishindikana kwa hitilafu ya cuDNN Flash Attention. Mbali ndogo ya takriban 1 GB ya `qwen3.5-0.8b-generic-cpu:3` ilirudisha maandishi lakini ikasema picha haikutolewa, kwa data za picha ilizoambatishwa na ombi la URL ya picha kutoka kwa nyongeza. Njia zote mbili za kuona hazikupita kwenye runtime ya Foundry Local iliyosakinishwa. Tumia utoaji wa wingu unaothibitishwa unaoweza kutumia picha kwa mwongozo wa kuona hadi uthibitishe uelewa wa picha kwenye runtime lengwa lako. Kupakia mfano kwa mafanikio au kupata jibu la HTTP 200 si uthibitisho wa uelewa wa picha.

## Endesha daftari za Python

Kutoka kwenye shina la ghala, tengeneza mazingira pepe ya Python 3.12 au baadaye, kisha sakinisha utegemezi wa utambuzi uliowekwa:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

Kwenye macOS au Linux, washia na `source .venv/bin/activate`. Weka vigezo vya muuzaji kabla ya kuanzisha seva ya daftari. Fungua daftari kutoka kwa makabrasha haya na chagua kiini cha mazingira haya. Kila daftari lililohamishwa linaona [foundry_client.py](../../../code/foundry_client.py) kutoka kwenye saraka ya sasa ya kazi, ambayo lazima iwe ndani ya makabrasha haya. Endesha seli kwa mpangilio. Pakiti za ziada zilizowekwa na daftari huwekwa pale panapohitajika.

Kagua msimbo uliotengenezwa kabla ya kuutekeleza, hasa seli ya onyesho la kuona ya `exec`. Haina sandbox.

Ili kuendesha kiwanda kisichoongezeka mtandaoni na ukaguzi wa RAG kutoka kwenye shina la ghala:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Ukaguzi huu hutumia maiga kwa ajili ya utambuzi wa wingu na utafutaji. Haukidhi utoaji au mwongozo wa orodha wa moja kwa moja.

## Codespaces na uunganishaji endelevu

Devcontainer ya ghala hutoa Python, si zana zote za maendeleo ya nyongeza. Kwa sampuli ya TypeScript, sakinisha Node.js 22 LTS na Azure CLI katika mazingira ya maendeleo kwanza. Ingia kwa `az login` ndani ya Codespaces, na weka vigezo sawa vya kiunganishi kisicho cha siri na utoaji. Utambuzi wa wingu husababisha gharama za Azure; Codespaces haipatikani bila malipo kwa utambuzi wa mfano.

Foundry Local inaendesha kwenye kompyuta inayoshikilia kiini cha nyongeza au daftari, si kwenye kompyuta ya kivinjari chako. Usielekeze `localhost` wa Codespace kwa mfano unaoendesha kwenye kompyuta yako ya mkononi. Tumia mfumo wa uendeshaji wa eneo unaounga mkono kwa njia ya kifaa.

Hakuna mtiririko wa sampuli unaohitaji siri ya mfano. Kwa majaribio ya wingu yasiyo na mshirika, tumia kitambulisho cha mzigo kilichounganishwa kwa RBAC na usanidi wa mazingira unaofaa; usilete tokeni ya kufikia binafsi. Wahifadhi majaribio yasiyo na mtandao tofauti na majaribio yanayolipishwa yanayokubaliwa.

## Marejeo rasmi ya API

| Kipengee | Marejeo yaliyoangaliwa |
|---|---|
| Uhamishaji wa SDK ya OpenAI, pakiti za Python na JavaScript | [Mwongozo wa uhamishaji](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Kiunganishi, utoleo, muktadha wa tokeni na RBAC | [API ya OpenAI v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Majina ya utoaji wa Phi na matumizi ya rasilimali-v1 | [Toa modeli kwa Azure CLI au Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Mzunguko wa ofa za wingu za sasa | [Ratiba ya kuachishwa kwa modeli](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` na mteja wa JavaScript | [Lugha zinazoungwa mkono](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| Ufungaji wa `foundry`, upakiaji wa modeli, vitambulisho na API ya ndani | [Marejeo ya CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Kiwanda cha wateja wa Python na ukaguzi wa lengo | [Utekelezaji](../../../code/foundry_client.py), [miji](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->