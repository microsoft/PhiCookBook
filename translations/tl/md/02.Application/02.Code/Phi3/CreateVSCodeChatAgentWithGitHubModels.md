# Gumawa ng Visual Studio Code Copilot Chat agent gamit ang Phi at Microsoft Foundry

Palawakin ang Copilot Chat gamit ang `@phicoding`, isang participant na bumubuo ng code mula sa natural-language na prompt o larawan ng chart. Gamitin ang Microsoft Foundry Models para sa cloud inference, o Microsoft Foundry Local para sa inference sa device.

Dati, GitHub Models ang gamit ng sample na ito, ngunit itinigil ito noong Hulyo 2026.

## Tuklasin ang mga command

| Command | Gawi |
|---|---|
| `@phicoding /help` | Ipinapakilala ang assistant sa pamamagitan ng VS Code Copilot language-model API. Nangangailangan ng access sa Copilot. |
| `@phicoding /gen <prompt>` | Bumubuo ng code gamit ang naka-configure na text model. |
| `@phicoding /image <url>` | Bumubuo ng code para likhain muli ang chart gamit ang model na may suporta sa vision at isang PNG o JPG URL. |

Nananatili sa [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) ang registration ng participant, mga prompt at generation parameter. Nabuong text ang ibinabalik ng mga command na ito, hindi mga executable na tool call. Suriin ang nabuong code bago ito patakbuhin.

## I-set up ang mga model

Sundin ang [Foundry setup at mga model mapping](../../../../code/README-foundry.md). Ang mga kinakailangan sa cloud ay Azure subscription, Foundry resource at project, mga compatible na text at image model deployment, at access sa **Cognitive Services OpenAI User** sa resource para sa OpenAI v1 endpoint. Mag-sign in gamit ang `az login`. Entra ID ang default; tahasang fallback ang isang API key.

Ang dating `Phi-3.5-mini-instruct` model ay tumutugma sa isang text deployment gaya ng `Phi-4-mini-instruct`. Ang dating `Phi-3.5-vision-instruct` ay tumutugma sa isang deployment na kayang tumanggap ng larawan gaya ng `Phi-4-multimodal-instruct`. Suriin ang availability sa rehiyon at suporta sa v1 endpoint para sa deployment na pipiliin mo; ang naka-configure na value ay pangalan ng iyong deployment, hindi model ID na may provider prefix.

Para sa lokal na paggamit, i-install ang Foundry Local at suriin ang catalog nito. Magsimula sa `foundry model load phi-4-mini` para sa text. Para sa mga larawan, pumili ng model na tahasang nagsasabing suportado nito ang vision, gaya ng `qwen3.5-9b` kung available. Inilalarawan sa nakabahaging setup ang mga kinakailangan sa hardware at download; huwag ipalit ang text-only na model sa `/image`.

## Patakbuhin ang extension

1. I-clone ang repository na ito at buksan ang [folder ng extension](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) sa Visual Studio Code.
2. I-install ang Node.js 22 LTS at npm. Sa folder ng extension, patakbuhin ang `npm ci`.
3. Kopyahin ang `.env.sample` sa `.env`. Itakda ang `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` at `FOUNDRY_VISION_DEPLOYMENT`, o piliin ang `MODEL_PROVIDER=foundry-local` at i-configure ang lokal na endpoint at buong mga ID ng mga na-load na model.
4. Patakbuhin ang `npm run compile`, pagkatapos ay pindutin ang **F5**. Sa Extension Development Host, buksan ang Copilot Chat at subukan ang tatlong command sa itaas.

Nasa [README ng sample](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) ang kumpletong mga hakbang sa configuration at validation. Binabasa ng debugger ang naka-ignore na `.env`; hindi na dapat ilagay ang mga secret sa mga setting ng VS Code.

## Unawain ang client

Ang [modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) ang nag-iisang provider factory. Ginagamit nito ang OpenAI SDK at `DefaultAzureCredential` kasama ang token provider na nagre-refresh para sa cloud inference. Gumagamit ang lokal na inference ng loopback na OpenAI-compatible endpoint at walang cloud credential. Tinatanggihan ng factory ang mga kulang na setting at hindi kailanman tahimik na lumilipat sa pagitan ng mga provider.

Nagtatapos sa `/openai/v1/` ang v1 cloud endpoint; hindi kailangan ng `api-version` parameter na may petsa. Tingnan ang [opisyal na gabay sa paglipat](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) at [reference sa v1 authentication](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Subukan ang mga kaugnay na Python demonstration:

- [Bumuo ng code mula sa prompt](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Bumuo ng code mula sa larawan ng chart](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Mga screenshot at reference

Hindi na inilalarawan ng mga lumang screenshot ng provider ang setup at hindi na ipinapakita rito.

[KINAKAILANGAN NG SCREENSHOT: Foundry deployment endpoint at extension configuration na gumagamit ng Entra authentication.]

[KINAKAILANGAN NG SCREENSHOT: @phicoding /help at /gen sa Extension Development Host.]

[KINAKAILANGAN NG SCREENSHOT: @phicoding /image gamit ang Foundry Local model na may suporta sa vision.]

- [Reference sa Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Gumawa ng VS Code extension](https://code.visualstudio.com/api/get-started/your-first-extension).
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->