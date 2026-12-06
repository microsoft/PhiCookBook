# Esegui i campioni Phi migrati con Microsoft Foundry

Questi campioni utilizzano per impostazione predefinita l'SDK OpenAI con i modelli Microsoft Foundry o Microsoft Foundry Local sul tuo dispositivo. Questa raccolta di campioni utilizzava in precedenza i modelli GitHub, ritirati a luglio 2026.

## Configura l'inferenza cloud

1. Usa un abbonamento Azure e crea una risorsa e un progetto in [Microsoft Foundry](https://ai.azure.com). Segui [Distribuisci modelli Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) per distribuire un modello di chat. Distribuisci anche un modello abilitato all'immagine per gli esempi di visione.
2. Chiedi all'amministratore della risorsa di concedere alla tua identità **Cognitive Services OpenAI User** sulla risorsa per l'endpoint OpenAI v1, come descritto nei [prerequisiti v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). L'accesso al progetto da solo non è sufficiente per l'inferenza a livello di risorsa.
3. Installa [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) e accedi con `az login`. Seleziona l'abbonamento contenente la tua risorsa con `az account set --subscription <subscription-id>`.
4. Copia l'endpoint compatibile OpenAI della risorsa dai dettagli della distribuzione. Usa `https://<resource>.openai.azure.com/openai/v1/` o `https://<resource>.services.ai.azure.com/openai/v1/`, non un URL di progetto o un endpoint di inferenza legacy.
5. Nel terminale che avvierà il server del notebook o VS Code, imposta le seguenti variabili. Sostituisci i segnaposto con il nome della risorsa e della distribuzione.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

In bash, usa `export NAME="value"` per le stesse variabili. Gli helper usano `DefaultAzureCredential` e un provider di token rinnovabile con `https://ai.azure.com/.default`. La [API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) incorpora la sua versione nell'URL: non è richiesto un parametro di query `api-version` datato.

Se il tuo ambiente richiede una chiave, imposta esplicitamente `FOUNDRY_AUTH=api-key` e fornisci `FOUNDRY_API_KEY` tramite ambiente di processo o archivio segreto. Una chiave presente non sovrascrive automaticamente Entra ID. Non inserire chiavi nelle impostazioni di VS Code, notebook, celle di output o controllo sorgente. Il [modello ambiente](../../../code/.env.sample) contiene solo segnaposto; Python legge le variabili di processo, non automaticamente file `.env`.

## Scegli il modello equivalente

I nomi di distribuzione sono nomi scelti da te, non ID catalogo. Disponibilità e tipi di distribuzione variano per regione; verifica che la distribuzione selezionata esponga l'API Chat Completions v1 prima di eseguire un esempio.

| Modello precedente | Distribuzione cloud da configurare | Scelta locale |
|---|---|---|
| `Phi-3.5-mini-instruct` | Una distribuzione di `Phi-4-mini-instruct`, o un equivalente chat testuale supportato | Alias `phi-4-mini` |
| `Phi-3.5-vision-instruct` | Una distribuzione di `Phi-4-multimodal-instruct`, o un equivalente con input immagine supportato | Un modello di visione configurato esplicitamente, come `qwen3.5-9b` se elencato con supporto per la visione |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Una distribuzione del modello di ragionamento corrispondente | Un modello di ragionamento catalogato; `phi-4-mini` è solo una baseline istruzioni, non un sostituto equivalente al ragionamento |

Il [catalogo modelli Microsoft](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) documenta le capacità di input di Phi. I modelli solo testo non possono sostituire i modelli di visione. Il campione Copilot non ha strumenti di chiamata funzione: `/gen` e `/image` inviano richieste chat, mentre `/help` continua a usare l'API modello linguistico Copilot VS Code.

> [!IMPORTANT]
> Controlla il [programma di dismissione modelli](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) prima di preparare un workshop. Al 4 dicembre 2026, le offerte cloud Phi-4 elencate sono programmate per essere ritirate il 17 gennaio 2027. Queste mappature descrivono le capacità attuali, non l'indisponibilità indefinita. La sostituzione Managed Compute suggerita non è un endpoint resource-v1 plug-in per questa factory. Seleziona una distribuzione cloud disponibile e compatibile o usa Foundry Local, e rivalida le capacità modello prima del workshop.

## Configura inferenza locale

Segui il [riferimento CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). Su Windows, installa con `winget install Microsoft.FoundryLocal` poi riapri il terminale. Su macOS Apple Silicon, usa `brew tap microsoft/foundrylocal` seguito da `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

In alternativa, `foundry run phi-4-mini` scarica e avvia una chat interattiva. La CLI attuale usa `foundry model load` per inferenza server; non esiste un comando `foundry model run`. Copia l'URL API pubblico e l'ID modello completo caricato, incluso qualsiasi suffisso di versione, invece di passare l'alias all'SDK OpenAI.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

L'endpoint deve essere HTTP loopback. Le richieste locali usano una chiave SDK dummy e non inviano mai credenziali cloud né ricorrono silenziosamente al cloud. Non è richiesto un abbonamento Azure per l'inferenza modello locale.

Per `/image` o un notebook visione, controlla prima `foundry model info qwen3.5-9b`. Se il catalogo segnala supporto visione e l'hardware può caricarlo, esegui `foundry model load qwen3.5-9b` e imposta `FOUNDRY_LOCAL_VISION_MODEL` al suo ID completo caricato. Senza questa variabile, le richieste immagine falliscono per errore di configurazione. Un modello Phi solo testo non sostituisce la comprensione immagini.

### Hardware

Usa un dispositivo Windows x64/Arm64 o macOS Apple Silicon supportato. Una variante CPU compatibile non richiede GPU o NPU dedicate; vedi [Prerequisiti Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Per questo workshop, pianifica **16 GB di RAM di sistema** e spazio libero su disco sufficiente per il modello e runtime selezionati. È una raccomandazione campione, non un minimo certificato dal produttore. Il catalogo ispezionato elenca un download CPU Phi-4-mini di circa 4,8 GB e un download Qwen3.5-9B CUDA di circa 7 GB. Per un test smoke text-only più piccolo, la variante `qwen2.5-0.5b-instruct-generic-cpu:4` è di circa 822 MB e evita dipendenze dal driver GPU; non è un equivalente Phi o qualità ragionamento. La dimensione del download non è RAM o VRAM di picco: lunghezza del contesto, input immagine e provider di esecuzione aggiungono overhead. Le pagine ufficiali non specificano un minimo universale per modello; ispeziona `foundry model info <alias>` e verifica un carico sull'hardware target.

La variante Qwen3.5-9B CUDA caricata sulla macchina di validazione ha fallito l'inferenza con errore cuDNN Flash Attention. Un'alternativa più piccola di circa 1 GB `qwen3.5-0.8b-generic-cpu:3` ha restituito testo ma ha segnalato assenza di immagine fornita, con dati immagine inline e richiesta URL immagine dell'estensione. Nessun percorso visione ha passato il runtime Foundry Local installato. Usa una distribuzione cloud abilitata immagine verificata per la dimostrazione visione finché non valuti la comprensione immagine locale sul runtime target. Caricamento modello riuscito o risposta HTTP 200 non garantiscono comprensione immagine.

## Esegui i notebook Python

Dalla radice del repository, crea un ambiente virtuale Python 3.12 o superiore, quindi installa le dipendenze inferenza bloccate:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

Su macOS o Linux, attiva con `source .venv/bin/activate`. Imposta le variabili provider prima di avviare il server notebook. Apri il notebook da questo checkout e seleziona il kernel di questo ambiente. Ogni notebook migrato individua [foundry_client.py](../../../code/foundry_client.py) nella sua directory di lavoro corrente, che deve essere dentro il checkout. Esegui le celle in ordine. Pacchetti bloccati aggiuntivi sono installati dalla cella setup del notebook se necessario.

Controlla il codice generato prima di eseguirlo, soprattutto la cella `exec` della dimostrazione visione. Non è sandboxed.

Per eseguire i controlli offline factory e regressione RAG dalla radice del repository:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Questi controlli utilizzano mock per inferenza cloud e ricerca. Non sostituiscono una distribuzione live o walkthrough indice.

## Codespaces e integrazione continua

Il devcontainer del repository fornisce Python, non tutti gli strumenti di sviluppo estensione. Per il campione TypeScript, installa Node.js 22 LTS e Azure CLI prima nell'ambiente di sviluppo. Accedi con `az login` dentro Codespaces e configura le stesse variabili endpoint e distribuzione non segrete. L'inferenza cloud comporta costi Azure; Codespaces non fornisce inferenza modello gratuita.

Foundry Local gira sulla macchina che ospita l'estensione o kernel notebook, non sul computer del tuo browser. Non puntare il `localhost` di un Codespace a un modello che gira sul tuo laptop. Usa un OS locale supportato per il percorso on-device.

Nessun workflow campione richiede un segreto modello. Per test cloud non presidiati, usa un'identità workload federata con RBAC e configurazione ambiente adeguata; non introdurre token di accesso personale. Mantieni separati test offline da test live opt-in a pagamento.

## Riferimenti API ufficiali

| Elemento | Riferimento verificato |
|---|---|
| Migrazione SDK OpenAI, pacchetti Python e JavaScript | [Guida alla migrazione](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Endpoint, versionamento, ambito token e RBAC | [API OpenAI v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Nomi distribuzioni Phi e consumo resource-v1 | [Distribuire modelli con Azure CLI o Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Ciclo di vita offerta cloud corrente | [Programma dismissione modelli](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` e client JavaScript | [Lingue supportate](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| Installazione `foundry`, caricamento modello, ID e API locale | [Riferimento CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Factory client Python e controlli specifici | [Implementazione](../../../code/foundry_client.py), [test](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->