# Asystent kodowania Phi dla Visual Studio Code

Utwórz uczestnika Copilot Chat, który generuje kod na podstawie tekstu lub obrazu wykresu. Microsoft Foundry Models jest domyślnym dostawcą; Microsoft Foundry Local to opcjonalny dostawca na urządzeniu.

Ten przykład używał wcześniej GitHub Models, który został wycofany w lipcu 2026.

## Wymagania wstępne

Zainstaluj Node.js 22 LTS, npm oraz Visual Studio Code 1.102 lub nowszą wersję z dostępem do GitHub Copilot Chat. Przypięte SDK wymagają Node.js 22, w tym w hoście rozszerzeń. Polecenie `/help` korzysta z modelu Copilot; polecenia `/gen` i `/image` korzystają z wybranego dostawcy Foundry.

Do wykonywania w chmurze potrzebujesz subskrypcji Azure, zasobu i projektu Foundry, kompatybilnych wdrożeń modeli tekstowych i wizualnych, Azure CLI oraz dostępu **Cognitive Services OpenAI User** do zasobu. Postępuj zgodnie z [wspólną konfiguracją Foundry](../../../../README-foundry.md) dla wdrożenia, RBAC, uwierzytelniania Entra ID, mapowania modeli, instalacji lokalnej, sprzętu i instrukcji Codespaces.

## Konfiguracja i uruchomienie

1. W terminalu otwórz ten folder z twojego repozytorium:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Edytuj `.env` z punktami końcowymi zasobów i nazwami wdrożeń. Zachowaj `MODEL_PROVIDER=foundry` i `FOUNDRY_AUTH=entra`. Zaloguj się za pomocą `az login` w tym środowisku. Debugger odczytuje `.env`; klucze nie są przechowywane w ustawieniach VS Code. Punkt końcowy v1 nie wymaga ustawienia wersji API z datą.
3. Otwórz ten folder w VS Code. Uruchom `npm run compile`, następnie naciśnij **F5**, aby uruchomić Extension Development Host.
4. W nowym oknie otwórz Copilot Chat i wypróbuj `@phicoding /help`, `@phicoding /gen Write a Python sorting function` oraz `@phicoding /image https://YOUR-HOST/chart.png`. Użyj dostępnego URL PNG lub JPG zawierającego niepoufne przykładowe dane.

Dla uwierzytelniania kluczem tylko gdy to wymagane, jawnie ustaw `FOUNDRY_AUTH=api-key` i `FOUNDRY_API_KEY` w ignorowanym pliku `.env`. Nigdy nie zatwierdzaj tego pliku.

## Używanie Foundry Local

Zainstaluj CLI i sprawdź katalog zgodnie z [lokalną konfiguracją](../../../../README-foundry.md#skonfiguruj-inferencję-lokalną). Uruchom `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` i `foundry model list --loaded --verbose`. Zaktualizuj `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Zamień `PORT` i identyfikator modelu zgodnie z wyjściem CLI, następnie zrestartuj Extension Development Host. Phi-4-mini obsługuje tylko tekst. Dla `/image` załaduj model, którego wyjście `foundry model info` potwierdza wsparcie wizji, na przykład `qwen3.5-9b` tam, gdzie jest dostępny, i ustaw `FOUNDRY_LOCAL_VISION_MODEL` na jego pełny załadowany identyfikator. Bez tego polecenie zgłosi brak konfiguracji zamiast wysyłać obrazy do modelu tekstowego lub chmury.

## Sprawdź przykład

```powershell
npm run test:unit
npm run lint
npm run package
```

Testy jednostkowe sprawdzają fabrykę i wszystkie trzy obsługi poleceń za pomocą lokalnego fałszywego endpointu HTTP i fałszywego API VS Code. Nie są dowodem rzeczywistego wnioskowania modelu ani rzeczywistej sesji Copilot. Ręcznie uruchom powyższe trzy polecenia na swoich wdrożeniach i modelach lokalnych, aby sprawdzić wygenerowane wyniki. `/gen` i `/image` zwracają kod; nie wykonują generowanych funkcji.

[WYMAGANE ZDJĘCIE EKRANU: Konfiguracja Foundry z uwierzytelnieniem Entra i wyjście /gen.]

[WYMAGANE ZDJĘCIE EKRANU: Konfiguracja modelu wizji Foundry Local i wyjście /image.]

## Implementacja i odniesienia

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) zachowuje polecenia i podpowiedzi. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) centralizuje wybór dostawcy, dane uwierzytelniające i nazwy modeli. Stare ustawienia tokenów zostały usunięte.

Zobacz [przewodnik migracji SDK OpenAI](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [referencję uwierzytelniania v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [referencję Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) oraz [API czatu VS Code](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->