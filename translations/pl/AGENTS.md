# AGENTS.md

## Przegląd projektu

PhiCookBook to kompleksowe repozytorium z przykładami, zawierające praktyczne przykłady, samouczki i dokumentację dotyczącą pracy z rodziną małych modeli językowych (SLM) Phi firmy Microsoft. Repozytorium prezentuje różne zastosowania, w tym wnioskowanie, dostrajanie, kwantyzację, implementacje RAG i aplikacje multimodalne na różnych platformach i w różnych strukturach.

**Kluczowe technologie:**
- **Języki:** Python, C#/.NET, JavaScript/Node.js
- **Struktury:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Platformy:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Typy modeli:** Phi-3, Phi-3.5, Phi-4 (warianty tekstowe, wizyjne, multimodalne i rozumujące)

**Struktura repozytorium:**
- `/code/` - Przykłady działającego kodu i przykładowe implementacje
- `/md/` - Szczegółowa dokumentacja, samouczki i instrukcje  
- `/translations/` - Tłumaczenia na wiele języków (ponad 50 języków za pośrednictwem zautomatyzowanego procesu)
- `/.devcontainer/` - Konfiguracja kontenera deweloperskiego (Python 3.12 z Ollama)

## Konfiguracja środowiska programistycznego

### Korzystanie z GitHub Codespaces lub kontenerów deweloperskich (zalecane)

1. Otwórz w GitHub Codespaces (najszybsza opcja):
   - Kliknij plakietkę „Open in GitHub Codespaces” w pliku README
   - Kontener automatycznie skonfiguruje środowisko z Pythonem 3.12 i Ollama z Phi-3

2. Otwórz w kontenerach deweloperskich VS Code:
   - Użyj plakietki „Open in Dev Containers” z pliku README
   - Kontener wymaga co najmniej 16 GB pamięci hosta

### Konfiguracja lokalna

