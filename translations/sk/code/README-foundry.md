# Spustite migrované príklady Phi s Microsoft Foundry

Tieto príklady štandardne používajú OpenAI SDK s modelmi Microsoft Foundry alebo Microsoft Foundry Local na vašom zariadení. Táto kolekcia príkladov predtým používala modely GitHub, ktoré boli vyradené v júli 2026.

## Nastavenie cloudového inferenčného prostredia

1. Použite predplatné Azure a vytvorte zdroj a projekt v [Microsoft Foundry](https://ai.azure.com). Postupujte podľa [Implementácia modelov Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) na nasadenie chatovacieho modelu. Pre príklady so videním nasadte aj model s podporou obrázkov.
2. Požiadajte správcu zdroja, aby vašej identite udelil **Cognitive Services OpenAI User** na zdroj pre endpoint OpenAI v1, ako je popísané v [predpokladoch pre v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). Prístup k projektu sám o sebe nestačí na inferenciu na úrovni zdroja.
3. Nainštalujte [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) a prihláste sa pomocou `az login`. Vyberte predplatné obsahujúce váš zdroj príkazom `az account set --subscription <subscription-id>`.
4. Skopírujte OpenAI-kompatibilný endpoint zdroja z jeho detailov nasadenia. Použite `https://<resource>.openai.azure.com/openai/v1/` alebo `https://<resource>.services.ai.azure.com/openai/v1/`, nie URL projektu alebo starý endpoint pre inferenciu.
5. V termináli, ktorý spustí váš notebook server alebo VS Code, nastavte nasledujúce premenné. Nahraďte zástupné symboly názvami vášho zdroja a nasadenia.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

V bashi používajte `export NAME="value"` pre tie isté premenné. Pomocné nástroje používajú `DefaultAzureCredential` a poskytovateľa obnovovacieho tokenu `https://ai.azure.com/.default`. [v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) zahrnuje svoju verziu v URL: nie je potrebný zastaraný dátovaný parameter dotazu `api-version`.

Ak vaše prostredie vyžaduje kľúč, explicitne nastavte `FOUNDRY_AUTH=api-key` a dodajte `FOUNDRY_API_KEY` prostredníctvom prostredia procesu alebo úložiska tajomstiev. Existujúci kľúč automaticky neprepíše Entra ID. Nepoužívajte kľúče v nastaveniach VS Code, notebookoch, výstupných bunkách alebo zdrojovom riadení. [šablóna prostredia](../../../code/.env.sample) obsahuje iba zástupné symboly; Python automaticky nečíta súbory `.env`, ale premenné procesu.

## Vyberte ekvivalentný model

Názvy nasadení si volíte vy, nie sú to ID katalógu. Dostupnosť a typy nasadenia sa líšia podľa regiónu; overte si, že vybrané nasadenie podporuje API pre Chat Completions vo verzii v1 pred spustením príkladu.

| Predchádzajúci model | cloudové nasadenie na konfiguráciu | lokálna voľba |
|---|---|---|
| `Phi-3.5-mini-instruct` | Nasadenie `Phi-4-mini-instruct` alebo podporovaný ekvivalent pre textový chat | alias `phi-4-mini` |
| `Phi-3.5-vision-instruct` | Nasadenie `Phi-4-multimodal-instruct` alebo podporovaný ekvivalent na vstup obrázkov | Explicitne nakonfigurovaný model na videnie, napr. `qwen3.5-9b`, ak je uvedený s podporou vízie |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Nasadenie zodpovedajúceho modelu na uvažovanie | katologový model na uvažovanie; `phi-4-mini` je iba inštrukčný základ, nie náhrada ekvivalentná uvažovaniu |

[Katalóg modelov Microsoft](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) dokumentuje vstupné schopnosti Phi. Modely len s textom nedokážu nahradiť modely pre víziu. Príklad Copilot neobsahuje nástroje na volanie funkcií: `/gen` a `/image` posielajú chatové požiadavky, zatiaľ čo `/help` naďalej používa VS Code Copilot API pre jazykový model.

> [!IMPORTANT]
> Pred prípravou workshopu si skontrolujte [plán vyradenia modelov](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community). Stav kontrolovaný 4. decembra 2026 uvádza, že uvedené cloudové ponuky Phi-4 sa plánujú vyradiť 17. januára 2027. Tieto mapovania popisujú aktuálne schopnosti, nie neobmedzenú dostupnosť. Navrhovaná náhrada Managed Compute nie je priamou náhradou zdroja v1 pre túto factory. Vyberte dostupné a kompatibilné cloudové nasadenie alebo použite Foundry Local a znovu overte schopnosti modelu pred workshopom.

## Nastavenie lokálnej inferencie

Postupujte podľa [referencie Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). Na Windows nainštalujte pomocou `winget install Microsoft.FoundryLocal` a potom reštartujte terminál. Na macOS Apple Silicon použite `brew tap microsoft/foundrylocal` následne `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Alternatívne `foundry run phi-4-mini` stiahne a spustí interaktívny chat. Súčasné CLI používa `foundry model load` pre serverovú inferenciu; príkaz `foundry model run` neexistuje. Skopírujte verejnú API URL a plnú ID nahratého modelu vrátane verzií namiesto odovzdávania aliasu do OpenAI SDK.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Endpoint musí byť HTTP na loopback. Lokálne požiadavky používajú falošný SDK kľúč a nikdy neodosielajú cloudové poverenia alebo sa ticho nepreklopia do cloudu. Na lokálnu inferenciu modelu sa nevyžaduje Azure predplatné.

Pre `/image` alebo víziový notebook najprv skontrolujte `foundry model info qwen3.5-9b`. Ak katalóg uvádza podporu vízie a váš hardware ju zvládne načítať, spustite `foundry model load qwen3.5-9b` a nastavte `FOUNDRY_LOCAL_VISION_MODEL` na plnú ID nahraného modelu. Bez tejto premennej obrazové požiadavky zlyhajú s konfiguračnou chybou. Model Phi len s textom nenahradí porozumenie obrázky.

### Hardware

Použite podporované zariadenie Windows x64/Arm64 alebo macOS Apple Silicon. Kompatibilný variant CPU nevyžaduje samostatnú GPU alebo NPU; pozrite si [predpoklady Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Pre tento workshop plánujte **16 GB systémovej RAM** a dostatok voľného miesta na disku pre vybraný model a runtime. Ide o odporúčanie k príkladu, nie certifikované minimum výrobcov. Katalóg uvádza stiahnutie Phi-4-mini CPU cca 4,8 GB a Qwen3.5-9B CUDA cca 7 GB. Pre menší textový test má varianta `qwen2.5-0.5b-instruct-generic-cpu:4` asi 822 MB a nevyžaduje závislosti na GPU ovládačoch; nie je to ekvivalent Phi alebo na uvažovanie kvality. Veľkosť stiahnutia nie je maximálna RAM alebo VRAM: dĺžka kontextu, vstupy obrázkov a poskytovateľ vykonania pridávajú záťaž. Oficiálne stránky neuvádzajú univerzálne minimum pre každý model; skontrolujte `foundry model info <alias>` a overte záťaž na cieľovom hardvéri.

Varianta Qwen3.5-9B CUDA sa načítala na validačnom zariadení, ale inferencia zlyhala s chybou cuDNN Flash Attention. Menšia alternatíva `qwen3.5-0.8b-generic-cpu:3` zhruba 1 GB vrátila text, ale uviedla, že nebol dodaný obrázok, aj pri vložených dátach aj požiadavke extensie s URL obrázku. Ani jedna víziová cesta neprešla s nainštalovaným Foundry Local runtime. Použite overené cloudové nasadenie s podporou obrázkov pre ukážku vízie, kým neoveríte lokálne porozumenie obrázkom na cieľovom runtime. Úspešné načítanie modelu alebo HTTP 200 nie je dôkazom porozumenia obrazu.

## Spustite Python notebooky

Z koreňového adresára repozitára vytvorte virtuálne prostredie Python 3.12 alebo novšie a potom nainštalujte spevnené závislosti inferencie:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

Na macOS alebo Linux aktivujte pomocou `source .venv/bin/activate`. Pred spustením notebook servera nastavte premenné poskytovateľa. Otvorte notebook z tohto checkoutu a vyberte jadro tohto prostredia. Každý migrovaný notebook vyhľadá [foundry_client.py](../../../code/foundry_client.py) vo svojom pracovnom adresári, ktorý musí byť v checkout. Spúšťajte bunky postupne. Dodatočné spevnené balíčky inštaluje bunková príprava notebooku podľa potreby.

Pred spustením si dôkladne prezrite generovaný kód, najmä bunku `exec` v demonštrácii vízie. Kód nebeží v izolovanom prostredí.

Na spustenie offline kontroly factory a regresie RAG z koreňového adresára repozitára:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Tieto kontroly používajú makrá pre cloudovú inferenciu a vyhľadávanie. Nahrádzajú živé nasadenie alebo prechádzku indeksom nevykonávajú.

## Codespaces a kontinuálna integrácia

Vývojový kontajner repozitára poskytuje Python, nie všetky nástroje pre vývoj extensií. Pre TypeScript príklad najprv nainštalujte Node.js 22 LTS a Azure CLI vo vývojovom prostredí. Prihláste sa pomocou `az login` v Codespaces a nakonfigurujte rovnaké ne-tajné endpointové a nasadzovacie premenné. Cloudová inferencia generuje poplatky Azure; Codespaces neposkytuje bezplatnú inferenciu modelov.

Foundry Local beží na stroji hostiteľskom dla extesní alebo jadra notebooku, nie na počítači vo vašom prehliadači. Nenastavujte Codespaces `localhost` na model bežiaci na vašom notebooku. Použite podporovaný lokálny OS pre lokálnu cestu.

Žiadny príkladový pracovný tok nevyžaduje tajomstvo modelu. Pre bezobslužné cloudové testy používajte federovanú identitu záťaže s príslušnou RBAC a konfiguráciou prostredia; nezavádzajte osobné prístupové tokeny. Offline testy držte oddelene od voliteľných fakturovateľných živých testov.

## Oficiálne referencie API

| Položka | Referencia overená |
|---|---|
| Migrácia OpenAI SDK, balíčky Python a JavaScript | [Sprievodca migráciou](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Endpoint, verziovanie, rozsah tokenov a RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Názvy nasadení Phi a spotreba resource-v1 | [Nasadenie modelov cez Azure CLI alebo Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Životný cyklus aktuálnej cloudovej ponuky | [Plán vyradenia modelov](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` a JavaScript klient | [Podporované jazyky](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| Inštalácia `foundry`, nahrávanie modelov, ID a lokálne API | [Referencie CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Fabrika Python klienta a zamerané kontroly | [Implementácia](../../../code/foundry_client.py), [testy](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->