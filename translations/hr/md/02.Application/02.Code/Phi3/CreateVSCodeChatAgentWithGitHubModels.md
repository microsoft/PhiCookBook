# Stvorite agenta Copilot Chat za Visual Studio Code s modelima Phi i Microsoft Foundry

Proširite Copilot Chat pomoću `@phicoding`, sudionika koji generira kod iz upita na prirodnom jeziku ili slike grafikona. Za zaključivanje u oblaku upotrijebite Microsoft Foundry Models, a za zaključivanje na uređaju Microsoft Foundry Local.

Ovaj je primjer prije koristio GitHub Models, čija je upotreba obustavljena u srpnju 2026.

## Istražite naredbe

| Naredba | Ponašanje |
|---|---|
| `@phicoding /help` | Predstavlja pomoćnika putem API-ja jezičnog modela za VS Code Copilot. Potreban je pristup Copilotu. |
| `@phicoding /gen <prompt>` | Generira kod pomoću konfiguriranog tekstnog modela. |
| `@phicoding /image <url>` | Generira kod za rekreiranje grafikona pomoću modela koji podržava obradu slika te URL-a PNG ili JPG datoteke. |

Registracija sudionika, upiti i parametri generiranja nalaze se u datoteci [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). Te naredbe vraćaju generirani tekst, a ne izvršive pozive alata. Pregledajte generirani kod prije pokretanja.

## Postavite modele

Slijedite upute za [postavljanje Foundryja i mapiranje modela](../../../../code/README-foundry.md). Preduvjeti za oblak su pretplata na Azure, resurs i projekt Foundry, kompatibilne implementacije tekstnog modela i modela za slike te pristup **Cognitive Services OpenAI User** na resursu za krajnju točku OpenAI v1. Prijavite se pomoću `az login`. Entra ID zadana je opcija; API ključ izričita je zamjenska opcija.

Prijašnji model `Phi-3.5-mini-instruct` mapira se na tekstnu implementaciju kao što je `Phi-4-mini-instruct`. Prijašnji model `Phi-3.5-vision-instruct` mapira se na implementaciju koja podržava slike, kao što je `Phi-4-multimodal-instruct`. Provjerite dostupnost u regiji i podršku za krajnju točku v1 za implementaciju koju odaberete; konfigurirana vrijednost naziv je vaše implementacije, a ne ID modela s prefiksom davatelja usluge.

Za lokalnu upotrebu instalirajte Foundry Local i pregledajte njegov katalog. Za tekst počnite s `foundry model load phi-4-mini`. Za slike odaberite model koji izričito oglašava podršku za obradu slika, kao što je `qwen3.5-9b`, ako je dostupan. Zahtjevi za hardver i preuzimanje opisani su u zajedničkim uputama za postavljanje; nemojte zamijeniti `/image` modelom koji podržava samo tekst.

## Pokrenite proširenje

1. Klonirajte ovo spremište i otvorite [mapu proširenja](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext) u Visual Studio Codeu.
2. Instalirajte Node.js 22 LTS i npm. U mapi proširenja pokrenite `npm ci`.
3. Kopirajte `.env.sample` u `.env`. Postavite `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` i `FOUNDRY_VISION_DEPLOYMENT` ili odaberite `MODEL_PROVIDER=foundry-local` i konfigurirajte lokalnu krajnju točku i pune ID-ove učitanih modela.
4. Pokrenite `npm run compile`, a zatim pritisnite **F5**. U okruženju Extension Development Host otvorite Copilot Chat i isprobajte tri gornje naredbe.

[Datoteka README s primjerom](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) sadrži potpune korake konfiguracije i provjere valjanosti. Program za ispravljanje pogrešaka čita zanemarenu datoteku `.env`; tajne više ne pripadaju postavkama VS Codea.

## Upoznajte klijenta

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) jedina je tvornica davatelja usluge. Za zaključivanje u oblaku koristi SDK za OpenAI i `DefaultAzureCredential` s davateljem tokena koji se osvježava. Za lokalno zaključivanje koristi krajnju točku kompatibilnu s OpenAI-jem na povratnoj petlji i ne zahtijeva vjerodajnice za oblak. Tvornica odbija nedostajuće postavke i nikad se ne prebacuje tiho između davatelja usluga.

Krajnja točka v1 za oblak završava s `/openai/v1/`; parametar `api-version` s datumom nije potreban. Pogledajte [službeni vodič za migraciju](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) i [referencu za provjeru autentičnosti v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Isprobajte povezane demonstracije u Pythonu:

- [Generirajte kod iz upita](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Generirajte kod iz slike grafikona](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Snimke zaslona i reference

Snimke zaslona starog davatelja usluge više ne prikazuju postupak postavljanja i ovdje nisu prikazane.

[POTREBNA SNIMKA ZASLONA: Krajnja točka implementacije Foundryja i konfiguracija proširenja s provjerom autentičnosti putem Entra ID-ja.]

[POTREBNA SNIMKA ZASLONA: @phicoding /help i /gen u okruženju Extension Development Host.]

[POTREBNA SNIMKA ZASLONA: @phicoding /image uz lokalni model Foundry koji podržava obradu slika.]

- [Referenca CLI-ja za Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Stvorite proširenje za VS Code](https://code.visualstudio.com/api/get-started/your-first-extension).
- [Chat API za VS Code](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->