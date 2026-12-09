# Phi-codeassistent voor Visual Studio Code

Maak een Copilot Chat-deelnemer die code genereert op basis van tekst of een grafiekafbeelding. Microsoft Foundry Models is de standaardprovider; Microsoft Foundry Local is de optionele provider op het apparaat.

Dit voorbeeld gebruikte eerder GitHub Models, dat in juli 2026 is beëindigd.

## Vereisten

Installeer Node.js 22 LTS, npm en Visual Studio Code 1.102 of hoger met toegang tot GitHub Copilot Chat. De vastgepinde SDK's vereisen Node.js 22, ook in de extensiehost. De opdracht `/help` gebruikt een Copilot-model; de opdrachten `/gen` en `/image` gebruiken de door jou geselecteerde Foundry-provider.

Voor deductie in de cloud heb je een Azure-abonnement, een Foundry-resource en -project, compatibele implementaties van tekst- en vision-modellen, de Azure CLI en toegang tot **Cognitive Services OpenAI User** op de resource nodig. Volg de [gedeelde Foundry-installatiehandleiding](../../../../README-foundry.md) voor instructies over implementatie, RBAC, Entra ID-verificatie, modeltoewijzingen, lokale installatie, hardware en Codespaces.

## Configureren en uitvoeren

1. Open in een terminal deze map vanuit je lokale kopie van de repository:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Bewerk `.env` met het eindpunt van je resource en je implementatienamen. Behoud `MODEL_PROVIDER=foundry` en `FOUNDRY_AUTH=entra`. Meld je in deze omgeving aan met `az login`. De debugger leest `.env`; sleutels worden niet opgeslagen in de instellingen van VS Code. Voor het v1-eindpunt is geen gedateerde API-versie-instelling nodig.
3. Open deze map in VS Code. Voer `npm run compile` uit en druk vervolgens op **F5** om de Extension Development Host te starten.
4. Open in het nieuwe venster Copilot Chat en probeer `@phicoding /help`, `@phicoding /gen Write a Python sorting function` en `@phicoding /image https://YOUR-HOST/chart.png`. Gebruik een bereikbare PNG- of JPG-URL met niet-gevoelige voorbeeldgegevens.

Alleen als sleutelverificatie vereist is, stel je `FOUNDRY_AUTH=api-key` en `FOUNDRY_API_KEY` expliciet in je genegeerde `.env` in. Commit het bestand nooit.

## Foundry Local gebruiken

Installeer de CLI en bekijk de catalogus zoals beschreven in de [lokale installatiehandleiding](../../../../README-foundry.md#set-up-local-inference). Voer `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` en `foundry model list --loaded --verbose` uit. Werk `.env` bij:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Vervang `PORT` en de model-ID door de uitvoer van de CLI en start vervolgens de Extension Development Host opnieuw. Phi-4-mini ondersteunt alleen tekst. Laad voor `/image` een model waarvan de uitvoer van `foundry model info` vision-ondersteuning bevestigt, bijvoorbeeld `qwen3.5-9b` waar beschikbaar, en stel `FOUNDRY_LOCAL_VISION_MODEL` in op de volledige ID van het geladen model. Zonder deze instelling meldt de opdracht dat een configuratie ontbreekt, in plaats van afbeeldingen naar een tekstmodel of de cloud te sturen.

## Het voorbeeld controleren

```powershell
npm run test:unit
npm run lint
npm run package
```

De unittests testen de factory en alle drie de opdrachtafhandelaars met een nagebootst lokaal HTTP-eindpunt en een nagebootste VS Code-API. Ze vormen geen bewijs van echte modelinferentie of een echte Copilot-sessie. Voer alle drie bovenstaande opdrachten handmatig uit met je implementaties en lokale modellen om de gegenereerde uitvoer te controleren. `/gen` en `/image` retourneren code; ze voeren gegenereerde functies niet uit.

[SCHERMAFBEELDING NODIG: Foundry-configuratie met Entra-verificatie en uitvoer van /gen.]

[SCHERMAFBEELDING NODIG: configuratie van het vision-model Foundry Local en uitvoer van /image.]

## Implementatie en referenties

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) bevat nog steeds de opdrachten en prompts. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) centraliseert de providerselectie, referenties en modelnamen. De oude tokeninstellingen zijn verwijderd.

Zie de [migratiehandleiding voor de OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), de [referentie voor v1-verificatie](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), de [CLI-referentie voor Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) en de [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**: Deze vertaling is met hulp van AI gemaakt. Bij verschillen is het Engelse origineel leidend.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->