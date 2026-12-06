# Microsoft Foundry کے ساتھ منتقل شدہ Phi نمونے چلائیں

یہ نمونے بذریعہ ڈیفالٹ Microsoft Foundry ماڈلز کے ساتھ OpenAI SDK استعمال کرتے ہیں، یا آپ کے آلے پر Microsoft Foundry Local۔ اس نمونہ مجموعہ نے پہلے GitHub ماڈلز استعمال کیے تھے، جو جولائی 2026 میں بند کر دیے گئے تھے۔

## کلاؤڈ انفرنس سیٹ اپ کریں

1. Azure سبسکرپشن استعمال کریں اور [Microsoft Foundry](https://ai.azure.com) میں ایک ریسورس اور پروجیکٹ بنائیں۔ چیٹ ماڈل تعینات کرنے کے لیے [Foundry ماڈلز تعینات کریں](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) کی پیروی کریں۔ وژن مثالوں کے لیے تصویر-قابل ماڈل بھی تعینات کریں۔
2. اپنے ریسورس ایڈمنسٹریٹر سے درخواست کریں کہ وہ آپ کی شناخت کو OpenAI v1 اینڈ پوائنٹ کے لیے **Cognitive Services OpenAI User** مہیا کرے، جیسا کہ [v1 ضروریات](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) میں بیان ہے۔ صرف پروجیکٹ تک رسائی ریسورس سطح کی انفرنس کے لیے کافی نہیں ہے۔
3. [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) انسٹال کریں اور `az login` سے سائن ان کریں۔ اپنی ریسورس رکھنے والی سبسکرپشن کا انتخاب کریں `az account set --subscription <subscription-id>` کے ذریعے۔
4. اپنی ریسورس کی تعیناتی کی تفصیلات سے OpenAI-مطابق اینڈ پوائنٹ کی کاپی کریں۔ پروجیکٹ URL یا پرانا انفرنس اینڈ پوائنٹ نہیں، `https://<resource>.openai.azure.com/openai/v1/` یا `https://<resource>.services.ai.azure.com/openai/v1/` استعمال کریں۔
5. وہ ٹرمینل جہاں آپ اپنا نوٹ بک سرور یا VS Code شروع کریں گے، درج ذیل متغیرات سیٹ کریں۔ جگہ دار کو اپنی ریسورس اور تعیناتی کے نام سے بدلیں۔

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

bash میں، وہی متغیرات کے لیے `export NAME="value"` استعمال کریں۔ ہیلپرز `DefaultAzureCredential` اور ٹوکن ریفریشر کے لیے `https://ai.azure.com/.default` استعمال کرتے ہیں۔ [v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) اپنے ورژن کو URL میں شامل کرتا ہے: کوئی پرانا `api-version` سوالیہ پیرا میٹر درکار نہیں۔

اگر ماحول کلید کا تقاضا کرتا ہے، تو واضح طور پر `FOUNDRY_AUTH=api-key` سیٹ کریں اور عمل کے ماحول یا راز اسٹور کے ذریعے `FOUNDRY_API_KEY` مہیا کریں۔ موجودہ کلید خود بخود Entra ID کو اوور رائیڈ نہیں کرتی۔ VS Code کی ترتیبات، نوٹ بکس، آؤٹ پٹ سیلز یا سورس کنٹرول میں کلید نہ رکھیں۔ [ماحول کے سانچے](../../../code/.env.sample) میں صرف جگہ دار ہیں؛ پائتھن خودکار طور پر `.env` فائلوں کو نہیں پڑھتا بلکہ عمل کے متغیرات کو پڑھتا ہے۔

## متوازی ماڈل منتخب کریں

تعیناتی کے نام آپ کے منتخب کردہ ہوتے ہیں، کیٹلاگ IDs نہیں۔ دستیابی اور تعیناتی کی اقسام خطے کے حساب سے مختلف ہوتی ہیں؛ ایک نمونہ چلانے سے پہلے تصدیق کریں کہ منتخب تعیناتی v1 چیٹ مکملات API فراہم کرتی ہے۔

| پچھلا ماڈل | کلاؤڈ تعیناتی جسے ترتیب دینا ہے | مقامی انتخاب |
|---|---|---|
| `Phi-3.5-mini-instruct` | `Phi-4-mini-instruct` کی تعیناتی، یا معاون متن چیٹ متبادل | `phi-4-mini` عرف |
| `Phi-3.5-vision-instruct` | `Phi-4-multimodal-instruct` کی تعیناتی، یا معاون تصویر ان پٹ متبادل | واضح طور پر ترتیب دیا گیا وژن ماڈل، جیسے اگر وژن سپورٹ کے ساتھ فہرست میں ہو تو `qwen3.5-9b` |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | متعلقہ منطق ماڈل کی تعیناتی | کیلٹلاگ منطق ماڈل؛ `phi-4-mini` صرف ایک ہدایت والا بنیادی ماڈل ہے، منطق کے متبادل کی حیثیت سے نہیں |

[Microsoft ماڈل کیلٹلاگ](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) میں Phi کی ان پٹ صلاحیتوں کی دستاویزات ہیں۔ صرف متن والے ماڈلز وژن ماڈلز کی جگہ نہیں لے سکتے۔ Copilot نمونہ میں فانکشن کالنگ ٹولز نہیں ہیں: `/gen` اور `/image` چیٹ کی درخواستیں بھیجتے ہیں، جبکہ `/help` اب بھی VS Code Copilot لینگویج ماڈل API استعمال کرتا ہے۔

> [!IMPORTANT]
> ورکشاپ کی فراہمی سے پہلے [ماڈل ریٹائرمنٹ شیڈول](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) کی جانچ کریں۔ جیسا کہ 4 دسمبر 2026 کو چیک کیا گیا، درج کردہ Phi-4 کلاؤڈ پیشکشیں 17 جنوری 2027 کو ریٹائر ہونے والی ہیں۔ یہ میپنگز موجودہ صلاحیتیں بیان کرتی ہیں، مستقل دستیابی نہیں۔ تجویز کردہ Managed Compute متبادل اس فیکٹری کے لیے ڈراپ-ان ریسورس-v1 اینڈ پوائنٹ نہیں ہے۔ دستیاب، مطابقت رکھنے والی کلاؤڈ تعیناتی منتخب کریں یا Foundry Local استعمال کریں، اور ورکشاپ سے پہلے ماڈل صلاحیتوں کی دوبارہ تصدیق کریں۔

## مقامی انفرنس سیٹ اپ کریں

[Foundry Local CLI حوالہ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) کی پیروی کریں۔ Windows پر `winget install Microsoft.FoundryLocal` کے ساتھ انسٹال کریں، پھر اپنا ٹرمینل دوبارہ کھولیں۔ macOS Apple Silicon پر `brew tap microsoft/foundrylocal` کے بعد `brew install foundrylocal` استعمال کریں۔

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

دوسری طرف، `foundry run phi-4-mini` ڈاؤن لوڈ کرتا ہے اور ایک انٹرایکٹو چیٹ شروع کرتا ہے۔ موجودہ CLI سرور انفرنس کے لیے `foundry model load` استعمال کرتا ہے؛ کوئی `foundry model run` کمانڈ نہیں ہے۔ عوامی API URL اور مکمل لوڈ شدہ ماڈل آئی ڈی، ورژن لاحقہ سمیت، کی کاپی کریں، نہ کہ عرف کو OpenAI SDK کو دیں۔

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

اینڈ پوائنٹ کو لوپ بیک HTTP ہونا چاہیے۔ مقامی درخواستیں فرضی SDK کلید استعمال کرتی ہیں اور کبھی بھی کلاؤڈ اسناد نہیں بھیجتیں یا خاموشی سے کلاؤڈ پر واپس نہیں جاتیں۔ مقامی ماڈل انفرنس کے لیے Azure سبسکرپشن ضروری نہیں۔

`/image` یا وژن نوٹ بک کے لیے پہلے `foundry model info qwen3.5-9b` کا معائنہ کریں۔ اگر کیلٹلاگ وژن سپورٹ رپورٹ کرتا ہے اور آپ کا ہارڈویئر اسے لوڈ کر سکتا ہے، تو `foundry model load qwen3.5-9b` چلائیں اور `FOUNDRY_LOCAL_VISION_MODEL` کو اس کی مکمل لوڈ شدہ آئی ڈی پر سیٹ کریں۔ اس متغیر کے بغیر، تصویر کی درخواستوں میں کنفگریشن کی خرابی ہوگی۔ صرف متن والا Phi ماڈل تصویر کی سمجھ کا متبادل نہیں ہے۔

### ہارڈویئر

ایک معاون Windows x64/Arm64 یا macOS Apple Silicon ڈیوائس استعمال کریں۔ ایک موافق CPU ورژن کو مخصوص GPU یا NPU کی ضرورت نہیں ہے؛ دیکھیں [Foundry Local کی ضروریات](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites)۔

اس ورکشاپ کے لیے، **16 GB سسٹم RAM** اور منتخب کردہ ماڈل اور رن ٹائم کے لیے کافی خالی ڈسک کی جگہ کا منصوبہ بنائیں۔ یہ ایک نمونہ سفارش ہے، مینوفیکچرر کی کم از کم تصدیق شدہ حد نہیں۔ معائنہ شدہ کیلٹلاگ میں ایک Phi-4-mini CPU ڈاؤن لوڈ تقریباً 4.8 GB اور ایک Qwen3.5-9B CUDA ڈاؤن لوڈ تقریباً 7 GB کا ذکر ہے۔ ایک چھوٹے متن والے دھواں آزمائش کے لیے، `qwen2.5-0.5b-instruct-generic-cpu:4` ورژن تقریباً 822 MB ہے اور GPU ڈرائیور منحصرات سے بچتا ہے؛ یہ Phi یا منطق کی معیار کا متبادل نہیں۔ ڈاؤن لوڈ کا سائز RAM یا VRAM کی چوٹی نہیں ہے: کانٹیکسٹ کی لمبائی، تصویر ان پٹ اور ایکزیکیوشن پرووائیڈر اضافی بار ہیں۔ سرکاری صفحات ہر ماڈل کے لیے یونیورسل کم از کم وضاحت نہیں کرتے؛ `foundry model info <alias>` کا معائنہ کریں اور ہدف ہارڈویئر پر بوجھ کی تصدیق کریں۔

Qwen3.5-9B CUDA ورژن جانچ کی مشین پر لوڈ ہوا لیکن انفرنس cuDNN Flash Attention کی خرابی کے ساتھ ناکام ہوئی۔ ایک چھوٹا، تقریباً 1 GB `qwen3.5-0.8b-generic-cpu:3` متبادل نے متن واپس دیا لیکن کہا کہ کوئی تصویر فراہم نہیں کی گئی، چاہے لائن میں تصویر کا ڈیٹا ہو یا توسیع کی تصویر-URL درخواست ہو۔ نصب شدہ Foundry Local رن ٹائم پر دونوں وژن راستے نہیں چلے۔ وژن واک تھرو کے لیے منظوری تک تصدیق شدہ تصویر-قابل کلاؤڈ تعیناتی استعمال کریں جب تک آپ کے ہدف رن ٹائم پر مقامی تصویر کی سمجھ کی تصدیق نہ ہو۔ کامیاب ماڈل لوڈ یا HTTP 200 جواب تصویر کی سمجھ کا ثبوت نہیں ہے۔

## پائتھن نوٹ بکس چلائیں

ذخیرہ-root سے، Python 3.12 یا بعد کا ورچوئل ماحول بنائیں، پھر مقررہ انفرنس انحصارات انسٹال کریں:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

macOS یا لینکس پر، `source .venv/bin/activate` کے ساتھ متحرک کریں۔ نوٹ بک سرور شروع کرنے سے پہلے فراہم کنندہ کے متغیرات سیٹ کریں۔ اس چیک آؤٹ سے نوٹ بک کھولیں اور اس ماحول کا کرنل منتخب کریں۔ ہر منتقل شدہ نوٹ بک اپنے موجودہ کام کرنے والے ڈائریکٹری سے [foundry_client.py](../../../code/foundry_client.py) تلاش کرتا ہے، جو چیک آؤٹ کے اندر ہونا چاہیے۔ سیلز کو ترتیب سے چلائیں۔ اضافی مقررہ پیکجز جہاں ضرورت ہو نوٹ بک کے سیٹ اپ سیل سے نصب ہوتے ہیں۔

خاص طور پر وژن ڈیموسٹریشن کے `exec` سیل کے لیے چلانے سے پہلے تیار کردہ کوڈ کا جائزہ لیں۔ یہ سینڈباکس نہیں ہے۔

ذخیرہ-root سے آف لائن فیکٹری اور RAG رجریشن چیکس چلانے کے لیے:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

یہ چیکس کلاؤڈ انفرنس اور تلاش کے لیے موازوں کا استعمال کرتے ہیں۔ یہ براہ راست تعیناتی یا انڈیکس واک تھرو کا متبادل نہیں ہیں۔

## Codespaces اور مسلسل انضمام

ذخیرہ devcontainer پائتھن فراہم کرتا ہے، تمام توسیع ترقی ٹولز نہیں۔ ٹائپ اسکرپٹ نمونہ کے لیے، پہلے ڈویلپمنٹ ماحول میں Node.js 22 LTS اور Azure CLI انسٹال کریں۔ Codespaces کے اندر `az login` سے سائن ان کریں، اور وہی غیر رازدار اینڈ پوائنٹ اور تعیناتی متغیرات ترتیب دیں۔ کلاؤڈ انفرنس Azure چارجز کا باعث ہے؛ Codespaces مفت ماڈل انفرنس فراہم نہیں کرتا۔

Foundry Local اس مشین پر چلتا ہے جہاں توسیع یا نوٹ بک کرنل ہو، آپ کے براؤزر کے کمپیوٹر پر نہیں۔ Codespace کے `localhost` کو اپنے لیپ ٹاپ پر چلنے والے ماڈل پر پوائنٹ نہ کریں۔ مقامی راستے کے لیے معاون لوکل OS استعمال کریں۔

کسی نمونہ ورک فلو کے لیے ماڈل سیکریٹ کی ضرورت نہیں ہوتی۔ غیر حاضر کلاؤڈ ٹیسٹ کے لیے، مناسب RBAC اور ماحول کی ترتیب کے ساتھ فیڈریٹڈ ورک لوڈ شناخت استعمال کریں؛ ذاتی رسائی ٹوکن متعارف نہ کروائیں۔ آف لائن ٹیسٹس کو اختیاری چارجبل لائیو ٹیسٹس سے الگ رکھیں۔

## سرکاری API حوالہ جات

| آئٹم | حوالہ چیک کیا گیا |
|---|---|
| OpenAI SDK منتقلی، پائتھن اور جاوا اسکرپٹ پیکیجز | [منتقلی رہنما](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| اینڈ پوائنٹ، ورژننگ، ٹوکن دائرہ کار اور RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Phi تعیناتی کے نام اور ریسورس-v1 استعمال | [Azure CLI یا Bicep کے ساتھ ماڈلز تعینات کریں](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| موجودہ کلاؤڈ پیشکش کا لائف سائیکل | [ماڈل ریٹائرمنٹ شیڈول](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`، `getBearerTokenProvider` اور جاوا اسکرپٹ کلائنٹ | [معاون زبانیں](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| `foundry` کی تنصیب، ماڈل لوڈنگ، IDs اور مقامی API | [CLI حوالہ](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| پائتھن کلائنٹ فیکٹری اور مرکوز چیکس | [عمل درآمد](../../../code/foundry_client.py)، [چیکس](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->