**Wymagania wstępne:**
- Python 3.12 lub nowszy
- Zestaw SDK .NET 8.0 (dla przykładów w C#)
- Node.js 18+ i npm (dla przykładów w JavaScript)
- Zalecane co najmniej 16 GB pamięci RAM

**Instalacja:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Dla przykładów w Pythonie:**
Przejdź do katalogów poszczególnych przykładów i zainstaluj zależności:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**Dla przykładów w .NET:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**Dla przykładów w JavaScript/Web:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## Organizacja repozytorium

### Przykłady kodu (`/code/`)

- **01.Introduce/** - Podstawowe wprowadzenia i przykłady na dobry początek
- **03.Finetuning/** i **04.Finetuning/** - Przykłady dostrajania różnymi metodami
- **03.Inference/** - Przykłady wnioskowania na różnym sprzęcie (AIPC, MLX)
- **06.E2E/** - Przykłady aplikacji od początku do końca
- **07.Lab/** - Implementacje laboratoryjne/eksperymentalne
- **08.RAG/** - Przykłady generowania wspomaganego wyszukiwaniem
- **09.UpdateSamples/** - Najnowsze zaktualizowane przykłady

### Dokumentacja (`/md/`)

- **01.Introduction/** - Przewodniki wprowadzające, konfiguracja środowiska, przewodniki dotyczące platform
- **02.Application/** - Przykłady aplikacji uporządkowane według typu (tekst, kod, obraz, dźwięk itp.)
- **02.QuickStart/** - Przewodniki szybkiego startu dla Microsoft Foundry i OpenAI SDK (`GitHubModel_QuickStart.md` przeniesiono po wycofaniu GitHub Models)
- **03.FineTuning/** - Dokumentacja i samouczki dotyczące dostrajania
- **04.HOL/** - Laboratoria praktyczne (zawierają przykłady .NET)

### Formaty plików

- **Notatniki Jupyter (`.ipynb`)** - Interaktywne samouczki w Pythonie oznaczone w pliku README symbolem 📓
- **Skrypty Python (`.py`)** - Samodzielne przykłady w Pythonie
- **Projekty C# (`.csproj`, `.sln`)** - Aplikacje i przykłady .NET
- **JavaScript (`.js`, `package.json`)** - Przykłady internetowe i Node.js
- **Markdown (`.md`)** - Dokumentacja i przewodniki

## Praca z przykładami

### Uruchamianie notatników Jupyter

Większość przykładów jest udostępniona w postaci notatników Jupyter:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Uruchamianie skryptów Python

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### Uruchamianie przykładów .NET

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Możesz też skompilować całe rozwiązanie:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### Uruchamianie przykładów JavaScript/Web

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Testowanie

To repozytorium zawiera przykładowy kod i samouczki, a nie tradycyjny projekt oprogramowania z testami jednostkowymi. Walidacja zazwyczaj polega na:

1. **Uruchamianiu przykładów** - Każdy przykład powinien działać bez błędów
2. **Weryfikowaniu wyników** - Sprawdź, czy odpowiedzi modelu są właściwe
3. **Postępowaniu zgodnie z samouczkami** - Instrukcje krok po kroku powinny działać zgodnie z opisem

**Typowe podejście do walidacji:**
- Przetestuj uruchamianie przykładu w środowisku docelowym
- Sprawdź, czy zależności instalują się prawidłowo
- Sprawdź, czy pobieranie/ładowanie modelu kończy się powodzeniem
- Potwierdź, że oczekiwane działanie odpowiada dokumentacji

## Styl kodu i konwencje

### Ogólne wytyczne

- Przykłady powinny być czytelne, dobrze skomentowane i edukacyjne
- Stosuj konwencje właściwe dla danego języka (PEP 8 dla Pythona, standardy C# dla .NET)
- Skupiaj przykłady na prezentowaniu konkretnych możliwości modeli Phi
- Dodawaj komentarze wyjaśniające kluczowe pojęcia i parametry specyficzne dla modelu

### Standardy dokumentacji

**Formatowanie adresów URL:**
- Używaj formatu `[text](../../url)` bez dodatkowych spacji
- Linki względne: używaj `./` dla bieżącego katalogu i `../` dla katalogu nadrzędnego
- Nie używaj w adresach URL lokalizacji specyficznych dla kraju (unikaj `/en-us/`, `/en/`)

**Obrazy:**
- Przechowuj wszystkie obrazy w katalogu `/imgs/`
- Używaj opisowych nazw składających się z angielskich liter, cyfr i myślników
- Przykład: `phi-3-architecture.png`

**Pliki Markdown:**
- Odnoś się do rzeczywistych działających przykładów w katalogu `/code/`
- Dbaj o synchronizację dokumentacji ze zmianami w kodzie
- Używaj emoji 📓 do oznaczania linków do notatników Jupyter w pliku README

### Organizacja plików

- Przykłady kodu w `/code/` są uporządkowane według tematu/funkcji
- Dokumentacja w `/md/` odzwierciedla strukturę kodu, gdy ma to zastosowanie
- Przechowuj powiązane pliki (notatniki, skrypty, konfiguracje) razem w podkatalogach

## Wytyczne dotyczące żądań ściągnięcia

### Przed wysłaniem

1. **Utwórz fork repozytorium** na swoim koncie
2. **Rozdziel PR-y według rodzaju:**
   - Poprawki błędów w jednym PR-ze
   - Aktualizacje dokumentacji w osobnym PR-ze
   - Nowe przykłady w osobnych PR-ach
   - Poprawki literówek można łączyć

3. **Rozwiąż konflikty scalania:**
   - Zaktualizuj lokalną gałąź `main` przed wprowadzeniem zmian
   - Często synchronizuj zmiany z repozytorium nadrzędnym

4. **PR-y z tłumaczeniami:**
   - Muszą zawierać tłumaczenia WSZYSTKICH plików w folderze
   - Zachowuj strukturę zgodną z oryginalnym językiem

### Wymagane kontrole

PR-y automatycznie uruchamiają przepływy pracy GitHub w celu walidacji:

1. **Walidacja ścieżek względnych** - Wszystkie linki wewnętrzne muszą działać
   - Testuj linki lokalnie: Ctrl+kliknięcie w VS Code
   - Korzystaj z podpowiedzi ścieżek w VS Code (`./` lub `../`)

2. **Kontrola lokalizacji w adresach URL** - Adresy internetowe nie mogą zawierać lokalizacji krajowych
   - Usuń `/en-us/`, `/en/` lub inne kody języków
   - Używaj ogólnych, międzynarodowych adresów URL

3. **Kontrola uszkodzonych adresów URL** - Wszystkie adresy URL muszą zwracać status 200
   - Przed wysłaniem sprawdź, czy linki są dostępne
   - Uwaga: Niektóre błędy mogą wynikać z ograniczeń sieciowych

### Format tytułu PR

```
[component] Brief description
```

Przykłady:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Typowe wzorce programistyczne

### Praca z modelami Phi

**Ładowanie modeli:**
- Przykłady wykorzystują różne struktury: Transformers, ONNX Runtime, MLX, OpenVINO
- Modele są zwykle pobierane z Hugging Face lub Azure albo uruchamiane lokalnie za pomocą Foundry Local
- Sprawdź zgodność modelu ze swoim sprzętem (CPU, GPU, NPU)

**Wzorce wnioskowania:**
- Generowanie tekstu: większość przykładów wykorzystuje warianty chat/instruct
- Obraz: Phi-3-vision i Phi-4-multimodal do rozumienia obrazów
- Dźwięk: Phi-4-multimodal obsługuje dane wejściowe audio
- Rozumowanie: warianty Phi-4-reasoning do zaawansowanych zadań rozumowania

### Uwagi dotyczące poszczególnych platform

**Microsoft Foundry:**
- Wymaga subskrypcji platformy Azure i kluczy API
- Zobacz `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (wycofane):**
- GitHub Models wycofano 30 lipca 2026 r., a wersję beta zestawu SDK `azure-ai-inference` — 26 sierpnia 2026 r.; nie dodawaj nowych przykładów, które z nich korzystają
- Zamiast tego używaj zestawu SDK `openai` z punktem końcowym Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) lub Foundry Local
- Zobacz `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Wnioskowanie lokalne:**
- ONNX Runtime: wieloplatformowe, zoptymalizowane wnioskowanie
- Ollama: łatwe lokalne zarządzanie modelami (wstępnie skonfigurowane w kontenerze deweloperskim)
- Apple MLX: zoptymalizowane dla układów Apple Silicon

## Rozwiązywanie problemów

### Typowe problemy

**Problemy z pamięcią:**
- Modele Phi wymagają znacznej ilości pamięci RAM (zwłaszcza warianty wizyjne/multimodalne)
- W środowiskach o ograniczonych zasobach używaj modeli skwantyzowanych
- Zobacz `/md/01.Introduction/04/QuantifyingPhi.md`

**Konflikty zależności:**
- Przykłady w Pythonie mogą mieć określone wymagania dotyczące wersji
- Używaj środowisk wirtualnych dla poszczególnych przykładów
- Sprawdź poszczególne pliki `requirements.txt`

**Błędy pobierania modeli:**
- Pobieranie dużych modeli może przekroczyć limit czasu przy wolnym połączeniu
- Rozważ użycie środowisk chmurowych (Codespaces, Azure)
- Sprawdź pamięć podręczną Hugging Face: `~/.cache/huggingface/`

**Problemy z projektami .NET:**
- Upewnij się, że zestaw SDK .NET 8.0 jest zainstalowany
- Przed kompilacją użyj `dotnet restore`
- Niektóre projekty mają konfiguracje specyficzne dla CUDA (Debug_Cuda)

**Przykłady JavaScript/Web:**
- Dla zachowania zgodności używaj Node.js 18+
- Jeśli problemy nie ustępują, wyczyść `node_modules` i zainstaluj ponownie
- Sprawdź w konsoli przeglądarki problemy ze zgodnością z WebGPU

### Uzyskiwanie pomocy

- **Discord:** Dołącz do społeczności Microsoft Foundry na Discordzie
- **GitHub Issues:** Zgłaszaj błędy i problemy w repozytorium
- **GitHub Discussions:** Zadawaj pytania i dziel się wiedzą

## Dodatkowe informacje

### Odpowiedzialna sztuczna inteligencja

Wszystkie zastosowania modeli Phi powinny być zgodne z zasadami odpowiedzialnej sztucznej inteligencji firmy Microsoft:
- Uczciwość, niezawodność, bezpieczeństwo
- Prywatność i ochrona  
- Inkluzywność, przejrzystość, odpowiedzialność
- W aplikacjach produkcyjnych używaj Azure AI Content Safety
- Zobacz `/md/01.Introduction/01/01.AISafety.md`

### Tłumaczenia

- Ponad 50 języków obsługiwanych za pośrednictwem zautomatyzowanej akcji GitHub
- Tłumaczenia znajdują się w katalogu `/translations/`
- Utrzymywane przez przepływ pracy co-op-translator
- Nie edytuj ręcznie przetłumaczonych plików (są generowane automatycznie)

### Współtworzenie

- Postępuj zgodnie z wytycznymi w `CONTRIBUTING.md`
- Zaakceptuj Contributor License Agreement (CLA)
- Przestrzegaj kodeksu postępowania Microsoft Open Source
- Nie umieszczaj danych uwierzytelniających ani informacji związanych z bezpieczeństwem w zatwierdzeniach

### Obsługa wielu języków

To wielojęzyczne repozytorium zawiera przykłady w językach:
- **Python** - Przepływy pracy ML/AI, notatniki Jupyter, dostrajanie
- **C#/.NET** - Aplikacje korporacyjne, integracja z ONNX Runtime
- **JavaScript** - Sztuczna inteligencja w sieci, wnioskowanie w przeglądarce z WebGPU

Wybierz język najlepiej dopasowany do swojego zastosowania i docelowego środowiska wdrożeniowego.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->