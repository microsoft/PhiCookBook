# Rulați exemplele migrate Phi cu Microsoft Foundry

Aceste exemple utilizează SDK-ul OpenAI cu modelele Microsoft Foundry implicit sau Microsoft Foundry Local pe dispozitivul dumneavoastră. Această colecție de exemple a folosit anterior Modelele GitHub, care au fost retrase în iulie 2026.

## Configurați inferența în cloud

1. Folosiți un abonament Azure și creați o resursă și un proiect în [Microsoft Foundry](https://ai.azure.com). Urmați [Implementarea modelelor Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) pentru a implementa un model de chat. Implementați și un model capabil de imagini pentru exemplele de viziune.
2. Rugați administratorul resursei să acorde identității dumneavoastră **Cognitive Services OpenAI User** pe resursa pentru punctul final OpenAI v1, așa cum este descris în [prerechizitele v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). Accesul la proiect singur nu este suficient pentru inferența la nivel de resursă.
3. Instalați [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) și autentificați-vă cu `az login`. Selectați abonamentul care conține resursa cu `az account set --subscription <subscription-id>`.
4. Copiați punctul final compatibil OpenAI al resursei din detaliile implementării acesteia. Utilizați `https://<resource>.openai.azure.com/openai/v1/` sau `https://<resource>.services.ai.azure.com/openai/v1/`, nu un URL de proiect sau un punct final moștenit de inferență.
5. În terminalul care va porni serverul notebook sau VS Code, setați următoarele variabile. Înlocuiți marcatorii cu numele specific resursei și al implementării.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

În bash, folosiți `export NAME="value"` pentru aceleași variabile. Asistenții folosesc `DefaultAzureCredential` și un furnizor de token de reîmprospătare cu `https://ai.azure.com/.default`. [API-ul v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) își încorporează versiunea în URL: nu este necesar parametrul de interogare `api-version` datat.

Dacă mediul dumneavoastră necesită o cheie, setați explicit `FOUNDRY_AUTH=api-key` și furnizați `FOUNDRY_API_KEY` prin mediul de proces sau un depozit de secrete. O cheie prezentă nu suprascrie automat Entra ID. Nu puneți chei în setările VS Code, notebook-uri, celule de ieșire sau controlul sursei. [Șablonul de mediu](../../../code/.env.sample) conține doar marcatori; Python citește variabile de proces, nu fișiere `.env` automat.

## Alegeți modelul echivalent

Numele implementărilor sunt nume alese de dumneavoastră, nu ID-uri din catalog. Disponibilitatea și tipurile de implementare variază în funcție de regiune; verificați că implementarea selectată expune API-ul v1 Chat Completions înainte de a rula un exemplu.

| Model anterior | Implementare în cloud de configurat | Opțiune locală |
|---|---|---|
| `Phi-3.5-mini-instruct` | O implementare a `Phi-4-mini-instruct`, sau un echivalent de chat text suportat | Alias `phi-4-mini` |
| `Phi-3.5-vision-instruct` | O implementare a `Phi-4-multimodal-instruct`, sau un echivalent cu intrare imagine suportat | Un model de viziune configurat explicit, cum ar fi `qwen3.5-9b` dacă este listat cu suport pentru viziune |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | O implementare a modelului corespunzător de raționament | Un model de raționament din catalog; `phi-4-mini` este doar o bază instruct, nu un înlocuitor echivalent de raționament |

[Catalogul de modele Microsoft](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) documentează capabilitățile de intrare Phi. Modelele text-only nu pot înlocui modelele de viziune. Exemplul Copilot nu are instrumente de apelare funcțională: `/gen` și `/image` trimit cereri de chat, în timp ce `/help` continuă să folosească API-ul modelului de limbaj Copilot din VS Code.

> [!IMPORTANT]
> Verificați [programul de retragere a modelelor](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) înainte de a pregăti un atelier. Conform verificării din 4 decembrie 2026, ofertele cloud Phi-4 listate sunt programate să fie retrase pe 17 ianuarie 2027. Aceste asocieri descriu capabilități curente, nu disponibilitate pe termen nelimitat. Înlocuitorul sugerat Managed Compute nu este un punct final drop-in resource-v1 pentru această fabrică. Selectați o implementare cloud compatibilă disponibilă sau utilizați Foundry Local și revalidați capabilitățile modelului înainte de atelier.

## Configurați inferența locală

Urmați [referința Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). Pe Windows, instalați cu `winget install Microsoft.FoundryLocal`, apoi redeschideți terminalul. Pe macOS Apple Silicon, utilizați `brew tap microsoft/foundrylocal` urmat de `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Alternativ, `foundry run phi-4-mini` descarcă și pornește un chat interactiv. CLI-ul actual folosește `foundry model load` pentru inferența server; nu există o comandă `foundry model run`. Copiați URL-ul API public și ID-ul complet al modelului încărcat, inclusiv eventualul sufix de versiune, în loc să furnizați aliasul către SDK-ul OpenAI.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Punctul final trebuie să fie HTTP loopback. Cererile locale folosesc o cheie SDK dummy și nu trimit niciodată credențiale cloud sau nu recurg silențios la cloud. Nu este necesar un abonament Azure pentru inferența locală a modelului.

Pentru `/image` sau un notebook de vedere, inspectați mai întâi `foundry model info qwen3.5-9b`. Dacă catalogul raportează suport pentru viziune și hardware-ul dumneavoastră îl poate încărca, rulați `foundry model load qwen3.5-9b` și setați `FOUNDRY_LOCAL_VISION_MODEL` la ID-ul său complet încărcat. Fără această variabilă, cererile de imagini eșuează cu o eroare de configurare. Un model Phi doar text nu este un înlocuitor pentru înțelegerea imaginilor.

### Hardware

Folosiți un dispozitiv Windows x64/Arm64 sau macOS Apple Silicon suportat. O variantă CPU compatibilă nu necesită GPU sau NPU dedicat; vedeți [prerechizitele Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Pentru acest atelier, planificați **16 GB RAM de sistem** și suficient spațiu liber pe disc pentru modelul și runtime-ul selectate. Aceasta este o recomandare de eșantionare, nu un minim certificat de producător. Catalogul inspectat listează un download CPU Phi-4-mini de aproximativ 4,8 GB și un download Qwen3.5-9B CUDA de aproximativ 7 GB. Pentru un test rapid doar text, varianta `qwen2.5-0.5b-instruct-generic-cpu:4` este de circa 822 MB și evită dependențele de drivere GPU; nu este un echivalent de calitate Phi sau raționament. Dimensiunea download-ului nu reprezintă RAM sau VRAM maxim: lungimea contextului, intrările de imagine și furnizorul de execuție adaugă overhead. Pagini oficiale nu specifică un minim universal per model; inspectați `foundry model info <alias>` și verificați încărcarea pe hardware-ul țintă.

Varianta Qwen3.5-9B CUDA a fost încărcată pe mașina de validare, dar inferența a eșuat cu o eroare cu cuDNN Flash Attention. O alternativă mai mică, de aproximativ 1 GB `qwen3.5-0.8b-generic-cpu:3`, a returnat text, dar a declarat că nu s-a furnizat nicio imagine, cu date inline pentru imagine și cererea URL a extensiei. Niciuna dintre căile de viziune nu a trecut pe runtime-ul Foundry Local instalat. Folosiți o implementare cloud capabilă de imagini verificată pentru demonstrația de viziune până când validați înțelegerea locală a imaginilor pe runtime-ul țintă. Încărcarea cu succes a modelului sau răspunsul HTTP 200 nu sunt dovadă de înțelegere a imaginii.

## Rulați notebook-urile Python

Din directorul rădăcină al depozitului, creați un mediu virtual Python 3.12 sau ulterior, apoi instalați dependențele fixe de inferență:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

Pe macOS sau Linux, activați cu `source .venv/bin/activate`. Setați variabilele furnizorului înainte de a porni serverul notebook. Deschideți notebook-ul din această clonă și selectați kernelul acestui mediu. Fiecare notebook migrat localizează [foundry_client.py](../../../code/foundry_client.py) din directorul său de lucru curent, care trebuie să fie în interiorul clonării. Rulați celulele în ordine. Pachete fixe suplimentare sunt instalate de celula de configurare a notebook-ului, dacă este cazul.

Revizuiți codul generat înainte de execuție, în special celula `exec` pentru demonstrația de viziune. Execuția nu are loc într-un mediu izolat.

Pentru a rula fabrica offline și verificările regresiei RAG din directorul rădăcină al depozitului:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Aceste verificări folosesc simulări pentru inferența în cloud și căutare. Nu înlocuiesc o implementare live sau o parcurgere a indexului.

## Codespaces și integrarea continuă

Devcontainer-ul depozitului oferă Python, nu toate uneltele de dezvoltare pentru extensii. Pentru exemplul TypeScript, instalați mai întâi Node.js 22 LTS și Azure CLI în mediul de dezvoltare. Autentificați-vă cu `az login` în Codespaces și configurați aceleași variabile non-secrete de punct final și implementare. Inferența în cloud implică taxe Azure; Codespaces nu oferă inferență gratuită a modelelor.

Foundry Local rulează pe mașina care găzduiește extensia sau kernelul notebook-ului, nu pe computerul browser-ului. Nu direcționați un `localhost` dintr-un Codespace către un model care rulează pe laptopul dumneavoastră. Folosiți un OS local suportat pentru calea pe dispozitiv.

Niciun flux de lucru exemplu nu necesită un secret de model. Pentru testele neasistate în cloud, folosiți o identitate de sarcină federată cu RBAC și configurare de mediu adecvată; nu introduceți un token de acces personal. Păstrați testele offline separate de testele live cu tarifare opțională.

## Referințe oficiale API

| Element | Referință verificată |
|---|---|
| Migrarea SDK OpenAI, pachete Python și JavaScript | [Ghid de migrare](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Punct final, versionare, domeniul token și RBAC | [API OpenAI v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Numele implementării Phi și consumul resource-v1 | [Implementați modele cu Azure CLI sau Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Ciclul de viață curent al ofertei cloud | [Programul de retragere a modelelor](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` și client JavaScript | [Limbi suportate](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| Instalare `foundry`, încărcare model, ID-uri și API local | [Referință CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Fabrică client Python și verificări focalizate | [Implementare](../../../code/foundry_client.py), [teste](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->