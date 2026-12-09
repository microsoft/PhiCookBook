# Uruchom przeniesione próbki Phi z Microsoft Foundry

Te próbki domyślnie korzystają z SDK OpenAI z modelami Microsoft Foundry lub Microsoft Foundry Local na Twoim urządzeniu. Ten zestaw próbek wcześniej używał modeli GitHub, które zostały wycofane w lipcu 2026.

## Skonfiguruj inferencję w chmurze

1. Użyj subskrypcji Azure i utwórz zasób oraz projekt w [Microsoft Foundry](https://ai.azure.com). Postępuj zgodnie z [Deploy Foundry Models](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models), aby wdrożyć model czatu. Wdroż również model obsługujący obraz do przykładów wizji.
2. Poproś administratora zasobu o nadanie Twojej tożsamości **Cognitive Services OpenAI User** na zasobie dla punktu końcowego OpenAI v1, zgodnie z opisem w [v1 prerequisites](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). Dostęp do projektu sam w sobie nie wystarcza do inferencji na poziomie zasobu.
3. Zainstaluj [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) i zaloguj się za pomocą `az login`. Wybierz subskrypcję zawierającą Twój zasób za pomocą `az account set --subscription <subscription-id>`.
4. Skopiuj zgodny z OpenAI punkt końcowy zasobu z jego szczegółów wdrożenia. Używaj `https://<resource>.openai.azure.com/openai/v1/` lub `https://<resource>.services.ai.azure.com/openai/v1/`, nie URL projektu ani przestarzałego punktu końcowego inferencji.
5. W terminalu, z którego uruchomisz serwer notatnika lub VS Code, ustaw następujące zmienne. Zamień symbole zastępcze nazwami swojego zasobu i wdrożenia.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

W bashu użyj `export NAME="value"` dla tych samych zmiennych. Narzędzia pomocnicze korzystają z `DefaultAzureCredential` oraz odświeżającego dostawcy tokenów z `https://ai.azure.com/.default`. [API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) zawiera wersję w URL: nie jest wymagany przestarzały parametr zapytania `api-version`.

Jeśli środowisko wymaga klucza, explicite ustaw `FOUNDRY_AUTH=api-key` i dostarcz `FOUNDRY_API_KEY` poprzez środowisko procesu lub magazyn sekretów. Istniejący klucz nie nadpisuje automatycznie identyfikacji Entra ID. Nie umieszczaj kluczy w ustawieniach VS Code, notatnikach, komórkach wyjściowych ani kontroli źródła. [Szablon środowiska](../../../code/.env.sample) zawiera tylko symbole zastępcze; Python czyta zmienne procesu, a nie pliki `.env` automatycznie.

## Wybierz model równoważny

Nazwy wdrożeń to nazwy wybrane przez Ciebie, nie identyfikatory katalogowe. Dostępność i typy wdrożeń różnią się w zależności od regionu; przed uruchomieniem próbki zweryfikuj, czy wybrane wdrożenie udostępnia API v1 Chat Completions.

| Poprzedni model | Wdrożenie chmurowe do skonfigurowania | Wybór lokalny |
|---|---|---|
| `Phi-3.5-mini-instruct` | Wdrożenie `Phi-4-mini-instruct` lub odpowiednik obsługujący tekstowy czat wspierany | Alias `phi-4-mini` |
| `Phi-3.5-vision-instruct` | Wdrożenie `Phi-4-multimodal-instruct` lub odpowiednik obsługujący wejście obrazu | Wyraźnie skonfigurowany model wizji, taki jak `qwen3.5-9b` jeśli wymieniony jako wspierający wizję |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Wdrożenie odpowiadającego modelu rozumowania | Model rozumowania katalogowego; `phi-4-mini` jest tylko bazą instrukcji, nie zastępuje modelu rozumowania |

[Katalog modeli Microsoft](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) dokumentuje możliwości wejścia Phi. Modele tylko tekstowe nie zastąpią modeli wizji. Próbka Copilot nie ma narzędzi wywołujących funkcje: `/gen` i `/image` wysyłają zapytania czatu, a `/help` dalej korzysta z API modelu językowego VS Code Copilot.

> [!IMPORTANT]
> Sprawdź [harmonogram wycofywania modeli](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) przed przygotowaniem warsztatu. Stan na 4 grudnia 2026: wymienione oferty chmurowe Phi-4 zaplanowano na wycofanie 17 stycznia 2027. Te mapowania opisują aktualne możliwości, a nie nieograniczoną dostępność. Zalecana zamiana na Managed Compute nie jest bezpośrednim zasobem punktu końcowego v1 dla tej fabryki. Wybierz dostępne, kompatybilne wdrożenie chmurowe lub użyj Foundry Local i ponownie zweryfikuj możliwości modelu przed warsztatem.

## Skonfiguruj inferencję lokalną

Postępuj zgodnie z [referencją Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). Na Windows zainstaluj za pomocą `winget install Microsoft.FoundryLocal`, następnie ponownie otwórz terminal. Na macOS Apple Silicon użyj `brew tap microsoft/foundrylocal` a potem `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Alternatywnie, `foundry run phi-4-mini` pobiera i uruchamia interaktywny czat. Aktualne CLI korzysta z `foundry model load` do inferencji na serwerze; nie ma polecenia `foundry model run`. Skopiuj publiczny URL API i pełny identyfikator załadowanego modelu, łącznie z ewentualnym sufiksem wersji, zamiast przekazywać alias do SDK OpenAI.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Punkt końcowy musi być HTTP loopback. Lokalnie żądania używają fikcyjnego klucza SDK i nigdy nie przesyłają poświadczeń chmury ani nie przełączają się cicho na chmurę. Do lokalnej inferencji modelu nie jest wymagana subskrypcja Azure.

Dla `/image` lub notatnika wizji najpierw sprawdź `foundry model info qwen3.5-9b`. Jeśli katalog raportuje obsługę wizji i sprzęt może ją załadować, uruchom `foundry model load qwen3.5-9b` i ustaw `FOUNDRY_LOCAL_VISION_MODEL` na jego pełny załadowany ID. Bez tej zmiennej zapytania obrazowe kończą się błędem konfiguracji. Model Phi tylko tekstowy nie zastąpi rozumienia obrazu.

### Sprzęt

Użyj wspieranego urządzenia Windows x64/Arm64 lub macOS Apple Silicon. Kompatybilny wariant CPU nie wymaga dedykowanego GPU lub NPU; patrz [Wymagania Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Na ten warsztat zaplanuj **16 GB pamięci RAM systemu** i wolne miejsce na dysku dla wybranego modelu i środowiska uruchomieniowego. To rekomendacja przykładowa, nie certyfikowany przez producenta minimum. Sprawdzony katalog podaje pobranie Phi-4-mini CPU około 4,8 GB i Qwen3.5-9B CUDA około 7 GB. Do drobnego testu tekstowego wariant `qwen2.5-0.5b-instruct-generic-cpu:4` waży około 822 MB i unika zależności sterowników GPU; nie jest równoważny Phi ani jakości rozumowania. Rozmiar pobrania to nie szczytowy RAM czy VRAM: długość kontekstu, wejścia obrazu i dostawca wykonania dodają narzut. Oficjalne strony nie podają uniwersalnego minimum na model; sprawdź `foundry model info <alias>` i zweryfikuj załadunek na docelowym sprzęcie.

Wariant Qwen3.5-9B CUDA załadował się na maszynie weryfikacyjnej, ale inferencja zakończyła się błędem cuDNN Flash Attention. Mniejsza, około 1 GB alternatywa `qwen3.5-0.8b-generic-cpu:3` zwróciła tekst, ale zgłosiła brak dostarczonego obrazu, pomimo danych obrazu inline i żądania URL obrazu rozszerzenia. Żaden z kierunków wizji nie przeszedł na zainstalowanym Foundry Local runtime. Do demonstracji wizji użyj zweryfikowanego wdrożenia chmurowego, aż potwierdzisz lokalne rozumienie obrazu na docelowym runtime. Sukces załadunku modelu lub odpowiedź HTTP 200 nie dowodzi zrozumienia obrazu.

## Uruchom notatniki Pythona

Z katalogu głównego repozytorium utwórz wirtualne środowisko Python 3.12 lub nowszy i zainstaluj przypięte zależności inferencji:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

Na macOS lub Linux aktywuj za pomocą `source .venv/bin/activate`. Ustaw zmienne dostawcy przed uruchomieniem serwera notatnika. Otwórz notatnik z tego checkoutu i wybierz jądro tego środowiska. Każdy przeniesiony notatnik lokalizuje [foundry_client.py](../../../code/foundry_client.py) względem bieżącego katalogu roboczego, który musi być w checkout. Uruchamiaj komórki kolejno. Dodatkowe przypięte pakiety instalowane są w komórce setup notatnika, jeżeli potrzeba.

Sprawdź wygenerowany kod przed jego wykonaniem, szczególnie komórkę `exec` demonstracji wizji. Nie jest ona odizolowana sandboxem.

Aby uruchomić offline fabrykę i kontrole regresji RAG z katalogu repozytorium:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Te testy używają atrap dla inferencji chmurowej i wyszukiwania. Nie zastępują działającego wdrożenia ani przejścia przez wzorzec indeksu.

## Codespaces i ciągła integracja

Devcontainer repozytorium zapewnia Pythona, nie wszystkie narzędzia programistyczne rozszerzeń. Dla próbki TypeScript najpierw zainstaluj Node.js 22 LTS i Azure CLI w środowisku programistycznym. Zaloguj się za pomocą `az login` wewnątrz Codespaces i skonfiguruj te same niepoufne zmienne punktu końcowego i wdrożenia. Inferencja w chmurze generuje opłaty Azure; Codespaces nie oferuje bezpłatnej inferencji modelu.

Foundry Local działa na maszynie hostującej rozszerzenie lub jądro notatnika, nie na komputerze przeglądarki. Nie kieruj `localhost` Codespace do modelu działającego na laptopie. Użyj obsługiwanego lokalnego systemu operacyjnego dla ścieżki na urządzeniu.

Żaden przykładowy workflow nie wymaga tajemnicy modelu. Do bezobsługowych testów chmurowych używaj federowanej tożsamości obciążenia z odpowiednią kontrolą dostępu i konfiguracją środowiska; nie wprowadzaj osobistego tokena dostępu. Testy offline trzymaj oddzielnie od dobrowolnych płatnych testów na żywo.

## Oficjalne referencje API

| Element | Referencja sprawdzona |
|---|---|
| Migracja SDK OpenAI, pakiety Python i JavaScript | [Przewodnik migracji](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Punkt końcowy, wersjonowanie, zakres tokenów i RBAC | [API OpenAI v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Nazwy wdrożeń Phi i zużycie resource-v1 | [Wdrażanie modeli za pomocą Azure CLI lub Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Aktualny cykl życia oferty chmurowej | [Harmonogram wycofywania modeli](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` oraz klient JavaScript | [Obsługiwane języki](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| Instalacja `foundry`, ładowanie modelu, ID i lokalne API | [Referencja CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Fabryka klienta Python i dedykowane testy | [Implementacja](../../../code/foundry_client.py), [testy](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->