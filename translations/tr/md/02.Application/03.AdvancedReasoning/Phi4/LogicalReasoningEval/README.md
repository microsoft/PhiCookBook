# Phi-4-mini-reasoning ile tümdengelimsel ve abdüktif akıl yürütmenin değerlendirilmesi

Kurulum komutlarını çalıştırmadan önce [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) ve [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) dosyalarını indirin ve ikisini de not defteriyle aynı klasöre kaydedin. Bu klasörü not defteri çekirdeğinin çalışma dizini olarak kullanın.

Bu örnek, Phi-4-mini-reasoning'in **mantıksal** akıl yürütmeyi matematikten ne kadar iyi yönettiğini ölçer ve *nerede* başarısız olduğunu bulmanın yolunu gösterir. Sentetik gerçekler ve kurallardan oluşturulmuş iki küçük, açık kıyaslama kullanır:

| Görev | Soru | Veri seti |
|---|---|---|
| **Tümdengelimli** | Verilen gerçekler ve kurallara göre, bir ifade Doğru mu yoksa Yanlış mı? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), derinlik 2-5 (MIT) |
| **Abdüktif** | Verilen gerçekler, kurallar ve takip etmeyen bir gözlemle, hangi tek eksik gerçek bunu açıklar? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), *Basit* bölme (MIT) |

