# Creează un agent de chat Visual Studio Code Copilot cu Phi și Microsoft Foundry

Extinde Copilot Chat cu `@phicoding`, un participant care generează cod dintr-un prompt în limbaj natural sau dintr-o imagine a unui grafic. Folosește modelele Microsoft Foundry pentru inferență în cloud sau Microsoft Foundry Local pentru inferență pe dispozitiv.

Acest exemplu a folosit anterior modelele GitHub, care au fost retrase în iulie 2026.

## Explorează comenzile

| Comandă | Comportament |
|---|---|
| `@phicoding /help` | Introduc asistentul prin API-ul modelului de limbaj VS Code Copilot. Necesită acces la Copilot. |
| `@phicoding /gen <prompt>` | Generează cod folosind modelul de text configurat. |
| `@phicoding /image <url>` | Generează cod pentru recreerea unui grafic folosind un model cu capabilități vizuale și o adresă URL PNG sau JPG. |

Înregistrarea participantului, prompturile și parametrii de generare rămân în [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). Aceste comenzi returnează text generat, nu apeluri de instrumente executabile. Revizuiește codul generat înainte de al rula.

## Configurează modelele

Urmărește [configurarea Foundry și mapările modelelor](../../../../code/README-foundry.md). Prerechizitele cloud sunt un abonament Azure, o resursă și un proiect Foundry, implementări compatibile de modele de text și imagine și acces **Cognitive Services OpenAI User** pe resursă pentru endpoint-ul OpenAI v1. Autentifică-te cu `az login`. Entra ID este implicit; o cheie API este o opțiune explicită de rezervă.

Fostul model `Phi-3.5-mini-instruct` corespunde unei implementări de text precum `Phi-4-mini-instruct`. Fostul `Phi-3.5-vision-instruct` corespunde unei implementări capabile de imagini, precum `Phi-4-multimodal-instruct`. Verifică disponibilitatea regională și suportul endpoint-ului v1 pentru implementarea aleasă; valoarea configurată este numele implementării tale, nu un ID de model prefixat cu furnizor.

Pentru utilizare locală, instalează Foundry Local și verifică catalogul său. Începe cu `foundry model load phi-4-mini` pentru text. Pentru imagini, selectează un model care anunță explicit suportul pentru vedere, precum `qwen3.5-9b` dacă este disponibil. Cerințele hardware și de descărcare sunt descrise în configurarea comună; nu substitui un model doar pentru text pentru `/image`.

## Rulează extensia

1. Clonează acest depozit și deschide [folderul extensiei](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) în Visual Studio Code.
2. Instalează Node.js 22 LTS și npm. În folderul extensiei, rulează `npm ci`.
3. Copiază `.env.sample` în `.env`. Configurează `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` și `FOUNDRY_VISION_DEPLOYMENT`, sau selectează `MODEL_PROVIDER=foundry-local` și configurează endpoint-ul local și ID-urile de modele încărcate complet.
4. Rulează `npm run compile`, apoi apasă **F5**. În gazda de dezvoltare a extensiilor, deschide Copilot Chat și încearcă cele trei comenzi de mai sus.

[README-ul exemplului](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) conține pașii compleți de configurare și validare. Depanatorul citește `.env` ignorat; secretele nu mai aparțin setărilor VS Code.

## Înțelege clientul

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) este singurul factory de furnizori. Folosește SDK-ul OpenAI și `DefaultAzureCredential` cu un provider de tokeni care se reîmprospătează pentru inferența în cloud. Inferența locală folosește un endpoint compatibil OpenAI de tip loopback și nu folosește credențiale cloud. Factory-ul respinge setările lipsă și nu trece niciodată implicit între furnizori.

Endpoint-ul cloud v1 se termină în `/openai/v1/`; un parametru învechit `api-version` nu este necesar. Consultă [ghidul oficial de migrare](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) și [referința de autentificare v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Încearcă demonstrațiile Python conexe:

- [Generează cod dintr-un prompt](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Generează cod dintr-o imagine a unui grafic](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Capturi de ecran și referințe

Capturile de ecran ale vechiului furnizor nu mai descriu configurarea și nu sunt afișate aici.

[CAPTURĂ DE ECRAN NECESARĂ: endpoint de implementare Foundry și configurarea extensiei autentificată Entra.]

[CAPTURĂ DE ECRAN NECESARĂ: @phicoding /help și /gen în gazda de dezvoltare a extensiilor.]

[CAPTURĂ DE ECRAN NECESARĂ: @phicoding /image folosind un model Foundry Local cu capabilități vizuale.]

- [Referința CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Crearea unei extensii VS Code](https://code.visualstudio.com/api/get-started/your-first-extension).
- [API-ul de Chat VS Code](https://code.visualstudio.com/api/extension-guides/chat).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->