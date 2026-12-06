# Pokretanje migriranih primjera Phi uz Microsoft Foundry

Ovi primjeri prema zadanim postavkama upotrebljavaju OpenAI SDK s modelima Microsoft Foundry Models ili Microsoft Foundry Local na vašem uređaju. Ova zbirka primjera prethodno je upotrebljavala GitHub Models, koji je povučen u srpnju 2026.

## Postavljanje zaključivanja u oblaku

1. Upotrijebite pretplatu za Azure i stvorite resurs i projekt u [Microsoft Foundry](https://ai.azure.com). Slijedite upute za [implementaciju modela Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) da biste implementirali model za čavrljanje. Za primjere vida implementirajte i model koji podržava slike.
2. Zatražite od administratora resursa da vašem identitetu dodijeli ulogu **Cognitive Services OpenAI User** na resursu za krajnju točku OpenAI v1, kako je opisano u [preduvjetima za v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). Sam pristup projektu nije dovoljan za zaključivanje na razini resursa.
3. Instalirajte [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) i prijavite se pomoću `az login`. Odaberite pretplatu koja sadrži vaš resurs pomoću `az account set --subscription <subscription-id>`.
4. Kopirajte krajnju točku kompatibilnu s OpenAI-jem resursa iz pojedinosti o njegovoj implementaciji. Upotrijebite `https://<resource>.openai.azure.com/openai/v1/` ili `https://<resource>.services.ai.azure.com/openai/v1/`, a ne URL projekta ili naslijeđenu krajnju točku za zaključivanje.
5. U terminalu iz kojeg ćete pokrenuti poslužitelj za bilježnice ili VS Code postavite sljedeće varijable. Zamijenite rezervirana mjesta nazivima svog resursa i implementacije.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

U bashu upotrijebite `export NAME="value"` za iste varijable. Pomoćne funkcije upotrebljavaju `DefaultAzureCredential` i davatelja tokena koji se osvježava pomoću `https://ai.azure.com/.default`. [API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) uključuje svoju verziju u URL: nije potreban parametar upita `api-version` s datumom.

Ako vaše okruženje zahtijeva ključ, izričito postavite `FOUNDRY_AUTH=api-key` i navedite `FOUNDRY_API_KEY` putem okruženja procesa ili spremišta tajni. Postojeći ključ nikad automatski ne nadjačava Entra ID. Nemojte stavljati ključeve u postavke VS Codea, bilježnice, izlazne ćelije ili sustav za kontrolu izvornog koda. [Predložak okruženja](../../../code/.env.sample) sadrži samo rezervirana mjesta; Python čita varijable procesa, a ne datoteke `.env` automatski.

## Odabir ekvivalentnog modela

Nazivi implementacija nazivi su koje odaberete, a ne ID-ovi kataloga. Dostupnost i vrste implementacija razlikuju se po regijama; prije pokretanja primjera provjerite izlaže li odabrana implementacija API za dovršavanje čavrljanja v1.

| Prethodni model | Implementacija u oblaku koju treba konfigurirati | Lokalni odabir |
|---|---|---|
| `Phi-3.5-mini-instruct` | Implementacija modela `Phi-4-mini-instruct` ili podržanog ekvivalenta za tekstualno čavrljanje | Pseudonim `phi-4-mini` |
| `Phi-3.5-vision-instruct` | Implementacija modela `Phi-4-multimodal-instruct` ili podržanog ekvivalenta s unosom slika | Izričito konfiguriran model vida, kao što je `qwen3.5-9b` ako je naveden uz podršku za vid |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Implementacija odgovarajućeg modela za zaključivanje | Model za zaključivanje iz kataloga; `phi-4-mini` samo je osnovna instruct varijanta, a ne zamjenski model ekvivalentan modelu za zaključivanje |

[Katalog modela Microsofta](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) dokumentira mogućnosti unosa modela Phi. Modeli koji podržavaju samo tekst ne mogu zamijeniti modele za vid. Primjer Copilot nema alate za pozivanje funkcija: `/gen` i `/image` šalju zahtjeve za čavrljanje, dok `/help` nastavlja upotrebljavati API jezičnog modela VS Code Copilota.

> [!IMPORTANT]
> Prije dodjele resursa za radionicu provjerite [raspored povlačenja modela](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community). Prema provjeri od 4. prosinca 2026., navedene ponude Phi-4 u oblaku predviđene su za povlačenje 17. siječnja 2027. Ova mapiranja opisuju trenutačne mogućnosti, a ne neograničenu dostupnost. Predložena zamjena Managed Compute nije zamjenska krajnja točka resursa v1 za ovu tvornicu. Odaberite dostupnu, kompatibilnu implementaciju u oblaku ili upotrijebite Foundry Local te ponovno provjerite mogućnosti modela prije radionice.

## Postavljanje lokalnog zaključivanja

Slijedite [referentni priručnik za CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). U sustavu Windows instalirajte pomoću `winget install Microsoft.FoundryLocal`, a zatim ponovno otvorite terminal. Na računalima Mac s Apple Siliconom upotrijebite `brew tap microsoft/foundrylocal`, a zatim `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Umjesto toga, naredba `foundry run phi-4-mini` preuzima model i pokreće interaktivno čavrljanje. Trenutačni CLI upotrebljava `foundry model load` za zaključivanje na poslužitelju; naredba `foundry model run` ne postoji. Kopirajte javni URL API-ja i puni ID učitanog modela, uključujući sufiks verzije, umjesto da alias prosljeđujete OpenAI SDK-u.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Krajnja točka mora biti HTTP petlje povratne veze. Lokalni zahtjevi upotrebljavaju lažni ključ SDK-a i nikad ne šalju vjerodajnice za oblak niti se neprimjetno prebacuju na oblak. Za lokalno zaključivanje modela nije potrebna pretplata za Azure.

Za `/image` ili bilježnicu za vid najprije pregledajte `foundry model info qwen3.5-9b`. Ako katalog prijavljuje podršku za vid i vaš je hardver može učitati, pokrenite `foundry model load qwen3.5-9b` i postavite `FOUNDRY_LOCAL_VISION_MODEL` na puni ID učitanog modela. Bez te varijable zahtjevi sa slikama neće uspjeti zbog pogreške konfiguracije. Phi model koji podržava samo tekst nije zamjena za razumijevanje slika.

### Hardver

Upotrijebite podržani uređaj sa sustavom Windows x64/Arm64 ili macOS-om i Apple Siliconom. Kompatibilna varijanta za CPU ne zahtijeva namjenski GPU ni NPU; pogledajte [preduvjete za Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Za ovu radionicu planirajte **16 GB sistemskog RAM-a** i dovoljno slobodnog prostora na disku za odabrani model i okruženje izvođenja. Ovo je preporuka za primjer, a ne minimum koji je potvrdio proizvođač. U pregledanom katalogu navedeno je preuzimanje Phi-4-mini za CPU veličine oko 4,8 GB i preuzimanje Qwen3.5-9B CUDA veličine oko 7 GB. Za manji test rada samo s tekstom varijanta `qwen2.5-0.5b-instruct-generic-cpu:4` velika je oko 822 MB i ne ovisi o upravljačkim programima GPU-a; ona nije ekvivalentna modelu Phi ni modelu usporedive kvalitete zaključivanja. Veličina preuzimanja nije najveća potrebna količina RAM-a ili VRAM-a: duljina konteksta, unosi slika i davatelj izvođenja stvaraju dodatno opterećenje. Službene stranice ne navode univerzalni minimum za svaki model; pregledajte `foundry model info <alias>` i provjerite može li se model učitati na ciljnom hardveru.

Varijanta Qwen3.5-9B CUDA učitana je na računalu za provjeru valjanosti, ali zaključivanje nije uspjelo zbog pogreške cuDNN Flash Attention. Manja alternativa `qwen3.5-0.8b-generic-cpu:3`, velika približno 1 GB, vratila je tekst, ali je navela da nije poslana slika, i s podacima slike u retku i sa zahtjevom URL-a slike proširenja. Nijedan od načina za vid nije prošao na instaliranom okruženju izvođenja Foundry Local. Upotrebljavajte provjerenu implementaciju u oblaku koja podržava slike za prikaz postupka za vid dok ne potvrdite razumijevanje slika na lokalnom ciljnom okruženju izvođenja. Uspješno učitavanje modela ili HTTP odgovor 200 nije dokaz razumijevanja slika.

## Pokretanje Python bilježnica

Iz korijenskog direktorija repozitorija izradite virtualno okruženje s Pythonom 3.12 ili novijim, a zatim instalirajte zaključane ovisnosti za zaključivanje:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

U sustavu macOS ili Linux aktivirajte okruženje pomoću `source .venv/bin/activate`. Postavite varijable davatelja prije pokretanja poslužitelja za bilježnice. Otvorite bilježnicu iz ove odjavljene kopije repozitorija i odaberite jezgru tog okruženja. Svaka migrirana bilježnica pronalazi [foundry_client.py](../../../code/foundry_client.py) iz svojeg trenutačnog radnog direktorija, koji mora biti unutar odjavljene kopije. Pokrećite ćelije redom. Dodatni zaključani paketi instaliraju se prema potrebi putem ćelije za postavljanje u bilježnici.

Pregledajte generirani kod prije njegova izvršavanja, osobito ćeliju `exec` u demonstraciji vida. Nije izolirana u sigurnom okruženju.

Za pokretanje izvanmrežnih provjera regresije za tvornicu i RAG iz korijenskog direktorija repozitorija:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Ove provjere upotrebljavaju zamjenske objekte za zaključivanje i pretraživanje u oblaku. Ne zamjenjuju prikaz postupka uz aktivnu implementaciju ili indeks.

## Codespaces i kontinuirana integracija

Devcontainer repozitorija sadrži Python, ali ne i sve alate za razvoj proširenja. Za primjer u TypeScriptu najprije instalirajte Node.js 22 LTS i Azure CLI u razvojno okruženje. Prijavite se pomoću `az login` unutar Codespacesa i konfigurirajte iste varijable krajnje točke i implementacije koje ne sadrže tajne. Zaključivanje u oblaku stvara troškove za Azure; Codespaces ne pruža besplatno zaključivanje modela.

Foundry Local radi na računalu na kojem se nalazi proširenje ili jezgra bilježnice, a ne na računalu koje upotrebljavate za preglednik. Nemojte usmjeravati `localhost` u Codespaceu na model koji se izvodi na vašem prijenosnom računalu. Za put na uređaju upotrijebite podržani lokalni OS.

Nijedan primjer tijeka rada ne zahtijeva tajnu modela. Za testove u oblaku bez nadzora upotrijebite udruženi identitet radnog opterećenja s odgovarajućim RBAC-om i konfiguracijom okruženja; nemojte uvoditi osobni token za pristup. Izvanmrežne testove držite odvojenima od testova uživo koji se pokreću po izboru i naplaćuju.

## Službene reference za API

| Stavka | Provjerena referenca |
|---|---|
| Migracija OpenAI SDK-a, paketi za Python i JavaScript | [Vodič za migraciju](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Krajnja točka, verzioniranje, opseg tokena i RBAC | [OpenAI API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Nazivi implementacija Phi i upotreba resursa v1 | [Implementacija modela putem Azure CLI-ja ili Bicepa](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Trenutačni životni ciklus ponuda u oblaku | [Raspored povlačenja modela](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` i JavaScript klijent | [Podržani jezici](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| Instalacija `foundry`, učitavanje modela, ID-ovi i lokalni API | [Referentni priručnik za CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Tvornica klijenta za Python i ciljane provjere | [Implementacija](../../../code/foundry_client.py), [testovi](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->