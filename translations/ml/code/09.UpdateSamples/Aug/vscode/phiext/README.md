# Visual Studio Code-നുള്ള Phi കോഡിങ് അസിസ്റ്റന്റ്

ടെക്സ്റ്റിൽ നിന്നോ ചാർട്ട് ചിത്രത്തിൽ നിന്നോ കോഡ് സൃഷ്ടിക്കുന്ന ഒരു Copilot Chat പങ്കാളിയെ സൃഷ്ടിക്കുക. Microsoft Foundry Models ഡിഫോൾട്ട് പ്രൊവൈഡറാണ്; Microsoft Foundry Local ഐച്ഛികമായി ഉപകരണത്തിൽ പ്രവർത്തിക്കുന്ന പ്രൊവൈഡറാണ്.

ഈ സാമ്പിൾ മുമ്പ് GitHub Models ഉപയോഗിച്ചിരുന്നു; അത് 2026 ജൂലൈയിൽ നിർത്തലാക്കി.

## മുൻവ്യവസ്ഥകൾ

Node.js 22 LTS, npm, GitHub Copilot Chat ആക്‌സസ് ഉള്ള Visual Studio Code 1.102 അല്ലെങ്കിൽ അതിനുശേഷമുള്ള പതിപ്പ് എന്നിവ ഇൻസ്റ്റാൾ ചെയ്യുക. പതിപ്പ് നിശ്ചയിച്ച SDK-കൾക്ക് എക്സ്റ്റൻഷൻ ഹോസ്റ്റിലുൾപ്പെടെ Node.js 22 ആവശ്യമാണ്. `/help` കമാൻഡ് ഒരു Copilot മോഡൽ ഉപയോഗിക്കുന്നു; `/gen`, `/image` കമാൻഡുകൾ നിങ്ങൾ തിരഞ്ഞെടുത്ത Foundry പ്രൊവൈഡർ ഉപയോഗിക്കുന്നു.

ക്ലൗഡ് ഇൻഫറൻസിന് ഒരു Azure സബ്‌സ്‌ക്രിപ്‌ഷൻ, Foundry റിസോഴ്‌സും പ്രോജക്റ്റും, അനുയോജ്യമായ ടെക്സ്റ്റ്, വിഷൻ മോഡൽ ഡിപ്ലോയ്‌മെന്റുകൾ, Azure CLI, റിസോഴ്‌സിൽ **Cognitive Services OpenAI User** ആക്‌സസ് എന്നിവ ആവശ്യമാണ്. ഡിപ്ലോയ്‌മെന്റ്, RBAC, Entra ID പ്രാമാണീകരണം, മോഡൽ മാപ്പിങ്ങുകൾ, ലോക്കൽ ഇൻസ്റ്റാളേഷൻ, ഹാർഡ്‌വെയർ, Codespaces എന്നിവയുടെ നിർദേശങ്ങൾക്ക് [പൊതുവായ Foundry സജ്ജീകരണം](../../../../README-foundry.md) പിന്തുടരുക.

## കോൺഫിഗർ ചെയ്ത് പ്രവർത്തിപ്പിക്കുക

1. ഒരു ടെർമിനലിൽ, നിങ്ങളുടെ ചെക്ക്ഔട്ടിൽ നിന്ന് ഈ ഫോൾഡർ തുറക്കുക:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. നിങ്ങളുടെ റിസോഴ്‌സ് എൻഡ്‌പോയിന്റും ഡിപ്ലോയ്‌മെന്റ് പേരുകളും നൽകി `.env` എഡിറ്റ് ചെയ്യുക. `MODEL_PROVIDER=foundry`, `FOUNDRY_AUTH=entra` എന്നിവ നിലനിർത്തുക. ഈ പരിതസ്ഥിതിയിൽ `az login` ഉപയോഗിച്ച് സൈൻ ഇൻ ചെയ്യുക. ഡീബഗ്ഗർ `.env` വായിക്കുന്നു; കീകൾ VS Code ക്രമീകരണങ്ങളിൽ സംഭരിക്കില്ല. v1 എൻഡ്‌പോയിന്റിന് തീയതിയുള്ള API-version ക്രമീകരണം ആവശ്യമില്ല.
3. ഈ ഫോൾഡർ VS Code-ൽ തുറക്കുക. `npm run compile` പ്രവർത്തിപ്പിച്ച ശേഷം Extension Development Host ആരംഭിക്കാൻ **F5** അമർത്തുക.
4. പുതിയ വിൻഡോയിൽ Copilot Chat തുറന്ന് `@phicoding /help`, `@phicoding /gen Write a Python sorting function`, `@phicoding /image https://YOUR-HOST/chart.png` എന്നിവ പരീക്ഷിക്കുക. സെൻസിറ്റീവ് അല്ലാത്ത സാമ്പിൾ ഡാറ്റ അടങ്ങിയതും ആക്‌സസ് ചെയ്യാവുന്നതുമായ PNG അല്ലെങ്കിൽ JPG URL ഉപയോഗിക്കുക.

കീ പ്രാമാണീകരണം ആവശ്യമായിരിക്കുമ്പോൾ മാത്രം, അവഗണിക്കപ്പെടുന്ന നിങ്ങളുടെ `.env`-ൽ `FOUNDRY_AUTH=api-key`, `FOUNDRY_API_KEY` എന്നിവ വ്യക്തമായി സജ്ജമാക്കുക. ആ ഫയൽ ഒരിക്കലും കമ്മിറ്റ് ചെയ്യരുത്.

## Foundry Local ഉപയോഗിക്കുക

