# Asistent kódovania Phi pre Visual Studio Code

Vytvorte účastníka Copilot Chat, ktorý generuje kód z textu alebo obrázka diagramu. Predvoleným poskytovateľom je Microsoft Foundry Models; voliteľným poskytovateľom na zariadení je Microsoft Foundry Local.

Tento príklad predtým používal GitHub Models, ktoré bolo ukončené v júli 2026.

## Požiadavky

Nainštalujte Node.js 22 LTS, npm a Visual Studio Code 1.102 alebo novší s prístupom GitHub Copilot Chat. Pripnuté SDK vyžadujú Node.js 22, vrátane rozšíreného hostiteľa. Príkaz `/help` používa model Copilot; príkazy `/gen` a `/image` používajú váš vybraný poskytovateľ Foundry.

Pre cloudovú inferenciu potrebujete predplatné Azure, Foundry zdroj a projekt, kompatibilné nasadenia textových a vizionárskych modelov, Azure CLI a prístup **Cognitive Services OpenAI User** k zdroju. Postupujte podľa [zdieľanej konfigurácie Foundry](../../../../README-foundry.md) pre nasadenie, RBAC, Entra ID overovanie, mapovanie modelov, lokálnu inštaláciu, hardvér a pokyny Codespaces.

## Konfigurácia a spustenie

1. V termináli otvorte túto zložku zo svojho checkoutu:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Upravte `.env` s koncovým bodom a názvami nasadení vašich zdrojov. Zachovajte `MODEL_PROVIDER=foundry` a `FOUNDRY_AUTH=entra`. Prihláste sa cez `az login` v tomto prostredí. Ladič číta `.env`; kľúče sa neukladajú v nastaveniach VS Code. Koncový bod v1 nevyžaduje nastavenie dátovanej verzie API.
3. Otvorte túto zložku v VS Code. Spustite `npm run compile` a potom stlačte **F5**, čím spustíte Extension Development Host.
4. V novom okne otvorte Copilot Chat a vyskúšajte `@phicoding /help`, `@phicoding /gen Write a Python sorting function` a `@phicoding /image https://YOUR-HOST/chart.png`. Použite dostupnú PNG alebo JPG URL obsahujúcu nesenzitívne vzorové dáta.

Pre autentifikáciu kľúčom iba keď je to potrebné, explicitne nastavte `FOUNDRY_AUTH=api-key` a `FOUNDRY_API_KEY` vo vašom ignorovanom `.env`. Nikdy tento súbor nezverejňujte.

## Použitie Foundry Local

Nainštalujte CLI a prezrite si katalóg podľa [lokálnej konfigurácie](../../../../README-foundry.md#nastavenie-lokálnej-inferencie). Spustite `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` a `foundry model list --loaded --verbose`. Aktualizujte `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Nahraďte `PORT` a ID modelu výstupom CLI, potom reštartujte Extension Development Host. Phi-4-mini je len textové. Pre `/image` načítajte model, ktorého výstup `foundry model info` potvrdzuje podporu vízie, napríklad `qwen3.5-9b` kde je dostupný, a nastavte `FOUNDRY_LOCAL_VISION_MODEL` na jeho plné načítané ID. Bez toho príkaz oznámi chýbajúcu konfiguráciu namiesto odoslania obrázkov do textového modelu alebo cloudu.

## Skontrolujte príklad

```powershell
npm run test:unit
npm run lint
npm run package
```

Jednotkové testy testujú fabriku a všetky tri spracovateľov príkazov s lokálnym HTTP koncovým bodom a simulovaným API VS Code. Nie sú dôkazom reálnej inferencie modelu ani skutočnej relácie Copilot. Ručne spustite všetky tri príkazy voči vašim nasadeniam a lokálnym modelom, aby ste skontrolovali generovaný výstup. `/gen` a `/image` vracajú kód; nevykonávajú generované funkcie.

[POTREBNÝ SNÍMOK OBRAZOVKY: Konfigurácia Foundry overená cez Entra a výstup /gen.]

[POTREBNÝ SNÍMOK OBRAZOVKY: Konfigurácia víziového modelu Foundry Local a výstup /image.]

## Implementácia a odkazy

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) uchováva príkazy a výzvy. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) centralizuje výber poskytovateľa, poverenia a názvy modelov. Staré nastavenia tokenov boli odstránené.

Pozrite si [sprievodcu migráciou OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [referenciu autentifikácie v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [referenciu CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) a [API rozhovoru vo VS Code](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->