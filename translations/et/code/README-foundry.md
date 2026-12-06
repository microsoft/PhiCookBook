# Üle viidud Phi näidete käivitamine Microsoft Foundryga

Need näited kasutavad vaikimisi OpenAI SDK-d koos Microsoft Foundry Modelsi mudelitega või sinu seadmes Microsoft Foundry Localit. See näidete kogum kasutas varem GitHub Modelsit, mille kasutus lõpetati 2026. aasta juulis.

## Pilves järelduste tegemise seadistamine

1. Kasuta Azure'i tellimust ning loo [Microsoft Foundrys](https://ai.azure.com) ressurss ja projekt. Vestlusmudeli juurutamiseks järgi juhendit [Foundry Modelsi mudelite juurutamine](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models). Pilditöötluse näidete jaoks juuruta ka pilte toetav mudel.
2. Palu oma ressursi administraatoril anda sinu identiteedile OpenAI v1 lõpp-punkti jaoks ressursis õigus **Cognitive Services OpenAI User**, nagu on kirjeldatud [v1 eeltingimustes](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). Ainult projektile juurdepääsust ei piisa ressursitasemel järelduste tegemiseks.
3. Installi [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) ja logi sisse käsuga `az login`. Vali oma ressurssi sisaldav tellimus käsuga `az account set --subscription <subscription-id>`.
4. Kopeeri ressursi OpenAI-ga ühilduv lõpp-punkt selle juurutuse üksikasjadest. Kasuta `https://<resource>.openai.azure.com/openai/v1/` või `https://<resource>.services.ai.azure.com/openai/v1/`, mitte projekti URL-i ega pärandversiooni järelduste tegemise lõpp-punkti.
5. Määra järgmised muutujad terminalis, millest käivitad märkmikuserveri või VS Code'i. Asenda kohatäited oma ressursi ja juurutuste nimedega.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

Bashis kasuta samade muutujate jaoks `export NAME="value"`. Abifunktsioonid kasutavad `DefaultAzureCredential` ja uuendatava loa pakkujat koos väärtusega `https://ai.azure.com/.default`. [V1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) versioon sisaldub URL-is: kuupäevaga päringuparameetrit `api-version` pole vaja.

Kui sinu keskkond nõuab võtit, määra `FOUNDRY_AUTH=api-key` selgesõnaliselt ja edasta `FOUNDRY_API_KEY` protsessi keskkonna või saladuste hoidla kaudu. Olemasolev võti ei asenda kunagi Entra ID-d automaatselt. Ära pane võtmeid VS Code'i sätetesse, märkmikesse, väljundlahtritesse ega lähtekoodihoidlasse. [Keskkonnamall](../../../code/.env.sample) sisaldab ainult kohatäiteid; Python loeb protsessi muutujaid ega loe automaatselt `.env` faile.

## Samaväärse mudeli valimine

Juurutuste nimed valid sina; need ei ole kataloogi ID-d. Saadavus ja juurutustüübid sõltuvad piirkonnast; enne näite käivitamist kontrolli, et valitud juurutus pakub v1 Chat Completions API-t.

| Varasem mudel | Seadistatav pilvejuurutus | Kohalik valik |
|---|---|---|
| `Phi-3.5-mini-instruct` | Mudeli `Phi-4-mini-instruct` juurutus või toetatud samaväärne tekstivestluse mudel | `phi-4-mini` alias |
| `Phi-3.5-vision-instruct` | Mudeli `Phi-4-multimodal-instruct` juurutus või toetatud samaväärne pildisisendiga mudel | Selgesõnaliselt seadistatud pildimudel, näiteks `qwen3.5-9b`, kui see on loetletud pilditöötluse toega |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Vastava arutlusmudeli juurutus | Kataloogi arutlusmudel; `phi-4-mini` on ainult juhiseid järgivate mudelite baasvõrdlus, mitte arutlusvõimelt samaväärne asendus |

[Microsofti mudelikataloog](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) kirjeldab Phi sisendivõimalusi. Ainult teksti toetavad mudelid ei saa asendada pildimudeleid. Copiloti näites pole funktsioonide väljakutsumise tööriistu: `/gen` ja `/image` saadavad vestluspäringuid, `/help` aga kasutab endiselt VS Code'i Copiloti keelemudeli API-t.

