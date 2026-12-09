# AGENTS.md

## Panoramica del progetto

PhiCookBook è un repository completo di ricette che contiene esempi pratici, esercitazioni e documentazione per lavorare con la famiglia di Small Language Models (SLM) Phi di Microsoft. Il repository illustra vari casi d'uso, tra cui inferenza, fine-tuning, quantizzazione, implementazioni RAG e applicazioni multimodali su piattaforme e framework diversi.

**Tecnologie principali:**
- **Linguaggi:** Python, C#/.NET, JavaScript/Node.js
- **Framework:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Piattaforme:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Tipi di modelli:** Phi-3, Phi-3.5, Phi-4 (varianti di testo, visione, multimodali e di ragionamento)

**Struttura del repository:**
- `/code/` - Esempi di codice funzionanti e implementazioni di esempio
- `/md/` - Documentazione dettagliata, esercitazioni e guide pratiche  
- `/translations/` - Traduzioni in più lingue (oltre 50 lingue tramite flusso di lavoro automatizzato)
- `/.devcontainer/` - Configurazione del contenitore di sviluppo (Python 3.12 con Ollama)

## Configurazione dell'ambiente di sviluppo

### Uso di GitHub Codespaces o Dev Containers (consigliato)

1. Apri in GitHub Codespaces (il metodo più rapido):
   - Fai clic sul badge "Open in GitHub Codespaces" nel README
   - Il contenitore si configura automaticamente con Python 3.12 e Ollama con Phi-3

2. Apri in VS Code Dev Containers:
   - Usa il badge "Open in Dev Containers" nel README
   - Il contenitore richiede almeno 16 GB di memoria host

### Configurazione locale

