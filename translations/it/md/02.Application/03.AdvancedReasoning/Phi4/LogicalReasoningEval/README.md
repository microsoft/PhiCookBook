# Valutazione del ragionamento deduttivo e abduttivo con Phi-4-mini-reasoning

Prima di eseguire i comandi di configurazione, scarica [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) e [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) e salva entrambi nella stessa cartella del notebook. Usa questa cartella come directory di lavoro del kernel del notebook.

Questo esempio misura quanto bene Phi-4-mini-reasoning gestisce il ragionamento **logico**, a differenza della matematica, e mostra come scoprire *dove* fallisce. Usa due piccoli benchmark aperti costruiti da fatti e regole sintetiche:

| Compito | Domanda | Dataset |
|---|---|---|
| **Deduttivo** | Dato fatti e regole, un'affermazione è Vera o Falsa? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), profondità 2-5 (MIT) |
| **Abduttivo** | Dato fatti, regole e un'osservazione che non segue, quale singolo fatto mancante la spiega? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), divisione *Semplice* (MIT) |

Il codice di valutazione comunica con qualsiasi **end point compatibile con OpenAI**, quindi funziona senza modifiche con [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM o un deployment Microsoft Foundry.

## File

| File | Cosa fa |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Guida passo passo: scegli un end point, carica dati, esegui, leggi la suddivisione di precisione e errori (elementi 80, pochi minuti su una GPU) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Caricamento dati, prompt, parsing risposte, punteggio e classificazione errori. Anche uno strumento da riga di comando per esecuzioni più grandi |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Avvio rapido

Esegui l'avvio rapido dalla cartella sorgente canonica `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval`, che contiene `reasoning_eval.py` e `requirements.txt`. Se apri il notebook localizzato, imposta la directory di lavoro del kernel sulla stessa cartella canonica prima di eseguire le celle che importano l’helper condiviso.

Esegui i comandi CLI autonomi dalla directory originale della lezione [LogicalReasoningEval](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/).

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Per Foundry Local o Ollama, vedi la prima cella del notebook. I file di test sono scaricati una volta dalle fonti sopra e memorizzati in cache in `./data`. I campioni sono estratti con seme fisso, così ogni modello vede gli stessi elementi.

## Risultati

Esecuzione completa con 200 quesiti deduttivi (50 per livello di profondità, con etichette True/False bilanciate) e 200 quesiti abduttivi (100 di tipo Animal, 100 di tipo Person). I modelli sono stati eseguiti con vLLM su una sola A100.

* **Phi-4-mini-reasoning**: impostazioni di campionamento dal modello (temperature 0.8, top-p 0.95), `max_tokens` 12288, media ± deviazione standard su 3 esecuzioni.
* **Phi-4-mini-instruct**: stessi prompt, decodifica greedy, `max_tokens` 4096, esecuzione 1, inclusa come base non di ragionamento.

| Fetta | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abduttivo (tutti)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abduttivo / Animale | 100 | 87.3 ± 7.2 | 66.0 |
| Abduttivo / Persona | 100 | 89.0 ± 1.7 | 62.0 |
| **Deduttivo (tutti)** | 200 | 74.0 ± 2.8 | **78.5** |
| Deduttivo / profondità 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Deduttivo / profondità 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Deduttivo / profondità 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Deduttivo / profondità 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Deduttivo / regole **con negazione** | 93 | **56.3 ± 3.8** | 64.5 |
| Deduttivo / regole senza negazione | 107 | 89.4 ± 1.9 | 90.7 |

Sono campioni piccoli (n = 50 per profondità), quindi considera differenze di pochi punti come rumore.

### Cosa mostrano i numeri

1. **Il modello di ragionamento offre un vantaggio evidente nell’abduzione** (+24 punti). Il problema principale del modello instruct non è una congettura errata. In 52 casi su 200 risponde `None`, sostenendo che l’osservazione sia già deducibile e rifiutando così la premessa del compito. Phi-4-mini-reasoning non lo fa quasi mai.
2. **La negazione è il punto debole per la deduzione.** Senza negazione, entrambi i modelli sono vicino al 90%. Con regole come `If someone is not big then they are poor`, che devono essere lette con l'assunzione di mondo chiuso (*non derivabile* significa *falso*), Phi-4-mini-reasoning scende a 56%, vicino al caso. Le tracce mostrano che mescola interpretazioni a mondo chiuso e aperto ("il gatto potrebbe non essere potente") all'interno di una stessa catena.
3. **Pensare di più è un segnale d'allarme.** Nelle tre esecuzioni, la lunghezza mediana di completamento delle risposte *errate* è 2.6× di quella corretta negli elementi deduttivi (3,912 vs 1,516 token) e 4.2× negli elementi abduttivi (7,076 vs 1,667). Un budget di token è un segnale di confidenza economico: tracce lunghe meritano un secondo sguardo o un nuovo tentativo.
4. **La troncatura è rara a 12k token** (4-8 di 400 per esecuzione). Con un budget `max_tokens` minore diventa una vera fonte d'errori, quindi verifica `finish_reason` prima di dare la colpa al modello. Una risposta tagliata a `max_tokens` conta solo se aveva già scritto la linea finale nella risposta.
5. **Effettua il parsing con cautela.** In 2-5% delle risposte, Phi-4-mini-reasoning chiude il ragionamento con un tag malformato (per esempio `</roll`) e poi dà una linea `Final answer:` normale. I parser leggono l'ultima linea di risposta invece di affidarsi a un `</think>` ben formato, e funzionano sia che il server restituisca o meno il tag di apertura `<think>`.

## Tipi di errore

`reasoning_eval.py` etichetta ogni risposta sbagliata, così puoi contare le modalità di errore invece di leggere 400 tracce:

| Compito | Tipo di errore | Significato |
|---|---|---|
| deduttivo | `false_positive` / `false_negative` | ha risposto Vero a una affermazione Falsa / Falso a una Vera |
| abduttivo | `wrong_attribute` | entità giusta, proprietà sbagliata |
| abduttivo | `wrong_entity` | un fatto su un'entità diversa |
| abduttivo | `restated_known_fact` | "ha spiegato" l'osservazione con un fatto già nel contesto |
| abduttivo | `denied_missing_fact` | ha risposto "Nessuno", affermando che l'osservazione già segue |
| entrambi | `truncated` / `no_answer` | interrotto a `max_tokens` o nessuna linea finale analizzabile |

## Adattamento dell'esempio

* **Un altro modello**: cambia `MODEL` (o `--model`). Phi-4-reasoning, Phi-4-reasoning-plus e checkpoint fine-tuned funzionano finché sono serviti dietro un'API compatibile con OpenAI.
* **I tuoi dati**: scrivi un loader che restituisca oggetti `Example` (`context`, `question`, `answer`). Prompt, parser e report restano gli stessi.
* **Esecuzioni più grandi**: aumenta `per_depth` / `per_domain`. Ogni profondità PARARULE-Plus ha circa 2,700 elementi di test e ogni dominio AbductionRules circa 600 contesti.

## Limitazioni

* I dati sintetici basati su regole verificano il rispetto delle regole, non la conoscenza del mondo. Non interpretare i punteggi come capacità generali di ragionamento.
* La valutazione abduttiva è corrispondenza esatta dopo normalizzazione. La divisione *Semplice* ha una singola spiegazione valida per osservazione, mantenendo l’equità, ma le divisioni confuse avrebbero bisogno di un verificatore che accerti se un fatto previsto realmente implica l'osservazione.
* I risultati sopra vengono da un solo template di prompt. La formulazione del prompt influenza entrambi i modelli, soprattutto su come viene spiegata l'assunzione di mondo chiuso.

## Riferimenti

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [scheda modello Phi-4-mini-reasoning](https://huggingface.co/microsoft/Phi-4-mini-reasoning) e [rapporto tecnico](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->