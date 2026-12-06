# Phi-kodassistent för Visual Studio Code

Skapa en Copilot Chat-deltagare som genererar kod utifrån text eller en diagrambild. Microsoft Foundry Models är standardleverantören och Microsoft Foundry Local är en valfri leverantör som körs på enheten.

Det här exemplet använde tidigare GitHub Models, som avvecklades i juli 2026.

## Förutsättningar

Installera Node.js 22 LTS, npm och Visual Studio Code 1.102 eller senare med åtkomst till GitHub Copilot Chat. De versionslåsta SDK:erna kräver Node.js 22, även i tilläggsvärden. Kommandot `/help` använder en Copilot-modell. Kommandona `/gen` och `/image` använder den Foundry-leverantör du har valt.

För inferens i molnet behöver du en Azure-prenumeration, en Foundry-resurs och ett projekt, kompatibla distributioner av text- och bildmodeller, Azure CLI samt åtkomst till **Cognitive Services OpenAI User** på resursen. Följ den [gemensamma installationsguiden för Foundry](../../../../README-foundry.md) för instruktioner om distribution, RBAC, Entra ID-autentisering, modellmappningar, lokal installation, maskinvara och Codespaces.

## Konfigurera och kör

1. Öppna den här mappen från din utcheckade kopia i en terminal:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Redigera `.env` med resursens slutpunkt och namnen på dina distributioner. Behåll `MODEL_PROVIDER=foundry` och `FOUNDRY_AUTH=entra`. Logga in med `az login` i den här miljön. Felsökaren läser `.env`; nycklar lagras inte i inställningarna för VS Code. Slutpunkten för v1 kräver ingen daterad inställning för API-version.
3. Öppna den här mappen i VS Code. Kör `npm run compile` och tryck sedan på **F5** för att starta Extension Development Host.
4. Öppna Copilot Chat i det nya fönstret och prova `@phicoding /help`, `@phicoding /gen Write a Python sorting function` och `@phicoding /image https://YOUR-HOST/chart.png`. Använd en tillgänglig PNG- eller JPG-URL som innehåller exempeldata utan känslig information.

Endast när nyckelautentisering krävs ska du uttryckligen ange `FOUNDRY_AUTH=api-key` och `FOUNDRY_API_KEY` i din ignorerade `.env`. Checka aldrig in filen.

## Använd Foundry Local

Installera CLI-verktyget och undersök katalogen enligt beskrivningen i [installationsguiden för lokal användning](../../../../README-foundry.md#set-up-local-inference). Kör `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` och `foundry model list --loaded --verbose`. Uppdatera `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Ersätt `PORT` och modell-ID:t med utdata från CLI-verktyget och starta sedan om Extension Development Host. Phi-4-mini stöder endast text. För `/image` laddar du en modell vars utdata från `foundry model info` bekräftar stöd för bildtolkning, till exempel `qwen3.5-9b` där den är tillgänglig, och anger dess fullständiga laddade ID i `FOUNDRY_LOCAL_VISION_MODEL`. Utan detta rapporterar kommandot att konfiguration saknas i stället för att skicka bilder till en textmodell eller molnet.

## Kontrollera exemplet

```powershell
npm run test:unit
npm run lint
npm run package
```

Enhetstesterna testar fabriken och alla tre kommandohanterare med en simulerad lokal HTTP-slutpunkt och ett simulerat VS Code-API. De bevisar inte att faktisk modellinferens eller en riktig Copilot-session fungerar. Kör alla tre kommandona ovan manuellt mot dina distributioner och lokala modeller för att kontrollera den genererade utdata. `/gen` och `/image` returnerar kod; de kör inte genererade funktioner.

[SKÄRMBILD BEHÖVS: Entra-autentiserad Foundry-konfiguration och utdata från /gen.]

[SKÄRMBILD BEHÖVS: Konfiguration av bildtolkningsmodell för Foundry Local och utdata från /image.]

## Implementering och referenser

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) innehåller fortfarande kommandona och promptarna. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) samlar val av leverantör, autentiseringsuppgifter och modellnamn på ett ställe. De gamla tokeninställningarna har tagits bort.

Se [migreringsguiden för OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [referensen för v1-autentisering](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [CLI-referensen för Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) och [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**: Översättningen har tagits fram med hjälp av AI. Vid skillnader gäller det engelska originalet.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->