# Vytvořte agenta Visual Studio Code Copilot Chat s Phi a Microsoft Foundry

Rozšiřte Copilot Chat pomocí `@phicoding`, účastníka, který generuje kód z přirozeného jazykového podnětu nebo obrázku grafu. Použijte modely Microsoft Foundry pro cloudové inference nebo Microsoft Foundry Local pro inference na zařízení.

Tento příklad dříve používal GitHub Models, které byly ukončeny v červenci 2026.

## Prozkoumejte příkazy

| Příkaz | Chování |
|---|---|
| `@phicoding /help` | Představuje asistenta prostřednictvím API jazykového modelu VS Code Copilot. Vyžaduje přístup ke Copilotu. |
| `@phicoding /gen <prompt>` | Generuje kód pomocí nakonfigurovaného textového modelu. |
| `@phicoding /image <url>` | Generuje kód k rekreaci grafu pomocí modelu s schopnostmi vidění a URL PNG nebo JPG. |

Registrace účastníka, výzvy a parametry generování zůstávají v [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). Tyto příkazy vracejí vygenerovaný text, nikoli spustitelné nástroje. Zkontrolujte vygenerovaný kód před jeho spuštěním.

## Nastavte modely

Postupujte podle [Nastavení Foundry a mapování modelů](../../../../code/README-foundry.md). Cloudové požadavky zahrnují předplatné Azure, prostředek a projekt Foundry, kompatibilní nasazení textových a obrazových modelů a přístup **Cognitive Services OpenAI User** na prostředku pro OpenAI v1 endpoint. Přihlaste se pomocí `az login`. Entra ID je výchozí; API klíč je explicitní záložní varianta.

Původní model `Phi-3.5-mini-instruct` odpovídá textovému nasazení, jako je `Phi-4-mini-instruct`. Původní `Phi-3.5-vision-instruct` odpovídá nasazení s podporou obrázků, jako je `Phi-4-multimodal-instruct`. Zkontrolujte regionální dostupnost a podporu v1 endpoint pro vybrané nasazení; nakonfigurovaná hodnota je název vašeho nasazení, nikoli ID modelu s předponou poskytovatele.

Pro místní použití nainstalujte Foundry Local a prohlédněte si jeho katalog. Začněte s `foundry model load phi-4-mini` pro text. Pro obrázky vyberte model, který explicitně podporuje vidění, například `qwen3.5-9b`, pokud je dostupný. Požadavky na hardware a stahování jsou popsány ve společném nastavení; nenahrazujte `/image` textovým modelem bez vidění.

## Spusťte rozšíření

1. Klonujte tento repozitář a otevřete [složku rozšíření](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) ve Visual Studio Code.
2. Nainstalujte Node.js 22 LTS a npm. Ve složce rozšíření spusťte `npm ci`.
3. Zkopírujte `.env.sample` do `.env`. Nastavte `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` a `FOUNDRY_VISION_DEPLOYMENT`, nebo vyberte `MODEL_PROVIDER=foundry-local` a nakonfigurujte místní endpoint a úplná ID načtených modelů.
4. Spusťte `npm run compile` a poté stiskněte **F5**. V hostiteli pro vývoj rozšíření otevřete Copilot Chat a vyzkoušejte výše uvedené tři příkazy.

[README vzoru](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) obsahuje kompletní konfiguraci a kroky ověření. Ladicí nástroj čte ignorované `.env`; tajné údaje již nepatří do nastavení VS Code.

## Porozumění klientovi

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) je jediná továrna poskytovatele. Používá SDK OpenAI a `DefaultAzureCredential` s obnovovatelným tokenovým poskytovatelem pro cloudovou inferenci. Místní inference používá smyčkově vracející se endpoint kompatibilní s OpenAI bez cloudových přihlašovacích údajů. Továrna zamítá chybějící nastavení a nikdy automaticky nepřechází mezi poskytovateli.

Cloudový v1 endpoint končí na `/openai/v1/`; zastaralý parametr `api-version` není potřeba. Viz [oficiální průvodce migrací](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) a [referenční autentifikace v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Vyzkoušejte související demonstrační ukázky v Pythonu:

- [Generování kódu z podnětu](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Generování kódu z obrázku grafu](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Snímky obrazovky a reference

Snímky obrazovky starých poskytovatelů již nepopsují nastavení a zde nejsou zobrazeny.

[POŽADOVÁN SNÍMEK OBRAZOVKY: Endpoint nasazení Foundry a konfigurace rozšíření autentizovaná přes Entra.]

[POŽADOVÁN SNÍMEK OBRAZOVKY: @phicoding /help a /gen v hostiteli pro vývoj rozšíření.]

[POŽADOVÁN SNÍMEK OBRAZOVKY: @phicoding /image používající model Foundry Local s podporou vidění.]

- [Reference Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Vytvoření rozšíření VS Code](https://code.visualstudio.com/api/get-started/your-first-extension).
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->