# Unda wakala wa Visual Studio Code Copilot Chat kwa Phi na Microsoft Foundry

Panua Copilot Chat na `@phicoding`, mshiriki anayetoa msimbo kutoka kwa amri ya lugha ya asili au picha ya chati. Tumia Microsoft Foundry Models kwa kutabiri katika wingu, au Microsoft Foundry Local kwa kutabiri kifaa kwa kifaa.

Mfano huu awali ulikuwa unatumia GitHub Models, ambayo ilifutwa mwezi Julai 2026.

## Chunguza amri

| Amri | Tabia |
|---|---|
| `@phicoding /help` | Hutambulisha msaidizi kupitia VS Code Copilot API ya modeli ya lugha. Inahitaji upatikanaji wa Copilot. |
| `@phicoding /gen <prompt>` | Huunda msimbo kwa kutumia modeli ya maandishi iliyowekwa. |
| `@phicoding /image <url>` | Huunda msimbo wa kuunda upya chati kwa kutumia modeli inayoweza kuona na URL ya PNG au JPG. |

Usajili wa mshiriki, vitisho na vigezo vya kizazi vinaendelea kuwa katika [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). Amri hizi hurejesha maandishi yaliyotengenezwa, sio wito wa zana zinazotekelezwa. Kagua msimbo uliotengenezwa kabla ya kuutumia.

## Sanidi modeli

Fuata [mipangilio na ramani za Foundry](../../../../code/README-foundry.md). Mahitaji ya wingu ni usajili wa Azure, rasilimali na mradi wa Foundry, usambazaji unaofaa wa modeli za maandishi na picha, na upatikanaji wa **Cognitive Services OpenAI User** kwenye rasilimali kwa mwisho wa OpenAI v1. Ingia kwa kutumia `az login`. Entra ID ni chaguo-msingi; ufunguo wa API ni mbadala wazi.

Modeli ya zamani ya `Phi-3.5-mini-instruct` inaelekezwa kwa usambazaji wa maandishi kama `Phi-4-mini-instruct`. Modeli ya zamani ya `Phi-3.5-vision-instruct` inaelekezwa kwa usambazaji unaoweza kuona picha kama `Phi-4-multimodal-instruct`. Angalia upatikanaji wa kikanda na msaada wa mwisho wa v1 kwa usambazaji uliouchagua; thamani iliyowekwa ni jina lako la usambazaji, si ID ya modeli inayotanguliwa na muuzaji.

Kwa matumizi ya ndani, sanidi Foundry Local na kagua orodha yake. Anza na `foundry model load phi-4-mini` kwa maandishi. Kwa picha, chagua modeli inayotangaza wazi uungaji mkono wa kuona, kama `qwen3.5-9b` pale inapopatikana. Mahitaji ya vifaa na kupakua vimeelezewa katika usanidi wa pamoja; usibadilishe modeli ya maandishi tu kwa `/image`.

## Endesha kiendelezi

1. Nakili hazina hii, kisha ufungue [folda ya kiendelezi](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) katika Visual Studio Code.
2. Sakinisha Node.js 22 LTS na npm. Katika folda ya kiendelezi, enda `npm ci`.
3. Nakili `.env.sample` hadi `.env`. Weka `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` na `FOUNDRY_VISION_DEPLOYMENT`, au chagua `MODEL_PROVIDER=foundry-local` na usanidi wa mwisho wa ndani pamoja na ID za modeli zilizosakazwa kikamilifu.
4. Endesha `npm run compile`, kisha bonyeza **F5**. Katika Mchezaji wa Maendeleo ya Kiendelezi, fungua Copilot Chat na jaribu amri tatu hapo juu.

[README ya mfano](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) ina hatua kamili za usanidi na uthibitishaji. Kichezeshi hutafsiri `.env` iliyopuuziwa; siri hazipo tena katika mipangilio ya VS Code.

## Elewa mteja

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) ni kiwanda kimoja cha muuzaji. Inatumia OpenAI SDK na `DefaultAzureCredential` yenye muuzaji wa tokeni anayeibua upya kwa kutabiri wingu. Kutabiri kwa ndani hutumia mwisho wa huduma unaoambatana na OpenAI na hakimiliki ya wingu. Kiwanda huharibu mipangilio isiyokamilika na haziungi nyuma kimya kimya kati ya wauzaji.

Mwisho wa wingu wa v1 unaishia `/openai/v1/`; kigezo cha `api-version` kilichotokea zamani hakihitajiki. Angalia [mwongozo rasmi wa uhamiaji](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) na [marejeleo ya uthibitishaji v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Jaribu maonyesho ya Python yanayohusiana:

- [Toa msimbo kutoka kwa amri](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Toa msimbo kutoka kwa picha ya chati](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Picha za skrini na marejeleo

Picha za kiolesura cha muuzaji wa zamani hazielezi usanidi na hazionyeshwa hapa.

[PIGA PICHA INAHITAJIKA: Mwisho wa usambazaji wa Foundry na usanidi wa kiendelezi ulioidhinishwa na Entra.]

[PIGA PICHA INAHITAJIKA: @phicoding /help na /gen katika Mchezaji wa Maendeleo ya Kiendelezi.]

[PIGA PICHA INAHITAJIKA: @phicoding /image ikitumia mfano wa Foundry Local unao uwezo wa kuona.]

- [Marejeleo ya CLI ya Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Unda kiendelezi cha VS Code](https://code.visualstudio.com/api/get-started/your-first-extension).
- [API ya VS Code Chat](https://code.visualstudio.com/api/extension-guides/chat).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->