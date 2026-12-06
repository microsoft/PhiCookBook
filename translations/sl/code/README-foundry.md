# Zaženite preseljene primere Phi z Microsoft Foundry

Ti primeri privzeto uporabljajo OpenAI SDK z Microsoft Foundry Models ali Microsoft Foundry Local v vaši napravi. Ta zbirka primerov je prej uporabljala GitHub Models, ki je bil ukinjen julija 2026.

## Nastavitev izvajanja sklepanja v oblaku

1. Uporabite naročnino na Azure ter ustvarite vir in projekt v [Microsoft Foundry](https://ai.azure.com). Upoštevajte navodila v [Deploy Foundry Models](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models), da uvedete model za klepet. Za primere uporabe vida uvedite tudi model, ki podpira slike.
2. Prosite skrbnika vira, naj vaši identiteti dodeli vlogo **Cognitive Services OpenAI User** za vir za končno točko OpenAI v1, kot je opisano v [predpogojih za v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). Sam dostop do projekta ne zadostuje za izvajanje sklepanja na ravni vira.
3. Namestite [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) in se vpišite z ukazom `az login`. Z ukazom `az account set --subscription <subscription-id>` izberite naročnino, ki vsebuje vaš vir.
4. V podrobnostih uvedbe vira kopirajte njegovo končno točko, združljivo z OpenAI. Uporabite `https://<resource>.openai.azure.com/openai/v1/` ali `https://<resource>.services.ai.azure.com/openai/v1/`, ne pa URL-ja projekta ali starejše končne točke za sklepanje.
5. V terminalu, iz katerega boste zagnali strežnik zvezkov ali VS Code, nastavite naslednje spremenljivke. Nadomestne oznake zamenjajte z imeni svojega vira in uvedbe.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

V bashu za iste spremenljivke uporabite `export NAME="value"`. Pomožne funkcije uporabljajo `DefaultAzureCredential` in ponudnika osveževalnih žetonov z `https://ai.azure.com/.default`. [API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) vključuje različico v URL-ju: parametrizacija poizvedbe `api-version` z datumom ni potrebna.

Če vaše okolje zahteva ključ, izrecno nastavite `FOUNDRY_AUTH=api-key` in posredujte `FOUNDRY_API_KEY` prek okolja procesa ali shrambe skrivnosti. Prisoten ključ samodejno nikoli ne preglasi Entra ID. Ključev ne vpisujte v nastavitve VS Code, zvezke, izhodne celice ali sistem za nadzor različic. [Predloga okolja](../../../code/.env.sample) vsebuje samo nadomestne oznake; Python bere spremenljivke procesa, ne pa samodejno datotek `.env`.

## Izbira enakovrednega modela

Imena uvedb izberete sami; to niso ID-ji iz kataloga. Razpoložljivost in vrste uvedb se razlikujejo glede na regijo; pred zagonom primera preverite, ali izbrana uvedba podpira API Chat Completions v1.

| Prejšnji model | Uvedba v oblaku za konfiguracijo | Lokalna izbira |
|---|---|---|
| `Phi-3.5-mini-instruct` | Uvedba modela `Phi-4-mini-instruct` ali podprtega enakovrednega besedilnega klepetalnega modela | Vzdevek `phi-4-mini` |
| `Phi-3.5-vision-instruct` | Uvedba modela `Phi-4-multimodal-instruct` ali podprtega enakovrednega modela za vhodne slike | Izrecno konfiguriran model za vid, na primer `qwen3.5-9b`, če je v katalogu navedena podpora za vid |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Uvedba ustreznega modela za sklepanje | Kataloški model za sklepanje; `phi-4-mini` je samo osnovni model instruct in ni ustrezna zamenjava za model za sklepanje |

[Katalog modelov Microsoft](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) dokumentira zmožnosti vhodnih podatkov Phi. Besedilni modeli ne morejo nadomestiti modelov za vid. Primer Copilot ne uporablja orodij za klicanje funkcij: `/gen` in `/image` pošiljata zahteve za klepet, medtem ko `/help` še naprej uporablja API jezikovnega modela VS Code Copilot.

> [!IMPORTANT]
> Pred pripravo okolja za delavnico preverite [urnik umika modelov](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community). Po stanju na 4. december 2026 naj bi se navedene ponudbe Phi-4 v oblaku umaknile 17. januarja 2027. Te preslikave opisujejo trenutne zmožnosti, ne pa zagotovljene stalne razpoložljivosti. Predlagana zamenjava Managed Compute za to tovarno ni neposredno zamenljiva končna točka resource-v1. Izberite razpoložljivo in združljivo uvedbo v oblaku ali uporabite Foundry Local ter pred delavnico znova preverite zmožnosti modela.

## Nastavitev lokalnega izvajanja sklepanja

Upoštevajte [referenčna navodila za Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). V sistemu Windows namestite z ukazom `winget install Microsoft.FoundryLocal`, nato znova odprite terminal. V sistemu macOS z Apple Silicon uporabite `brew tap microsoft/foundrylocal`, nato pa `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Namesto tega `foundry run phi-4-mini` prenese model in zažene interaktivni klepet. Trenutni CLI za sklepanje prek strežnika uporablja `foundry model load`; ukaz `foundry model run` ne obstaja. Kopirajte javni URL API-ja in celotni ID naloženega modela, vključno s pripono različice, namesto da bi OpenAI SDK-ju posredovali vzdevek.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Končna točka mora uporabljati zanko lokalnega gostitelja HTTP. Lokalne zahteve uporabljajo navidezni ključ SDK-ja in nikoli ne pošiljajo poverilnic za oblak ali se tiho preusmerijo v oblak. Za lokalno sklepanje z modeli ne potrebujete naročnine na Azure.

Za `/image` ali zvezek za vid najprej preglejte `foundry model info qwen3.5-9b`. Če katalog navaja podporo za vid in jo vaša strojna oprema zmore naložiti, zaženite `foundry model load qwen3.5-9b` in nastavite `FOUNDRY_LOCAL_VISION_MODEL` na celotni ID naloženega modela. Brez te spremenljivke zahteve s slikami ne uspejo zaradi napake v konfiguraciji. Besedilni model Phi ni nadomestilo za razumevanje slik.

### Strojna oprema

Uporabite podprto napravo z operacijskim sistemom Windows x64/Arm64 ali macOS z Apple Silicon. Združljiva različica za CPU ne potrebuje namenske grafične procesne enote GPU ali NPU; glejte [predpogoje za Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Za to delavnico načrtujte **16 GB sistemskega RAM-a** in dovolj prostega prostora na disku za izbrani model in izvajalno okolje. To je priporočilo za primer, ne pa najmanjša vrednost, ki bi jo potrdil proizvajalec. V pregledanem katalogu je navedeno, da je prenos različice Phi-4-mini za CPU velik približno 4,8 GB, različice Qwen3.5-9B CUDA pa približno 7 GB. Za manjši preizkus samo besedilnega modela je različica `qwen2.5-0.5b-instruct-generic-cpu:4` velika približno 822 MB in ne potrebuje gonilnikov za GPU; ni pa enakovredna modelu Phi ali modelu s primerljivo kakovostjo sklepanja. Velikost prenosa ne pomeni največje porabe RAM-a ali VRAM-a: dolžina konteksta, slikovni vhodi in ponudnik izvajanja povzročajo dodatno obremenitev. Uradne strani ne določajo univerzalne najmanjše zahteve za posamezne modele; preglejte `foundry model info <alias>` in preverite, ali se model naloži na ciljni strojni opremi.

Različica Qwen3.5-9B CUDA se je v validacijskem računalniku naložila, vendar je sklepanje spodletelo zaradi napake cuDNN Flash Attention. Manjša alternativa `qwen3.5-0.8b-generic-cpu:3`, velika približno 1 GB, je vrnila besedilo, vendar sporočila, da ni bila podana nobena slika, in sicer tako pri slikovnih podatkih v vrstici kot pri zahtevi za URL slike iz razširitve. Na nameščenem izvajalnem okolju Foundry Local ni delovala nobena od poti za vid. Za prikaz uporabe vida uporabljajte preverjeno uvedbo modela v oblaku, ki podpira slike, dokler ne preverite lokalnega razumevanja slik v ciljnem izvajalnem okolju. Uspešno nalaganje modela ali odziv HTTP 200 ne dokazuje, da model razume slike.

## Zagon zvezkov Python

V korenski mapi repozitorija ustvarite navidezno okolje Python 3.12 ali novejše različice, nato pa namestite zaklenjene odvisnosti za sklepanje:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

V sistemu macOS ali Linux aktivirajte okolje z ukazom `source .venv/bin/activate`. Pred zagonom strežnika zvezkov nastavite spremenljivke ponudnika. Odprite zvezek iz te odjave repozitorija in izberite jedro tega okolja. Vsak preseljeni zvezek poišče datoteko [foundry_client.py](../../../code/foundry_client.py) glede na trenutno delovno mapo, ki mora biti znotraj odjave repozitorija. Celice zaženite po vrsti. Dodatni zaklenjeni paketi se po potrebi namestijo v nastavitveni celici zvezka.

Pred izvajanjem preglejte ustvarjeno kodo, zlasti celico `exec` v prikazu uporabe vida. Izvajanje ni izolirano.

Za zagon offline regresijskih preverjanj za tovarno in RAG iz korenske mape repozitorija:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Ta preverjanja uporabljajo nadomestne objekte za sklepanje v oblaku in iskanje. Ne nadomeščajo prikaza uporabe delujoče uvedbe ali indeksa.

## Codespaces in neprekinjena integracija

Razvojni vsebnik repozitorija zagotavlja Python, ne pa vseh orodij za razvoj razširitev. Za primer TypeScript najprej namestite Node.js 22 LTS in Azure CLI v razvojno okolje. Vpišite se z ukazom `az login` znotraj okolja Codespaces in konfigurirajte enake neskrite spremenljivke za končno točko in uvedbo. Sklepanje v oblaku povzroča stroške Azure; Codespaces ne zagotavlja brezplačnega sklepanja z modeli.

Foundry Local se izvaja v računalniku, ki gosti razširitev ali jedro zvezka, ne pa v računalniku z vašim brskalnikom. Spremenljivke `localhost` v okolju Codespace ne nastavite tako, da kaže na model, ki se izvaja v vašem prenosniku. Za izvajanje v napravi uporabite podprt lokalni operacijski sistem.

Noben primer v delovnem postopku ne potrebuje skrivnosti modela. Za nenadzorovane preizkuse v oblaku uporabite združeno identiteto delovne obremenitve z ustreznimi nastavitvami RBAC in okolja; ne uvajajte osebnega žetona za dostop. Offline preizkuse ločite od izbirnih plačljivih preizkusov v živo.

## Uradni referenčni viri za API

| Element | Preverjeni referenčni vir |
|---|---|
| Selitev OpenAI SDK, paketa Python in JavaScript | [Navodila za selitev](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Končna točka, upravljanje različic, obseg žetona in RBAC | [API OpenAI v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Imena uvedb Phi in uporaba resource-v1 | [Uvajanje modelov z Azure CLI ali Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Trenutni življenjski cikel ponudb v oblaku | [Urnik umika modelov](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` in odjemalec JavaScript | [Podprti jeziki](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| Namestitev `foundry`, nalaganje modelov, ID-ji in lokalni API | [Referenčni priročnik za CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Tovarna odjemalcev Python in usmerjena preverjanja | [Implementacija](../../../code/foundry_client.py), [preizkusi](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->