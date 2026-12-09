# Phi pomoćnik za programiranje za Visual Studio Code

Stvorite sudionika za Copilot Chat koji generira kod iz teksta ili slike grafikona. Microsoft Foundry Models zadani je pružatelj; Microsoft Foundry Local neobavezni je pružatelj na uređaju.

Ovaj je primjer prethodno koristio GitHub Models, koji je povučen iz upotrebe u srpnju 2026.

## Preduvjeti

Instalirajte Node.js 22 LTS, npm i Visual Studio Code 1.102 ili noviji s pristupom GitHub Copilot Chatu. Prikvačeni SDK-ovi zahtijevaju Node.js 22, uključujući i u hostu proširenja. Naredba `/help` koristi model Copilot; naredbe `/gen` i `/image` koriste vaš odabrani pružatelj Foundry.

Za zaključivanje u oblaku potreban vam je Azure pretplatnički račun, resurs i projekt Foundry, kompatibilne implementacije tekstualnih i vizualnih modela, Azure CLI i pristup **Cognitive Services OpenAI User** na resursu. Slijedite [zajedničke upute za postavljanje Foundryja](../../../../README-foundry.md) za upute o implementaciji, RBAC-u, provjeri autentičnosti Entra ID-a, mapiranju modela, lokalnoj instalaciji, hardveru i Codespacesu.

## Konfiguriranje i pokretanje

1. U terminalu otvorite ovu mapu iz svojeg lokalnog repozitorija:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Uredite `.env` s krajnjom točkom resursa i nazivima implementacija. Zadržite `MODEL_PROVIDER=foundry` i `FOUNDRY_AUTH=entra`. Prijavite se pomoću `az login` u ovom okruženju. Program za ispravljanje pogrešaka čita `.env`; ključevi se ne pohranjuju u postavkama VS Codea. Krajnja točka v1 ne zahtijeva postavku verzije API-ja s datumom.
3. Otvorite ovu mapu u VS Codeu. Pokrenite `npm run compile`, a zatim pritisnite **F5** da biste pokrenuli Extension Development Host.
4. U novom prozoru otvorite Copilot Chat i isprobajte `@phicoding /help`, `@phicoding /gen Write a Python sorting function` i `@phicoding /image https://YOUR-HOST/chart.png`. Upotrijebite dostupni URL PNG ili JPG slike s neosjetljivim oglednim podacima.

Za provjeru autentičnosti ključem, samo kada je potrebna, izričito postavite `FOUNDRY_AUTH=api-key` i `FOUNDRY_API_KEY` u zanemarenu datoteku `.env`. Nikad nemojte predati tu datoteku u repozitorij.

## Korištenje Foundry Local

Instalirajte CLI i pregledajte katalog prema uputama u [lokalnim uputama za postavljanje](../../../../README-foundry.md#set-up-local-inference). Pokrenite `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` i `foundry model list --loaded --verbose`. Ažurirajte `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Zamijenite `PORT` i ID modela izlazom CLI-ja, a zatim ponovno pokrenite Extension Development Host. Phi-4-mini podržava samo tekst. Za `/image` učitajte model čiji izlaz naredbe `foundry model info` potvrđuje podršku za vizualne podatke, primjerice `qwen3.5-9b` ako je dostupan, i postavite `FOUNDRY_LOCAL_VISION_MODEL` na njegov puni učitani ID. Bez toga naredba prijavljuje nedostajuću konfiguraciju umjesto da šalje slike tekstualnom modelu ili u oblak.

## Provjera primjera

```powershell
npm run test:unit
npm run lint
npm run package
```

Jedinični testovi provjeravaju tvornicu i sva tri rukovatelja naredbi s lažnom lokalnom HTTP krajnjom točkom i lažnim API-jem VS Codea. Oni nisu dokaz stvarnog zaključivanja modela ni stvarne Copilot sesije. Ručno pokrenite sve tri prethodne naredbe za svoje implementacije i lokalne modele kako biste provjerili generirani izlaz. `/gen` i `/image` vraćaju kod; ne izvršavaju generirane funkcije.

[POTREBAN SNIMAK ZASLONA: Konfiguracija Foundryja s provjerom autentičnosti Entra i izlazom naredbe /gen.]

[POTREBAN SNIMAK ZASLONA: Konfiguracija vizualnog modela Foundry Local i izlaz naredbe /image.]

## Implementacija i reference

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) zadržava naredbe i upite. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) objedinjuje odabir pružatelja, vjerodajnice i nazive modela. Stare postavke tokena uklonjene su.

Pogledajte [vodič za migraciju OpenAI SDK-a](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [referencu za provjeru autentičnosti v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [referencu za CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) i [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->