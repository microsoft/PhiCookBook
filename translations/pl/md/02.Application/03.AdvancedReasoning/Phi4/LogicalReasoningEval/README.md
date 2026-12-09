# Ocena rozumowania dedukcyjnego i abdukcyjnego za pomocą Phi-4-mini-reasoning

Przed uruchomieniem poleceń konfiguracji pobierz [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) i [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) oraz zapisz oba pliki w tym samym folderze co notes. Użyj tego folderu jako katalogu roboczego jądra notesu.

Ten przykład mierzy, jak dobrze Phi-4-mini-reasoning radzi sobie z **logiczny** rozumowaniem, a nie matematyką, i pokazuje, *gdzie* zawodzi. Korzysta z dwóch małych, otwartych benchmarków zbudowanych z syntetycznych faktów i reguł:

| Zadanie | Pytanie | Zbiór danych |
|---|---|---|
| **Dedukcyjne** | Biorąc pod uwagę fakty i reguły, czy zdanie jest prawdziwe czy fałszywe? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), głębokość 2-5 (MIT) |
| **Abdukcyjne** | Biorąc pod uwagę fakty, reguły i obserwację, która nie wynika, który pojedynczy brakujący fakt ją wyjaśnia? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), *Prosty* podział (MIT) |

Kod oceny komunikuje się z dowolnym **kompatybilnym z OpenAI punktem końcowym**, więc działa bez zmian przeciwko [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM lub wdrożeniu Microsoft Foundry.

## Pliki

| Plik | Co robi |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Przewodnik krok po kroku: wybierz punkt końcowy, załaduj dane, uruchom, przeczytaj rozkład dokładności i błędy (elementy 80, kilka minut na jednym GPU) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Ładowanie danych, podpowiedzi, analiza odpowiedzi, punktacja i klasyfikacja błędów. Również narzędzie wiersza poleceń do większych uruchomień |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Szybki start

Uruchom szybki start z kanonicznego folderu źródłowego `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval`, który zawiera `reasoning_eval.py` i `requirements.txt`. Jeśli otwierasz lokalizowany notebook, ustaw jego katalog roboczy jądra na ten sam kanoniczny folder przed uruchomieniem komórek importujących wspólną pomoc.

Samodzielne polecenia CLI uruchamiaj z oryginalnego katalogu lekcji [LogicalReasoningEval](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/).

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Dla Foundry Local lub Ollama zobacz pierwszą komórkę notebooka. Pliki testowe są pobierane raz z powyższych źródeł i buforowane w `./data`. Próbki są losowane z ustalonym seedem, więc każdy model widzi te same elementy.

## Wyniki

Pełna ewaluacja obejmowała 200 zadań dedukcyjnych (po 50 na poziom głębokości, ze zrównoważonym rozkładem etykiet True/False) oraz 200 zadania abdukcyjne (100 typu Animal i 100 typu Person). Modele udostępniono przez vLLM na pojedynczej karcie A100.

* **Phi-4-mini-reasoning**: ustawienia próbkowania z karty modelu (temperatura 0.8, top-p 0.95), `max_tokens` 12288, średnia ± odchylenie standardowe dla 3 uruchomień.
* **Phi-4-mini-instruct**: te same podpowiedzi, chciwe dekodowanie, `max_tokens` 4096, uruchomienie 1, uwzględnione jako baza bez rozumowania.

| Wycinka | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abdukcyjne (wszystkie)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abdukcyjne / Zwierzę | 100 | 87.3 ± 7.2 | 66.0 |
| Abdukcyjne / Osoba | 100 | 89.0 ± 1.7 | 62.0 |
| **Dedukcyjne (wszystkie)** | 200 | 74.0 ± 2.8 | **78.5** |
| Dedukcyjne / głębokość 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Dedukcyjne / głębokość 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Dedukcyjne / głębokość 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Dedukcyjne / głębokość 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Dedukcyjne / reguły **z negacją** | 93 | **56.3 ± 3.8** | 64.5 |
| Dedukcyjne / reguły bez negacji | 107 | 89.4 ± 1.9 | 90.7 |

To są małe próbki (n = 50 na głębokość), więc różnice kilku punktów traktuj jak szum.

### Co pokazują liczby

1. **Abdukcja to obszar, gdzie model rozumowania wyraźnie pomaga** (+24 punktów). Główna wada modelu instrukcyjnego to nie błędne odgadnięcie. W 52 z 200 przypadków odpowiada `None`, twierdząc, że obserwacja już wynika i odrzucając założenie zadania. Phi-4-mini-reasoning prawie nigdy tego nie robi.
2. **Negacja to słaby punkt dedukcji.** Bez negacji oba modele mają blisko 90%. Przy regułach takich jak `If someone is not big then they are poor`, które muszą być czytane pod założeniem świata zamkniętego (*nie da się wyprowadzić* oznacza *fałsz*), Phi-4-mini-reasoning spada do 56%, blisko losowego trafienia. Ślady pokazują mieszanie czytania świata zamkniętego i otwartego ("kot może nie być potężny") w jednej ścieżce.
3. **Dłuższe rozumowanie to sygnał ostrzegawczy.** W trzech uruchomieniach mediana długości *błędnych* odpowiedzi w zadaniach dedukcyjnych wyniosła 2.6× mediany dla poprawnych odpowiedzi (3,912 wobec 1,516 tokenów), a w zadaniach abdukcyjnych 4.2× tej wartości (7,076 wobec 1,667 tokenów). Budżet tokenów daje prostą wskazówkę co do pewności odpowiedzi: długie ślady rozumowania warto ponownie przejrzeć lub wykonać kolejną próbę.
4. **Obcinanie jest rzadkie przy 12k tokenach** (4-8 z 400 na wywołanie). Przy mniejszym budżecie `max_tokens` staje się ono realnym źródłem błędów, więc sprawdzaj `finish_reason` zanim obwinisz model. Odpowiedź odcięta na `max_tokens` liczy się tylko, jeśli wcześniej wypisała swoją ostateczną linię odpowiedzi.
5. **Analizuj defensywnie.** W 2-5% odpowiedzi Phi-4-mini-reasoning zamyka rozumowanie z błędnym tagiem (na przykład `</roll`) i potem podaje normalną linię `Final answer:`. Parsery czytają ostatnią linię odpowiedzi zamiast polegać na dobrze uformowanym `</think>` i działają niezależnie od tego, czy serwer zwraca otwierający tag `<think>`.

## Rodzaje błędów

`reasoning_eval.py` oznacza każdy błędny wynik, więc możesz policzyć tryby błędów zamiast czytać 400 ślady:

| Zadanie | Rodzaj błędu | Znaczenie |
|---|---|---|
| dedukcyjne | `false_positive` / `false_negative` | odpowiedź Prawda na fałszywe zdanie / Fałsz na prawdziwe |
| abdukcyjne | `wrong_attribute` | właściwy podmiot, niewłaściwa cecha |
| abdukcyjne | `wrong_entity` | fakt dotyczący innego podmiotu |
| abdukcyjne | `restated_known_fact` | „wyjaśnił” obserwację faktem już obecnym w kontekście |
| abdukcyjne | `denied_missing_fact` | odpowiedział „Nic”, twierdząc, że obserwacja już wynika |
| oba | `truncated` / `no_answer` | zatrzymany na `max_tokens` lub brak parsowalnej finalnej linii |

## Dostosowywanie przykładu

* **Inny model**: zmień `MODEL` (lub `--model`). Phi-4-reasoning, Phi-4-reasoning-plus i dopasowane checkpointy działają, o ile są udostępniane przez kompatybilne z OpenAI API.
* **Własne dane**: napisz loader zwracający obiekty `Example` (`context`, `question`, `answer`). Podpowiedzi, parsery i raporty pozostają bez zmian.
* **Większe uruchomienia**: zwiększ `per_depth` / `per_domain`. Każda głębokość PARARULE-Plus ma około 2,700 elementów testowych, a każda domena AbductionRules około 600 kontekstów.

## Ograniczenia

* Syntetyczne dane oparte na regułach sprawdzają przestrzeganie zasad, a nie wiedzę o świecie. Nie interpretuj wyników jako ogólnej zdolności rozumowania.
* Punktacja abdukcyjna to dokładne dopasowanie po normalizacji. *Prosty* podział ma pojedyncze ważne wyjaśnienie na obserwację, co utrzymuje uczciwość, ale złożone podziały wymagałyby weryfikatora, który potwierdzi, czy przewidziany fakt faktycznie implikuje obserwację.
* Powyższe wyniki pochodzą z jednego szablonu podpowiedzi. Sposób formułowania prompta wpływa na oba modele, zwłaszcza na wyjaśnienie założenia świata zamkniętego.

## Odwołania

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Karta modelu Phi-4-mini-reasoning](https://huggingface.co/microsoft/Phi-4-mini-reasoning) i [raport techniczny](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->