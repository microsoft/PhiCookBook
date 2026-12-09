# Phi-4-mini-reasoning के साथ निगमनात्मक और अपहरणात्मक तर्क का मूल्यांकन

सेटअप कमांड चलाने से पहले [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) और [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) डाउनलोड करें और दोनों को नोटबुक वाले फ़ोल्डर में सहेजें। उस फ़ोल्डर को नोटबुक कर्नेल की वर्किंग डायरेक्टरी के रूप में उपयोग करें।

यह नमूना मापता है कि Phi-4-mini-reasoning गणित के बजाय **तार्किक** तर्क को कितनी अच्छी तरह संभालता है, और दिखाता है कि यह *कहाँ* विफल होता है, इसका पता कैसे लगाएँ। इसमें कृत्रिम तथ्यों और नियमों से बने दो छोटे, खुले benchmarks का उपयोग होता है:

| कार्य | प्रश्न | डेटासेट |
|---|---|---|
| **निगमनात्मक** | तथ्यों और नियमों को देखते हुए, क्या कोई कथन True है या False? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), गहराई 2-5 (MIT) |
| **अपहरणात्मक** | तथ्यों, नियमों और उनसे न निकलने वाले एक अवलोकन को देखते हुए, कौन सा एक गायब तथ्य उसकी व्याख्या करता है? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), *Simple* split (MIT) |