**Prerequisiti:**
- Python 3.12 o versioni successive
- .NET 8.0 SDK (per gli esempi C#)
- Node.js 18+ e npm (per gli esempi JavaScript)
- Consigliati almeno 16 GB di RAM

**Installazione:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Per gli esempi Python:**
Vai alle directory degli esempi specifici e installa le dipendenze:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**Per gli esempi .NET:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**Per gli esempi JavaScript/Web:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## Organizzazione del repository

### Esempi di codice (`/code/`)

- **01.Introduce/** - Introduzioni di base ed esempi per iniziare
- **03.Finetuning/** e **04.Finetuning/** - Esempi di fine-tuning con vari metodi
- **03.Inference/** - Esempi di inferenza su hardware diversi (AIPC, MLX)
- **06.E2E/** - Esempi di applicazioni end-to-end
- **07.Lab/** - Implementazioni sperimentali/di laboratorio
- **08.RAG/** - Esempi di generazione aumentata dal recupero (RAG)
- **09.UpdateSamples/** - Esempi aggiornati di recente

### Documentazione (`/md/`)

- **01.Introduction/** - Guide introduttive, configurazione dell'ambiente e guide alle piattaforme
- **02.Application/** - Esempi di applicazioni organizzati per tipo (testo, codice, visione, audio e così via)
- **02.QuickStart/** - Guide rapide per Microsoft Foundry e OpenAI SDK (`GitHubModel_QuickStart.md` è stato migrato dopo il ritiro di GitHub Models)
- **03.FineTuning/** - Documentazione ed esercitazioni sul fine-tuning
- **04.HOL/** - Laboratori pratici (include esempi .NET)

### Formati dei file

- **Notebook Jupyter (`.ipynb`)** - Esercitazioni Python interattive contrassegnate con 📓 nel README
- **Script Python (`.py`)** - Esempi Python autonomi
- **Progetti C# (`.csproj`, `.sln`)** - Applicazioni ed esempi .NET
- **JavaScript (`.js`, `package.json`)** - Esempi basati sul Web e su Node.js
- **Markdown (`.md`)** - Documentazione e guide

## Uso degli esempi

### Esecuzione dei notebook Jupyter

La maggior parte degli esempi è fornita sotto forma di notebook Jupyter:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Esecuzione degli script Python

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### Esecuzione degli esempi .NET

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Oppure compila l'intera soluzione:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### Esecuzione degli esempi JavaScript/Web

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Test

Questo repository contiene esempi di codice ed esercitazioni, anziché un progetto software tradizionale con test unitari. La convalida viene in genere eseguita tramite:

1. **Esecuzione degli esempi** - Ogni esempio dovrebbe essere eseguito senza errori
2. **Verifica dei risultati** - Controlla che le risposte del modello siano appropriate
3. **Esecuzione delle esercitazioni** - Le guide passo passo dovrebbero funzionare come documentato

**Approccio di convalida comune:**
- Verifica l'esecuzione degli esempi nell'ambiente di destinazione
- Verifica che le dipendenze vengano installate correttamente
- Controlla che i modelli vengano scaricati/caricati correttamente
- Conferma che il comportamento previsto corrisponda alla documentazione

## Stile e convenzioni del codice

### Linee guida generali

- Gli esempi devono essere chiari, ben commentati e formativi
- Segui le convenzioni specifiche del linguaggio (PEP 8 per Python, standard C# per .NET)
- Mantieni gli esempi incentrati sulla dimostrazione di specifiche funzionalità dei modelli Phi
- Includi commenti che spieghino i concetti chiave e i parametri specifici del modello

### Standard per la documentazione

**Formattazione degli URL:**
- Usa il formato `[text](../../url)` senza spazi aggiuntivi
- Link relativi: usa `./` per la directory corrente, `../` per la directory padre
- Non usare localizzazioni specifiche per paese negli URL (evita `/en-us/`, `/en/`)

**Immagini:**
- Archivia tutte le immagini nella directory `/imgs/`
- Usa nomi descrittivi con caratteri inglesi, numeri e trattini
- Esempio: `phi-3-architecture.png`

**File Markdown:**
- Fai riferimento a esempi effettivamente funzionanti nella directory `/code/`
- Mantieni la documentazione sincronizzata con le modifiche al codice
- Usa l'emoji 📓 per contrassegnare i link ai notebook Jupyter nel README

### Organizzazione dei file

- Gli esempi di codice in `/code/` sono organizzati per argomento/funzionalità
- La documentazione in `/md/` rispecchia la struttura del codice, ove applicabile
- Tieni i file correlati (notebook, script, configurazioni) insieme nelle sottodirectory

## Linee guida per le pull request

### Prima di inviare

1. **Crea un fork del repository** nel tuo account
2. **Separa le PR per tipo:**
   - Correzioni di bug in una PR
   - Aggiornamenti alla documentazione in un'altra
   - Nuovi esempi in PR separate
   - Le correzioni di refusi possono essere raggruppate

3. **Gestisci i conflitti di merge:**
   - Aggiorna il tuo branch locale `main` prima di apportare modifiche
   - Sincronizzati spesso con il repository upstream

4. **PR di traduzione:**
   - Devono includere le traduzioni di TUTTI i file della cartella
   - Mantieni una struttura coerente con la lingua originale

### Controlli obbligatori

Le PR avviano automaticamente i flussi di lavoro GitHub per convalidare:

1. **Convalida dei percorsi relativi** - Tutti i link interni devono funzionare
   - Prova i link localmente: Ctrl+clic in VS Code
   - Usa i suggerimenti sui percorsi di VS Code (`./` o `../`)

2. **Controllo delle localizzazioni negli URL** - Gli URL Web non devono contenere localizzazioni di paesi
   - Rimuovi `/en-us/`, `/en/` o altri codici di lingua
   - Usa URL internazionali generici

3. **Controllo degli URL non funzionanti** - Tutti gli URL devono restituire lo stato 200
   - Verifica che i link siano accessibili prima dell'invio
   - Nota: alcuni errori possono essere dovuti a restrizioni di rete

### Formato del titolo della PR

```
[component] Brief description
```

Esempi:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Modelli di sviluppo comuni

### Uso dei modelli Phi

**Caricamento dei modelli:**
- Gli esempi usano vari framework: Transformers, ONNX Runtime, MLX, OpenVINO
- In genere, i modelli vengono scaricati da Hugging Face o Azure oppure eseguiti localmente con Foundry Local
- Verifica la compatibilità del modello con il tuo hardware (CPU, GPU, NPU)

**Modelli di inferenza:**
- Generazione di testo: la maggior parte degli esempi usa varianti chat/instruct
- Visione: Phi-3-vision e Phi-4-multimodal per la comprensione delle immagini
- Audio: Phi-4-multimodal supporta input audio
- Ragionamento: varianti Phi-4-reasoning per attività di ragionamento avanzato

### Note specifiche per piattaforma

**Microsoft Foundry:**
- Richiede una sottoscrizione Azure e chiavi API
- Vedi `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (ritirato):**
- GitHub Models è stato ritirato il 30 luglio 2026 e l'SDK beta `azure-ai-inference` il 26 agosto 2026; non aggiungere nuovi esempi che li usino
- Usa invece l'SDK `openai` con un endpoint Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) o Foundry Local
- Vedi `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Inferenza locale:**
- ONNX Runtime: inferenza multipiattaforma ottimizzata
- Ollama: gestione semplice dei modelli locali (preconfigurato nel contenitore di sviluppo)
- Apple MLX: ottimizzato per Apple Silicon

## Risoluzione dei problemi

### Problemi comuni

**Problemi di memoria:**
- I modelli Phi richiedono una quantità significativa di RAM (soprattutto le varianti di visione/multimodali)
- Usa modelli quantizzati negli ambienti con risorse limitate
- Vedi `/md/01.Introduction/04/QuantifyingPhi.md`

**Conflitti tra dipendenze:**
- Gli esempi Python possono avere requisiti specifici di versione
- Usa ambienti virtuali per ogni esempio
- Controlla i singoli file `requirements.txt`

**Errori di download dei modelli:**
- Il download di modelli di grandi dimensioni può andare in timeout con connessioni lente
- Valuta l'uso di ambienti cloud (Codespaces, Azure)
- Controlla la cache di Hugging Face: `~/.cache/huggingface/`

**Problemi con i progetti .NET:**
- Assicurati che .NET 8.0 SDK sia installato
- Usa `dotnet restore` prima di compilare
- Alcuni progetti hanno configurazioni specifiche per CUDA (Debug_Cuda)

**Esempi JavaScript/Web:**
- Usa Node.js 18+ per garantire la compatibilità
- Svuota `node_modules` e reinstalla se i problemi persistono
- Controlla la console del browser per eventuali problemi di compatibilità con WebGPU

### Come ottenere aiuto

- **Discord:** Unisciti al server Discord della community Microsoft Foundry
- **Problemi GitHub:** Segnala bug e problemi nel repository
- **Discussioni GitHub:** Fai domande e condividi conoscenze

## Contesto aggiuntivo

### IA responsabile

Tutti gli utilizzi dei modelli Phi devono rispettare i principi di IA responsabile di Microsoft:
- Equità, affidabilità, sicurezza
- Privacy e protezione  
- Inclusività, trasparenza, responsabilità
- Usa Azure AI Content Safety per le applicazioni di produzione
- Vedi `/md/01.Introduction/01/01.AISafety.md`

### Traduzioni

- Oltre 50 lingue supportate tramite GitHub Action automatizzata
- Traduzioni nella directory `/translations/`
- Gestite dal flusso di lavoro co-op-translator
- Non modificare manualmente i file tradotti (vengono generati automaticamente)

### Contributi

- Segui le linee guida in `CONTRIBUTING.md`
- Accetta il Contributor License Agreement (CLA)
- Rispetta il Microsoft Open Source Code of Conduct
- Non includere credenziali o informazioni di sicurezza nei commit

### Supporto multilingue

Questo è un repository poliglotta con esempi in:
- **Python** - Flussi di lavoro ML/AI, notebook Jupyter, fine-tuning
- **C#/.NET** - Applicazioni aziendali, integrazione con ONNX Runtime
- **JavaScript** - IA basata sul Web, inferenza nel browser con WebGPU

Scegli il linguaggio più adatto al tuo caso d'uso e alla destinazione di distribuzione.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->