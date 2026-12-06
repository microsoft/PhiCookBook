# Asistentul de codare Phi pentru Visual Studio Code

Creează un participant Copilot Chat care generează cod din text sau o imagine de diagramă. Microsoft Foundry Models este furnizorul implicit; Microsoft Foundry Local este furnizorul opțional pe dispozitiv.

Acest exemplu a folosit anterior GitHub Models, care a fost retras în iulie 2026.

## Precondiții

Instalează Node.js 22 LTS, npm și Visual Studio Code 1.102 sau o versiune ulterioară cu acces GitHub Copilot Chat. SDK-urile fixate necesită Node.js 22, inclusiv în gazda extensiei. Comanda `/help` folosește un model Copilot; comenzile `/gen` și `/image` folosesc furnizorul Foundry selectat.

Pentru inferența în cloud, ai nevoie de un abonament Azure, o resursă și un proiect Foundry, implementări compatibile ale modelelor text și vizuale, Azure CLI și acces **Cognitive Services OpenAI User** la resursă. Urmează [configurarea shared Foundry](../../../../README-foundry.md) pentru implementare, RBAC, autentificare Entra ID, maparea modelelor, instalare locală, hardware și instrucțiuni Codespaces.

## Configurare și rulare

1. Într-un terminal, deschide acest folder din checkout-ul tău:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Editează `.env` cu punctul tău de acces și numele implementărilor. Păstrează `MODEL_PROVIDER=foundry` și `FOUNDRY_AUTH=entra`. Conectează-te cu `az login` în acest mediu. Debuggerul citește `.env`; cheile nu sunt stocate în setările VS Code. Endpoint-ul v1 nu necesită o setare a versiunii API datate.
3. Deschide acest folder în VS Code. Rulează `npm run compile`, apoi apasă **F5** pentru a lansa Extension Development Host.
4. În fereastra nouă, deschide Copilot Chat și încearcă `@phicoding /help`, `@phicoding /gen Write a Python sorting function` și `@phicoding /image https://YOUR-HOST/chart.png`. Folosește un URL PNG sau JPG accesibil care conține date de probă nesensibile.

Pentru autentificare cu cheie doar când este necesar, setează explicit `FOUNDRY_AUTH=api-key` și `FOUNDRY_API_KEY` în fișierul tău `.env` ignorat. Nu comite niciodată fișierul.

## Folosește Foundry Local

Instalează CLI-ul și inspectează catalogul așa cum este descris în [configurarea locală](../../../../README-foundry.md#configurați-inferența-locală). Rulează `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` și `foundry model list --loaded --verbose`. Actualizează `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Înlocuiește `PORT` și ID-ul modelului cu ieșirea CLI-ului, apoi repornește Extension Development Host. Phi-4-mini este doar pentru text. Pentru `/image`, încarcă un model a cărui ieșire `foundry model info` confirmă suportul pentru viziune, de exemplu `qwen3.5-9b` unde este disponibil, și setează `FOUNDRY_LOCAL_VISION_MODEL` la ID-ul său complet încărcat. Fără aceasta, comanda raportează o configurație lipsă în loc să trimită imagini unui model text sau în cloud.

## Verifică exemplul

```powershell
npm run test:unit
npm run lint
npm run package
```

Teste unitare analizează fabrica și toți cei trei handleri de comandă cu un endpoint HTTP local fictiv și un API VS Code simulat. Ele nu dovedesc inferența reală a modelului sau o sesiune Copilot reală. Rulează manual toate cele trei comenzi de mai sus pe implementările și modelele locale pentru a verifica ieșirea generată. `/gen` și `/image` returnează cod; nu execută funcțiile generate.

[CAPTURĂ DE ECRAN NECESARĂ: configurația Foundry autenticată Entra și ieșirea /gen.]

[CAPTURĂ DE ECRAN NECESARĂ: configurația modelului vizual Foundry Local și ieșirea /image.]

## Implementare și referințe

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) păstrează comenzile și prompturile. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) centralizează selecția furnizorului, acreditările și numele modelelor. Setările vechi ale tokenului au fost eliminate.

Vezi [ghidul de migrare OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [referința de autentificare v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [referința Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) și [API-ul VS Code Chat](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->