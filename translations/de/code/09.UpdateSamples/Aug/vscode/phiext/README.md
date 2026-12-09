# Phi-Coding-Assistent für Visual Studio Code

Erstellen Sie einen Copilot Chat-Teilnehmer, der Code aus Text oder einem Diagrammbild generiert. Microsoft Foundry Models ist der Standardanbieter; Microsoft Foundry Local ist der optionale Anbieter für die Ausführung auf dem Gerät.

Dieses Beispiel verwendete zuvor GitHub Models, das im Juli 2026 eingestellt wurde.

## Voraussetzungen

Installieren Sie Node.js 22 LTS, npm und Visual Studio Code 1.102 oder höher mit Zugriff auf GitHub Copilot Chat. Die auf feste Versionen festgelegten SDKs erfordern Node.js 22, auch im Erweiterungshost. Der Befehl `/help` verwendet ein Copilot-Modell; die Befehle `/gen` und `/image` verwenden den von Ihnen ausgewählten Foundry-Anbieter.

Für die Cloudinferenz benötigen Sie ein Azure-Abonnement, eine Foundry-Ressource und ein Foundry-Projekt, kompatible Bereitstellungen für Text- und Vision-Modelle, Azure CLI sowie Zugriff auf **Cognitive Services OpenAI User** für die Ressource. Folgen Sie der [gemeinsamen Foundry-Einrichtungsanleitung](../../../../README-foundry.md) für Anweisungen zu Bereitstellung, RBAC, Entra ID-Authentifizierung, Modellzuordnungen, lokaler Installation, Hardware und Codespaces.

## Konfigurieren und ausführen

1. Öffnen Sie in einem Terminal diesen Ordner aus Ihrem ausgecheckten Repository:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Bearbeiten Sie `.env` und tragen Sie den Endpunkt Ihrer Ressource und die Namen Ihrer Bereitstellungen ein. Behalten Sie `MODEL_PROVIDER=foundry` und `FOUNDRY_AUTH=entra` bei. Melden Sie sich in dieser Umgebung mit `az login` an. Der Debugger liest `.env`; Schlüssel werden nicht in den Einstellungen von VS Code gespeichert. Der v1-Endpunkt erfordert keine datierte API-Versionseinstellung.
3. Öffnen Sie diesen Ordner in VS Code. Führen Sie `npm run compile` aus und drücken Sie anschließend **F5**, um Extension Development Host zu starten.
4. Öffnen Sie im neuen Fenster Copilot Chat und probieren Sie `@phicoding /help`, `@phicoding /gen Write a Python sorting function` und `@phicoding /image https://YOUR-HOST/chart.png` aus. Verwenden Sie eine erreichbare PNG- oder JPG-URL mit nicht vertraulichen Beispieldaten.

Nur wenn eine Schlüsselauthentifizierung erforderlich ist, legen Sie `FOUNDRY_AUTH=api-key` und `FOUNDRY_API_KEY` explizit in Ihrer ignorierten Datei `.env` fest. Committen Sie die Datei niemals.

## Foundry Local verwenden

Installieren Sie die CLI und prüfen Sie den Katalog wie in der [lokalen Einrichtungsanleitung](../../../../README-foundry.md#set-up-local-inference) beschrieben. Führen Sie `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` und `foundry model list --loaded --verbose` aus. Aktualisieren Sie `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Ersetzen Sie `PORT` und die Modell-ID durch die CLI-Ausgabe und starten Sie Extension Development Host anschließend neu. Phi-4-mini unterstützt nur Text. Laden Sie für `/image` ein Modell, dessen `foundry model info`-Ausgabe Vision-Unterstützung bestätigt, beispielsweise `qwen3.5-9b`, sofern verfügbar, und setzen Sie `FOUNDRY_LOCAL_VISION_MODEL` auf dessen vollständige ID im geladenen Zustand. Ohne diese Einstellung meldet der Befehl eine fehlende Konfiguration, statt Bilder an ein Textmodell oder die Cloud zu senden.

## Beispiel überprüfen

```powershell
npm run test:unit
npm run lint
npm run package
```

Die Komponententests prüfen die Factory und alle drei Befehlshandler mit einem simulierten lokalen HTTP-Endpunkt und einer simulierten VS Code-API. Sie belegen weder eine tatsächliche Modellinferenz noch eine tatsächliche Copilot-Sitzung. Führen Sie alle drei oben genannten Befehle manuell mit Ihren Bereitstellungen und lokalen Modellen aus, um die generierte Ausgabe zu prüfen. `/gen` und `/image` geben Code zurück; sie führen keine generierten Funktionen aus.

[SCREENSHOT ERFORDERLICH: Entra-authentifizierte Foundry-Konfiguration und /gen-Ausgabe.]

[SCREENSHOT ERFORDERLICH: Konfiguration des Foundry Local-Vision-Modells und /image-Ausgabe.]

## Implementierung und Referenzen

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) enthält weiterhin die Befehle und Prompts. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) bündelt die Anbieterauswahl, Anmeldeinformationen und Modellnamen. Die alten Tokeneinstellungen wurden entfernt.

Weitere Informationen finden Sie im [OpenAI SDK-Migrationsleitfaden](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), in der [Referenz zur v1-Authentifizierung](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), in der [Foundry Local CLI-Referenz](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) und in der [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**: Diese Übersetzung wurde mit KI-Unterstützung erstellt. Bei Abweichungen gilt das englische Original.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->