# Patakbuhin ang mga nailipat na Phi sample gamit ang Microsoft Foundry

Bilang default, ginagamit ng mga sample na ito ang OpenAI SDK kasama ng Microsoft Foundry Models, o ang Microsoft Foundry Local sa iyong device. Dati, GitHub Models ang gamit ng koleksyong ito ng mga sample, ngunit itinigil ito noong Hulyo 2026.

## I-set up ang cloud inference

1. Gumamit ng Azure subscription at gumawa ng resource at project sa [Microsoft Foundry](https://ai.azure.com). Sundin ang [Pag-deploy ng Foundry Models](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) upang mag-deploy ng chat model. Mag-deploy din ng model na kayang tumanggap ng larawan para sa mga vision example.
2. Hilingin sa administrator ng iyong resource na bigyan ang iyong identity ng **Cognitive Services OpenAI User** sa resource para sa OpenAI v1 endpoint, gaya ng inilalarawan sa [mga kinakailangan para sa v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). Hindi sapat ang access sa project lamang para sa inference sa antas ng resource.
3. I-install ang [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) at mag-sign in gamit ang `az login`. Piliin ang subscription na naglalaman ng iyong resource gamit ang `az account set --subscription <subscription-id>`.
4. Kopyahin ang OpenAI-compatible endpoint ng resource mula sa mga detalye ng deployment nito. Gamitin ang `https://<resource>.openai.azure.com/openai/v1/` o `https://<resource>.services.ai.azure.com/openai/v1/`, hindi ang project URL o lumang inference endpoint.
5. Sa terminal na gagamitin para simulan ang notebook server o VS Code, itakda ang mga sumusunod na variable. Palitan ang mga placeholder ng mga pangalan ng iyong resource at deployment.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

Sa bash, gamitin ang `export NAME="value"` para sa parehong mga variable. Gumagamit ang mga helper ng `DefaultAzureCredential` at token provider na nagre-refresh gamit ang `https://ai.azure.com/.default`. Nasa URL na ng [v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) ang bersyon nito: hindi kailangan ng query parameter na `api-version` na may petsa.

Kung nangangailangan ng key ang iyong environment, tahasang itakda ang `FOUNDRY_AUTH=api-key` at ibigay ang `FOUNDRY_API_KEY` sa pamamagitan ng process environment o isang secret store. Hindi kailanman awtomatikong pinapalitan ng isang key ang Entra ID. Huwag maglagay ng mga key sa mga setting ng VS Code, notebook, output cell o source control. Mga placeholder lamang ang laman ng [environment template](../../../code/.env.sample); mga process variable ang binabasa ng Python at hindi nito awtomatikong binabasa ang mga `.env` file.

## Piliin ang katumbas na model

Ikaw ang pumipili ng mga pangalan ng deployment; hindi ito mga catalog ID. Nag-iiba ang availability at mga uri ng deployment ayon sa rehiyon; tiyaking inilalantad ng napili mong deployment ang v1 Chat Completions API bago magpatakbo ng sample.

| Dating model | Cloud deployment na iko-configure | Lokal na opsyon |
|---|---|---|
| `Phi-3.5-mini-instruct` | Isang deployment ng `Phi-4-mini-instruct`, o isang suportadong katumbas na text chat model | Alias ng `phi-4-mini` |
| `Phi-3.5-vision-instruct` | Isang deployment ng `Phi-4-multimodal-instruct`, o isang suportadong katumbas na model na tumatanggap ng larawan | Isang tahasang na-configure na vision model, gaya ng `qwen3.5-9b` kung nakalista itong may suporta sa vision |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Isang deployment ng kaukulang reasoning model | Isang reasoning model mula sa catalog; instruct baseline lamang ang `phi-4-mini`, hindi kapalit na katumbas sa reasoning |

Inilalarawan ng [Microsoft model catalog](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) ang mga kakayahan ng Phi sa pagtanggap ng input. Hindi maaaring ipalit ang mga text-only model sa mga vision model. Walang function-calling tool ang Copilot sample: nagpapadala ng mga chat request ang `/gen` at `/image`, habang patuloy na ginagamit ng `/help` ang VS Code Copilot language-model API.

> [!IMPORTANT]
> Suriin ang [iskedyul ng pagtigil sa mga model](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) bago mag-provision para sa isang workshop. Batay sa pagsusuri noong 4 Disyembre 2026, nakatakdang itigil sa 17 Enero 2027 ang mga nakalistang Phi-4 cloud offer. Inilalarawan ng mga mapping na ito ang kasalukuyang mga kakayahan, hindi ang walang takdang availability. Ang iminungkahing Managed Compute na kapalit ay hindi direktang mapapalit bilang resource-v1 endpoint para sa factory na ito. Pumili ng available at compatible na cloud deployment o gamitin ang Foundry Local, at muling suriin ang mga kakayahan ng model bago ang workshop.

<a id="set-up-local-inference"></a>

## I-set up ang lokal na inference

Sundin ang [reference sa Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). Sa Windows, mag-install gamit ang `winget install Microsoft.FoundryLocal`, pagkatapos ay muling buksan ang iyong terminal. Sa macOS Apple Silicon, gamitin ang `brew tap microsoft/foundrylocal` na susundan ng `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Bilang alternatibo, dina-download ng `foundry run phi-4-mini` at sinisimulan ang isang interactive na chat. Ginagamit ng kasalukuyang CLI ang `foundry model load` para sa server inference; walang command na `foundry model run`. Kopyahin ang public API URL at ang buong model ID matapos itong i-load, kasama ang anumang version suffix, sa halip na ipasa ang alias sa OpenAI SDK.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Dapat loopback HTTP ang endpoint. Gumagamit ang mga lokal na request ng dummy SDK key at hindi kailanman nagpapadala ng mga cloud credential o tahimik na lumilipat sa cloud. Hindi kailangan ng Azure subscription para sa lokal na model inference.

Para sa `/image` o isang vision notebook, suriin muna ang `foundry model info qwen3.5-9b`. Kung iniulat ng catalog na suportado ang vision at kaya itong i-load ng iyong hardware, patakbuhin ang `foundry model load qwen3.5-9b` at itakda ang `FOUNDRY_LOCAL_VISION_MODEL` sa buong ID nito matapos i-load. Kung wala ang variable na ito, mabibigo ang mga image request dahil sa configuration error. Hindi kapalit ang text-only na Phi model para sa pag-unawa sa larawan.

### Hardware

Gumamit ng suportadong Windows x64/Arm64 o macOS Apple Silicon device. Hindi nangangailangan ng dedikadong GPU o NPU ang isang compatible na CPU variant; tingnan ang [mga kinakailangan para sa Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Para sa workshop na ito, maglaan ng **16 GB na system RAM** at sapat na libreng disk space para sa napiling model at runtime. Rekomendasyon ito para sa sample, hindi minimum na pinatunayan ng manufacturer. Sa sinuring catalog, humigit-kumulang 4.8 GB ang download ng Phi-4-mini CPU at humigit-kumulang 7 GB ang download ng Qwen3.5-9B CUDA. Para sa mas maliit na text-only na smoke test, humigit-kumulang 822 MB ang `qwen2.5-0.5b-instruct-generic-cpu:4` variant at hindi ito nakadepende sa mga GPU driver; hindi ito katumbas ng Phi o ng kalidad ng reasoning nito. Hindi katumbas ng laki ng download ang pinakamataas na RAM o VRAM na magagamit: nagdaragdag ng paggamit ng memory ang haba ng context, mga image input at execution provider. Hindi tumutukoy ang mga opisyal na pahina ng pangkalahatang minimum para sa bawat model; suriin ang `foundry model info <alias>` at tiyaking naglo-load ang model sa target na hardware.

Nag-load ang Qwen3.5-9B CUDA variant sa validation machine ngunit nabigo ang inference dahil sa cuDNN Flash Attention error. Nagbalik ng text ang isang mas maliit na alternatibong `qwen3.5-0.8b-generic-cpu:3` na humigit-kumulang 1 GB, ngunit sinabi nitong walang ibinigay na larawan, kapwa sa inline na image data at sa image-URL request ng extension. Walang pumasa sa dalawang vision path sa naka-install na Foundry Local runtime. Gumamit ng napatunayang cloud deployment na kayang tumanggap ng larawan para sa vision walkthrough hanggang sa ma-validate mo ang lokal na pag-unawa sa larawan sa iyong target na runtime. Hindi patunay ng pag-unawa sa larawan ang matagumpay na pag-load ng model o HTTP 200 response.

## Patakbuhin ang mga Python notebook

Mula sa root ng repository, gumawa ng virtual environment na may Python 3.12 o mas bago, pagkatapos ay i-install ang mga naka-pin na inference dependency:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

Sa macOS o Linux, i-activate gamit ang `source .venv/bin/activate`. Itakda ang mga provider variable bago simulan ang notebook server. Buksan ang notebook mula sa checkout na ito at piliin ang kernel ng environment na ito. Hinahanap ng bawat nailipat na notebook ang [foundry_client.py](../../../code/foundry_client.py) mula sa kasalukuyang working directory nito, na dapat nasa loob ng checkout. Patakbuhin ang mga cell ayon sa pagkakasunod. Ini-install ng setup cell ng notebook ang mga karagdagang naka-pin na package kung kinakailangan.

Suriin ang nabuong code bago ito patakbuhin, lalo na ang `exec` cell ng vision demonstration. Hindi ito naka-sandbox.

Para patakbuhin ang offline na factory at RAG regression check mula sa root ng repository:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Gumagamit ang mga check na ito ng mga mock para sa cloud inference at search. Hindi nito pinapalitan ang isang walkthrough gamit ang live na deployment o index.

## Codespaces at continuous integration

Nagbibigay ang devcontainer ng repository ng Python, ngunit hindi ng lahat ng tool para sa extension development. Para sa TypeScript sample, i-install muna ang Node.js 22 LTS at Azure CLI sa development environment. Mag-sign in gamit ang `az login` sa loob ng Codespaces, at i-configure ang parehong endpoint at deployment variable na hindi secret. May kaakibat na Azure charges ang cloud inference; hindi nagbibigay ang Codespaces ng libreng model inference.

Tumatakbo ang Foundry Local sa machine na nagho-host ng extension o notebook kernel, hindi sa computer kung saan tumatakbo ang iyong browser. Huwag ituro ang `localhost` ng isang Codespace sa model na tumatakbo sa iyong laptop. Gumamit ng suportadong lokal na OS para sa paggamit sa device.

Walang sample workflow na nangangailangan ng model secret. Para sa mga cloud test na walang nagbabantay, gumamit ng federated workload identity na may naaangkop na RBAC at environment configuration; huwag gumamit ng personal access token. Panatilihing hiwalay ang mga offline test sa mga kusang pinapagana at nasisingilang live test.

## Mga opisyal na API reference

| Item | Sinuring reference |
|---|---|
| Paglipat sa OpenAI SDK, mga Python at JavaScript package | [Gabay sa paglipat](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Endpoint, versioning, token scope at RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Mga pangalan ng Phi deployment at paggamit sa resource-v1 | [Mag-deploy ng mga model gamit ang Azure CLI o Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Kasalukuyang lifecycle ng cloud offer | [Iskedyul ng pagtigil sa mga model](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` at JavaScript client | [Mga suportadong wika](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| Pag-install ng `foundry`, pag-load ng model, mga ID at lokal na API | [Reference sa CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python client factory at mga nakatuong check | [Implementation](../../../code/foundry_client.py), [mga test](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**: Inihanda ang saling ito sa tulong ng AI. Kung may pagkakaiba, sumangguni sa orihinal na dokumento sa Ingles.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->