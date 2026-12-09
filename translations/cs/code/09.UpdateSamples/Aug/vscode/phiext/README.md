# Pomocník Phi pro kódování pro Visual Studio Code

Vytvořte účastníka Copilot Chat, který generuje kód z textu nebo obrázku schématu. Microsoft Foundry Models je výchozí poskytovatel; Microsoft Foundry Local je volitelný poskytovatel přímo na zařízení.

Tento příklad dříve používal GitHub Models, který byl ukončen v červenci 2026.

## Požadavky

Nainstalujte Node.js 22 LTS, npm a Visual Studio Code 1.102 nebo novější s přístupem GitHub Copilot Chat. Připnuté SDK vyžadují Node.js 22, včetně hostitele rozšíření. Příkaz `/help` používá model Copilot; příkazy `/gen` a `/image` používají vašeho vybraného poskytovatele Foundry.

Pro inferenci v cloudu potřebujete předplatné Azure, prostředek a projekt Foundry, kompatibilní konfigurace textových a vizuálních modelů, Azure CLI a přístup **Cognitive Services OpenAI User** na prostředku. Postupujte podle [sdílené konfigurace Foundry](../../../../README-foundry.md) pro nasazení, RBAC, autentizaci Entra ID, mapování modelů, lokální instalaci, hardware a pokyny Codespaces.

## Konfigurace a spuštění

1. V terminálu otevřete tuto složku z vašeho checkoutu:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Upravte `.env` s koncovým bodem vašeho prostředku a názvy nasazení. Zachovejte `MODEL_PROVIDER=foundry` a `FOUNDRY_AUTH=entra`. Přihlaste se přes `az login` v tomto prostředí. Ladicí program čte `.env`; klíče nejsou ukládány v nastaveních VS Code. Koncový bod v1 nevyžaduje nastavení pojmenované verze API.
3. Otevřete tuto složku v VS Code. Spusťte `npm run compile`, pak stiskněte **F5** pro spuštění Extension Development Host.
4. V novém okně otevřete Copilot Chat a vyzkoušejte `@phicoding /help`, `@phicoding /gen Write a Python sorting function` a `@phicoding /image https://YOUR-HOST/chart.png`. Použijte dostupnou URL PNG nebo JPG, která obsahuje nesoukromá ukázková data.

Pro autentizaci klíčem pouze když je potřeba, explicitně nastavte `FOUNDRY_AUTH=api-key` a `FOUNDRY_API_KEY` ve vašem ignorovaném `.env`. Soubor nikdy neukládejte do repozitáře.

## Použití Foundry Local

Nainstalujte CLI a prohlédněte si katalog podle popisu v [lokální konfiguraci](../../../../README-foundry.md#nastavte-místní-inferenci). Spusťte `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` a `foundry model list --loaded --verbose`. Aktualizujte `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Nahraďte `PORT` a ID modelu výstupem z CLI, pak restartujte Extension Development Host. Phi-4-mini je pouze textový. Pro `/image` načtěte model, jehož výstup `foundry model info` potvrzuje podporu vidění, například `qwen3.5-9b` pokud je dostupný, a nastavte `FOUNDRY_LOCAL_VISION_MODEL` na jeho plné načtené ID. Bez toho příkaz hlásí chybějící konfiguraci místo odesílání obrázků do textového modelu nebo do cloudu.

## Zkontrolujte příklad

```powershell
npm run test:unit
npm run lint
npm run package
```

Jednotkové testy ověřují továrnu a všechny tři zpracovatele příkazů s lokálním testovacím HTTP koncovým bodem a mock API VS Code. Neprokazují skutečné inferování modelu ani reálnou relaci Copilota. Ručně spusťte všechny tři výše uvedené příkazy proti vašim nasazením a lokálním modelům, abyste ověřili generovaný výstup. `/gen` a `/image` vracejí kód; nevykonávají generované funkce.

[SCREENSHOT NUTNÝ: Konfigurace Foundry s autentizací Entra a výstup /gen.]

[SCREENSHOT NUTNÝ: Konfigurace vizuálního modelu Foundry Local a výstup /image.]

## Implementace a odkazy

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) si ponechává příkazy a výzvy. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) centralizuje výběr poskytovatele, přihlašovací údaje a názvy modelů. Staré nastavení tokenů bylo odstraněno.

Viz [příručka migrace SDK OpenAI](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [referenční autentizace v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [referenční příručka Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) a [API chatu VS Code](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->