[ലോക്കൽ സജ്ജീകരണത്തിൽ](../../../../README-foundry.md#set-up-local-inference) വിവരിച്ചതുപോലെ CLI ഇൻസ്റ്റാൾ ചെയ്ത് കാറ്റലോഗ് പരിശോധിക്കുക. `foundry server start`, `foundry model load phi-4-mini`, `foundry server status`, `foundry model list --loaded --verbose` എന്നിവ പ്രവർത്തിപ്പിക്കുക. `.env` പുതുക്കുക:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

`PORT`, മോഡൽ ID എന്നിവയ്ക്കു പകരം CLI ഔട്ട്പുട്ടിലെ മൂല്യങ്ങൾ നൽകുക; തുടർന്ന് Extension Development Host പുനരാരംഭിക്കുക. Phi-4-mini ടെക്സ്റ്റ് മാത്രം പിന്തുണയ്ക്കുന്നു. `/image`-ന്, `foundry model info` ഔട്ട്പുട്ട് വിഷൻ പിന്തുണ സ്ഥിരീകരിക്കുന്ന ഒരു മോഡൽ ലോഡ് ചെയ്യുക; ഉദാഹരണത്തിന്, ലഭ്യമാണെങ്കിൽ `qwen3.5-9b` ഉപയോഗിക്കുക. തുടർന്ന് `FOUNDRY_LOCAL_VISION_MODEL` അതിന്റെ ലോഡ് ചെയ്ത പൂർണ്ണ ID ആയി സജ്ജമാക്കുക. ഇതില്ലെങ്കിൽ, ചിത്രങ്ങൾ ടെക്സ്റ്റ് മോഡലിലേക്കോ ക്ലൗഡിലേക്കോ അയയ്ക്കുന്നതിനു പകരം കോൺഫിഗറേഷൻ ഇല്ലെന്ന വിവരം കമാൻഡ് നൽകും.

## സാമ്പിൾ പരിശോധിക്കുക

```powershell
npm run test:unit
npm run lint
npm run package
```

യൂണിറ്റ് ടെസ്റ്റുകൾ ഒരു മോക്ക് ലോക്കൽ HTTP എൻഡ്‌പോയിന്റും മോക്ക് VS Code API-യും ഉപയോഗിച്ച് ഫാക്ടറിയും മൂന്ന് കമാൻഡ് ഹാൻഡ്‌ലറുകളും പരിശോധിക്കുന്നു. അവ യഥാർത്ഥ മോഡൽ ഇൻഫറൻസ് നടന്നതിനോ യഥാർത്ഥ Copilot സെഷനോ തെളിവല്ല. സൃഷ്ടിച്ച ഔട്ട്പുട്ട് പരിശോധിക്കാൻ മുകളിലെ മൂന്ന് കമാൻഡുകളും നിങ്ങളുടെ ഡിപ്ലോയ്‌മെന്റുകൾക്കും ലോക്കൽ മോഡലുകൾക്കുമെതിരെ നേരിട്ട് പ്രവർത്തിപ്പിക്കുക. `/gen`, `/image` എന്നിവ കോഡ് നൽകുന്നു; അവ സൃഷ്ടിച്ച ഫങ്ഷനുകൾ പ്രവർത്തിപ്പിക്കുന്നില്ല.

[സ്‌ക്രീൻഷോട്ട് ആവശ്യമാണ്: Entra ഉപയോഗിച്ച് പ്രാമാണീകരിച്ച Foundry കോൺഫിഗറേഷനും /gen ഔട്ട്പുട്ടും.]

[സ്‌ക്രീൻഷോട്ട് ആവശ്യമാണ്: Foundry Local വിഷൻ മോഡൽ കോൺഫിഗറേഷനും /image ഔട്ട്പുട്ടും.]

## നടപ്പാക്കലും അവലംബങ്ങളും

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) കമാൻഡുകളും പ്രോംപ്റ്റുകളും നിലനിർത്തുന്നു. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) പ്രൊവൈഡർ തിരഞ്ഞെടുപ്പ്, ക്രെഡൻഷ്യലുകൾ, മോഡൽ പേരുകൾ എന്നിവ കേന്ദ്രീകരിക്കുന്നു. പഴയ ടോക്കൺ ക്രമീകരണങ്ങൾ നീക്കം ചെയ്തിട്ടുണ്ട്.

[OpenAI SDK മൈഗ്രേഷൻ ഗൈഡ്](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [v1 പ്രാമാണീകരണ റഫറൻസ്](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [Foundry Local CLI റഫറൻസ്](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat) എന്നിവ കാണുക.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
ഡിസ്‌ക്ലെയിമർ:
ഈ രേഖ AI പരിഭാഷ സേവനമായ [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ചാണ് പരിഭാഷ ചെയ്തിരിക്കുന്നത്. ഞങ്ങൾ കൃത്യത ഉറപ്പാക്കാൻ ശ്രമിച്ചിരുന്നാലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ തെറ്റുകളോ അശുദ്ധതകളോ ഉണ്ടാകാമെന്ന് ദയവായി ശ്രദ്ധിക്കുക. സ്വദേശഭാഷയിലെ মূল രേഖ തന്നെ അധികാരപരമായ ഉറവിടമായി പരിഗണിക്കേണ്ടതാണ്. ഗുരുതരമായ വിവരങ്ങൾക്കായി പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യപ്പെടുന്നു. ഈ പരിഭാഷയുടെ ഉപയോഗത്തിൽ നിന്നുണ്ടാകുന്ന ഏതെങ്കിലും തെറ്റിദ്ധാരണകൾക്കോ വ്യാഖ്യാനക്കഥനങ്ങളേക്കുറിച്ചോ ഞങ്ങൾ ഉത്തരവാദികൾ അല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->