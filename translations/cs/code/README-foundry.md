# Spusťte migrované ukázky Phi s Microsoft Foundry

Tyto ukázky ve výchozím nastavení používají OpenAI SDK s Microsoft Foundry Models nebo Microsoft Foundry Local na vašem zařízení. Tento soubor ukázek dříve používal GitHub Models, které bylo ukončeno v červenci 2026.

## Nastavte cloudovou inferenci

1. Použijte předplatné Azure a vytvořte zdroj a projekt v [Microsoft Foundry](https://ai.azure.com). Postupujte podle [Nasazení modelů Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) pro nasazení chatovacího modelu. Pro ukázky vidění nasazujte také model schopný práce s obrázky.
2. Požádejte správce zdroje, aby vaší identitě udělil **Cognitive Services OpenAI User** ke zdroji pro koncový bod OpenAI v1, jak je popsáno v [předpokladech pro v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). Přístup k projektu sám o sobě nestačí pro inferenci na úrovni zdroje.
3. Nainstalujte [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) a přihlaste se pomocí `az login`. Vyberte předplatné obsahující váš zdroj příkazem `az account set --subscription <subscription-id>`.
4. Zkopírujte OpenAI-kompatibilní koncový bod zdroje z jeho podrobností o nasazení. Použijte `https://<resource>.openai.azure.com/openai/v1/` nebo `https://<resource>.services.ai.azure.com/openai/v1/`, nikoli URL projektu nebo starý inferenční koncový bod.
5. V terminálu, který spustí váš notebook server nebo VS Code, nastavte následující proměnné. Nahraďte zástupné symboly názvy vašeho zdroje a nasazení.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

V bashi použijte pro stejné proměnné `export NAME="value"`. Pomocné nástroje používají `DefaultAzureCredential` a aktualizující token provider s `https://ai.azure.com/.default`. [API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) má verzi přímo v URL: parametr dotazu `api-version` s datem není potřeba.

Pokud vaše prostředí vyžaduje klíč, explicitně nastavte `FOUNDRY_AUTH=api-key` a poskytněte `FOUNDRY_API_KEY` přes procesní prostředí nebo úložiště tajemství. Existující klíč automaticky nenahrazuje Entra ID. Nevkládejte klíče do nastavení VS Code, notebooků, výstupních buněk ani zdrojové kontroly. [Šablona prostředí](../../../code/.env.sample) obsahuje pouze zástupné symboly; Python čte procesní proměnné, nikoli automaticky `.env` soubory.

## Vyberte odpovídající model

Názvy nasazení jsou vámi zvolené názvy, ne katalogová ID. Dostupnost a typy nasazení se liší podle regionu; před spuštěním ukázky ověřte, že vybrané nasazení nabízí API v1 Chat Completions.

| Předchozí model | Konfigurované cloudové nasazení | Místní volba |
|---|---|---|
| `Phi-3.5-mini-instruct` | Nasazení `Phi-4-mini-instruct` nebo podporovaný textový chat ekvivalent | Alias `phi-4-mini` |
| `Phi-3.5-vision-instruct` | Nasazení `Phi-4-multimodal-instruct` nebo podporovaný vstupní model pro obrázky | Explicitně nakonfigurovaný model vidění, například `qwen3.5-9b`, pokud je uveden s podporou vidění |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Nasazení odpovídajícího modelu pro odvozování | Katalogový model pro odvozování; `phi-4-mini` je pouze výchozí verze pro instrukce, ne ekvivalent pro odvozování |

[Katalog modelů Microsoft](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) dokumentuje vstupní schopnosti Phi. Modely pouze pro text nemohou nahradit modely vidění. Ukázka Copilota nemá nástroje pro volání funkcí: `/gen` a `/image` odesílají chatovací požadavky, zatímco `/help` stále používá API jazykového modelu VS Code Copilot.

> [!IMPORTANT]
> Před připravením workshopu zkontrolujte [plán ukončení modelů](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community). K 4. prosinci 2026 je ukončení pro Phi-4 cloudové nabídky naplánováno na 17. ledna 2027. Tyto mapování popisují aktuální možnosti, ne neomezenou dostupnost. Navrhovaný Managed Compute náhrada není náhradou za resource-v1 koncový bod této továrny. Vyberte dostupné, kompatibilní cloudové nasazení nebo použijte Foundry Local a před workshopem znovu ověřte schopnosti modelu.

## Nastavte místní inferenci

Postupujte podle [reference Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). Na Windows nainstalujte pomocí `winget install Microsoft.FoundryLocal` a potom znovu otevřete terminál. Na macOS Apple Silicon použijte `brew tap microsoft/foundrylocal` a následně `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Alternativně `foundry run phi-4-mini` stáhne a spustí interaktivní chat. Aktuální CLI používá `foundry model load` pro serverovou inferenci; příkaz `foundry model run` neexistuje. Zkopírujte veřejnou API URL a plné ID načteného modelu včetně verzi, ne alias, který předává OpenAI SDK.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Koncový bod musí být HTTP na loopbacku. Místní požadavky používají fiktivní SDK klíč a nikdy neodesílají přihlašovací údaje do cloudu nebo tiše nepřecházejí na cloud. Pro místní inferenci modelu není potřeba předplatné Azure.

Pro `/image` nebo notebook vidění nejdříve zkontrolujte `foundry model info qwen3.5-9b`. Pokud katalog uvádí podporu vidění a váš hardware ji zvládne načíst, spusťte `foundry model load qwen3.5-9b` a nastavte `FOUNDRY_LOCAL_VISION_MODEL` na její plné ID načtení. Bez této proměnné selžou požadavky na obrázky s chybou konfigurace. Textový Phi model nelze použít jako náhradu za porozumění obrázků.

### Hardware

Použijte podporované zařízení Windows x64/Arm64 nebo macOS Apple Silicon. Kompatibilní varianta CPU nevyžaduje dedikované GPU nebo NPU; viz [Předpoklady Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Pro tento workshop plánujte **16 GB RAM systému** a dostatek volného místa na disku pro vybraný model a runtime. Jedná se o doporučení ukázky, nikoli minimální hodnotu schválenou výrobcem. Kontrolovaný katalog uvádí stažení Phi-4-mini CPU asi 4,8 GB a Qwen3.5-9B CUDA přibližně 7 GB. Pro menší test pouze textu je varianta `qwen2.5-0.5b-instruct-generic-cpu:4` asi 822 MB a nevyžaduje závislosti na ovladači GPU; není ekvivalentem Phi nebo modelu pro odvozování. Velikost stažení není vrcholovou RAM nebo VRAM: délka kontextu, vstupy obrázků a poskytovatel provádění přidávají režii. Oficiální stránky neuvádějí univerzální minimální hodnotu pro každý model; zkontrolujte `foundry model info <alias>` a ověřte zatížení na cílovém hardwaru.

Varianta Qwen3.5-9B CUDA se načetla na testovacím stroji, ale inference selhala s chybou cuDNN Flash Attention. Menší, přibližně 1 GB `qwen3.5-0.8b-generic-cpu:3` alternativa vrátila text, ale uvedla, že nebyl dodán obrázek, i přes vložená obrazová data i požadavek na obrázek z URL rozšíření. Žádná cesta vidění neprošla na nainstalovaném Foundry Local runtime. Použijte ověřené cloudové nasazení s podporou obrázků pro průvodce viděním, dokud na cílovém runtime neověříte místní porozumění obrázků. Úspěšné načtení modelu nebo HTTP 200 nejsou důkazem porozumění obrázkům.

## Spusťte Python notebooky

Z kořene repozitáře vytvořte virtuální prostředí Python 3.12 nebo vyšší a nainstalujte pevně dané závislosti pro inferenci:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

Na macOS nebo Linuxu aktivujte pomocí `source .venv/bin/activate`. Nastavte proměnné poskytovatele před spuštěním serveru notebooku. Otevřete notebook z této kopie a vyberte jádro z tohoto prostředí. Každý migrovaný notebook vyhledává [foundry_client.py](../../../code/foundry_client.py) z aktuálního pracovního adresáře, který musí být uvnitř kopie. Spouštějte buňky v pořadí. Dodatečné pevně dané balíky instaluje buňka nastavení notebooku podle potřeby.

Před spuštěním zkontrolujte vygenerovaný kód, zejména buňku `exec` v ukázce vidění. Neprobíhá v sandboxu.

Pro spuštění offline továrny a regresních kontrol RAG z kořene repozitáře:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Tyto kontroly používají mocky pro cloudovou inferenci a vyhledávání. Nenahrazují nasazení do živého prostředí ani průchod indexu.

## Codespaces a kontinuální integrace

Devcontainer repozitáře poskytuje Python, ne všechny nástroje pro vývoj rozšíření. Pro TypeScript ukázku nejprve v prostředí vývoje nainstalujte Node.js 22 LTS a Azure CLI. Přihlaste se pomocí `az login` uvnitř Codespaces a nakonfigurujte stejné neprivátní proměnné koncových bodů a nasazení. Cloudová inference bude účtována přes Azure; Codespaces nenabízí zdarma inferenci modelů.

Foundry Local běží na počítači hostujícím rozšíření nebo jádro notebooku, ne na počítači ve vašem prohlížeči. Neriskujte, že `localhost` Codespace bude ukazovat na model běžící na notebooku. Pro lokální cestu používejte podporovaný lokální OS.

Žádný ukázkový workflow nevyžaduje tajemství modelu. Pro testy bez dozoru v cloudu použijte federovanou identitu pracovního zatížení s odpovídajícím RBAC a konfigurací prostředí; nezavádějte osobní přístupový token. Oddělte offline testy od dobrovolných zpoplatněných živých testů.

## Oficiální reference API

| Položka | Referenční ověření |
|---|---|
| Migrace OpenAI SDK, balíčky Python a JavaScript | [Průvodce migrací](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Koncový bod, verzování, rozsah tokenů a RBAC | [OpenAI API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Názvy nasazení Phi a spotřeba zdrojů v v1 | [Nasazení modelů pomocí Azure CLI nebo Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Aktuální životní cyklus cloudové nabídky | [Plán ukončení modelů](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` a JavaScript klient | [Podporované jazyky](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| Instalace `foundry`, načítání modelu, ID a lokální API | [Reference CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python klientská továrna a zaměřené kontroly | [Implementace](../../../code/foundry_client.py), [testy](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->