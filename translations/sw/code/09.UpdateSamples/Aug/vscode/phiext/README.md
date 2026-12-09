# Msaidizi wa uandishi wa nambari wa Phi kwa Visual Studio Code

Tengeneza mshiriki wa Copilot Chat anayetengeneza nambari kutoka kwa maandishi au picha ya chati. Microsoft Foundry Models ni mtoaji aliyetangazwa kama chaguo-msingi; Microsoft Foundry Local ni mtoaji wa chaguo la kifaa.

Mfano huu ulitumia GitHub Models hapo awali, ambayo ilisitishwa mwezi Julai 2026.

## Masharti ya awali

Sakinisha Node.js 22 LTS, npm na Visual Studio Code 1.102 au baadaye ukiwa na ufikiaji wa GitHub Copilot Chat. SDK zilizofungwa zinahitaji Node.js 22, zikiwemo kwenye mwenyeji wa kiendelezi. Amri ya `/help` hutumia mfano wa Copilot; amri za `/gen` na `/image` hutumia mtoaji wa Foundry uliochaguliwa na wewe.

Kwa utambuzi wa wingu, unahitaji usajili wa Azure, rasilimali na mradi wa Foundry, utekelezaji wa mifano ya maandishi na maono inayoendana, Azure CLI, na ufikiaji wa **Cognitive Services OpenAI User** kwenye rasilimali. Fuata [usanidi wa pamoja wa Foundry](../../../../README-foundry.md) kwa utekelezaji, RBAC, uthibitishaji wa Entra ID, ramani za mifano, usakinishaji wa eneo, maelekezo ya vifaa na Codespaces.

## Sanidi na endesha

1. Katika terminali, fungua folda hii kutoka kwenye msimbo wako uliyochukua:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Hariri `.env` kwa kutumia kivinjari cha rasilimali na majina ya utekelezaji. Hifadhi `MODEL_PROVIDER=foundry` na `FOUNDRY_AUTH=entra`. Ingia kwa kutumia `az login` katika mazingira haya. Kigaaji kinafanya kazi na `.env`; funguo hazihifadhiwi katika mipangilio ya VS Code. Kivinjari cha toleo la v1 hakiitaji mpangilio wa toleo la API wenye tarehe.
3. Fungua folda hii katika VS Code. Endesha `npm run compile`, kisha bonyeza **F5** kuanzisha Extension Development Host.
4. Katika dirisha jipya, fungua Copilot Chat na jaribu `@phicoding /help`, `@phicoding /gen Write a Python sorting function`, na `@phicoding /image https://YOUR-HOST/chart.png`. Tumia URL ya PNG au JPG inayopatikana yenye data ya mfano isiyohusisha siri.

Kwa uthibitishaji wa funguo pekee inapohitajika, weka wazi `FOUNDRY_AUTH=api-key` na `FOUNDRY_API_KEY` katika `.env` yako isiyojaliwa. Kamwe usiweke faili hii kwenye kumbukumbu.

## Tumia Foundry Local

Sakinisha CLI na angalia katalogi kama ilivyoelezwa katika [usanidi wa eneo](../../../../README-foundry.md#anzisha-utambuzi-wa-ndani). Endesha `foundry server start`, `foundry model load phi-4-mini`, `foundry server status`, na `foundry model list --loaded --verbose`. Sasisha `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Badilisha `PORT` na kitambulisho cha mfano na matokeo ya CLI, kisha anzisha upya Extension Development Host. Phi-4-mini ni maandishi tu. Kwa `/image`, pakua mfano ambao matokeo ya `foundry model info` yanathibitisha msaada wa maono, kwa mfano `qwen3.5-9b` pale panapopatikana, na weka `FOUNDRY_LOCAL_VISION_MODEL` kwa kitambulisho kamili cha upakiaji. Bila hapo, amri itaripoti mpangilio ukikosekana badala ya kutuma picha kwa mfano wa maandishi au wingu.

## Angalia mfano

```powershell
npm run test:unit
npm run lint
npm run package
```

Vipimo vya kitengo vinajaribu kiwanda na watendaji watatu wa amri na kivinjari cha HTTP cha ndani kama mfano na API ya VS Code kama mfano. Hii si ushahidi wa utambuzi halisi wa mfano au kikao halisi cha Copilot. Endesha amri zote tatu ulizotaja kwa mikono dhidi ya utekelezaji wako na mifano ya ndani kuthibitisha matokeo yanayotolewa. `/gen` na `/image` hurejesha nambari; hazitii nambari zilizotengenezwa.

[Picha ya skrini inahitajika: Usanidi wa Foundry uliothibitishwa na Entra na matokeo ya /gen.]

[Picha ya skrini inahitajika: Usanidi wa mfano wa maono wa Foundry Local na matokeo ya /image.]

## Utangazaji na rejea

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) huendeleza amri na maelekezo. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) inaleta pamoja uchaguzi wa mtoaji, vitambulisho na majina ya mifano. Mipangilio ya tokeni ya zamani imetolewa.

Tazama [mwongozo wa uhamisho wa SDK wa OpenAI](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [marejeo ya uthibitishaji wa v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [marejeo ya CLI ya Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) na [API ya mazungumzo ya VS Code](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->