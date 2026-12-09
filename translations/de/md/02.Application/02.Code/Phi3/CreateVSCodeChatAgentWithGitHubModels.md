# Einen Visual Studio Code Copilot Chat-Agenten mit Phi und Microsoft Foundry erstellen

Erweitern Sie Copilot Chat mit `@phicoding`, einem Teilnehmer, der Code aus einem natürlichsprachlichen Prompt oder einem Diagrammbild generiert. Verwenden Sie Microsoft Foundry Models für Cloudinferenz oder Microsoft Foundry Local für die Inferenz auf dem Gerät.

Dieses Beispiel verwendete zuvor GitHub Models, das im Juli 2026 eingestellt wurde.

## Befehle kennenlernen

| Befehl | Verhalten |
|---|---|
| `@phicoding /help` | Stellt den Assistenten über die Sprachmodell-API von VS Code Copilot vor. Erfordert Zugriff auf Copilot. |
| `@phicoding /gen <prompt>` | Generiert Code mit dem konfigurierten Textmodell. |
| `@phicoding /image <url>` | Generiert Code zum Nachbilden eines Diagramms mithilfe eines Vision-fähigen Modells und einer PNG- oder JPG-URL. |

Die Registrierung des Teilnehmers, Prompts und Generierungsparameter bleiben in [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). Diese Befehle geben generierten Text zurück, keine ausführbaren Toolaufrufe. Prüfen Sie generierten Code vor der Ausführung.

## Modelle einrichten

Folgen Sie der Anleitung zur [Foundry-Einrichtung und Modellzuordnung](../../../../code/README-foundry.md). Voraussetzungen für die Cloud sind ein Azure-Abonnement, eine Foundry-Ressource und ein Foundry-Projekt, kompatible Bereitstellungen für Text- und Bildmodelle sowie Zugriff auf **Cognitive Services OpenAI User** für die Ressource und den OpenAI v1-Endpunkt. Melden Sie sich mit `az login` an. Entra ID ist die Standardeinstellung; ein API-Schlüssel ist eine explizite Rückfalloption.

Das bisherige Modell `Phi-3.5-mini-instruct` wird einer Textbereitstellung wie `Phi-4-mini-instruct` zugeordnet. Das bisherige Modell `Phi-3.5-vision-instruct` wird einer bildfähigen Bereitstellung wie `Phi-4-multimodal-instruct` zugeordnet. Prüfen Sie die regionale Verfügbarkeit und die Unterstützung des v1-Endpunkts für die gewählte Bereitstellung; der konfigurierte Wert ist Ihr Bereitstellungsname und keine Modell-ID mit Anbieterpräfix.

Installieren Sie für die lokale Verwendung Foundry Local und prüfen Sie dessen Katalog. Beginnen Sie für Text mit `foundry model load phi-4-mini`. Wählen Sie für Bilder ein Modell, das ausdrücklich Vision-Unterstützung ausweist, beispielsweise `qwen3.5-9b`, sofern verfügbar. Die Hardware- und Downloadanforderungen sind in der gemeinsamen Einrichtungsanleitung beschrieben; ersetzen Sie `/image` nicht durch ein Modell, das nur Text unterstützt.

## Erweiterung ausführen

1. Klonen Sie dieses Repository und öffnen Sie [den Erweiterungsordner](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) in Visual Studio Code.
2. Installieren Sie Node.js 22 LTS und npm. Führen Sie im Erweiterungsordner `npm ci` aus.
3. Kopieren Sie `.env.sample` nach `.env`. Legen Sie `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` und `FOUNDRY_VISION_DEPLOYMENT` fest oder wählen Sie `MODEL_PROVIDER=foundry-local` und konfigurieren Sie den lokalen Endpunkt sowie die vollständigen IDs der geladenen Modelle.
4. Führen Sie `npm run compile` aus und drücken Sie anschließend **F5**. Öffnen Sie im Extension Development Host Copilot Chat und probieren Sie die drei oben genannten Befehle aus.

Die [README-Datei des Beispiels](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) enthält alle Schritte zur Konfiguration und Validierung. Der Debugger liest die ignorierte Datei `.env`; Geheimnisse gehören nicht mehr in die VS Code-Einstellungen.

## Den Client verstehen

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) ist die zentrale Anbieter-Factory. Sie verwendet für Cloudinferenz das OpenAI SDK und `DefaultAzureCredential` mit einem Tokenanbieter, der Token erneuert. Die lokale Inferenz verwendet einen OpenAI-kompatiblen Loopback-Endpunkt und keine Cloud-Anmeldeinformationen. Die Factory weist fehlende Einstellungen zurück und wechselt niemals stillschweigend zwischen Anbietern.

Der v1-Cloudendpunkt endet auf `/openai/v1/`; ein datierter Parameter `api-version` ist nicht erforderlich. Weitere Informationen finden Sie im [offiziellen Migrationsleitfaden](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) und in der [Referenz zur v1-Authentifizierung](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Probieren Sie die zugehörigen Python-Demonstrationen aus:

- [Code aus einem Prompt generieren](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Code aus einem Diagrammbild generieren](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Screenshots und Referenzen

Die alten Screenshots des Anbieters beschreiben die Einrichtung nicht mehr und werden hier nicht angezeigt.

[SCREENSHOT ERFORDERLICH: Endpunkt der Foundry-Bereitstellung und Entra-authentifizierte Erweiterungskonfiguration.]

[SCREENSHOT ERFORDERLICH: @phicoding /help und /gen im Extension Development Host.]

[SCREENSHOT ERFORDERLICH: @phicoding /image mit einem Vision-fähigen Foundry Local-Modell.]

- [Foundry Local CLI-Referenz](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Eine VS Code-Erweiterung erstellen](https://code.visualstudio.com/api/get-started/your-first-extension).
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**: Diese Übersetzung wurde mit KI-Unterstützung erstellt. Bei Abweichungen gilt das englische Original.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->