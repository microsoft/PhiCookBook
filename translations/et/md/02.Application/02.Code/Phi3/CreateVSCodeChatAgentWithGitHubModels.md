# Visual Studio Code'i Copilot Chati agendi loomine Phi ja Microsoft Foundry abil

Laienda Copilot Chati osalisega `@phicoding`, mis genereerib koodi loomulikus keeles viiba või diagrammipildi põhjal. Kasuta pilves järelduste tegemiseks Microsoft Foundry Modelsit või seadmesiseseks järelduste tegemiseks Microsoft Foundry Localit.

See näide kasutas varem GitHub Modelsit, mille kasutus lõpetati 2026. aasta juulis.

## Käskudega tutvumine

| Käsk | Käitumine |
|---|---|
| `@phicoding /help` | Tutvustab assistenti VS Code'i Copiloti keelemudeli API kaudu. Vajab juurdepääsu Copilotile. |
| `@phicoding /gen <prompt>` | Genereerib koodi seadistatud tekstimudeli abil. |
| `@phicoding /image <url>` | Genereerib diagrammi taasloomise koodi pilte toetava mudeli ja PNG- või JPG-pildi URL-i abil. |

Osalise registreerimine, viibad ja genereerimisparameetrid asuvad endiselt failis [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). Need käsud tagastavad genereeritud teksti, mitte käivitatavaid tööriistakutseid. Vaata genereeritud kood enne käivitamist üle.

## Mudelite seadistamine

Järgi [Foundry seadistuse ja mudelivastenduste juhendit](../../../../code/README-foundry.md). Pilve kasutamise eeltingimused on Azure'i tellimus, Foundry ressurss ja projekt, ühilduvad teksti- ja pildimudeli juurutused ning ressursis OpenAI v1 lõpp-punkti jaoks juurdepääs **Cognitive Services OpenAI User**. Logi sisse käsuga `az login`. Vaikimisi kasutatakse Entra ID-d; API võti on selgesõnaliselt määratav varuvariant.

Varasem mudel `Phi-3.5-mini-instruct` vastab tekstimudeli juurutusele, näiteks `Phi-4-mini-instruct`. Varasem `Phi-3.5-vision-instruct` vastab pilte toetavale juurutusele, näiteks `Phi-4-multimodal-instruct`. Kontrolli valitud juurutuse piirkondlikku saadavust ja v1 lõpp-punkti tuge; seadistatud väärtus on sinu juurutuse nimi, mitte pakkuja prefiksiga mudeli ID.

Kohalikuks kasutamiseks installi Foundry Local ja uuri selle kataloogi. Alusta teksti jaoks mudeliga `foundry model load phi-4-mini`. Piltide jaoks vali mudel, millel on selgesõnaliselt märgitud pilditöötluse tugi, näiteks `qwen3.5-9b`, kui see on saadaval. Riistvara- ja allalaadimisnõudeid kirjeldatakse ühises seadistusjuhendis; ära asenda `/image` jaoks vajalikku mudelit ainult teksti toetava mudeliga.

## Laienduse käivitamine

1. Klooni see hoidla ja ava Visual Studio Code'is [laienduse kaust](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/).
2. Installi Node.js 22 LTS ja npm. Käivita laienduse kaustas `npm ci`.
3. Kopeeri `.env.sample` asukohta `.env`. Määra `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` ja `FOUNDRY_VISION_DEPLOYMENT` või vali `MODEL_PROVIDER=foundry-local` ning seadista kohalik lõpp-punkt ja laaditud mudelite täielikud ID-d.
4. Käivita `npm run compile` ja vajuta seejärel **F5**. Ava laienduse arendushostis Copilot Chat ja proovi kolme eespool toodud käsku.

[Näite README](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) sisaldab kõiki seadistamise ja valideerimise samme. Silur loeb ignoreeritavat faili `.env`; saladusi ei panda enam VS Code'i sätetesse.

## Kliendi tööpõhimõte

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) on ainus pakkujatehas. See kasutab pilves järelduste tegemiseks OpenAI SDK-d ja `DefaultAzureCredential` koos uuendatava loa pakkujaga. Kohalik järelduste tegemine kasutab loopback-aadressil OpenAI-ga ühilduvat lõpp-punkti ega kasuta pilve identimisteavet. Tehas lükkab puuduvate sätetega päringud tagasi ega lülitu kunagi märkamatult pakkujate vahel ümber.

V1 pilve lõpp-punkt lõpeb väärtusega `/openai/v1/`; kuupäevaga parameetrit `api-version` pole vaja. Vaata [ametlikku üleminekujuhendit](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) ja [v1 autentimise teatmematerjali](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Proovi seotud Pythoni näiteid:

- [Koodi genereerimine viiba põhjal](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Koodi genereerimine diagrammipildi põhjal](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Kuvatõmmised ja viited

Vanad pakkuja kuvatõmmised ei kajasta enam seadistust ja neid siin ei näidata.

[VAJALIK KUVATÕMMIS: Foundry juurutuse lõpp-punkt ja Entra abil autenditud laienduse konfiguratsioon.]

[VAJALIK KUVATÕMMIS: @phicoding /help ja /gen laienduse arendushostis.]

[VAJALIK KUVATÕMMIS: @phicoding /image koos pilte toetava Foundry Locali mudeliga.]

- [Foundry Local CLI teatmematerjal](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [VS Code'i laienduse loomine](https://code.visualstudio.com/api/get-started/your-first-extension).
- [VS Code'i vestluse API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**: Tõlge on koostatud tehisintellekti abil. Erinevuste korral lähtuge ingliskeelsest originaalist.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->