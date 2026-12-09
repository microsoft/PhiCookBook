# Crea un agente Visual Studio Code Copilot Chat con Phi e Microsoft Foundry

Estendi Copilot Chat con `@phicoding`, un partecipante che genera codice da un prompt in linguaggio naturale o da un'immagine di grafico. Usa Microsoft Foundry Models per l'inferenza cloud o Microsoft Foundry Local per l'inferenza on-device.

Questo esempio utilizzava in precedenza GitHub Models, che è stato ritirato nel luglio 2026.

## Esplora i comandi

| Comando | Comportamento |
|---|---|
| `@phicoding /help` | Presenta l'assistente attraverso l'API del modello linguistico VS Code Copilot. Richiede accesso a Copilot. |
| `@phicoding /gen <prompt>` | Genera codice usando il modello di testo configurato. |
| `@phicoding /image <url>` | Genera codice per la ricreazione del grafico utilizzando un modello con capacità di visione e un URL PNG o JPG. |

La registrazione del partecipante, i prompt e i parametri di generazione sono in [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). Questi comandi restituiscono testo generato, non chiamate a strumenti eseguibili. Revisiona il codice generato prima di eseguirlo.

## Configura i modelli

Segui la [configurazione Foundry e le mappature dei modelli](../../../../code/README-foundry.md). I prerequisiti cloud sono un abbonamento Azure, una risorsa Foundry e un progetto, deployment compatibili per modelli di testo e immagine, e l'accesso **Cognitive Services OpenAI User** sulla risorsa per l'endpoint OpenAI v1. Accedi con `az login`. Entra ID è il predefinito; una chiave API è un fallback esplicito.

Il precedente modello `Phi-3.5-mini-instruct` corrisponde a un deployment di testo come `Phi-4-mini-instruct`. Il precedente `Phi-3.5-vision-instruct` corrisponde a un deployment con capacità visiva come `Phi-4-multimodal-instruct`. Verifica la disponibilità regionale e il supporto endpoint v1 per il deployment scelto; il valore configurato è il nome del deployment, non un ID modello prefissato dal provider.

Per uso locale, installa Foundry Local e ispeziona il suo catalogo. Inizia con `foundry model load phi-4-mini` per il testo. Per immagini, seleziona un modello che pubblicizzi esplicitamente supporto alla visione, come `qwen3.5-9b` dove disponibile. I requisiti hardware e di download sono descritti nella configurazione condivisa; non sostituire un modello solo testo per `/image`.

## Esegui l'estensione

1. Clona questo repository e apri [la cartella dell'estensione](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) in Visual Studio Code.
2. Installa Node.js 22 LTS e npm. Nella cartella dell'estensione, esegui `npm ci`.
3. Copia `.env.sample` in `.env`. Imposta `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` e `FOUNDRY_VISION_DEPLOYMENT`, oppure seleziona `MODEL_PROVIDER=foundry-local` e configura l'endpoint locale e gli ID modello caricati completamente.
4. Esegui `npm run compile`, poi premi **F5**. Nell'Extension Development Host, apri Copilot Chat e prova i tre comandi sopra.

Il [README dell'esempio](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) contiene passaggi completi di configurazione e validazione. Il debugger legge il `.env` ignorato; i segreti non sono più nei settaggi di VS Code.

## Comprendi il client

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) è l'unico factory provider. Usa l'SDK OpenAI e `DefaultAzureCredential` con un token provider a aggiornamento automatico per l'inferenza cloud. L'inferenza locale usa un endpoint compatibile OpenAI in loopback senza credenziali cloud. Il factory rifiuta impostazioni mancanti e non fa mai fallback silenzioso tra provider.

L'endpoint cloud v1 termina con `/openai/v1/`; un parametro datato `api-version` non è necessario. Consulta la [guida ufficiale alla migrazione](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) e la [riferimento autenticazione v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Prova le dimostrazioni Python correlate:

- [Genera codice da un prompt](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Genera codice da un'immagine di grafico](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Screenshot e riferimenti

Gli screenshot del vecchio provider non descrivono più la configurazione e non sono mostrati qui.

[SCREENSHOT NECESSARIO: endpoint deployment Foundry e configurazione estensione autenticata Entra.]

[SCREENSHOT NECESSARIO: @phicoding /help e /gen nell'Extension Development Host.]

[SCREENSHOT NECESSARIO: @phicoding /image usando un modello Foundry Local con capacità visiva.]

- [Riferimento CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Crea un'estensione VS Code](https://code.visualstudio.com/api/get-started/your-first-extension).
- [API Chat di VS Code](https://code.visualstudio.com/api/extension-guides/chat).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->