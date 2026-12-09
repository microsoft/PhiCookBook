# Bewertung von deduktivem und abduktivem Denken mit Phi-4-mini-reasoning

Dieses Beispiel misst, wie gut Phi-4-mini-reasoning **logisches** Denken bewältigt, im Gegensatz zu Mathematik, und zeigt, wie man herausfindet, *wo* es versagt. Es verwendet zwei kleine, offene Benchmarks, die aus synthetischen Fakten und Regeln erstellt wurden:

| Aufgabe | Frage | Datensatz |
|---|---|---|
| **Deduktiv** | Gegeben Fakten und Regeln, ist eine Aussage wahr oder falsch? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), Tiefe 2-5 (MIT) |
| **Abduktiv** | Gegeben Fakten, Regeln und eine Beobachtung, die nicht folgt, welcher einzelne fehlende Fakt erklärt sie? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), *Simple* Split (MIT) |

Der Evaluierungscode kommuniziert mit jedem **zu OpenAI kompatiblen Endpunkt** und kann daher unverändert mit [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM oder einer Microsoft Foundry-Bereitstellung ausgeführt werden.

## Dateien

| Datei | Funktionsweise |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Schritt-für-Schritt-Anleitung: Endpunkt wählen, Daten laden, ausführen, Genauigkeitsaufgliederung und Fehler anschauen (80 Items, wenige Minuten auf einer GPU) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Datenladen, Prompts, Antwortparsing, Bewertung und Fehlerklassifikation. Auch ein CLI-Tool für größere Läufe |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Schnellstart

Führen Sie den Schnellstart aus dem kanonischen Quellordner `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval` des Repositorys aus. Er enthält `reasoning_eval.py` und `requirements.txt`. Verwenden Sie diesen Ordner als Arbeitsverzeichnis des lokalisierten Notebookkernels.

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Für Foundry Local oder Ollama siehe die erste Zelle des Notebooks. Testdateien werden einmalig von den oben genannten Quellen heruntergeladen und im `./data` zwischengespeichert. Samples werden mit einem festen Seed gezogen, sodass jedes Modell dieselben Items sieht.

## Ergebnisse

Vollständiger Lauf: 200 deduktive Items (50 pro Tiefe, ausgewogen wahr/falsch) und 200 abduktive Items (100 Tier, 100 Person), ausgeführt mit vLLM auf einer A100.

* **Phi-4-mini-reasoning**: Sampling-Einstellungen aus der Modellkarte (Temperatur 0.8, Top-p 0.95), `max_tokens` 12288, Mittelwert ± Std. über 3 Läufe.
* **Phi-4-mini-instruct**: gleiche Prompts, Greedy-Decoding, `max_tokens` 4096, 1 Lauf, als Nicht-Denkbaseline aufgenommen.

| Ausschnitt | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abduktiv (gesamt)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abduktiv / Tier | 100 | 87.3 ± 7.2 | 66.0 |
| Abduktiv / Person | 100 | 89.0 ± 1.7 | 62.0 |
| **Deduktiv (gesamt)** | 200 | 74.0 ± 2.8 | **78.5** |
| Deduktiv / Tiefe 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Deduktiv / Tiefe 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Deduktiv / Tiefe 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Deduktiv / Tiefe 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Deduktiv / Regeln **mit Negation** | 93 | **56.3 ± 3.8** | 64.5 |
| Deduktiv / Regeln ohne Negation | 107 | 89.4 ± 1.9 | 90.7 |

Dies sind kleine Stichproben (n = 50 pro Tiefe), behandeln Sie Unterschiede von wenigen Punkten daher als Rauschen.

### Was die Zahlen zeigen

1. **Abduktion ist der Bereich, in dem das Denkmodell deutlich hilft** (+24 Punkte). Das Hauptversagen des Instruct-Modells ist keine falsche Vermutung. In 52 von 200 Fällen antwortet es mit `None`, besteht darauf, dass die Beobachtung bereits folgt und lehnt die Prämisse der Aufgabe ab. Phi-4-mini-reasoning macht das fast nie.
2. **Negation ist die Schwachstelle der Deduktion.** Ohne Negation sind beide Modelle nahe bei 90%. Mit Regeln wie `If someone is not big then they are poor`, die unter der Closed-World-Annahme gelesen werden müssen (*nicht ableitbar* bedeutet *falsch*), fällt Phi-4-mini-reasoning auf 56 %, nahe am Zufall. Die Spuren zeigen, dass es eine Mischung aus Closed- und Open-World-Lesen („die Katze könnte nicht mächtig sein“) innerhalb einer Kette anwendet.
3. **Mehr Nachdenken ist ein Warnsignal.** Über die drei Läufe hinweg ist die mittlere Antwortlänge bei falschen Antworten 2,6× so lang wie bei richtigen bei deduktiven Items (3.912 vs. 1.516 Tokens) und 4,2× bei abduktiven Items (7.076 vs. 1.667). Ein Token-Budget ist ein günstiges Vertrauenssignal: lange Spuren sind eine Prüfung oder einen erneuten Versuch wert.
4. **Abkappen ist bei 12k Tokens selten** (4-8 von 400 pro Lauf). Mit einem kleineren `max_tokens`-Budget wird es zu einer echten Fehlerquelle, prüfen Sie daher `finish_reason` bevor Sie das Modell beschuldigen. Eine bei `max_tokens` abgeschnittene Antwort zählt nur, wenn sie bereits ihre letzte Antwortzeile geschrieben hatte.
5. **Parse defensiv.** In 2-5 % der Antworten schließt Phi-4-mini-reasoning sein Denken mit einem fehlerhaften Tag ab (zum Beispiel `</roll`) und gibt dann eine normale `Final answer:`-Zeile aus. Die Parser lesen stattdessen die letzte Antwortzeile und verlassen sich nicht auf ein wohlgeformtes `</think>`, und sie funktionieren unabhängig davon, ob der Server das öffnende `<think>`-Tag zurückgibt.

## Fehlertypen

`reasoning_eval.py` kennzeichnet jede falsche Antwort, so dass Sie Versagensarten zählen können, anstatt 400 Spuren zu lesen:

| Aufgabe | Fehlertyp | Bedeutung |
|---|---|---|
| deduktiv | `false_positive` / `false_negative` | Wahr für eine falsche Aussage / Falsch für eine wahre Antwort |
| abduktiv | `wrong_attribute` | richtige Entität, falsche Eigenschaft |
| abduktiv | `wrong_entity` | ein Fakt über eine andere Entität |
| abduktiv | `restated_known_fact` | „erklärte“ die Beobachtung mit einem bereits kontextuellen Fakt |
| abduktiv | `denied_missing_fact` | Antwortete „None“, behauptete, die Beobachtung folge bereits |
| beide | `truncated` / `no_answer` | bei `max_tokens` abgebrochen oder keine parsebare letzte Zeile |

## Anpassung des Samples

* **Anderes Modell**: Ändern Sie `MODEL` (oder `--model`). Phi-4-reasoning, Phi-4-reasoning-plus und feingetunte Checkpoints funktionieren, solange sie hinter einer OpenAI-kompatiblen API bedient werden.
* **Eigene Daten**: Schreiben Sie einen Loader, der `Example`-Objekte zurückgibt (`context`, `question`, `answer`). Die Prompts, Parser und Berichte bleiben gleich.
* **Größere Läufe**: Erhöhen Sie `per_depth` / `per_domain`. Jede PARARULE-Plus-Tiefe hat etwa 2.700 Testitems und jeder AbductionRules-Bereich etwa 600 Kontexte.

## Einschränkungen

* Synthetische regelbasierte Daten prüfen Regelbefolgung, nicht Weltwissen. Lesen Sie die Scores nicht als allgemeine Denkfähigkeit.
* Abduktive Bewertung ist exakte Übereinstimmung nach Normalisierung. Der *Simple* Split hat eine einzelne gültige Erklärung pro Beobachtung, was dies fair hält, aber die verwirrten Splits würden einen Prüfer erfordern, der überprüft, ob ein vorhergesagter Fakt tatsächlich die Beobachtung impliziert.
* Die obigen Ergebnisse stammen aus einer Promptvorlage. Die Formulierung der Prompts beeinflusst beide Modelle, besonders wie die Closed-World-Annahme erklärt wird.

## Referenzen

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock und Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann und Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Phi-4-mini-reasoning Modellkarte](https://huggingface.co/microsoft/Phi-4-mini-reasoning) und [Technischer Bericht](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->