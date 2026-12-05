# Deduktiivisen ja abduktiivisen päättelyn arviointi Phi-4-mini-reasoningilla

Tämä näyte mittaa, kuinka hyvin Phi-4-mini-reasoning käsittelee **loogista** päättelyä matikan sijaan, ja näyttää, miten voi selvittää *missä* se epäonnistuu. Se käyttää kahta pientä, avointa vertailukoetta, jotka on rakennettu synteettisistä tosiasioista ja säännöistä:

| Tehtävä | Kysymys | Datasetti |
|---|---|---|
| **Deduktiivinen** | Annettujen tosiasioiden ja sääntöjen perusteella, onko lause tosi vai epätosi? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), syvyys 2-5 (MIT) |
| **Abduktiivinen** | Annettu tosiasiat, säännöt ja havainto, joka ei seuraa, mikä yksittäinen puuttuva tosiasia selittää sen? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), *Simple* jako (MIT) |

Arviointikoodi kommunikoi minkä tahansa **OpenAI-yhteensopivan päätepisteen** kanssa, joten se toimii muuttumattomana [Foundry Localin](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollaman, vLLM:n tai Microsoft Foundry -ympäristön kanssa.

## Tiedostot

| Tiedosto | Mitä se tekee |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Askeltain opastus: valitse päätepiste, lataa data, aja, lue tarkkuuden erittely ja virheet (80 kohdetta, muutama minuutti yhdellä GPU:lla) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Datan lataus, kehotteet, vastausten jäsentäminen, pisteytys ja virheiden luokittelu. Myös komentorivityökalu isompiin ajoihin |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Nopeasti käyntiin

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Foundry Localille tai Ollamalle katso muisti kirjan ensimmäistä solua. Testitiedostot ladataan kerran yllä olevista lähteistä ja välimuistitetaan `./data`. Näytteet otetaan kiinteällä siemenellä, joten jokainen malli näkee samat kohteet.

## Tulokset

Täysi ajo: 200 deduktiivista kohdetta (50 per syvyys, tasapainotettu Tosi/Epätosi) ja 200 abduktiivista kohdetta (100 Animal, 100 Person), tarjottu vLLM:llä yhdellä A100:lla.

* **Phi-4-mini-reasoning**: mallikortin näytteistysohjeet (lämpötila 0.8, top-p 0.95), `max_tokens` 12288, keskiarvo ± keskihajonta 3 ajokerrasta.
* **Phi-4-mini-instruct**: samat kehotteet, ahne dekoodaus, `max_tokens` 4096, 1 ajo, mukana perustasona ilman päättelyä.

| Osa | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abduktiivinen (kaikki)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abduktiivinen / Animal | 100 | 87.3 ± 7.2 | 66.0 |
| Abduktiivinen / Person | 100 | 89.0 ± 1.7 | 62.0 |
| **Deduktiivinen (kaikki)** | 200 | 74.0 ± 2.8 | **78.5** |
| Deduktiivinen / syvyys 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Deduktiivinen / syvyys 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Deduktiivinen / syvyys 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Deduktiivinen / syvyys 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Deduktiivinen / säännöt **kieltolauseella** | 93 | **56.3 ± 3.8** | 64.5 |
| Deduktiivinen / säännöt ilman kieltolausetta | 107 | 89.4 ± 1.9 | 90.7 |

Nämä ovat pieniä otoksia (n = 50 per syvyys), joten pidä muutaman pisteen erot kohinana.

### Mitä luvut näyttävät

1. **Abduktio on se, missä päättelymalli selvästi auttaa** (+24 pistettä). Instruct-mallin suurin virhe ei ole väärä arvaus. 52 tapauksessa 200:sta se vastaa `None`, vaatien, että havainto jo seuraa ja kieltäen tehtävän premissin. Phi-4-mini-reasoning ei lähes koskaan tee näin.
2. **Kieltolause on deduktiivisen heikoin lenkki.** Ilman kieltolausetta molemmat mallit ovat lähes 90%. Säännöillä kuten `If someone is not big then they are poor`, jotka on luettava suljetun maailman oletuksen mukaan (*ei johdettavissa* tarkoittaa *epätosi*), Phi-4-mini-reasoning putoaa 56%:iin, lähelle sattumaa. Jäljitykset näyttävät sekoittavan suljetun ja avoimen maailman lukemista ("kissa ei välttämättä ole voimakas") yhden ketjun sisällä.
3. **Lisää ajattelua on varoitusmerkki.** Kolmen ajokerran aikana väärien vastausten mediaanipituus on 2.6× oikeiden vastausten pituudesta deduktiivisissa kohteissa (3,912 vs 1,516 tokenia) ja 4.2× abduktiivisissa kohteissa (7,076 vs 1,667). Token-budjetti on halpa itsevarmuussignaali: pitkät jäljit ovat tarkemman tarkistuksen tai uudelleenyrityksen arvoisia.
4. **Katkaisu on harvinaista 12k tokenilla** (4-8 per 400 per ajo). Pienemmällä `max_tokens`-budjetilla siitä tulee todellinen virheiden lähde, joten tarkista `finish_reason` ennen mallin syyttämistä. Vastaus, joka katkaistaan `max_tokens`, lasketaan vain, jos se oli jo kirjoittanut lopullisen vastausrivinsä.
5. **Jäsentele varovasti.** 2-5% vastauksista Phi-4-mini-reasoning päättää päättelynsä muotoilematomalla tunnisteella (esim. `</roll`) ja antaa sitten normaalin `Final answer:`-rivin. Jäsentäjät lukevat viimeisen vastausrivin luottaen siihen, eivät hyvänmuotoiseen `</think>`, ja ne toimivat riippumatta siitä, palauttaako palvelin avaavan `<think>`-tunnisteen.

## Virhetyypit

`reasoning_eval.py` merkitsee jokaisen väärän vastauksen, joten voit laskea epäonnistumistavat lukematta 400 jäljitystä:

| Tehtävä | Virhetyyppi | Merkitys |
|---|---|---|
| deduktiivinen | `false_positive` / `false_negative` | vastasi Tosi väärälle lausunnolle / Epätosi oikealle lausunnolle |
| abduktiivinen | `wrong_attribute` | oikea olio, väärä ominaisuus |
| abduktiivinen | `wrong_entity` | tosiasia eri oliosta |
| abduktiivinen | `restated_known_fact` | "selitti" havainnon kontekstissa jo olevalla tosiasialla |
| abduktiivinen | `denied_missing_fact` | vastasi "None", väittäen, että havainto jo seuraa |
| molemmat | `truncated` / `no_answer` | pysähtyi `max_tokens`-kohtaan, tai ei jäsennettävää lopullista riviä |

## Näytteen mukauttaminen

* **Toinen malli**: vaihda `MODEL` (tai `--model`). Phi-4-reasoning, Phi-4-reasoning-plus ja hienosäädetyt tarkistuspisteet toimivat, kunhan ne ovat OpenAI-yhteensopivan API:n takana.
* **Oma data**: kirjoita lataaja, joka palauttaa `Example`-objekteja (`context`, `question`, `answer`). Kehotteet, jäsentäjät ja raportit pysyvät samoina.
* **Isommat ajot**: nosta `per_depth` / `per_domain`. Jokaisessa PARARULE-Plus -syvyydessä on noin 2,700 testiä ja jokaisessa AbductionRules -alueessa noin 600 kontekstia.

## Rajoitukset

* Synteettinen sääntöpohjainen data tarkistaa sääntöjen noudattamisen, ei maailmantietoa. Älä tulkitse pisteitä yleisenä päättelykykynä.
* Abduktiivinen pisteytys vaatii tarkan vastaavuuden normalisoinnin jälkeen. *Simple*-jako tarjoaa yhden kelvollisen selityksen per havainto, mikä pitää tämän tasapuolisena, mutta sekaannuttavat jaot vaatisivat tarkistajan, joka varmistaa, että ennustettu tosiasia todella johtaa havaintoon.
* Tulokset yllä tulevat yhdestä kehotepohjasta. Kehotesanamuoto vaikuttaa molempiin malleihin, erityisesti siihen, miten suljetun maailman oletus selitetään.

## Lähteet

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Phi-4-mini-reasoning mallikortti](https://huggingface.co/microsoft/Phi-4-mini-reasoning) ja [tekninen raportti](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->