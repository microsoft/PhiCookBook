# Ustvarite agenta Copilot Chat za Visual Studio Code s Phi in Microsoft Foundry

Razširite Copilot Chat z `@phicoding`, udeležencem, ki ustvari kodo na podlagi poziva v naravnem jeziku ali slike grafikona. Za sklepanje v oblaku uporabite Microsoft Foundry Models, za sklepanje v napravi pa Microsoft Foundry Local.

Ta vzorec je prej uporabljal GitHub Models, ki je bil ukinjen julija 2026.

## Raziščite ukaze

| Ukaz | Delovanje |
|---|---|
| `@phicoding /help` | Predstavi pomočnika prek API-ja jezikovnih modelov Copilot v VS Code. Zahteva dostop do Copilota. |
| `@phicoding /gen <prompt>` | Ustvari kodo z uporabo konfiguriranega besedilnega modela. |
| `@phicoding /image <url>` | Ustvari kodo za poustvarjanje grafikona z uporabo modela z zmožnostjo obdelave slik ter URL-ja PNG ali JPG. |

Registracija udeleženca, pozivi in parametri generiranja so še vedno v datoteki [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). Ti ukazi vrnejo ustvarjeno besedilo, ne izvršljivih klicev orodij. Pred zagonom preglejte ustvarjeno kodo.

## Nastavite modele

Upoštevajte [navodila za nastavitev Foundry in preslikave modelov](../../../../code/README-foundry.md). Za oblak potrebujete naročnino Azure, vir in projekt Foundry, združljive uvedbe besedilnega in slikovnega modela ter dostop **Cognitive Services OpenAI User** do vira za končno točko OpenAI v1. Vpišite se z `az login`. Privzeto je na voljo Entra ID; ključ API je izrecna nadomestna možnost.

Prejšnji model `Phi-3.5-mini-instruct` se preslika v besedilno uvedbo, kot je `Phi-4-mini-instruct`. Prejšnji `Phi-3.5-vision-instruct` se preslika v uvedbo z zmožnostjo obdelave slik, kot je `Phi-4-multimodal-instruct`. Preverite regionalno razpoložljivost in podporo končne točke v1 za izbrano uvedbo; konfigurirana vrednost je ime vaše uvedbe, ne ID modela s predpono ponudnika.

Za lokalno uporabo namestite Foundry Local in preglejte njegov katalog. Začnite z `foundry model load phi-4-mini` za besedilo. Za slike izberite model, ki izrecno navaja podporo za vid, na primer `qwen3.5-9b`, če je na voljo. Zahteve glede strojne opreme in prenosa so opisane v skupnih navodilih za nastavitev; modela, ki podpira samo besedilo, ne zamenjajte za `/image`.

## Zaženite razširitev

1. Klonirajte ta repozitorij in odprite [mapo razširitve](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext) v Visual Studio Code.
2. Namestite Node.js 22 LTS in npm. V mapi razširitve zaženite `npm ci`.
3. Kopirajte `.env.sample` v `.env`. Nastavite `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` in `FOUNDRY_VISION_DEPLOYMENT` ali izberite `MODEL_PROVIDER=foundry-local` ter konfigurirajte lokalno končno točko in polne ID-je naloženih modelov.
4. Zaženite `npm run compile` in nato pritisnite **F5**. V gostitelju za razvoj razširitev odprite Copilot Chat in preizkusite tri zgornje ukaze.

[Datoteka README z vzorcem](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) vsebuje celotna navodila za konfiguracijo in preverjanje. Razhroščevalnik bere prezrto datoteko `.env`; skrivnosti ne sodijo več v nastavitve VS Code.

## Spoznajte odjemalca

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) je edina tovarna ponudnikov. Za sklepanje v oblaku uporablja SDK OpenAI in `DefaultAzureCredential` z osvežujočim ponudnikom žetonov. Lokalno sklepanje uporablja zanko lokalne povratne povezave z združljivo končno točko OpenAI in ne potrebuje poverilnic za oblak. Tovarna zavrne manjkajoče nastavitve in nikoli ne preklopi tiho med ponudniki.

Končna točka v1 za oblak se konča z `/openai/v1/`; parameter `api-version` z datumom ni potreben. Oglejte si [uradna navodila za selitev](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) in [referenčni priročnik za preverjanje pristnosti v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Preizkusite povezane predstavitve v Pythonu:

- [Ustvarjanje kode iz poziva](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Ustvarjanje kode iz slike grafikona](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Posnetki zaslona in reference

Stari posnetki zaslona ponudnika ne opisujejo več nastavitve, zato niso prikazani tukaj.

[POTREBEN POSNETEK ZASLONA: Končna točka uvedbe Foundry in konfiguracija razširitve s preverjanjem pristnosti Entra.]

[POTREBEN POSNETEK ZASLONA: @phicoding /help in /gen v gostitelju za razvoj razširitev.]

[POTREBEN POSNETEK ZASLONA: @phicoding /image z modelom Foundry Local, ki podpira vid.]

- [Referenčni priročnik za CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Ustvarjanje razširitve za VS Code](https://code.visualstudio.com/api/get-started/your-first-extension).
- [API za klepet VS Code](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->