> [!IMPORTANT]
> Enne töötoa ettevalmistamist kontrolli [mudelite kasutuselt kõrvaldamise ajakava](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community). 4. detsembril 2026 tehtud kontrolli järgi on loetletud Phi-4 pilvepakkumiste kasutus kavas lõpetada 17. jaanuaril 2027. Need vastendused kirjeldavad praegusi võimalusi, mitte tähtajatut saadavust. Soovitatud Managed Compute'i asendus ei ole selle tehase jaoks vahetult kasutatav resource-v1 lõpp-punkt. Vali saadaval olev ühilduv pilvejuurutus või kasuta Foundry Localit ning kontrolli enne töötuba mudeli võimalused uuesti üle.

<a id="set-up-local-inference"></a>

## Kohaliku järelduste tegemise seadistamine

Järgi [Foundry Local CLI teatmematerjali](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). Windowsis installi käsuga `winget install Microsoft.FoundryLocal` ja ava terminal uuesti. Apple Siliconiga macOS-is kasuta esmalt `brew tap microsoft/foundrylocal` ja seejärel `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Teise võimalusena laadib `foundry run phi-4-mini` mudeli alla ja käivitab interaktiivse vestluse. Praegune CLI kasutab serveris järelduste tegemiseks käsku `foundry model load`; käsku `foundry model run` ei ole. Kopeeri avalik API URL ja laaditud mudeli täielik ID koos võimaliku versioonijärelliitega, selle asemel et edastada OpenAI SDK-le alias.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Lõpp-punkt peab olema loopback-aadressil töötav HTTP lõpp-punkt. Kohalikud päringud kasutavad SDK näidisvõtit ega saada kunagi pilve identimisteavet ega lülitu märkamatult pilvele. Kohaliku mudeliga järelduste tegemiseks pole Azure'i tellimust vaja.

Käsu `/image` või pilditöötluse märkmiku jaoks vaata kõigepealt `foundry model info qwen3.5-9b` väljundit. Kui kataloog näitab pilditöötluse tuge ja sinu riistvara suudab mudeli laadida, käivita `foundry model load qwen3.5-9b` ja määra `FOUNDRY_LOCAL_VISION_MODEL` väärtuseks laaditud mudeli täielik ID. Ilma selle muutujata nurjuvad pildipäringud konfiguratsiooniveaga. Ainult teksti toetav Phi mudel ei asenda piltide mõistmiseks mõeldud mudelit.

### Riistvara

Kasuta toetatud Windowsi x64/Arm64 või Apple Siliconiga macOS-i seadet. Ühilduv protsessorivariant ei vaja eraldi GPU-d ega NPU-d; vaata [Foundry Locali eeltingimusi](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Planeeri selle töötoa jaoks **16 GB süsteemimälu** ja piisavalt vaba kettaruumi valitud mudeli ning käituskeskkonna jaoks. See on näite soovitus, mitte tootja kinnitatud miinimumnõue. Kontrollitud kataloogis on Phi-4-mini protsessorivariandi allalaadimismaht umbes 4,8 GB ja Qwen3.5-9B CUDA variandi maht umbes 7 GB. Väiksema ainult tekstiga esmase testi jaoks on `qwen2.5-0.5b-instruct-generic-cpu:4` variandi maht umbes 822 MB ja see väldib GPU draiverite sõltuvusi; see ei ole Phi ega arutluskvaliteedi poolest samaväärne. Allalaadimismaht ei võrdu RAM-i või VRAM-i tippkasutusega: konteksti pikkus, pildisisendid ja käituspakkuja lisavad ressursikulu. Ametlikud lehed ei määra universaalset mudelipõhist miinimumi; vaata `foundry model info <alias>` väljundit ja kontrolli mudeli laadimist sihtriistvaral.

Qwen3.5-9B CUDA variant laaditi kontrollmasinas, kuid järelduste tegemine nurjus cuDNN Flash Attentioni veaga. Väiksem, ligikaudu 1 GB suurune `qwen3.5-0.8b-generic-cpu:3` alternatiiv tagastas teksti, kuid teatas nii tekstisiseselt edastatud pildiandmete kui ka laienduse pildi-URL-i päringu korral, et pilti ei esitatud. Kumbki pilditöötluse viis ei läbinud kontrolli installitud Foundry Locali käituskeskkonnas. Kuni oled sihtkäituskeskkonnas kohaliku piltide mõistmise valideerinud, kasuta pilditöötluse läbiharjutamisel kontrollitud pilte toetavat pilvejuurutust. Mudeli edukas laadimine või HTTP 200 vastus ei tõenda piltide mõistmist.

## Pythoni märkmike käivitamine

Loo hoidla juurkaustas Python 3.12 või uuema versiooni virtuaalkeskkond ja installi seejärel kindlatele versioonidele fikseeritud järelduste tegemise sõltuvused:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

Aktiveeri macOS-is või Linuxis keskkond käsuga `source .venv/bin/activate`. Määra pakkuja muutujad enne märkmikuserveri käivitamist. Ava märkmik sellest hoidla töökoopiast ja vali selle keskkonna kernel. Iga üle viidud märkmik otsib faili [foundry_client.py](../../../code/foundry_client.py) oma praeguse töökataloogi järgi, mis peab asuma hoidla töökoopias. Käivita lahtrid järjekorras. Vajaduse korral installib märkmiku seadistuslahter täiendavad kindlatele versioonidele fikseeritud paketid.

Vaata genereeritud kood enne käivitamist üle, eriti pilditöötluse näite lahter `exec`. See ei tööta liivakastis.

Võrguühenduseta tehase- ja RAG-i regressioonikontrollide käivitamiseks hoidla juurkaustast:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Need kontrollid kasutavad pilves järelduste tegemise ja otsingu imitatsioone. Need ei asenda tegeliku juurutuse või indeksi läbiproovimist.

## Codespaces ja pidevintegratsioon

Hoidla arenduskonteiner sisaldab Pythonit, kuid mitte kõiki laienduse arendamise tööriistu. TypeScripti näite jaoks installi esmalt arenduskeskkonda Node.js 22 LTS ja Azure CLI. Logi Codespacesis sisse käsuga `az login` ning seadista samad mittesalajased lõpp-punkti ja juurutuse muutujad. Pilves järelduste tegemise eest lisanduvad Azure'i tasud; Codespaces ei paku tasuta mudeliga järelduste tegemist.

Foundry Local töötab laiendust või märkmiku kernelit majutavas masinas, mitte sinu brauserit käitavas arvutis. Ära suuna Codespace'i muutujat `localhost` sülearvutis töötavale mudelile. Seadmesisese kasutuse jaoks kasuta toetatud kohalikku operatsioonisüsteemi.

Ükski näite töövoog ei nõua mudeli saladust. Järelevalveta pilvetestide jaoks kasuta liidetud töökoormuse identiteeti koos sobiva RBAC-i ja keskkonnakonfiguratsiooniga; ära lisa isiklikku juurdepääsutokenit. Hoia võrguühenduseta testid eraldi eraldi lubamist nõudvatest tasulistest tegeliku teenuse testidest.

## Ametlikud API teatmematerjalid

| Teema | Kontrollitud teatmematerjal |
|---|---|
| OpenAI SDK üleminek, Pythoni ja JavaScripti paketid | [Üleminekujuhend](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Lõpp-punkt, versioonimine, loa ulatus ja RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi juurutuste nimed ja resource-v1 kasutamine | [Mudelite juurutamine Azure CLI või Bicepiga](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Praeguse pilvepakkumise elutsükkel | [Mudelite kasutuselt kõrvaldamise ajakava](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` ja JavaScripti klient | [Toetatud keeled](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` installimine, mudelite laadimine, ID-d ja kohalik API | [CLI teatmematerjal](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Pythoni klienditehas ja sihitud kontrollid | [Teostus](../../../code/foundry_client.py), [testid](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**: Tõlge on koostatud tehisintellekti abil. Erinevuste korral lähtuge ingliskeelsest originaalist.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->