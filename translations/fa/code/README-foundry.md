# نمونه‌های مهاجرت‌شده فی را با Microsoft Foundry اجرا کنید

این نمونه‌ها به طور پیش‌فرض از SDK OpenAI با مدل‌های Microsoft Foundry یا Microsoft Foundry Local روی دستگاه شما استفاده می‌کنند. این مجموعه نمونه قبلاً از مدل‌های GitHub استفاده می‌کرد که در ژوئیه ۲۰۲۶ بازنشسته شدند.

## راه‌اندازی استنتاج ابری

1. یک اشتراک Azure داشته باشید و در [Microsoft Foundry](https://ai.azure.com) یک منبع و پروژه ایجاد کنید. برای استقرار مدل گفتگو، دستورالعمل [استقرار مدل‌های Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) را دنبال کنید. همچنین برای نمونه‌های بینایی، یک مدل توانمند به تصویر را هم مستقر کنید.
2. از مدیر منبع خود بخواهید تا هویت شما را برای نقطه پایانی OpenAI v1، مطابق توضیحات در [شرایط اولیه v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)، **Cognitive Services OpenAI User** کند. دسترسی فقط به پروژه برای استنتاج در سطح منبع کافی نیست.
3. [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) را نصب کرده و با `az login` وارد شوید. اشتراکی را انتخاب کنید که منبع شما در آن قرار دارد با `az account set --subscription <subscription-id>`.
4. نقطه پایانی سازگار با OpenAI منبع را از جزئیات استقرار آن کپی کنید. از `https://<resource>.openai.azure.com/openai/v1/` یا `https://<resource>.services.ai.azure.com/openai/v1/` استفاده کنید نه یک URL پروژه یا نقطه پایانی استنتاج قدیمی.
5. در ترمینالی که سرور دفترچه یادداشت یا VS Code را شروع می‌کند، متغیرهای زیر را تنظیم کنید. جایگزین‌های متغیرها را با نام‌های منبع و استقرار خود جایگزین کنید.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

در bash، برای این متغیرها از `export NAME="value"` استفاده کنید. کمک‌کننده‌ها از `DefaultAzureCredential` و یک ارائه‌دهنده توکن تازه‌کننده با `https://ai.azure.com/.default` بهره می‌برند. [API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) نسخه‌اش را در URL جاسازی می‌کند: پارامتر پرس‌وجوی تاریخی `api-version` لازم نیست.

اگر محیط شما به کلیدی نیاز دارد، `FOUNDRY_AUTH=api-key` را صریحاً تنظیم کنید و `FOUNDRY_API_KEY` را از طریق محیط فرآیند یا مخزن اسرار تامین کنید. کلید موجود به طور خودکار در Entra ID جایگزین نمی‌شود. کلیدها را در تنظیمات VS Code، دفترچه‌ها، سلول‌های خروجی یا کنترل منبع قرار ندهید. [قالب محیط](../../../code/.env.sample) فقط جایگزین دارد؛ پایتون به طور خودکار از فایل‌های `.env` متغیرهای فرآیند را نمی‌خواند.

## مدل معادل را انتخاب کنید

نام‌های استقرار نام‌هایی هستند که شما انتخاب می‌کنید، نه شناسه‌های کاتالوگ. نوع و در دسترس بودن استقرار بر اساس منطقه متفاوت است؛ قبل از اجرای نمونه مطمئن شوید استقرار انتخابی شما API تکمیل چت v1 را ارائه می‌دهد.

| مدل قبلی | استقرار ابری برای پیکربندی | انتخاب محلی |
|---|---|---|
| `Phi-3.5-mini-instruct` | استقرار `Phi-4-mini-instruct` یا معادل پشتیبانی شده گفتگو متنی | نام مستعار `phi-4-mini` |
| `Phi-3.5-vision-instruct` | استقرار `Phi-4-multimodal-instruct` یا معادل ورودی تصویر پشتیبانی شده | مدل بینایی صریح پیکربندی شده مانند `qwen3.5-9b` اگر با پشتیبانی بینایی فهرست شده باشد |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | استقرار مدل استدلال مربوطه | مدل استدلال کاتالوگ؛ `phi-4-mini` فقط یک پایه آموزشی است، نه جایگزین معادل استدلال |

[کاتالوگ مدل‌های مایکروسافت](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) قابلیت‌های ورودی فی را مستند کرده است. مدل‌های فقط متنی نمی‌توانند جایگزین مدل‌های بینایی باشند. نمونه Copilot ابزارهای فراخوانی عملکرد ندارد: `/gen` و `/image` درخواست‌های چت ارسال می‌کنند، در حالی که `/help` همچنان از API مدل زبان VS Code Copilot استفاده می‌کند.

> [!IMPORTANT]
> قبل از فراهم کردن کارگاه، [برنامه بازنشستگی مدل](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) را چک کنید. تا ۴ دسامبر ۲۰۲۶ بررسی شده است که پیشنهادات ابری Phi-4 فهرست شده قرار است در ۱۷ ژانویه ۲۰۲۷ بازنشسته شوند. این نگاشت‌ها قابلیت‌های فعلی را توصیف می‌کنند، نه در دسترس بودن نامحدود. جایگزین Managed Compute پیشنهاد شده یک نقطه پایانی منبع-v1 برای این کارخانه نیست. یک استقرار ابری سازگار و در دسترس انتخاب کنید یا از Foundry Local استفاده کرده و قبل از کارگاه قابلیت‌های مدل را دوباره بررسی کنید.

## تنظیم استنتاج محلی

مراجعه کنید به [مستندات CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). در ویندوز، با `winget install Microsoft.FoundryLocal` نصب کنید سپس ترمینال را دوباره باز کنید. در macOS Apple Silicon از `brew tap microsoft/foundrylocal` و سپس `brew install foundrylocal` استفاده کنید.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

یا، `foundry run phi-4-mini` دانلود کرده و یک چت تعاملی را آغاز می‌کند. CLI فعلی از `foundry model load` برای استنتاج سرور استفاده می‌کند؛ هیچ دستور `foundry model run` وجود ندارد. URL عمومی API و شناسه کامل مدل بارگذاری شده، از جمله پسوند نسخه را کپی کنید، نه نام مستعار را به SDK OpenAI بفرستید.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

نقطه پایانی باید HTTP لوپ‌بک باشد. درخواست‌های محلی از کلید SDK جعلی استفاده کرده و هرگز اطلاعات اعتبار ابری نمی‌فرستند یا به ندرت به ابر باز می‌گردند. برای استنتاج مدل محلی اشتراک Azure لازم نیست.

برای `/image` یا دفترچه بینایی، ابتدا `foundry model info qwen3.5-9b` را بررسی کنید. اگر کاتالوگ از پشتیبانی بینایی گزارش دهد و سخت‌افزار شما بتواند بارگذاری کند، `foundry model load qwen3.5-9b` را اجرا کنید و `FOUNDRY_LOCAL_VISION_MODEL` را به شناسه کامل بارگذاری شده آن تنظیم کنید. بدون این متغیر، درخواست‌های تصویر با خطای پیکربندی شکست می‌خورند. مدل فی فقط متنی جایگزین درک تصویر نیست.

### سخت‌افزار

از دستگاه ویندوز x64/Arm64 یا macOS Apple Silicon پشتیبانی شده استفاده کنید. نسخه سازگار CPU نیاز به GPU یا NPU اختصاصی ندارد؛ به [شرایط اولیه Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites) مراجعه کنید.

برای این کارگاه، برنامه‌ریزی کنید برای **۱۶ گیگابایت رم سیستم** و فضای دیسک کافی برای مدل و زمان اجرای انتخاب شده. این توصیه نمونه است، نه حداقل رسمی کارخانه. کاتالوگ بررسی شده دانلود حدود ۴.۸ گیگابایت Phi-4-mini CPU و حدود ۷ گیگابایت Qwen3.5-۹B CUDA را فهرست می‌کند. برای آزمایش دود کوچک فقط متن، متغیر `qwen2.5-0.5b-instruct-generic-cpu:4` حدود ۸۲۲ مگابایت است و وابستگی‌های GPU درایور را حذف می‌کند؛ این یک معادل Phi یا کیفیت استدلال نیست. اندازه دانلود معادل رم اوج یا VRAM نیست: طول متن، ورودی‌های تصویر و ارائه‌دهنده زمان اجرا سربار اضافه می‌کنند. صفحات رسمی حداقل عمومی برای هر مدل را مشخص نمی‌کنند؛ `foundry model info <alias>` را بررسی و بارگذاری روی سخت‌افزار هدف را تایید کنید.

متغیر Qwen3.5-9B CUDA روی دستگاه اعتبارسنجی بارگذاری شد ولی استنتاج با خطای cuDNN Flash Attention شکست خورد. جایگزین کوچکتر، حدود ۱ گیگابایت `qwen3.5-0.8b-generic-cpu:3` متن بازگرداند اما گفت تصویری ارسال نشده با داده تصویری خطی و درخواست آدرس URL تصویر افزونه. هیچ یک از مسیرهای بینایی روی زمان اجرای نصب‌شده Foundry Local موفق نبودند. برای راهنمای بینایی تا وقتی درک تصویر محلی را تایید نکردید، از استقرار ابری پشتیبانی شده استفاده کنید. بارگذاری موفق مدل یا پاسخ HTTP 200 نشانه درک تصویر نیست.

## دفترچه‌های پایتون را اجرا کنید

از ریشه مخزن، یک محیط مجازی پایتون 3.12 یا بالاتر بسازید، سپس وابستگی‌های نشان‌دار استنتاج را نصب کنید:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

در macOS یا لینوکس، با `source .venv/bin/activate` فعال کنید. متغیرهای ارائه‌دهنده را قبل از شروع سرور دفترچه تنظیم کنید. دفترچه را از این چک‌اوت باز کنید و کرنل محیط را انتخاب کنید. هر دفترچه مهاجرت‌شده [foundry_client.py](../../../code/foundry_client.py) را از دایرکتوری کاری جاری خود که باید داخل چک‌اوت باشد، پیدا می‌کند. سلول‌ها را به ترتیب اجرا کنید. بسته‌های نشان‌دار اضافی توسط سلول راه‌اندازی دفترچه در صورت نیاز نصب می‌شوند.

قبل از اجرای کد تولید شده بازبینی کنید، به ویژه سلول `exec` نمایش بینایی. این سلول در محیط مجازی اجرا نمی‌شود.

برای اجرای کارگاه آفلاین و بررسی‌های رگرسیون RAG از ریشه مخزن:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

این بررسی‌ها از تقلید برای استنتاج ابری و جستجو استفاده می‌کنند. جایگزین استقرار زنده یا راهنمای نمایه زنده نیستند.

## کداسپیس‌ها و ادغام مداوم

devcontainer مخزن پایتون را فراهم می‌کند، نه تمام ابزارهای توسعه افزونه. برای نمونه TypeScript، ابتدا Node.js 22 LTS و Azure CLI را در محیط توسعه نصب کنید. در Codespaces با `az login` وارد شوید و همان متغیرهای نقطه پایانی و استقرار غیرمحرمانه را تنظیم کنید. استنتاج ابری هزینه Azure ایجاد می‌کند؛ Codespaces استنتاج مدل رایگان ندارد.

Foundry Local روی ماشینی اجرا می‌شود که افزونه یا کرنل دفترچه را میزبان است، نه روی رایانه مرورگر شما. نقطه پایانی `localhost` کداسپیس را به مدل در لپ‌تاپ خود اشاره ندهید. مسیر دستگاه محلی از سیستم‌عامل محلی پشتیبانی شده استفاده کنید.

هیچ جریان کاری نمونه به راز مدل نیاز ندارد. برای آزمایش‌های ابری بدون نظارت، از هویت بار کاری فدرال با RBAC و پیکربندی محیط مناسب استفاده کنید؛ از توکن دسترسی شخصی استفاده نکنید. آزمایش‌های آفلاین را از آزمایش‌های زنده قابل صورتحساب جدا نگه دارید.

## مراجع رسمی API

| آیتم | مرجع بررسی شده |
|---|---|
| مهاجرت SDK OpenAI، بسته‌های پایتون و جاوااسکریپت | [راهنمای مهاجرت](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| نقطه پایانی، نسخه‌بندی، دامنه توکن و RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| نام‌های استقرار فی و مصرف منبع-v1 | [استقرار مدل‌ها با Azure CLI یا Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| چرخه عمر پیشنهاد فعلی ابری | [برنامه بازنشستگی مدل](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`، `getBearerTokenProvider` و کلاینت جاوااسکریپت | [زبان‌های پشتیبانی‌شده](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| نصب `foundry`، بارگذاری مدل، شناسه‌ها و API محلی | [مراجعه CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| کارخانه کلاینت پایتون و بررسی‌های متمرکز | [پیاده‌سازی](../../../code/foundry_client.py)، [تست‌ها](../../../code/test_foundry_client.py) |


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->