# یک عامل گفتگوی Visual Studio Code Copilot با Phi و Microsoft Foundry ایجاد کنید

گفتگوی Copilot را با `@phicoding`، یک شرکت‌کننده که از یک درخواست زبان طبیعی یا تصویر نمودار کد تولید می‌کند، گسترش دهید. از مدل‌های Microsoft Foundry برای استنتاج ابری یا Microsoft Foundry Local برای استنتاج روی دستگاه استفاده کنید.

این نمونه قبلاً از مدل‌های GitHub استفاده می‌کرد که در ژوئیه ۲۰۲۶ بازنشسته شد.

## دستورات را بررسی کنید

| دستور | رفتار |
|---|---|
| `@phicoding /help` | دستیار را از طریق API مدل زبان Copilot در VS Code معرفی می‌کند. نیاز به دسترسی به Copilot دارد. |
| `@phicoding /gen <prompt>` | با استفاده از مدل متن پیکربندی شده کد تولید می‌کند. |
| `@phicoding /image <url>` | کد بازتولید نمودار را با استفاده از مدل دارای قابلیت بینایی و یک URL PNG یا JPG تولید می‌کند. |

ثبت شرکت‌کننده، درخواست‌ها و پارامترهای تولید در [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) باقی می‌ماند. این دستورات متن تولید شده را بازمی‌گردانند، نه فراخوانی ابزار قابل اجرا. قبل از اجرای کد تولید شده آن را بررسی کنید.

## مدل‌ها را راه‌اندازی کنید

مطابق با [راه‌اندازی Foundry و نگاشت مدل‌ها](../../../../code/README-foundry.md) عمل کنید. پیش‌نیازهای ابری عبارت‌اند از اشتراک Azure، یک منبع و پروژه Foundry، استقرار مدل‌های متن و تصویر سازگار و دسترسی **Cognitive Services OpenAI User** روی منبع برای نقطه انتهایی OpenAI v1. با `az login` وارد شوید. Entra ID پیش‌فرض است؛ کلید API گزینه جایگزین صریح است.

مدل قبلی `Phi-3.5-mini-instruct` به استقرار متنی مانند `Phi-4-mini-instruct` نگاشت می‌شود. مدل قبلی `Phi-3.5-vision-instruct` به استقراری با قابلیت تصویر مانند `Phi-4-multimodal-instruct` نگاشت می‌شود. دسترسی منطقه‌ای و پشتیبانی نقطه انتهایی v1 برای استقرار انتخابی خود را بررسی کنید؛ مقدار پیکربندی‌شده نام استقرار شما است، نه شناسه مدل با پیش‌وند ارائه‌دهنده.

برای استفاده محلی، Foundry Local را نصب کرده و کاتالوگ آن را بررسی کنید. با `foundry model load phi-4-mini` برای متن شروع کنید. برای تصاویر، مدل‌هایی را انتخاب کنید که به صراحت از پشتیبانی بینایی تبلیغ می‌کنند، مانند `qwen3.5-9b` در صورت موجود بودن. نیازمندی‌های سخت‌افزاری و دانلود در راه‌اندازی مشترک شرح داده شده‌اند؛ مدل فقط متنی را به جای `/image` جایگزین نکنید.

## اکستنشن را اجرا کنید

1. این مخزن را کلون کنید و [پوشه اکستنشن](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) را در Visual Studio Code باز کنید.
2. Node.js نسخه ۲۲ LTS و npm را نصب کنید. در پوشه اکستنشن، `npm ci` را اجرا کنید.
3. `.env.sample` را به `.env` کپی کنید. `FOUNDRY_ENDPOINT`، `FOUNDRY_MODEL_DEPLOYMENT` و `FOUNDRY_VISION_DEPLOYMENT` را تنظیم کنید یا `MODEL_PROVIDER=foundry-local` را انتخاب کرده و نقطه انتهایی محلی و شناسه‌های مدل بارگذاری کامل شده را پیکربندی نمایید.
4. `npm run compile` را اجرا کنید، سپس **F5** را فشار دهید. در Extension Development Host، Copilot Chat را باز کرده و سه دستور بالا را امتحان کنید.

[README نمونه](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) شامل مراحل کامل پیکربندی و اعتبارسنجی است. دیباگر فایل `.env` نادیده گرفته شده را می‌خواند؛ اسرار دیگر در تنظیمات VS Code قرار ندارند.

## مشتری را درک کنید

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) تنها کارخانه ارائه‌دهنده است. از OpenAI SDK و `DefaultAzureCredential` با یک ارائه‌دهنده توکن تازه‌کننده برای استنتاج ابری استفاده می‌کند. استنتاج محلی از نقطه انتهایی سازگار با OpenAI لوپ‌بک و بدون اعتبارسنجی ابری بهره می‌گیرد. کارخانه تنظیمات گمشده را رد می‌کند و هرگز به‌صورت خاموش بین ارائه‌دهندگان جابجا نمی‌شود.

نقطه انتهایی ابری v1 با `/openai/v1/` خاتمه می‌یابد؛ پارامتر معیوب `api-version` لازم نیست. به [راهنمای رسمی مهاجرت](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) و [مرجع احراز هویت v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) مراجعه کنید.

نمونه‌های مرتبط پایتون را امتحان کنید:

- [تولید کد از درخواست متنی](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [تولید کد از تصویر نمودار](../../../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## تصاویر و مراجع

تصاویر ارائه‌دهنده قدیمی دیگر راه‌اندازی را توصیف نمی‌کنند و اینجا نمایش داده نمی‌شوند.

[نیاز به تصویر: نقطه انتهایی استقرار Foundry و پیکربندی اکستنشن مجاز شده با احراز هویت Entra.]

[نیاز به تصویر: @phicoding /help و /gen در Extension Development Host.]

[نیاز به تصویر: @phicoding /image با استفاده از مدل Foundry Local دارای پشتیبانی بینایی.]

- [مرجع CLI موجود محلی Foundry](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [ایجاد افزونه VS Code](https://code.visualstudio.com/api/get-started/your-first-extension).
- [API گفتگوی VS Code](https://code.visualstudio.com/api/extension-guides/chat).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->