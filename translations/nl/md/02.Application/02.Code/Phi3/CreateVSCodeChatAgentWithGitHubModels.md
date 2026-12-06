# Een Visual Studio Code Copilot Chat-agent maken met Phi en Microsoft Foundry

Breid Copilot Chat uit met `@phicoding`, een deelnemer die code genereert op basis van een prompt in natuurlijke taal of een grafiekafbeelding. Gebruik Microsoft Foundry Models voor inferentie in de cloud of Microsoft Foundry Local voor inferentie op het apparaat.

Dit voorbeeld gebruikte eerder GitHub Models, dat in juli 2026 is beëindigd.

## De opdrachten verkennen

| Opdracht | Gedrag |
|---|---|
| `@phicoding /help` | Introduceert de assistent via de VS Code Copilot-taalmodel-API. Vereist toegang tot Copilot. |
| `@phicoding /gen <prompt>` | Genereert code met het geconfigureerde tekstmodel. |
| `@phicoding /image <url>` | Genereert code om een grafiek na te maken met een model dat vision ondersteunt en een PNG- of JPG-URL. |

De registratie van de deelnemer, prompts en generatieparameters blijven in [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) staan. Deze opdrachten retourneren gegenereerde tekst, geen uitvoerbare toolaanroepen. Controleer gegenereerde code voordat je deze uitvoert.

## De modellen instellen

Volg de [Foundry-installatiehandleiding en modeltoewijzingen](../../../../code/README-foundry.md). Voor de cloud zijn een Azure-abonnement, een Foundry-resource en -project, compatibele implementaties van tekst- en afbeeldingsmodellen en toegang tot **Cognitive Services OpenAI User** op de resource voor het OpenAI v1-eindpunt vereist. Meld je aan met `az login`. Entra ID is de standaard; een API-sleutel is een expliciete terugvaloptie.

Het voormalige model `Phi-3.5-mini-instruct` wordt toegewezen aan een tekstimplementatie zoals `Phi-4-mini-instruct`. Het voormalige model `Phi-3.5-vision-instruct` wordt toegewezen aan een implementatie die afbeeldingen ondersteunt, zoals `Phi-4-multimodal-instruct`. Controleer de regionale beschikbaarheid en ondersteuning voor het v1-eindpunt van de gekozen implementatie; de geconfigureerde waarde is je implementatienaam, geen model-ID met een providerprefix.

Installeer Foundry Local voor lokaal gebruik en bekijk de catalogus. Begin met `foundry model load phi-4-mini` voor tekst. Selecteer voor afbeeldingen een model dat expliciet vision-ondersteuning vermeldt, zoals `qwen3.5-9b` waar beschikbaar. De hardware- en downloadvereisten staan in de gedeelde installatiehandleiding; vervang `/image` niet door een model dat alleen tekst ondersteunt.

## De extensie uitvoeren

1. Kloon deze repository en open [de extensiemap](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) in Visual Studio Code.
2. Installeer Node.js 22 LTS en npm. Voer in de extensiemap `npm ci` uit.
3. Kopieer `.env.sample` naar `.env`. Stel `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` en `FOUNDRY_VISION_DEPLOYMENT` in, of selecteer `MODEL_PROVIDER=foundry-local` en configureer het lokale eindpunt en de volledige ID's van de geladen modellen.
4. Voer `npm run compile` uit en druk vervolgens op **F5**. Open Copilot Chat in de Extension Development Host en probeer de drie bovenstaande opdrachten.

De [README van het voorbeeld](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) bevat de volledige configuratie- en validatiestappen. De debugger leest het genegeerde bestand `.env`; geheimen horen niet langer in de VS Code-instellingen.

## Inzicht in de client

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) is de centrale providerfactory. Deze gebruikt de OpenAI SDK en `DefaultAzureCredential` met een tokenprovider die tokens vernieuwt voor inferentie in de cloud. Lokale inferentie gebruikt een OpenAI-compatibel loopback-eindpunt en geen cloudreferenties. De factory weigert ontbrekende instellingen en valt nooit ongemerkt terug op een andere provider.

Het v1-cloudeindpunt eindigt op `/openai/v1/`; een gedateerde parameter `api-version` is niet nodig. Zie de [officiële migratiehandleiding](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) en de [referentie voor v1-verificatie](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Probeer de gerelateerde Python-demonstraties:

- [Code genereren op basis van een prompt](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Code genereren op basis van een grafiekafbeelding](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Schermafbeeldingen en referenties

De oude schermafbeeldingen van de provider beschrijven de configuratie niet langer en worden hier niet weergegeven.

[SCHERMAFBEELDING NODIG: Foundry-implementatie-eindpunt en extensieconfiguratie met Entra-verificatie.]

[SCHERMAFBEELDING NODIG: @phicoding /help en /gen in de Extension Development Host.]

[SCHERMAFBEELDING NODIG: @phicoding /image met een Foundry Local-model dat vision ondersteunt.]

- [CLI-referentie voor Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Een VS Code-extensie maken](https://code.visualstudio.com/api/get-started/your-first-extension).
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**: Deze vertaling is met hulp van AI gemaakt. Bij verschillen is het Engelse origineel leidend.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->