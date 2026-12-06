# Assistente di codifica Phi per Visual Studio Code

Crea un partecipante Copilot Chat che genera codice da testo o da un'immagine grafica. Microsoft Foundry Models è il provider predefinito; Microsoft Foundry Local è il provider opzionale on-device.

Questo esempio usava precedentemente GitHub Models, che è stato ritirato a luglio 2026.

## Prerequisiti

Installa Node.js 22 LTS, npm e Visual Studio Code 1.102 o versioni successive con accesso GitHub Copilot Chat. Gli SDK fissati richiedono Node.js 22, anche nell'host delle estensioni. Il comando `/help` usa un modello Copilot; i comandi `/gen` e `/image` usano il provider Foundry selezionato.

Per l'inferenza cloud, serve un abbonamento Azure, una risorsa e un progetto Foundry, distribuzioni modelli di testo e visione compatibili, Azure CLI e accesso **Cognitive Services OpenAI User** sulla risorsa. Segui il [setup condiviso di Foundry](../../../../README-foundry.md) per distribuzione, RBAC, autenticazione Entra ID, mappature modelli, installazione locale, hardware e istruzioni Codespaces.

## Configura ed esegui

1. In un terminale, apri questa cartella dal tuo checkout:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Modifica `.env` con il tuo endpoint risorsa e i nomi distribuzione. Mantieni `MODEL_PROVIDER=foundry` e `FOUNDRY_AUTH=entra`. Accedi con `az login` in questo ambiente. Il debugger legge `.env`; le chiavi non sono salvate nelle impostazioni VS Code. L'endpoint v1 non richiede un'impostazione di versione API datata.
3. Apri questa cartella in VS Code. Esegui `npm run compile`, poi premi **F5** per avviare il Extension Development Host.
4. Nella nuova finestra, apri Copilot Chat e prova `@phicoding /help`, `@phicoding /gen Write a Python sorting function` e `@phicoding /image https://YOUR-HOST/chart.png`. Usa un URL PNG o JPG raggiungibile contenente dati di esempio non sensibili.

Per l'autenticazione con chiave solo se richiesta, imposta esplicitamente `FOUNDRY_AUTH=api-key` e `FOUNDRY_API_KEY` nel tuo `.env` ignorato. Non commettere mai il file.

## Usa Foundry Local

Installa la CLI e ispeziona il catalogo come descritto nel [setup locale](../../../../README-foundry.md#configura-inferenza-locale). Esegui `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` e `foundry model list --loaded --verbose`. Aggiorna `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Sostituisci `PORT` e l'ID modello con l'output della CLI, poi riavvia il Extension Development Host. Phi-4-mini è solo testo. Per `/image`, carica un modello il cui output di `foundry model info` conferma il supporto alla visione, ad esempio `qwen3.5-9b` dove disponibile, e imposta `FOUNDRY_LOCAL_VISION_MODEL` al suo ID completo caricato. Senza questo il comando segnala una configurazione mancante invece di inviare immagini a un modello di testo o al cloud.

## Verifica l'esempio

```powershell
npm run test:unit
npm run lint
npm run package
```

I test unitari mettono alla prova la factory e tutti e tre i gestori di comando con un endpoint HTTP locale simulato e un'API VS Code mock. Non rappresentano una reale inferenza modello o una sessione Copilot reale. Esegui manualmente tutti e tre i comandi sopra sulle tue distribuzioni e modelli locali per verificare l'output generato. `/gen` e `/image` restituiscono codice; non eseguono le funzioni generate.

[SCREENSHOT RICHIESTO: Configurazione Foundry autenticata con Entra e output /gen.]

[SCREENSHOT RICHIESTO: Configurazione modello di visione Foundry Local e output /image.]

## Implementazione e riferimenti

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) mantiene comandi e prompt. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) centralizza la selezione del provider, le credenziali e i nomi modello. Le vecchie impostazioni token sono state rimosse.

Consulta la [guida alla migrazione SDK OpenAI](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), la [riferimento autenticazione v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), il [riferimento Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) e l'[API Chat VS Code](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->