# Visual Studio Code کے لیے Phi کوڈنگ اسسٹنٹ

ایک Copilot Chat شرکاء بنائیں جو متن یا چارٹ تصویر سے کوڈ جنریٹ کرے۔ Microsoft Foundry Models ڈیفالٹ فراہم کنندہ ہے؛ Microsoft Foundry Local اختیاری آن ڈیوائس فراہم کنندہ ہے۔

یہ نمونہ پہلے GitHub Models استعمال کرتا تھا، جسے جولائی 2026 میں ریٹائر کر دیا گیا تھا۔

## متطلبات پیشگی

Node.js 22 LTS، npm اور Visual Studio Code 1.102 یا اس کے بعد کے ورژن کو GitHub Copilot Chat رسائی کے ساتھ انسٹال کریں۔ مخصوص SDKs Node.js 22 کی ضرورت رکھتے ہیں، بشمول ایکسٹینشن ہوسٹ میں۔ `/help` کمانڈ Copilot ماڈل استعمال کرتی ہے؛ `/gen` اور `/image` کمانڈز آپ کے منتخب کردہ Foundry فراہم کنندہ استعمال کرتے ہیں۔

کلاؤڈ انفرینس کے لیے، آپ کو Azure سبسکرپشن، ایک Foundry ریسورس اور پروجیکٹ، مطابقت پذیر متن اور وژن ماڈل ڈپلوائمنٹس، Azure CLI، اور ریسورس پر **Cognitive Services OpenAI User** رسائی کی ضرورت ہے۔ ڈپلوائمنٹ، RBAC، Entra ID توثیق، ماڈل میپنگز، لوکل انسٹالیشن، ہارڈویئر اور Codespaces ہدایات کے لیے [مشترکہ Foundry سیٹ اپ](../../../../README-foundry.md) پر عمل کریں۔

## تشکیل اور چلائیں

1. ایک ٹرمینل میں، اپنی چیک آؤٹ سے یہ فولڈر کھولیں:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. اپنے ریسورس اینڈ پوائنٹ اور ڈپلوائمنٹ ناموں کے ساتھ `.env` کو ایڈٹ کریں۔ `MODEL_PROVIDER=foundry` اور `FOUNDRY_AUTH=entra` کو برقرار رکھیں۔ اس ماحول میں `az login` سے سائن ان کریں۔ ڈیبگر `.env` پڑھتا ہے؛ کنجیاں VS Code سیٹنگز میں محفوظ نہیں کی جاتیں۔ v1 اینڈ پوائنٹ کے لیے تاریخ شدہ API-version سیٹنگ کی ضرورت نہیں ہے۔
3. اس فولڈر کو VS Code میں کھولیں۔ `npm run compile` چلائیں، پھر **F5** دبا کر Extension Development Host لانچ کریں۔
4. نئی ونڈو میں، Copilot Chat کھولیں اور `@phicoding /help`، `@phicoding /gen Write a Python sorting function`، اور `@phicoding /image https://YOUR-HOST/chart.png` آزما کر دیکھیں۔ غیر حساس نمونہ ڈیٹا رکھنے والے قابل پہنچ PNG یا JPG URL استعمال کریں۔

صرف جب ضروری ہو تو کلید کی توثیق کے لیے، اپنی نظرانداز کردہ `.env` میں واضح طور پر `FOUNDRY_AUTH=api-key` اور `FOUNDRY_API_KEY` سیٹ کریں۔ فائل کو کبھی بھی کمیٹ نہ کریں۔

## Foundry Local استعمال کریں

CLI انسٹال کریں اور [لوکل سیٹ اپ](../../../../README-foundry.md#مقامی-انفرنس-سیٹ-اپ-کریں) میں بیان کردہ کیٹلاگ کا معائنہ کریں۔ `foundry server start`، `foundry model load phi-4-mini`، `foundry server status`، اور `foundry model list --loaded --verbose` چلائیں۔ `.env` کو اپ ڈیٹ کریں:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

CLI آؤٹ پٹ کے ساتھ `PORT` اور ماڈل ID بدلیں، پھر Extension Development Host کو دوبارہ شروع کریں۔ Phi-4-mini صرف متن ہے۔ `/image` کے لیے، ایسا ماڈل لوڈ کریں جس کا `foundry model info` آؤٹ پٹ وژن سپورٹ کی تصدیق کرے، مثلاً `qwen3.5-9b` جہاں دستیاب ہو، اور `FOUNDRY_LOCAL_VISION_MODEL` کو اس کے مکمل لوڈ شدہ ID پر سیٹ کریں۔ اس کے بغیر کمانڈ ایک گمشدہ کنفیگریشن رپورٹ کرے گی بجائے اس کے کہ تصاویر کو ٹیکسٹ ماڈل یا کلاؤڈ کو بھیجے۔

## نمونہ چیک کریں

```powershell
npm run test:unit
npm run lint
npm run package
```

یونٹ ٹیسٹس فیکٹری اور تینوں کمانڈ ہینڈلرز کو مقامی HTTP اینڈ پوائنٹ اور VS Code API کے ماک کے ساتھ جانچتی ہیں۔ یہ حقیقی ماڈل انفرننس یا حقیقی Copilot سیشن کا ثبوت نہیں ہیں۔ اپنا تیار کردہ آؤٹ پٹ چیک کرنے کے لیے اوپر دی گئی تینوں کمانڈز کو دستی طور پر اپنے ڈپلوائمنٹس اور لوکل ماڈلز پر چلائیں۔ `/gen` اور `/image` کوڈ واپس کرتے ہیں؛ وہ جنریٹ شدہ فنکشنز کو عمل نہیں کرتے۔

[سکرین شاٹ مطلوب: Entra توثیق شدہ Foundry کنفیگریشن اور /gen آؤٹ پٹ۔]

[سکرین شاٹ مطلوب: Foundry Local وژن ماڈل کنفیگریشن اور /image آؤٹ پٹ۔]

## نفاذ اور حوالے

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) کمانڈز اور پرامپٹس کو برقرار رکھتا ہے۔ [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) فراہم کنندہ کے انتخاب، اسناد اور ماڈل ناموں کو مرکزی کرتا ہے۔ پرانے ٹوکن سیٹنگز ہٹا دی گئی ہیں۔

دیکھیں [OpenAI SDK مائیگریشن گائیڈ](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)، [v1 توثیق ریفرنس](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)، [Foundry لوکل CLI ریفرنس](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) اور [VS Code چیٹ API](https://code.visualstudio.com/api/extension-guides/chat)۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->