Değerlendirme kodu herhangi bir **OpenAI-uyumlu uç noktayla** konuşur, bu yüzden [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM veya bir Microsoft Foundry dağıtımı karşısında değişmeden çalışır.

## Dosyalar

| Dosya | Yaptığı iş |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Adım adım geçiş: bir uç nokta seç, veriyi yükle, çalıştır, doğruluk dağılımını ve hataları oku (80 öğeleri, bir GPU'da birkaç dakika) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Veri yükleme, istemler, cevap çözümleme, puanlama ve hata sınıflandırması. Daha büyük koşular için ayrıca bir komut satırı aracı |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Hızlı başlangıç

Paylaşılan yardımcıyı içe aktaran hücreleri çalıştırmadan önce, yerelleştirilmiş not defterinin çalışma dizinini aynı kanonik klasöre ayarlayın; hızlı başlangıcı `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval` içindeki kanonik kaynak klasöründen çalıştırın, burası `reasoning_eval.py` ve `requirements.txt` içerir.

Bağımsız CLI komutlarını dersin özgün [LogicalReasoningEval](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/) dizininden çalıştırın.

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Foundry Local veya Ollama için, not defterinin ilk hücresine bakın. Test dosyaları yukarıdaki kaynaklardan bir kez indirilmektedir ve `./data` içinde önbelleğe alınır. Örnekler sabit bir tohumla seçilir, böylece her model aynı öğeleri görür.

## Sonuçlar

Tam değerlendirmede 200 tümdengelim sorusu (derinlik başına 50 soru, True/False dağılımı dengeli) ve 200 abdüktif soru (100 Hayvan, 100 Kişi) kullanıldı. Modeller, tek bir A100 üzerinde vLLM ile sunuldu.

* **Phi-4-mini-reasoning**: model kartından örnekleme ayarları (sıcaklık 0.8, top-p 0.95), `max_tokens` 12288, ortalama ± std 3 çalışma üzerinden.
* **Phi-4-mini-instruct**: aynı istemler, açgözlü çözümleme, `max_tokens` 4096, 1 çalışma, mantık yürütmeyen bir temel olarak dahil edildi.

| Dilime | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Abdüktif (tümü)** | 200 | **88.2 ± 3.3** | 64.0 |
| Abdüktif / Hayvan | 100 | 87.3 ± 7.2 | 66.0 |
| Abdüktif / Kişi | 100 | 89.0 ± 1.7 | 62.0 |
| **Tümdengelimli (tümü)** | 200 | 74.0 ± 2.8 | **78.5** |
| Tümdengelimli / derinlik 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Tümdengelimli / derinlik 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Tümdengelimli / derinlik 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Tümdengelimli / derinlik 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Tümdengelimli / kurallar **olumsuzlamayla** | 93 | **56.3 ± 3.8** | 64.5 |
| Tümdengelimli / olumsuzlamasız kurallar | 107 | 89.4 ± 1.9 | 90.7 |

Bunlar küçük örneklerdir (derinlik başına n = 50), bu yüzden birkaç puanlık farkları gürültü olarak değerlendirin.

### Sayıların gösterdiği

1. **Akıl yürütme modeli özellikle abdüktif çıkarımda yarar sağlar** (+24 puan). Instruct modelinin başlıca sorunu yanlış tahminde bulunması değil. 200 vakanın 52 tanesinde `None` yanıtını verir, gözlemin zaten öncüllerden çıktığını savunur ve görevin öncülünü reddeder. Phi-4-mini-reasoning ise bunu neredeyse hiç yapmaz.
2. **Olumsuzlama, tümdengelimin zayıf noktasıdır.** Olumsuzlama olmadığında her iki model de %90 düzeyine yaklaşır. Kapalı dünya varsayımına göre okunması gereken `If someone is not big then they are poor` gibi kurallarda (*türetilemeyen*, *yanlış* kabul edilir) Phi-4-mini-reasoning, rastgele tahmine yakın olan 56% düzeyine düşer. Akıl yürütme izleri, aynı zincirde kapalı ve açık dünya yorumlarını bir arada kullandığını gösterir (“kedi güçlü olmayabilir”).
3. **Daha uzun akıl yürütme bir uyarı işaretidir.** Üç çalıştırmada, *yanlış* yanıtların medyan çıktı uzunluğu tümdengelim sorularında doğru yanıtların 2.6× (3,912 ve 1,516 belirteç), abdüksiyon sorularında ise 4.2× (7,076 ve 1,667 belirteç) kadardır. Belirteç bütçesi, güven düzeyini düşük maliyetle değerlendirmeye yardımcı olur: uzun akıl yürütme izlerini yeniden incelemeye veya soruyu yeniden denemeye değer.
4. **12k belirteç sınırında yanıtlar nadiren kesilir** (çalıştırma başına 400 yanıttan 4-8 kadarı). Daha küçük bir `max_tokens` bütçesinde bu, kayda değer bir hata kaynağı olur. Bu yüzden sorunu modele bağlamadan önce `finish_reason` değerini kontrol edin. `max_tokens` sınırında kesilen yanıt yalnızca son yanıt satırı önceden yazılmışsa hesaba katılır.
5. **Yanıtları biçim hatalarına dayanıklı biçimde ayrıştırın.** Yanıtların 2-5% kadarında Phi-4-mini-reasoning, akıl yürütmesini hatalı bir etiketle (örneğin `</roll`) kapatır ve ardından normal bir `Final answer:` satırı verir. Ayrıştırıcılar, düzgün biçimlendirilmiş bir `</think>` etiketine güvenmek yerine son yanıt satırını okur ve sunucu açılış etiketi `<think>` değerini döndürse de döndürmese de çalışır.

## Hata türleri

`reasoning_eval.py` her yanlış cevabı etiketler, böylece 400 izlerini okumak yerine başarısızlık türlerini sayabilirsiniz:

| Görev | Hata türü | Anlamı |
|---|---|---|
| tümdengelimli | `false_positive` / `false_negative` | Yanlış ifade için Doğru, doğru ifade için Yanlış cevapladı |
| abdüktif | `wrong_attribute` | doğru varlık, yanlış özellik |
| abdüktif | `wrong_entity` | farklı bir varlık hakkında bir gerçek |
| abdüktif | `restated_known_fact` | gözlemi, bağlamda zaten bulunan bir gerçekle "açıklamış" |
| abdüktif | `denied_missing_fact` | gözlemin zaten takip ettiğini iddia ederek "Hiçbiri" yanıtını verdi |
| her ikisi | `truncated` / `no_answer` | `max_tokens`'de durdu veya çözümlenebilir son satırı yok |

## Örneği uyarlama

* **Başka bir model**: `MODEL` (veya `--model`) değiştirin. Phi-4-reasoning, Phi-4-reasoning-plus ve ince ayarlı kontrol noktaları, OpenAI-uyumlu bir API'nin arkasında sunulduğu sürece çalışır.
* **Kendi verileriniz**: `Example` nesneleri (`context`, `question`, `answer`) döndüren bir yükleyici yazın. İstemler, ayrıştırıcılar ve raporlar aynı kalır.
* **Daha büyük çalıştırmalar**: `per_depth` / `per_domain` değerlerini artırın. Her PARARULE-Plus derinliği yaklaşık 2,700 test öğesine ve her AbductionRules alanı yaklaşık 600 bağlama sahiptir.

## Sınırlamalar

* Sentetik kural tabanlı veriler, dünya bilgisini değil kurallara uyumu test eder. Puanları genel muhakeme yeteneği olarak okumayın.
* Abdüktif yanıtlar, normalizasyondan sonra tam eşleşme temelinde puanlanır. *Basit* bölümde her gözlem için tek geçerli açıklama bulunduğundan bu yöntem adildir. Ancak değişkenlerin iç içe geçtiği bölümlerde, tahmin edilen olgunun gözlemi gerçekten gerektirip gerektirmediğini denetleyen bir doğrulayıcı gerekir.
* Yukarıdaki sonuçlar bir istem şablonundan gelir. İstemin sözcükleri modelleri etkiler, özellikle kapalı dünya varsayımı nasıl açıklanıyorsa.

## Referanslar

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Phi-4-mini-reasoning model kartı](https://huggingface.co/microsoft/Phi-4-mini-reasoning) ve [teknik rapor](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->