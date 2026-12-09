# Phi اور Microsoft Foundry کے ساتھ Visual Studio Code Copilot Chat ایجنٹ بنائیں

Copilot Chat کو `@phicoding` کے ساتھ بڑھائیں، ایک حصہ لینے والا جو قدرتی زبان کے پرامپٹ یا چارٹ تصویر سے کوڈ تیار کرتا ہے۔ کلاؤڈ انفراسٹرکچر کے لیے Microsoft Foundry Models یا آن ڈیوائس انفراسٹرکچر کے لیے Microsoft Foundry Local استعمال کریں۔

یہ نمونہ پہلے GitHub Models استعمال کرتا تھا، جو جولائی 2026 میں بند ہو گیا تھا۔

## کمانڈز کو دریافت کریں

| کمانڈ | طرزِ عمل |
|---|---|
| `@phicoding /help` | VS Code Copilot زبان ماڈل API کے ذریعے اسسٹنٹ کو متعارف کراتا ہے۔ Copilot رسائی ضروری ہے۔ |
| `@phicoding /gen <prompt>` | تشکیل شدہ ٹیکسٹ ماڈل استعمال کرتے ہوئے کوڈ تیار کرتا ہے۔ |
| `@phicoding /image <url>` | ویژن کی صلاحیت والا ماڈل اور PNG یا JPG یو آر ایل کے ساتھ چارٹ دوبارہ تخلیق کا کوڈ تیار کرتا ہے۔ |

شرکت کنندہ کی رجسٹریشن، پرامپٹس اور تیار کرنے کے پیرامیٹرز [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) میں رہتے ہیں۔ یہ کمانڈز پیدا شدہ متن واپس کرتے ہیں، قابل عمل ٹول کال نہیں۔ چلانے سے پہلے تیار کردہ کوڈ کا جائزہ لیں۔

## ماڈلز ترتیب دیں

[Foundry کی ترتیب اور ماڈل میپنگز](../../../../code/README-foundry.md) پر عمل کریں۔ کلاؤڈ کے لیے Azure سبسکرپشن، Foundry ریسورس اور پروجیکٹ، موافق ٹیکسٹ اور امیج ماڈل تعیناتیاں، اور OpenAI v1 اینڈپوائنٹ کے لیے ریسورس پر **Cognitive Services OpenAI User** رسائی ضروری ہے۔ `az login` کے ساتھ سائن ان کریں۔ Entra ID ڈیفالٹ ہے؛ API کی ایک واضح متبادل ہے۔

پہلا `Phi-3.5-mini-instruct` ماڈل ایک ٹیکسٹ ڈیپلائمنٹ جیسے `Phi-4-mini-instruct` سے میپ ہوتا ہے۔ پہلا `Phi-3.5-vision-instruct` ایک تصویری قابل ڈیپلائمنٹ جیسے `Phi-4-multimodal-instruct` سے میپ ہوتا ہے۔ اپنے منتخب کردہ ڈیپلائمنٹ کے لیے علاقائی دستیابی اور v1 اینڈپوائنٹ سپورٹ چیک کریں؛ ترتیب شدہ ویلیو آپ کا ڈیپلائمنٹ نام ہے، پرووائیڈر پری فکسڈ ماڈل آئی ڈی نہیں۔

مقامی استعمال کے لیے Foundry Local انسٹال کریں اور اس کا کیٹلاگ دیکھیں۔ ٹیکسٹ کے لیے `foundry model load phi-4-mini` سے شروع کریں۔ امیجز کے لیے، وہ ماڈل منتخب کریں جو واضح طور پر وژن کی حمایت کا اعلان کرتا ہے، جیسے `qwen3.5-9b` جہاں دستیاب ہو۔ ہارڈویئر اور ڈاؤن لوڈ کی ضروریات مشترکہ ترتیب میں بیان کی گئی ہیں؛ `/image` کی جگہ صرف ٹیکسٹ والا ماڈل استعمال نہ کریں۔

## ایکسٹینشن چلائیں

1. اس ریپوزٹری کو کلون کریں اور Visual Studio Code میں [ایکسٹینشن فولڈر](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) کھولیں۔
2. Node.js 22 LTS اور npm انسٹال کریں۔ ایکسٹینشن فولڈر میں، `npm ci` چلائیں۔
3. `.env.sample` کو `.env` میں کاپی کریں۔ `FOUNDRY_ENDPOINT`، `FOUNDRY_MODEL_DEPLOYMENT` اور `FOUNDRY_VISION_DEPLOYMENT` سیٹ کریں، یا `MODEL_PROVIDER=foundry-local` منتخب کریں اور مقامی اینڈپوائنٹ اور مکمل لوڈ شدہ ماڈل آئی ڈیز ترتیب دیں۔
4. `npm run compile` چلائیں، پھر **F5** دبائیں۔ Extension Development Host میں Copilot Chat کھولیں اور اوپر دی گئی تین کمانڈز آزمانے کی کوشش کریں۔

[نمونہ README](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) مکمل ترتیب اور تصدیقی مراحل پر مشتمل ہے۔ ڈیبگر نظر انداز شدہ `.env` پڑھتا ہے؛ خفیہ معلومات اب VS Code کی ترتیبات میں نہیں رہتیں۔

## کلائنٹ کو سمجھیں

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) واحد پرووائیڈر فیکٹری ہے۔ یہ OpenAI SDK اور کلاؤڈ انفرنس کے لیے ریفریشنگ ٹوکن پرووائیڈر کے ساتھ `DefaultAzureCredential` استعمال کرتا ہے۔ لوکل انفرنس میں لوپ بیک OpenAI-موافق اینڈپوائنٹ استعمال ہوتا ہے اور کلاؤڈ اسناد نہیں۔ فیکٹری گمشدہ ترتیبات کو مسترد کرتی ہے اور کبھی خاموشی سے پرووائیڈرز کے درمیان واپس نہیں جاتی۔

کلاؤڈ کا v1 اینڈ پوائنٹ `/openai/v1/` پر ختم ہوتا ہے۔ تاریخ والا `api-version` پیرامیٹر درکار نہیں۔ [منتقلی کی سرکاری گائیڈ](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) اور [v1 توثیق کا حوالہ](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) دیکھیں۔

متعلقہ Python مظاہرے آزمائیں:

- [پرامپٹ سے کوڈ تیار کریں](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb)۔
- [چارٹ تصویر سے کوڈ تیار کریں](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb)۔

## اسکرین شاٹس اور حوالہ جات

پرانے پرووائیڈر کے اسکرین شاٹس اب ترتیب کو ظاہر نہیں کرتے اور یہاں دکھائے نہیں گئے ہیں۔

[اسکرین شاٹ درکار ہے: Foundry ڈیپلائمنٹ اینڈپوائنٹ اور Entra تصدیق شدہ ایکسٹینشن کی ترتیب۔]

[اسکرین شاٹ درکار ہے: @phicoding /help اور /gen Extension Development Host میں۔]

[اسکرین شاٹ درکار ہے: @phicoding /image وژن کی صلاحیت والے Foundry Local ماڈل کے ساتھ۔]

- [Foundry Local CLI حوالہ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)۔
- [VS Code ایکسٹینشن بنائیں](https://code.visualstudio.com/api/get-started/your-first-extension)۔
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat)۔


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->