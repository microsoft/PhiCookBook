# Phi pomočnik za programiranje za Visual Studio Code

Ustvarite udeleženca Copilot Chat, ki ustvarja kodo iz besedila ali slike grafikona. Privzeti ponudnik so modeli Microsoft Foundry; Microsoft Foundry Local je izbirni ponudnik za uporabo v napravi.

Ta vzorec je prej uporabljal GitHub Models, ki je bil ukinjen julija 2026.

## Pogoji

Namestite Node.js 22 LTS, npm in Visual Studio Code 1.102 ali novejšo različico z dostopom do GitHub Copilot Chat. Pripeti SDK-ji zahtevajo Node.js 22, tudi v gostitelju razširitev. Ukaz `/help` uporablja model Copilot; ukaza `/gen` in `/image` uporabljata izbranega ponudnika Foundry.

Za sklepanje v oblaku potrebujete naročnino Azure, vir in projekt Foundry, združljive uvedbe besedilnih in vidnih modelov, Azure CLI ter dostop **Cognitive Services OpenAI User** do vira. Za navodila za uvedbo, RBAC, preverjanje pristnosti Entra ID, preslikave modelov, lokalno namestitev, strojno opremo in Codespaces upoštevajte [skupna navodila za nastavitev Foundry](../../../../README-foundry.md).

## Konfiguracija in zagon

1. V terminalu odprite to mapo iz svojega izvornega drevesa:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Uredite `.env` z končno točko vira in imeni uvedb. Ohranite `MODEL_PROVIDER=foundry` in `FOUNDRY_AUTH=entra`. V tem okolju se prijavite z `az login`. Razhroščevalnik bere `.env`; ključi niso shranjeni v nastavitvah VS Code. Končna točka v1 ne zahteva nastavitve datuma različice API-ja.
3. Odprite to mapo v VS Code. Zaženite `npm run compile`, nato pritisnite **F5**, da zaženete gostitelja za razvoj razširitev.
4. V novem oknu odprite Copilot Chat in preizkusite `@phicoding /help`, `@phicoding /gen Write a Python sorting function` in `@phicoding /image https://YOUR-HOST/chart.png`. Uporabite dosegljiv URL PNG ali JPG, ki vsebuje neobčutljive vzorčne podatke.

Za preverjanje pristnosti s ključem, samo kadar je to potrebno, izrecno nastavite `FOUNDRY_AUTH=api-key` in `FOUNDRY_API_KEY` v prezrti datoteki `.env`. Datoteke nikoli ne potrdite v repozitorij.

## Uporaba Foundry Local

Namestite CLI in preglejte katalog, kot je opisano v [navodilih za lokalno nastavitev](../../../../README-foundry.md#set-up-local-inference). Zaženite `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` in `foundry model list --loaded --verbose`. Posodobite `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Zamenjajte `PORT` in ID modela z izpisom CLI, nato znova zaženite gostitelja za razvoj razširitev. Phi-4-mini podpira samo besedilo. Za `/image` naložite model, pri katerem izpis `foundry model info` potrjuje podporo za vidne podatke, na primer `qwen3.5-9b`, če je na voljo, in nastavite `FOUNDRY_LOCAL_VISION_MODEL` na njegov polni naloženi ID. Brez tega ukaz sporoči, da manjka konfiguracija, namesto da bi poslal slike besedilnemu modelu ali v oblak.

## Preverjanje vzorca

```powershell
npm run test:unit
npm run lint
npm run package
```

Enotski testi preizkusijo tovarno in vse tri obravnavalnike ukazov z lažno lokalno končno točko HTTP in lažnim API-jem VS Code. Ne dokazujejo dejanskega sklepanja modela ali resnične seje Copilot. Ročno zaženite vse tri zgornje ukaze za svoje uvedbe in lokalne modele ter preverite ustvarjeni izhod. `/gen` in `/image` vrneta kodo; ustvarjenih funkcij ne izvajata.

[POTREBEN POSNETEK ZASLONA: Konfiguracija Foundry s preverjanjem pristnosti Entra in izhod ukaza /gen.]

[POTREBEN POSNETEK ZASLONA: Konfiguracija vidnega modela Foundry Local in izhod ukaza /image.]

## Implementacija in reference

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) ohranja ukaze in pozive. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) centralizira izbiro ponudnika, poverilnice in imena modelov. Stare nastavitve žetonov so odstranjene.

Oglejte si [vodnik za prehod na OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [referenco za preverjanje pristnosti v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [referenco CLI za Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) in [API Chat za VS Code](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->