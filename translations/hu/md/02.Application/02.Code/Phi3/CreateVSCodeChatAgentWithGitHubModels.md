# Hozzon létre egy Visual Studio Code Copilot Chat ügynököt Phi és Microsoft Foundry segítségével

Bővítse a Copilot Chat-et `@phicoding`-vel, egy résztvevővel, amely természetes nyelvű utasításból vagy diagramképből generál kódot. Használja a Microsoft Foundry Modelleket felhőbeli végrehajtáshoz, vagy a Microsoft Foundry Local-t eszközön futó végrehajtáshoz.

Ez a minta korábban GitHub Modelleket használt, amelyek 2026 júliusában megszűntek.

## Fedezze fel a parancsokat

| Parancs | Viselkedés |
|---|---|
| `@phicoding /help` | Bevezeti az asszisztenst a VS Code Copilot nyelvi modell API-ján keresztül. Copilot-hozzáférés szükséges. |
| `@phicoding /gen <prompt>` | Kódot generál a konfigurált szöveg modell alapján. |
| `@phicoding /image <url>` | Diagram újrageneráló kódot generál látásra képes modell és PNG vagy JPG URL használatával. |

A résztvevő regisztrációja, a parancsok és generálási paraméterek a [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) fájlban maradnak. Ezek a parancsok generált szöveget adnak vissza, nem futtatható eszközparancsokat. Futás előtt ellenőrizze a generált kódot.

## Állítsa be a modelleket

Kövesse a [Foundry beállítási és modell leképezési](../../../../code/README-foundry.md) útmutatót. Felhőbeli előfeltételek: Azure-előfizetés, Foundry erőforrás és projekt, kompatibilis szöveg- és képmodelek telepítése, valamint **Cognitive Services OpenAI User** hozzáférés az OpenAI v1 végponton az erőforráson. Jelentkezzen be `az login`-val. Az Entra ID az alapértelmezett; API-kulcs expliciten választható tartalék.

A korábbi `Phi-3.5-mini-instruct` modell egy olyan szövegtelepítéshez van leképezve, mint például `Phi-4-mini-instruct`. A korábbi `Phi-3.5-vision-instruct` egy képképes telepítéshez, mint például `Phi-4-multimodal-instruct`. Ellenőrizze a régió szerinti elérhetőséget és a v1 végpont támogatását a választott telepítéssel; a konfigurált érték a telepítés neve, nem szolgáltatói előtag nélküli modellazonosító.

Helyi használatra telepítse a Foundry Local-t, és tekintse át a katalógusát. Kezdje `foundry model load phi-4-mini`-vel szöveghez. Képekhez válasszon explicit módon látást támogató modellt, például `qwen3.5-9b` ahol elérhető. A hardver- és letöltési követelményeket a közös beállítás írja le; ne helyettesítsen szöveg-alapú modellt `/image` helyett.

## Futtassa a kiterjesztést

1. Klonozza ezt a tárolót, és nyissa meg [a kiterjesztés mappáját](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) a Visual Studio Code-ban.
2. Telepítse a Node.js 22 LTS-t és az npm-et. A kiterjesztés mappájában futtassa `npm ci`-t.
3. Másolja `.env.sample`-t `.env`-be. Állítsa be `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` és `FOUNDRY_VISION_DEPLOYMENT` értékeket, vagy válassza a `MODEL_PROVIDER=foundry-local`-t, és konfigurálja a helyi végpontot és a teljesen betöltött modellazonosítókat.
4. Futtassa a `npm run compile` parancsot, majd nyomja meg a **F5**-öt. A Kiterjesztésfejlesztési Gazdagépben nyissa meg a Copilot Chat-et, és próbálja ki a fenti három parancsot.

A [minta README](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) tartalmazza a teljes konfigurációs és érvényesítési lépéseket. A hibakereső figyelmen kívül hagyja a `.env`-t; titkok már nem a VS Code beállításokban vannak.

## Ismerje meg az ügyfelet

A [modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) az egyetlen szolgáltatógyár. Használja az OpenAI SDK-t és `DefaultAzureCredential`-t egy frissítő token-szolgáltatóval a felhőalapú végrehajtáshoz. A helyi végrehajtás egy OpenAI-kompatibilis lokális végpontot használ felhőt hitelesítés nélkül. A gyár elutasítja a hiányzó beállításokat, és soha nem vált automatikusan szolgáltatók között.

A v1 felhőalapú végpont `/openai/v1/`-ra végződik; egy elavult `api-version` paraméter nem szükséges. Lásd a [hivatalos migrációs útmutatót](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) és a [v1 hitelesítési hivatkozást](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Próbálja ki a kapcsolódó Python bemutatókat:

- [Kód generálása egy utasítás alapján](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Kód generálása egy diagramképből](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Képernyőképek és hivatkozások

A régi szolgáltató képernyőképei már nem írják le a beállítást, és itt nem jelennek meg.

[KÉPERNYŐKÉP SZÜKSÉGES: Foundry telepítési végpont és Entra-hitelesített kiterjesztés konfiguráció.]

[KÉPERNYŐKÉP SZÜKSÉGES: @phicoding /help és /gen a Kiterjesztésfejlesztési Gazdagépben.]

[KÉPERNYŐKÉP SZÜKSÉGES: @phicoding /image látásra képes Foundry Local modellel.]

- [Foundry Local CLI referenciák](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [VS Code kiterjesztés készítése](https://code.visualstudio.com/api/get-started/your-first-extension).
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->