मूल्यांकन कोड किसी भी **OpenAI-compatible endpoint** से जुड़ता है, इसलिए यह बिना बदलाव के [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM या Microsoft Foundry deployment के साथ चलता है।

## फ़ाइलें

| फ़ाइल | कार्य |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 चरण-दर-चरण मार्गदर्शन: एक endpoint चुनें, डेटा लोड करें, चलाएँ और सटीकता का विवरण और त्रुटियाँ देखें (80 आइटम, एक GPU पर कुछ मिनट) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | डेटा लोड करना, prompts, उत्तर पार्स करना, स्कोरिंग और त्रुटियों का वर्गीकरण। बड़े रन के लिए कमांड-लाइन टूल भी |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## त्वरित शुरुआत

त्वरित शुरुआत को मूल स्रोत फ़ोल्डर `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval` से चलाएँ, जिसमें `reasoning_eval.py` और `requirements.txt` हैं। यदि आप स्थानीयकृत notebook खोलते हैं, तो साझा helper को आयात करने वाले सेल चलाने से पहले उसके kernel की कार्यशील डायरेक्टरी उसी मूल फ़ोल्डर पर सेट करें।

स्टैंडअलोन CLI कमांड मूल पाठ डायरेक्टरी [LogicalReasoningEval](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/) से चलाएँ।

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Foundry Local या Ollama के लिए, notebook का पहला सेल देखें। टेस्ट फ़ाइलें ऊपर दिए गए स्रोतों से एक बार डाउनलोड होती हैं और `./data` में कैश होती हैं। नमूने एक निश्चित seed से चुने जाते हैं, इसलिए हर मॉडल को वही आइटम मिलते हैं।

## परिणाम

पूरा रन: 200 निगमनात्मक आइटम (प्रति गहराई 50, True/False संतुलित) और 200 अपहरणात्मक आइटम (100 Animal, 100 Person), vLLM से एक A100 पर सर्व किए गए।

* **Phi-4-mini-reasoning**: मॉडल कार्ड की sampling settings (temperature 0.8, top-p 0.95), `max_tokens` 12288, 3 रन का औसत ± मानक विचलन।
* **Phi-4-mini-instruct**: वही prompts, greedy decoding, `max_tokens` 4096, 1 रन; गैर-reasoning baseline के रूप में शामिल।

| समूह | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **अपहरणात्मक (सभी)** | 200 | **88.2 ± 3.3** | 64.0 |
| अपहरणात्मक / Animal | 100 | 87.3 ± 7.2 | 66.0 |
| अपहरणात्मक / Person | 100 | 89.0 ± 1.7 | 62.0 |
| **निगमनात्मक (सभी)** | 200 | 74.0 ± 2.8 | **78.5** |
| निगमनात्मक / गहराई 2 | 50 | 82.0 ± 2.0 | 80.0 |
| निगमनात्मक / गहराई 3 | 50 | 78.0 ± 6.0 | 74.0 |
| निगमनात्मक / गहराई 4 | 50 | 66.0 ± 4.0 | 84.0 |
| निगमनात्मक / गहराई 5 | 50 | 70.0 ± 4.0 | 76.0 |
| निगमनात्मक / **निषेध वाले** नियम | 93 | **56.3 ± 3.8** | 64.5 |
| निगमनात्मक / निषेध के बिना नियम | 107 | 89.4 ± 1.9 | 90.7 |

ये छोटे नमूने हैं (प्रति गहराई n = 50), इसलिए कुछ अंकों के अंतर को यादृच्छिक उतार-चढ़ाव मानें।

### आँकड़े क्या दिखाते हैं

1. **अपहरणात्मक तर्क में reasoning मॉडल स्पष्ट रूप से मदद करता है** (+24 अंक)। instruct मॉडल की मुख्य विफलता गलत अनुमान लगाना नहीं है। 200 में से 52 मामलों में वह `None` उत्तर देता है और इस बात पर अड़ा रहता है कि अवलोकन पहले से ही निकलता है, जिससे वह कार्य की आधार धारणा को अस्वीकार कर देता है। Phi-4-mini-reasoning ऐसा लगभग कभी नहीं करता।
2. **निषेध निगमनात्मक तर्क की कमजोरी है।** निषेध के बिना दोनों मॉडल 90% के करीब हैं। `If someone is not big then they are poor` जैसे नियमों के साथ, जिन्हें closed-world assumption के तहत पढ़ना चाहिए (*जिसे सिद्ध नहीं किया जा सकता* उसका अर्थ *false* है), Phi-4-mini-reasoning घटकर 56% पर आ जाता है, जो संयोग से मिले परिणाम के करीब है। Traces दिखाते हैं कि वह एक ही तर्क शृंखला में closed-world और open-world व्याख्याओं को मिला देता है ("बिल्ली शायद शक्तिशाली न हो")।
3. **अधिक सोचना चेतावनी का संकेत है।** तीनों रन में *गलत* उत्तरों की मध्यिका completion लंबाई निगमनात्मक आइटम पर सही उत्तरों की 2.6× है (3,912 बनाम 1,516 tokens) और अपहरणात्मक आइटम पर 4.2× है (7,076 बनाम 1,667)। Token budget भरोसे का कम लागत वाला संकेत है: लंबे traces को दोबारा देखना या पुनः प्रयास करना उपयोगी है।
4. **12k tokens पर उत्तर का कटना दुर्लभ है** (प्रति रन 400 में से 4-8)। छोटे `max_tokens` budget के साथ यह त्रुटियों का वास्तविक स्रोत बन जाता है, इसलिए मॉडल को दोष देने से पहले `finish_reason` जाँचें। `max_tokens` पर कटा हुआ उत्तर केवल तभी गिना जाता है जब उसने अपनी अंतिम उत्तर पंक्ति पहले ही लिख दी हो।
5. **सावधानी से पार्स करें।** 2-5% उत्तरों में, Phi-4-mini-reasoning अपने तर्क को गलत संरचना वाले tag (जैसे `</roll`) से बंद करता है और फिर एक सामान्य `Final answer:` पंक्ति देता है। Parsers सही संरचना वाले `</think>` पर निर्भर रहने के बजाय अंतिम उत्तर पंक्ति पढ़ते हैं और सर्वर द्वारा शुरुआती `<think>` tag लौटाए जाने या न लौटाए जाने पर भी काम करते हैं।

## त्रुटियों के प्रकार

`reasoning_eval.py` हर गलत उत्तर को लेबल करता है, ताकि आप 400 traces पढ़ने के बजाय विफलता के प्रकारों की गिनती कर सकें:

| कार्य | त्रुटि का प्रकार | अर्थ |
|---|---|---|
| निगमनात्मक | `false_positive` / `false_negative` | False कथन के लिए True / True कथन के लिए False उत्तर दिया |
| अपहरणात्मक | `wrong_attribute` | सही इकाई, गलत गुण |
| अपहरणात्मक | `wrong_entity` | किसी दूसरी इकाई के बारे में तथ्य |
| अपहरणात्मक | `restated_known_fact` | संदर्भ में पहले से मौजूद तथ्य से अवलोकन की "व्याख्या" की |
| अपहरणात्मक | `denied_missing_fact` | "None" उत्तर दिया और दावा किया कि अवलोकन पहले से ही निष्कर्ष के रूप में निकलता है |
| दोनों | `truncated` / `no_answer` | `max_tokens` पर रुक गया, या पार्स की जा सकने वाली अंतिम पंक्ति नहीं थी |

## नमूने को अनुकूलित करना

* **दूसरा मॉडल**: `MODEL` (या `--model`) बदलें। Phi-4-reasoning, Phi-4-reasoning-plus और fine-tuned checkpoints तब तक काम करते हैं जब तक उन्हें OpenAI-compatible API के पीछे सर्व किया जाता है।
* **अपना डेटा**: ऐसा loader लिखें जो `Example` objects (`context`, `question`, `answer`) लौटाए। Prompts, parsers और reports वही रहते हैं।
* **बड़े रन**: `per_depth` / `per_domain` बढ़ाएँ। हर PARARULE-Plus गहराई पर लगभग 2,700 टेस्ट आइटम और हर AbductionRules डोमेन में लगभग 600 संदर्भ हैं।

## सीमाएँ

* कृत्रिम नियम-आधारित डेटा नियमों के पालन की जाँच करता है, दुनिया के ज्ञान की नहीं। स्कोर को सामान्य तर्क क्षमता का माप न मानें।
* अपहरणात्मक स्कोरिंग सामान्यीकरण के बाद सटीक मिलान पर आधारित है। *Simple* split में प्रत्येक अवलोकन की एक ही मान्य व्याख्या होती है, जिससे यह तरीका उचित रहता है। लेकिन confounded splits के लिए ऐसे जाँचकर्ता की आवश्यकता होगी जो सत्यापित करे कि अनुमानित तथ्य से वास्तव में अवलोकन निकलता है या नहीं।
* ऊपर के परिणाम एक ही prompt template से मिले हैं। Prompt की भाषा दोनों मॉडलों को प्रभावित करती है, खासकर closed-world assumption को कैसे समझाया जाता है।

## संदर्भ

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Phi-4-mini-reasoning मॉडल कार्ड](https://huggingface.co/microsoft/Phi-4-mini-reasoning) और [तकनीकी रिपोर्ट](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->