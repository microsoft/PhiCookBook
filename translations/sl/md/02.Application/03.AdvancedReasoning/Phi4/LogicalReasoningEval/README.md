# Vrednotenje deduktivnega in abduktivnega sklepanja s Phi-4-mini-reasoning

Ta primer meri, kako dobro Phi-4-mini-reasoning obvladuje **logično** sklepanje v nasprotju z matematiko, in pokaže, kako ugotoviti, *kje* mu spodleti. Uporablja dve majhni odprti primerjalni zbirki, sestavljeni iz sintetičnih dejstev in pravil:

| Naloga | Vprašanje | Zbirka podatkov |
|---|---|---|
| **Deduktivno** | Ali je izjava glede na dejstva in pravila resnična ali neresnična? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), globina 2–5 (MIT) |
| **Abduktivno** | Katero posamezno manjkajoče dejstvo glede na dejstva, pravila in opažanje, ki iz njih ne izhaja, to pojasni? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), razdelitev *Simple* (MIT) |

Vrednotenje se povezuje s katero koli **končno točko, združljivo z OpenAI**, zato deluje brez sprememb z [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollamo, vLLM ali uvedbo Microsoft Foundry.

## Datoteke

| Datoteka | Kaj počne |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Postopno vodenje: izberite končno točko, naložite podatke, zaženite vrednotenje ter preglejte razčlenitev točnosti in napake (80 primerov, nekaj minut na enem grafičnem procesorju) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Nalaganje podatkov, pozivi, razčlenjevanje odgovorov, ocenjevanje in razvrščanje napak. Je tudi orodje ukazne vrstice za obsežnejše izvajanje |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Hitri začetek

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Za Foundry Local ali Ollamo si oglejte prvo celico zvezka. Testne datoteke se enkrat prenesejo iz zgornjih virov in shranijo v predpomnilnik `./data`. Vzorci so izbrani s fiksnim semenom, zato vsi modeli vidijo iste primere.

## Rezultati

Celoten zagon: 200 deduktivnih primerov (50 na globino, enakomerno porazdeljenih med resničnimi in neresničnimi) ter 200 abduktivnih primerov (100 Žival, 100 Oseba), postreženih z vLLM na enem A100.

* **Phi-4-mini-reasoning**: nastavitve vzorčenja z informativnega lista modela (temperatura 0.8, top-p 0.95), `max_tokens` 12288, povprečje ± standardni odklon treh zagonov.
* **Phi-4-mini-instruct**: isti pozivi, pohlepno dekodiranje, `max_tokens` 4096, 1 zagon, vključen kot osnovni model brez sklepanja.

| Podmnožica | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abduktivno (vse)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abduktivno / Žival | 100 | 87.3 ± 7.2 | 66.0 |
| Abduktivno / Oseba | 100 | 89.0 ± 1.7 | 62.0 |
| **Deduktivno (vse)** | 200 | 74.0 ± 2.8 | **78.5** |
| Deduktivno / globina 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Deduktivno / globina 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Deduktivno / globina 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Deduktivno / globina 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Deduktivno / pravila **z negacijo** | 93 | **56.3 ± 3.8** | 64.5 |
| Deduktivno / pravila brez negacije | 107 | 89.4 ± 1.9 | 90.7 |

To so majhni vzorci (n = 50 na globino), zato razlike za nekaj točk obravnavajte kot šum.

### Kaj kažejo številke

1. **Abdukcija je področje, na katerem model za sklepanje očitno pomaga** (+24 točk). Glavna napaka modela instruct ni napačna domneva. V 52 od 200 primerov odgovori `None` in vztraja, da opažanje že izhaja iz konteksta, s čimer zavrne predpostavko naloge. Phi-4-mini-reasoning tega skoraj nikoli ne naredi.
2. **Negacija je šibka točka dedukcije.** Brez negacije sta oba modela blizu 90 %. Pri pravilih, kot je `If someone is not big then they are poor`, ki jih je treba razumeti ob predpostavki zaprtega sveta (*ni izpeljivo* pomeni *neresnično*), Phi-4-mini-reasoning pade na 56 %, kar je blizu naključnemu ugibanju. Sledi kažejo, da v isti verigi meša razumevanje zaprtega in odprtega sveta (»mačka morda ni mogočna«).
3. **Več razmišljanja je opozorilni znak.** Med tremi zagoni je bila mediana dolžine dokončanj *napačnih* odgovorov pri deduktivnih primerih 2.6-krat večja kot pri pravilnih (3,912 proti 1,516 žetonom), pri abduktivnih primerih pa 4.2-krat večja (7,076 proti 1,667). Omejitev števila žetonov je poceni pokazatelj zaupanja v odgovor: dolge sledi je vredno še enkrat preveriti ali ponoviti.
4. **Odrezanje pri 12k žetonih je redko** (4–8 od 400 na zagon). Pri manjši omejitvi `max_tokens` postane resničen vir napak, zato preverite `finish_reason`, preden okrivite model. Odgovor, odrezan pri `max_tokens`, se šteje le, če je model že zapisal vrstico s končnim odgovorom.
5. **Razčlenjujte obrambno.** V 2–5 % odgovorov Phi-4-mini-reasoning zaključi svoje sklepanje z nepravilno oblikovano oznako (na primer `</roll`), nato pa poda običajno vrstico `Final answer:`. Razčlenjevalniki preberejo zadnjo vrstico z odgovorom, namesto da bi se zanašali na pravilno oblikovan `</think>`, in delujejo ne glede na to, ali strežnik vrne začetno oznako `<think>`.

## Vrste napak

`reasoning_eval.py` označi vsak napačen odgovor, zato lahko preštejete vrste napak, ne da bi morali prebrati 400 sledi:

| Naloga | Vrsta napake | Pomen |
|---|---|---|
| deduktivna | `false_positive` / `false_negative` | odgovoril je True za neresnično izjavo / False za resnično izjavo |
| abduktivna | `wrong_attribute` | prava entiteta, napačna lastnost |
| abduktivna | `wrong_entity` | dejstvo o drugi entiteti |
| abduktivna | `restated_known_fact` | opažanje je »pojasnil« z dejstvom, ki je že bilo v kontekstu |
| abduktivna | `denied_missing_fact` | odgovoril je »None« in trdil, da opažanje že izhaja iz konteksta |
| obe | `truncated` / `no_answer` | ustavil se je pri `max_tokens` ali ni bilo razčlenljive zadnje vrstice |

## Prilagajanje primera

* **Drug model**: spremenite `MODEL` (ali `--model`). Phi-4-reasoning, Phi-4-reasoning-plus in fino nastavljene kontrolne točke delujejo, če se strežejo prek API-ja, združljivega z OpenAI.
* **Lastni podatki**: napišite nalagalnik, ki vrne objekte `Example` (`context`, `question`, `answer`). Pozivi, razčlenjevalniki in poročila ostanejo enaki.
* **Obsežnejši zagoni**: povečajte `per_depth` / `per_domain`. Vsaka globina PARARULE-Plus ima približno 2,700 testnih primerov, vsaka domena AbductionRules pa približno 600 kontekstov.

## Omejitve

* Sintetični podatki, ki temeljijo na pravilih, preverjajo upoštevanje pravil, ne pa poznavanja sveta. Rezultatov ne razlagajte kot splošno sposobnost sklepanja.
* Abduktivno ocenjevanje temelji na natančnem ujemanju po normalizaciji. Razdelitev *Simple* ima za vsako opažanje eno samo veljavno razlago, kar zagotavlja pošteno vrednotenje, vendar bi za zmedene razdelitve potrebovali preverjevalnik, ki potrdi, ali napovedano dejstvo dejansko implicira opažanje.
* Zgornji rezultati izhajajo iz ene predloge poziva. Besedilo poziva vpliva na oba modela, zlasti na način razlage predpostavke zaprtega sveta.

## Reference

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Večstopenjsko deduktivno sklepanje nad naravnim jezikom: empirična študija posploševanja zunaj porazdelitve.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: učenje transformatorjev za pojasnjevanje nepričakovanih vhodov.* Findings of ACL 2022.
* [Informativni list modela Phi-4-mini-reasoning](https://huggingface.co/microsoft/Phi-4-mini-reasoning) in [tehnično poročilo](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->