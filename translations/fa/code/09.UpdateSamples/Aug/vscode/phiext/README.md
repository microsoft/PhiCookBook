# دستیار برنامه‌نویسی فی برای Visual Studio Code

یک شرکت‌کننده Copilot Chat بسازید که کد را از متن یا تصویر نمودار تولید کند. Microsoft Foundry Models ارائه‌دهنده پیش‌فرض است؛ Microsoft Foundry Local ارائه‌دهنده اختیاری روی دستگاه است.

این نمونه قبلاً از GitHub Models استفاده می‌کرد که در ژوئیه ۲۰۲۶ بازنشسته شد.

## پیش‌نیازها

Node.js 22 LTS، npm و Visual Studio Code 1.102 یا نسخه‌های بعدی با دسترسی GitHub Copilot Chat را نصب کنید. SDK‌های پین‌شده نیازمند Node.js 22 هستند، از جمله در میزبان افزونه. فرمان `/help` از مدل Copilot استفاده می‌کند؛ فرمان‌های `/gen` و `/image` از ارائه‌دهنده Foundry انتخابی شما بهره می‌برند.

برای استنتاج ابری، به اشتراک Azure، منبع و پروژه Foundry، استقرار مدل‌های متن و بینایی سازگار، Azure CLI و دسترسی **Cognitive Services OpenAI User** روی منبع نیاز دارید. برای استقرار، RBAC، تایید هویت Entra ID، نگاشت مدل‌ها، نصب محلی، سخت‌افزار و دستورالعمل‌های Codespaces، راهنمای [راه‌اندازی مشترک Foundry](../../../../README-foundry.md) را دنبال کنید.

## پیکربندی و اجرا

1. در ترمینال، این پوشه را از نسخه برداری خود باز کنید:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. `.env` را با نقطه پایانی منبع و نام‌های استقرار خود ویرایش کنید. `MODEL_PROVIDER=foundry` و `FOUNDRY_AUTH=entra` را حفظ کنید. با `az login` در این محیط وارد شوید. دیباگر `.env` را می‌خواند؛ کلیدها در تنظیمات VS Code ذخیره نمی‌شوند. نقطه پایانی نسخه v1 به تنظیم نسخه API تاریخ‌دار نیاز ندارد.
3. این پوشه را در VS Code باز کنید. `npm run compile` را اجرا کنید، سپس برای راه‌اندازی Extension Development Host کلید **F5** را فشار دهید.
4. در پنجره جدید، Copilot Chat را باز کنید و `@phicoding /help`، `@phicoding /gen Write a Python sorting function` و `@phicoding /image https://YOUR-HOST/chart.png` را امتحان کنید. از URL قابل دسترسی PNG یا JPG حاوی داده نمونه غیرحساس استفاده کنید.

برای تأیید اعتبار کلید فقط در صورت نیاز، `FOUNDRY_AUTH=api-key` و `FOUNDRY_API_KEY` را به‌طور صریح در فایل `.env` نادیده گرفته شده تنظیم کنید. هرگز این فایل را تعهد ندهید.

## استفاده از Foundry Local

CLI را نصب کنید و کاتالوگ را طبق توضیح در [راه‌اندازی محلی](../../../../README-foundry.md#تنظیم-استنتاج-محلی) بررسی کنید. `foundry server start`، `foundry model load phi-4-mini`، `foundry server status` و `foundry model list --loaded --verbose` را اجرا کنید. `.env` را به‌روزرسانی کنید:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

`PORT` و شناسه مدل را با خروجی CLI جایگزین کرده و سپس Extension Development Host را مجدداً راه‌اندازی کنید. Phi-4-mini فقط متن است. برای `/image`، مدلی بارگذاری کنید که خروجی `foundry model info` آن پشتیبانی بینایی را تأیید کند، مانند `qwen3.5-9b` در صورت موجود بودن، و `FOUNDRY_LOCAL_VISION_MODEL` را به شناسه کامل بارگذاری شده آن تنظیم کنید. بدون این، فرمان به جای ارسال تصاویر به مدل متن یا ابر، پیکربندی ناقص گزارش می‌دهد.

## بررسی نمونه

```powershell
npm run test:unit
npm run lint
npm run package
```

تست‌های واحد، کارخانه و هر سه دسته فرمان را با نقطه پایان HTTP محلی و API شبیه‌سازی شده VS Code آزمایش می‌کنند. این‌ها شواهدی از استنتاج مدل واقعی یا جلسه واقعی Copilot نیستند. برای بررسی خروجی تولید شده، هر سه فرمان فوق را به صورت دستی روی استقرارها و مدل‌های محلی خود اجرا کنید. `/gen` و `/image` کد را بازمی‌گردانند؛ توابع تولید شده را اجرا نمی‌کنند.

[نیازمند عکس صفحه: پیکربندی Foundry با احراز هویت Entra و خروجی /gen.]

[نیازمند عکس صفحه: پیکربندی مدل بینایی Foundry Local و خروجی /image.]

## پیاده‌سازی و منابع

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) دستورات و درخواست‌ها را حفظ می‌کند. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) انتخاب ارائه‌دهنده، مدارک و نام مدل‌ها را متمرکز می‌کند. تنظیمات توکن قدیمی حذف شده‌اند.

به [راهنمای مهاجرت OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)، [مرجع احراز هویت v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)، [مرجع خط فرمان Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) و [مستندات VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat) مراجعه کنید.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->