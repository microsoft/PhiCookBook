# Futtassa le az áthelyezett Phi mintákat a Microsoft Foundry használatával

Ezek a minták alapértelmezés szerint az OpenAI SDK-t használják a Microsoft Foundry modellekkel, vagy a Microsoft Foundry Localt az eszközén. Ez a minta gyűjtemény korábban GitHub Modelleket használt, amelyet 2026 júliusában kivontak.

## Állítsa be a felhőalapú lekérdezést

1. Használjon Azure-előfizetést, és hozzon létre erőforrást és projektet a [Microsoft Foundry](https://ai.azure.com) szolgáltatásban. Kövesse a [Foundry modellek telepítése](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) útmutatót egy chat modell telepítéséhez. Az látás példákhoz telepítsen képesített képfeldolgozó modellt is.
2. Kérje meg az erőforrás adminisztrátorát, hogy adja meg az Ön azonosítójának a **Cognitive Services OpenAI User** engedélyt az erőforráson az OpenAI v1 végponthoz, amint azt a [v1 előfeltételek](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) leírják. Csak a projekt-hozzáférés nem elegendő az erőforrás szintű lekérdezéshez.
3. Telepítse az [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)-t és jelentkezzen be `az login` használatával. Válassza ki a kívánt előfizetést `az account set --subscription <subscription-id>` segítségével, amely az erőforrást tartalmazza.
4. Másolja ki az erőforrás OpenAI-kompatibilis végpontját a telepítési adatokból. Használjon `https://<resource>.openai.azure.com/openai/v1/` vagy `https://<resource>.services.ai.azure.com/openai/v1/` kulcsot, ne pedig projekt URL-t vagy régebbi lekérdezési végpontot.
5. A terminálban, amelyből elindítja a jegyzetfüzet szervert vagy a VS Code-ot, állítsa be a következő változókat. Cserélje ki a helyőrzőket a saját erőforrása és telepítési nevei szerint.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

Bash környezetben használja a `export NAME="value"` változókat. A segédek a `DefaultAzureCredential` és frissítő token szolgáltatóval a `https://ai.azure.com/.default`-at használják. A [v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) beágyazza a verziót az URL-ben: nincs szükség a dátumozott `api-version` lekérdezési paraméterre.

Ha az Ön környezete kulcsot igényel, állítsa be kifejezetten a `FOUNDRY_AUTH=api-key` változót, és adja meg a `FOUNDRY_API_KEY`-t a folyamat környezetből vagy titkos tárolóból. Egy jelenlévő kulcs nem írja felül automatikusan az Entra ID-t. Ne helyezzen kulcsokat a VS Code beállításaiba, jegyzetfüzetekbe, kimeneti cellákba vagy forrásvezérlésbe. A [környezeti sablon](../../../code/.env.sample) csak helyőrzőket tartalmaz; a Python automatikusan nem olvas `.env` fájlokat, a folyamat változókat olvassa.

## Válassza ki az egyenértékű modellt

A telepítési nevek Ön által választott nevek, nem pedig katalógusazonosítók. Az elérhetőség és a telepítési típusok régiónként eltérnek; ellenőrizze, hogy a választott telepítés támogatja-e a v1 Chat Completions API-t, mielőtt mintát futtatna.

| Korábbi modell | Beállításra kerülő felhőtelepítés | Helyi választás |
|---|---|---|
| `Phi-3.5-mini-instruct` | Egy `Phi-4-mini-instruct` telepítés vagy egy támogatott szöveges chat megfelelője | `phi-4-mini` álnév |
| `Phi-3.5-vision-instruct` | Egy `Phi-4-multimodal-instruct` telepítés vagy egy támogatott kép-bemeneti megfelelő | Egy kifejezetten konfigurált látás modell, például `qwen3.5-9b`, ha támogatott a látás funkció |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | A megfelelő érvelési modell telepítése | Egy katalógusbeli érvelő modell; a `phi-4-mini` csak egy oktató alapmodell, nem érvelésre egyenértékű pótlék |

A [Microsoft modell katalógus](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) dokumentálja az Phi bemeneti képességeit. Csak szöveges modellek nem helyettesíthetik a látás modelleket. A Copilot minta nem tartalmaz funkcióhívó eszközöket: a `/gen` és `/image` chat kéréseket küldenek, míg a `/help` továbbra is a VS Code Copilot nyelvi modell API-t használja.

> [!IMPORTANT]
> Ellenőrizze a [modell kivonási ütemtervet](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) a workshop előtti előkészítéskor. 2026. december 4-i ellenőrzés alapján a felsorolt Phi-4 felhő ajánlatok 2027. január 17-én kerülnek kivonásra. Ezek a leképezések a jelenlegi képességeket írják le, nem a határozatlan elérhetőséget. A javasolt Managed Compute pótlás nem egy beilleszthető erőforrás-v1 végpont ehhez a gyárhoz. Válasszon elérhető és kompatibilis felhőtelepítést vagy használja a Foundry Localt, és validálja újra a modell képességeit a workshop előtt.

## Állítson be helyi lekérdezést

Kövesse a [Foundry Local CLI hivatkozást](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). Windows alatt telepítse a `winget install Microsoft.FoundryLocal` segítségével, majd nyissa meg újra a terminált. macOS Apple Silicon esetén használja a `brew tap microsoft/foundrylocal` parancsot, majd a `brew install foundrylocal`-t.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Alternatívaként a `foundry run phi-4-mini` letölti és elindít egy interaktív chatet. A jelenlegi CLI `foundry model load`-t használ a szerveroldali lekérdezéshez; nincs `foundry model run` parancs. Másolja ki a nyilvános API URL-t és a teljes betöltött modellazonosítót, beleértve a verzió suffixet is, ahelyett hogy az álnévvel hívná az OpenAI SDK-t.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

A végpontnak loopback HTTP-nek kell lennie. A helyi kérések dummy SDK kulccsal mennek, soha nem küldenek felhő azonosítókat, és nem térnek át titokban a felhőre. Helyi modell lekérdezéshez nem szükséges Azure előfizetés.

`/image` vagy látás jegyzetfüzet esetén először nézze meg a `foundry model info qwen3.5-9b`-t. Ha a katalógus látás támogatást jelez, és a hardvere képes azt betölteni, futtassa a `foundry model load qwen3.5-9b` -at, és állítsa be a `FOUNDRY_LOCAL_VISION_MODEL` változót a teljes betöltött azonosítóra. Enélkül a változó nélkül a kép kérések konfigurációs hibára futnak. Csak szöveges Phi modell nem helyettesíti a kép megértést.

### Hardver

Használjon támogatott Windows x64/Arm64 vagy macOS Apple Silicon eszközt. A kompatibilis CPU változat nem igényel dedikált GPU-t vagy NPU-t; lásd a [Foundry Local előfeltételei](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites) fejezetet.

Ehhez a workshophoz tervezzen **16 GB rendszer RAM-ot**, valamint elegendő szabad lemezterületet a kiválasztott modell és futáshoz. Ez minta javaslat, nem gyártói minimum. Az ellenőrzött katalógusban a Phi-4-mini CPU letöltés kb. 4,8 GB, a Qwen3.5-9B CUDA kb. 7 GB. Egy kisebb csak szöveges teszthez a `qwen2.5-0.5b-instruct-generic-cpu:4` változat kb. 822 MB, és elkerüli a GPU-illesztő függőségeket; nem Phi vagy érvelés minőségű egyenértékű. A letöltési méret nem a csúcsteljesítményű RAM vagy VRAM; a kontextus hossza, kép bemenetek és végrehajtó szolgáltató többlet terhelést ad. A hivatalos oldalak nem adnak meg univerzális modellenként minimumot; ellenőrizze a `foundry model info <alias>` -t, és validálja a betöltést a célhardveren.

A Qwen3.5-9B CUDA változat betöltődött a vizsgáló gépen, de a lekérdezés cuDNN Flash Attention hibával sikertelen volt. Egy kisebb, kb. 1 GB `qwen3.5-0.8b-generic-cpu:3` alternatíva visszaadott szöveget, de azt mondta, nem adtak meg képet, mind inline kép adatokkal, mind a bővítmény kép-URL kérésével együtt. Egyik látás út sem működött a telepített Foundry Local futtatókörnyezettel. Használjon hitelesített képfeldolgozó felhő telepítést a látás bemutatóhoz, amíg nem validálja a helyi kép megértést a cél futtatókörnyezetén. Egy sikeres modell betöltés vagy HTTP 200 válasz nem bizonyítéka a kép megértésének.

## Futtassa a Python jegyzetfüzeteket

A tároló (repository) gyökérkönyvtárából hozzon létre egy Python 3.12 vagy újabb virtuális környezetet, majd telepítse a megkötött lekérdező függőségeket:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

macOS vagy Linux alatt aktiválja a `source .venv/bin/activate`-vel. Állítsa be a szolgáltató változókat a jegyzetfüzet szerver indítása előtt. Nyissa meg a jegyzetfüzetet ebből a checkout könyvtárból, és válassza ezt a környezeti kernelt. Minden áthelyezett jegyzetfüzet megtalálja a [foundry_client.py](../../../code/foundry_client.py) fájlt az aktuális munkakönyvtárból, ami a checkouton belül kell legyen. Futtassa a cellákat sorrendben. További megkötött csomagokat telepít az egyes jegyzetfüzetek setup cellája, ha szükséges.

Ellenőrizze a generált kódot futtatás előtt, különösen a látás demonstráció `exec` celláját. Az nincs homokozóba zárva.

Az offline gyár és RAG regressziós ellenőrzéseinek futtatásához a tároló gyökeréből:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Ezek az ellenőrzések felhőlekérdezés és keresés szimulációkat használnak. Nem helyettesítik az élő telepítést vagy index bejárást.

## Codespaces és folytonos integráció

A tároló devcontainer biztosítja a Python környezetet, nem minden kiterjesztésfejlesztő eszközt. A TypeScript mintához először telepítse a Node.js 22 LTS és az Azure CLI eszközöket a fejlesztői környezetben. Jelentkezzen be `az login`-nal a Codespaces-ben, és állítsa be ugyanazokat a nem titkos végpont és telepítési változókat. A felhőlekérdezés Azure költségekkel jár; a Codespaces nem biztosít ingyenes modell lekérdezést.

A Foundry Local a kiterjesztés vagy jegyzetfüzet kernelét futtató gépen működik, nem a böngésző számítógépén. Ne irányítsa egy Codespace `localhost` végpontját egy laptopon futó modellre. Használjon támogatott helyi operációs rendszert az eszköz alapú útvonalhoz.

Egyik minta munkafolyamat sem igényel modell titkos kulcsot. Az automatikus felhőtesztekhez használjon szövetséges munkafolyamat-azonosítót megfelelő RBAC-kal és környezeti konfigurációval; ne vezessen be személyes hozzáférési tokent. Tartsa elkülönítve az offline és az opcióként választható számlázható élő teszteket.

## Hivatalos API hivatkozások

| Tétel | Ellenőrzött hivatkozás |
|---|---|
| OpenAI SDK áthelyezése, Python és JavaScript csomagok | [Áttelepítési útmutató](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Végpont, verziózás, token hatókör és RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi telepítési nevek és erőforrás-v1 fogyasztás | [Modellek telepítése Azure CLI vagy Bicep segítségével](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Jelenlegi felhő ajánlat életciklusa | [Modell kivonási ütemterv](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` és JavaScript kliens | [Támogatott nyelvek](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` telepítés, modell betöltés, azonosítók és helyi API | [CLI hivatkozás](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Python kliens gyár és fókuszált ellenőrzések | [Implementáció](../../../code/foundry_client.py), [tesztek](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->