# Vytvorte agenta Visual Studio Code Copilot Chat s Phi a Microsoft Foundry

Rozšírte Copilot Chat o `@phicoding`, účastníka, ktorý generuje kód na základe prirodzeného jazyka alebo obrázka grafu. Použite modely Microsoft Foundry pre cloudové inferencie alebo Microsoft Foundry Local pre inferenciu na zariadení.

Tento príklad predtým používal GitHub modely, ktoré boli ukončené v júli 2026.

## Preskúmajte príkazy

| Príkaz | Správanie |
|---|---|
| `@phicoding /help` | Zavádza asistenta prostredníctvom API jazykového modelu VS Code Copilot. Vyžaduje prístup ku Copilot. |
| `@phicoding /gen <prompt>` | Generuje kód pomocou nakonfigurovaného textového modelu. |
| `@phicoding /image <url>` | Generuje kód na obnovenie grafu pomocou modelu s vizuálnou schopnosťou a URL PNG alebo JPG obrázka. |

Registrácia účastníka, výzvy a parametre generovania zostávajú v [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). Tieto príkazy vracajú generovaný text, nie volania spustiteľných nástrojov. Pred spustením skontrolujte vygenerovaný kód.

## Nastavte modely

Postupujte podľa [nastavenia Foundry a mapovania modelov](../../../../code/README-foundry.md). Cloudové požiadavky sú predplatné Azure, zdroj a projekt Foundry, kompatibilné nasadenia textových a obrazových modelov a prístup **Cognitive Services OpenAI User** na zdroji pre OpenAI v1 endpoint. Prihláste sa pomocou `az login`. Entra ID je predvolené; API kľúč je explicitná záloha.

Bývalý model `Phi-3.5-mini-instruct` sa mapuje na textové nasadenie, ako je `Phi-4-mini-instruct`. Bývalý `Phi-3.5-vision-instruct` sa mapuje na nasadenie s vizuálnou schopnosťou, ako je `Phi-4-multimodal-instruct`. Skontrolujte regionálnu dostupnosť a podporu v1 endpointu pre vybrané nasadenie; nakonfigurovaná hodnota je názov nasadenia, nie ID modelu s predponou poskytovateľa.

Pre lokálne použitie nainštalujte Foundry Local a pozrite si jeho katalóg. Začnite s `foundry model load phi-4-mini` pre text. Pre obrázky vyberte model, ktorý explicitne podporuje vizuálne schopnosti, ako je `qwen3.5-9b`, kde je dostupný. Hardvérové a sťahovacie požiadavky sú popísané v spoločnom nastavení; nepoužívajte textový model namiesto `/image`.

## Spustite rozšírenie

1. Naklonujte tento repozitár a otvorte [priečinok rozšírenia](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) vo Visual Studio Code.
2. Nainštalujte Node.js 22 LTS a npm. V priečinku rozšírenia spustite `npm ci`.
3. Skopírujte `.env.sample` do `.env`. Nastavte `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` a `FOUNDRY_VISION_DEPLOYMENT`, alebo vyberte `MODEL_PROVIDER=foundry-local` a nakonfigurujte lokálny endpoint a plné ID nahraných modelov.
4. Spustite `npm run compile`, potom stlačte **F5**. V Extension Development Host otvorte Copilot Chat a vyskúšajte tri vyššie uvedené príkazy.

[README príklad](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) obsahuje kompletné kroky konfigurácie a overenia. Ladiaci nástroj číta ignorovaný `.env`; tajomstvá už nesmú byť v nastaveniach VS Code.

## Pochopte klienta

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) je jediná továreň poskytovateľa. Používa OpenAI SDK a `DefaultAzureCredential` s obnovovateľným tokenovým poskytovateľom pre cloudovú inferenciu. Lokálna inferencia používa lokálny OpenAI-kompatibilný endpoint bez cloudových prihlasovacích údajov. Továreň odmieta chýbajúce nastavenia a nikdy ticho neprechádza medzi poskytovateľmi.

Cloudový v1 endpoint končí na `/openai/v1/`; zastaraný parameter `api-version` nie je potrebný. Pozrite [oficiálny sprievodca migráciou](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) a [referenciu autentifikácie v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Vyskúšajte súvisiace Python ukážky:

- [Generovať kód zo zadania](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Generovať kód z obrázka grafu](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Snímky obrazovky a odkazy

Staré snímky poskytovateľa už nepopisujú nastavenie a nie sú tu zobrazené.

[POTREBNÁ SNÍMKA: Záverečný bod nasadenia Foundry a konfigurácia rozšírenia s autentifikáciou Entra.]

[POTREBNÁ SNÍMKA: @phicoding /help a /gen v Extension Development Host.]

[POTREBNÁ SNÍMKA: @phicoding /image pomocou modelu Foundry Local s vizuálnou schopnosťou.]

- [Referenčný manuál Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Vytvoriť rozšírenie VS Code](https://code.visualstudio.com/api/get-started/your-first-extension).
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->