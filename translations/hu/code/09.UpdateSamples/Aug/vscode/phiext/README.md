# Phi kódoló asszisztens a Visual Studio Code számára

Hozzon létre egy Copilot Chat résztvevőt, amely szövegből vagy diagramképből generál kódot. Az alapértelmezett szolgáltató a Microsoft Foundry Models; a Microsoft Foundry Local az opcionális helyi szolgáltató.

Ez a példa korábban GitHub Models-t használt, amelyet 2026 júliusában kivontak.

## Előfeltételek

Telepítse a Node.js 22 LTS-t, az npm-et, valamint a Visual Studio Code 1.102 vagy újabb verzióját GitHub Copilot Chat hozzáféréssel. A rögzített SDK-k megkövetelik a Node.js 22-t, beleértve a bővítmény hosztot is. A `/help` parancs Copilot modellt használ; a `/gen` és a `/image` parancsok a kiválasztott Foundry szolgáltatót használják.

Felhő alapú következtetéshez Azure-előfizetésre, Foundry-erőforrásra és projektre, kompatibilis szöveg- és látásmodell-telepítésekre, a Azure CLI-re és **Cognitive Services OpenAI User** hozzáférésre van szükség az erőforráson. Kövesse a [megosztott Foundry beállítást](../../../../README-foundry.md) telepítéshez, RBAC, Entra ID hitelesítéshez, modell leképezésekhez, helyi telepítéshez, hardverhez és Codespaces utasításokhoz.

## Beállítás és futtatás

1. Terminálban nyissa meg ezt a mappát a letöltéséből:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Szerkessze a `.env`-t az erőforrás végpontjával és a telepítés neveivel. Tartsa meg a `MODEL_PROVIDER=foundry` és `FOUNDRY_AUTH=entra` értékeket. Jelentkezzen be ebben a környezetben `az login`-vel. A hibakereső a `.env`-t olvassa; a kulcsok nincsenek eltárolva a VS Code beállításokban. Az 1-es verziójú végpont nem igényel időbélyeges API-verzió beállítást.
3. Nyissa meg ezt a mappát a VS Code-ben. Futtassa a `npm run compile`-t, majd nyomja meg a **F5**-t a Extension Development Host elindításához.
4. Az új ablakban nyissa meg a Copilot Chat-t, és próbálja ki a `@phicoding /help`, `@phicoding /gen Write a Python sorting function` és `@phicoding /image https://YOUR-HOST/chart.png` parancsokat. Használjon elérhető PNG vagy JPG URL-t, amely nem tartalmaz érzékeny mintaadatokat.

Igény szerinti kulcshitelesítéshez explicit módon állítsa be a `FOUNDRY_AUTH=api-key` és `FOUNDRY_API_KEY` értékeket az ignorált `.env` fájlban. Soha ne kövesse el a fájlt verziókezelőbe.

## Használja a Foundry Local-t

Telepítse a CLI-t és nézze át a katalógust a [helyi beállítás](../../../../README-foundry.md#állítson-be-helyi-lekérdezést) szerint. Futtassa a `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` és `foundry model list --loaded --verbose` parancsokat. Frissítse a `.env`-t:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Cserélje ki a `PORT`-t és a modellazonosítót a CLI kimenetre, majd indítsa újra a Extension Development Host-t. A Phi-4-mini csak szöveget kezel. `/image` esetén töltse be azt a modellt, amelynek a `foundry model info` kimenete megerősíti a látás támogatását, például ahol elérhető, a `qwen3.5-9b` modellt, és állítsa a `FOUNDRY_LOCAL_VISION_MODEL` a teljes betöltött azonosítóra. Enélkül a parancs konfigurációhiányt jelez, ahelyett, hogy képeket küldene szövegmodellnek vagy a felhőnek.

## Ellenőrizze a példát

```powershell
npm run test:unit
npm run lint
npm run package
```

Az egységtesztek lefedik a gyárat és mindhárom parancskezelőt egy helyi hamis HTTP végponttal és egy hamis VS Code API-val. Ezek nem bizonyítékai valódi modell-következtetésnek vagy valódi Copilot munkamenetnek. Manuálisan futtassa mindhárom fent említett parancsot saját telepítései és helyi modelljei ellen, hogy ellenőrizze a generált eredményt. A `/gen` és `/image` kódot ad vissza, de nem hajtja végre a generált függvényeket.

[KÉPERNYŐKÉP SZÜKSÉGES: Entra hitelesített Foundry konfiguráció és /gen kimenet.]

[KÉPERNYŐKÉP SZÜKSÉGES: Foundry Local látásmodell konfiguráció és /image kimenet.]

## Megvalósítás és hivatkozások

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) megőrzi a parancsokat és az utasításokat. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) központosítja a szolgáltató választást, hitelesítést és a modellneveket. A régi token beállításokat eltávolították.

Lásd az [OpenAI SDK migrációs útmutatót](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [v1 hitelesítési referencia](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [Foundry helyi CLI referencia](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) és [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat) dokumentációkat.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->