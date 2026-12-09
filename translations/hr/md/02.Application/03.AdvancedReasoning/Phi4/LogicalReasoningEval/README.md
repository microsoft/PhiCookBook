# Vrednovanje deduktivnog i abduktivnog zaključivanja s modelom Phi-4-mini-reasoning

Ovaj primjer mjeri koliko se dobro model Phi-4-mini-reasoning nosi s **logičkim** zaključivanjem, za razliku od matematičkog, i pokazuje kako utvrditi *gdje* griješi. Koristi dva mala, otvorena mjerila izrađena od sintetičkih činjenica i pravila:

| Zadatak | Pitanje | Skup podataka |
|---|---|---|
| **Deduktivno** | Jesu li, s obzirom na činjenice i pravila, tvrdnje točne ili netočne? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), dubina 2-5 (MIT) |
| **Abduktivno** | Koja jedna činjenica koja nedostaje objašnjava opažanje koje ne slijedi iz zadanih činjenica i pravila? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), podskup *Simple* (MIT) |

Kod za vrednovanje povezuje se sa svim **krajnjim točkama kompatibilnima s OpenAI API-jem**, pa radi bez izmjena s [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollamom, vLLM-om ili implementacijom Microsoft Foundry.

## Datoteke

| Datoteka | Što radi |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Vodič korak po korak: odaberite krajnju točku, učitajte podatke, pokrenite izvođenje, pregledajte raščlambu točnosti i pogreške (80 stavki, nekoliko minuta na jednom GPU-u) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Učitavanje podataka, upiti, raščlamba odgovora, bodovanje i klasifikacija pogrešaka. Ujedno i alat naredbenog retka za veća izvođenja |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Brzi početak

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Za Foundry Local ili Ollamu pogledajte prvu ćeliju bilježnice. Datoteke za testiranje preuzimaju se jednom iz gore navedenih izvora i predmemoriraju u `./data`. Uzorci se izvlače s fiksnom vrijednošću za slučajni odabir, pa svi modeli obrađuju iste stavke.

## Rezultati

Puno izvođenje: 200 deduktivnih stavki (50 po dubini, uravnoteženo između točnih i netočnih) i 200 abduktivnih stavki (100 životinja, 100 osoba), posluženo pomoću vLLM-a na jednom A100.

* **Phi-4-mini-reasoning**: postavke uzorkovanja s kartice modela (temperatura 0.8, top-p 0.95), `max_tokens` 12288, prosjek ± standardno odstupanje za 3 izvođenja.
* **Phi-4-mini-instruct**: isti upiti, pohlepno dekodiranje, `max_tokens` 4096, 1 izvođenje, uključeno kao osnovna usporedba bez zaključivanja.

| Skupina | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abduktivno (sve)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abduktivno / životinja | 100 | 87.3 ± 7.2 | 66.0 |
| Abduktivno / osoba | 100 | 89.0 ± 1.7 | 62.0 |
| **Deduktivno (sve)** | 200 | 74.0 ± 2.8 | **78.5** |
| Deduktivno / dubina 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Deduktivno / dubina 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Deduktivno / dubina 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Deduktivno / dubina 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Deduktivno / pravila **s negacijom** | 93 | **56.3 ± 3.8** | 64.5 |
| Deduktivno / pravila bez negacije | 107 | 89.4 ± 1.9 | 90.7 |

Ovo su mali uzorci (n = 50 po dubini), stoga razlike od nekoliko bodova smatrajte šumom.

### Što pokazuju brojke

1. **Abdukcija je područje u kojem model za zaključivanje jasno pomaže** (+24 boda). Glavni način na koji model instruct griješi nije pogrešna pretpostavka. U 52 od 200 slučajeva odgovara `None`, inzistirajući na tome da opažanje već slijedi i odbacujući premisu zadatka. Phi-4-mini-reasoning to gotovo nikad ne radi.
2. **Negacija je slaba točka dedukcije.** Bez negacije oba su modela blizu 90 %. Uz pravila kao što je `If someone is not big then they are poor`, koja se moraju tumačiti prema pretpostavci zatvorenog svijeta (*nije moguće izvesti* znači *netočno*), rezultat modela Phi-4-mini-reasoning pada na 56 %, blizu slučajnog pogađanja. Tragovi zaključivanja pokazuju da u istom lancu miješa tumačenje zatvorenog i otvorenog svijeta („mačka možda nije moćna”).
3. **Više razmišljanja znak je upozorenja.** U tri izvođenja, medijalna duljina dovršetka pogrešnih odgovora 2.6 je puta veća od duljine točnih odgovora za deduktivne stavke (3,912 naspram 1,516 tokena) i 4.2 puta veća za abduktivne stavke (7,076 naspram 1,667). Proračun tokena je jeftin pokazatelj pouzdanosti: duge tragove vrijedi dodatno provjeriti ili ponoviti izvođenje.
4. **Skraćivanje je rijetko pri 12k tokena** (4-8 od 400 po izvođenju). Uz manji proračun `max_tokens`, ono postaje stvaran izvor pogrešaka, stoga provjerite `finish_reason` prije nego što okrivite model. Odgovor prekinut na `max_tokens` računa se samo ako je već ispisan završni redak odgovora.
5. **Raščlanjujte oprezno.** U 2-5 % odgovora Phi-4-mini-reasoning zatvara svoje zaključivanje neispravnom oznakom (na primjer `</roll`), a zatim daje uobičajeni redak `Final answer:`. Raščlanjivači čitaju posljednji redak odgovora umjesto da se oslanjaju na ispravno oblikovan `</think>`, a rade bez obzira na to vraća li poslužitelj početnu oznaku `<think>`.

## Vrste pogrešaka

`reasoning_eval.py` označava svaki pogrešan odgovor, pa možete prebrojati načine na koje model griješi umjesto da čitate 400 tragova zaključivanja:

| Zadatak | Vrsta pogreške | Značenje |
|---|---|---|
| deduktivno | `false_positive` / `false_negative` | odgovorio je Točno za netočnu tvrdnju / Netočno za točnu tvrdnju |
| abduktivno | `wrong_attribute` | točan entitet, pogrešno svojstvo |
| abduktivno | `wrong_entity` | činjenica o drugom entitetu |
| abduktivno | `restated_known_fact` | „objasnio” je opažanje činjenicom koja je već bila u kontekstu |
| abduktivno | `denied_missing_fact` | odgovorio je „Ništa” i ustvrdio da opažanje već slijedi |
| oboje | `truncated` / `no_answer` | zaustavio se na `max_tokens` ili nije bilo moguće raščlaniti završni redak |

## Prilagodba primjera

* **Drugi model**: promijenite `MODEL` (ili `--model`). Phi-4-reasoning, Phi-4-reasoning-plus i fino ugađene kontrolne točke funkcioniraju ako se poslužuju putem API-ja kompatibilnog s OpenAI API-jem.
* **Vlastiti podaci**: napišite učitavač koji vraća objekte `Example` (`context`, `question`, `answer`). Upiti, raščlanjivači i izvješća ostaju isti.
* **Veća izvođenja**: povećajte `per_depth` / `per_domain`. Svaka dubina PARARULE-Plus ima oko 2,700 testnih stavki, a svaka domena AbductionRules oko 600 konteksta.

## Ograničenja

* Sintetički podaci temeljeni na pravilima provjeravaju primjenu pravila, a ne poznavanje svijeta. Nemojte rezultate tumačiti kao opću sposobnost zaključivanja.
* Abduktivno bodovanje temelji se na točnom podudaranju nakon normalizacije. Podskup *Simple* ima jedno valjano objašnjenje po opažanju, što omogućuje pravednu usporedbu, no za podskupove s ometajućim čimbenicima bio bi potreban provjerivač koji utvrđuje povlači li predviđena činjenica doista opažanje.
* Gore navedeni rezultati dobiveni su s jednim predloškom upita. Formulacija upita utječe na oba modela, osobito na način objašnjavanja pretpostavke zatvorenog svijeta.

## Reference

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock i Jiamou Liu. 2022. *Višekoračno deduktivno zaključivanje nad prirodnim jezikom: empirijsko istraživanje generalizacije izvan distribucije.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann i Michael Witbrock. 2022. *AbductionRules: Učenje transformera za objašnjavanje neočekivanih ulaza.* Zbornik radova konferencije ACL 2022.
* [Kartica modela Phi-4-mini-reasoning](https://huggingface.co/microsoft/Phi-4-mini-reasoning) i [tehničko izvješće](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->