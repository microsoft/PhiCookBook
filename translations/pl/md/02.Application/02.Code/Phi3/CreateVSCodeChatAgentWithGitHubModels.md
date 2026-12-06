# Utwórz agenta Visual Studio Code Copilot Chat z Phi i Microsoft Foundry

Rozszerz Copilot Chat o `@phicoding`, uczestnika generującego kod na podstawie polecenia w języku naturalnym lub obrazu wykresu. Wykorzystaj modele Microsoft Foundry do wnioskowania w chmurze lub Microsoft Foundry Local do wnioskowania lokalnego na urządzeniu.

Przykład ten wcześniej wykorzystywał modele GitHub, które zostały wycofane w lipcu 2026 roku.

## Poznaj polecenia

| Polecenie | Działanie |
|---|---|
| `@phicoding /help` | Wprowadza asystenta za pomocą API modelu językowego VS Code Copilot. Wymaga dostępu do Copilot. |
| `@phicoding /gen <prompt>` | Generuje kod przy użyciu skonfigurowanego modelu tekstowego. |
| `@phicoding /image <url>` | Generuje kod odtwarzający wykres na podstawie modelu z obsługą wizji oraz adresu URL PNG lub JPG. |

Rejestracja uczestnika, wywołania i parametry generowania znajdują się w [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). Te polecenia zwracają wygenerowany tekst, a nie wykonywalne wywołania narzędzi. Przejrzyj wygenerowany kod przed jego uruchomieniem.

## Skonfiguruj modele

Postępuj zgodnie z [instrukcją konfiguracji Foundry oraz mapowaniem modeli](../../../../code/README-foundry.md). Wymagania w chmurze to subskrypcja Azure, zasób i projekt Foundry, kompatybilne wdrożenia modeli tekstowych i obrazowych oraz dostęp **Cognitive Services OpenAI User** na zasobie dla punktu końcowego OpenAI v1. Zaloguj się za pomocą `az login`. Entra ID jest domyślne; klucz API to jawny wariant zapasowy.

Poprzedni model `Phi-3.5-mini-instruct` przypisany jest do wdrożenia tekstowego, takiego jak `Phi-4-mini-instruct`. Poprzedni `Phi-3.5-vision-instruct` to wdrożenie z obsługą obrazów, takie jak `Phi-4-multimodal-instruct`. Sprawdź dostępność regionalną i wsparcie punktu końcowego v1 dla wybranego wdrożenia; skonfigurowana wartość to nazwa twojego wdrożenia, a nie identyfikator modelu z prefiksem dostawcy.

Do użytku lokalnego zainstaluj Foundry Local i przejrzyj jego katalog. Zacznij od `foundry model load phi-4-mini` dla tekstu. Dla obrazów wybierz model z wyraźnym wsparciem wizji, taki jak `qwen3.5-9b`, jeśli jest dostępny. Wymagania sprzętowe i dotyczące pobierania opisane są we wspólnej konfiguracji; nie zastępuj modelu obsługującego wizję modelem wyłącznie tekstowym dla `/image`.

## Uruchom rozszerzenie

1. Sklonuj to repozytorium i otwórz [folder rozszerzenia](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) w Visual Studio Code.
2. Zainstaluj Node.js 22 LTS i npm. W folderze rozszerzenia uruchom `npm ci`.
3. Skopiuj `.env.sample` do `.env`. Ustaw `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` oraz `FOUNDRY_VISION_DEPLOYMENT` albo wybierz `MODEL_PROVIDER=foundry-local` i skonfiguruj lokalny punkt końcowy oraz pełne identyfikatory załadowanych modeli.
4. Uruchom `npm run compile`, następnie naciśnij **F5**. W trybie rozwoju rozszerzenia otwórz Copilot Chat i wypróbuj trzy powyższe polecenia.

[Plik README przykładu](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) zawiera pełną konfigurację i kroki walidacji. Debugger korzysta z pomijanych `.env`; sekrety nie powinny już być w ustawieniach VS Code.

## Poznaj klienta

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) to pojedyncza fabryka dostawców. Wykorzystuje SDK OpenAI oraz `DefaultAzureCredential` z odświeżającym dostawcą tokenów do wnioskowania w chmurze. Wnioskowanie lokalne używa punktu końcowego kompatybilnego z OpenAI w pętli zwrotnej i nie wymaga poświadczeń chmurowych. Fabryka odrzuca brakujące ustawienia i nigdy nie przełącza się cicho między dostawcami.

Punkt końcowy chmury v1 kończy się na `/openai/v1/`; przestarzały parametr `api-version` nie jest potrzebny. Zobacz [oficjalny przewodnik migracji](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) oraz [referencję autoryzacji v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Wypróbuj powiązane demonstracje w Pythonie:

- [Generowanie kodu z polecenia](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Generowanie kodu z obrazu wykresu](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Zrzuty ekranu i odniesienia

Zrzuty ekranu dawnego dostawcy nie opisują już konfiguracji i nie są tutaj prezentowane.

[WYMAGANY ZRZUT EKRANU: Punkt końcowy wdrożenia Foundry i konfiguracja rozszerzenia z uwierzytelnieniem Entra.]

[WYMAGANY ZRZUT EKRANU: @phicoding /help oraz /gen w trybie rozszerzenia deweloperskiego.]

[WYMAGANY ZRZUT EKRANU: @phicoding /image używający modelu Foundry Local z obsługą wizji.]

- [Referencja CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Tworzenie rozszerzenia VS Code](https://code.visualstudio.com/api/get-started/your-first-extension).
- [API czatu VS Code](https://code.visualstudio.com/api/extension-guides/chat).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->