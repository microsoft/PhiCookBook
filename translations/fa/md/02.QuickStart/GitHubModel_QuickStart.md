# آغاز سریع Phi با Microsoft Foundry و OpenAI SDK

درخواست‌های چت پایه، چندمرحله‌ای و استریمینگ را با مدل‌های Microsoft Foundry انجام دهید، یا از Microsoft Foundry Local روی دستگاه خود استفاده کنید.

این نمونه‌ها قبلاً از مدل‌های GitHub استفاده می‌کردند که در ژوئیه ۲۰۲۶ بازنشسته شد.

## راه‌اندازی ارائه‌دهنده

ابتدا [راه‌اندازی مشترک Foundry](../../code/README-foundry.md) را کامل کنید. این مورد نیازمندی‌های اشتراک Azure و پروژه، استقرارها، **Cognitive Services OpenAI User** RBAC، `az login`، نصب محلی و سخت‌افزار را پوشش می‌دهد. قبل از شروع نمونه‌ها، متغیرهای استقرار `MODEL_PROVIDER`، `FOUNDRY_ENDPOINT` و محیط فرایند را تنظیم کنید.

از نقطه پایانی منبع `/openai/v1/` برای استنتاج ابری استفاده کنید. این نسخه API بخشی از URL است؛ پارامتر پرس‌وجوی تاریخی `api-version` اضافه نکنید. برای استنتاج محلی، نقطه پایانی عمومی `/v1/` و شناسه کامل مدل بارگذاری‌شده را از CLI کپی کنید.

## پایتون

از ریشه مخزن، وابستگی‌های پین‌شده را نصب کنید و کمک‌رسان مشترک را قابل وارد کردن کنید:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

در bash، از `export PYTHONPATH="$PWD/code"` استفاده کنید. هر قطعه کد را به صورت `sample.py` ذخیره کرده و `python sample.py` را از این ترمینال اجرا کنید.

### درخواست پایه‌ای انجام دهید

```python
from foundry_client import create_model_client

client, model = create_model_client()
response = client.chat.completions.create(
    model=model,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the capital of France?"},
    ],
    temperature=1.0,
    max_tokens=1000,
    top_p=1.0,
)
print(response.choices[0].message.content)
client.close()
```

### ادامه یک مکالمه

```python
from foundry_client import create_model_client

client, model = create_model_client()
messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is the capital of France?"},
    {"role": "assistant", "content": "The capital of France is Paris."},
    {"role": "user", "content": "What about Spain?"},
]
response = client.chat.completions.create(model=model, messages=messages)
print(response.choices[0].message.content)
client.close()
```

### استریم پاسخ

```python
from foundry_client import create_model_client

client, model = create_model_client()
response = client.chat.completions.create(
    model=model,
    stream=True,
    messages=[{"role": "user", "content": "Give me 5 good reasons why I should exercise every day."}],
)
for update in response:
    if update.choices:
        print(update.choices[0].delta.content or "", end="")
client.close()
```

## جاوااسکریپت و تایپ‌اسکریپت

از [کارخانه کلاینت تایپ‌اسکریپت](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) تست‌شده برای انتخاب همان ارائه‌دهنده و احراز هویت استفاده کنید. در [پوشه افزونه](../../../../code/09.UpdateSamples/Aug/vscode/phiext/)، اجرا کنید:

```powershell
npm ci
npm run compile-tests
```

این مثال جاوااسکریپت را به عنوان `sample.cjs` در آن پوشه ذخیره کنید و `node sample.cjs` را از ترمینالی که متغیرهای محیطی را تنظیم کرده‌اید اجرا کنید:

```javascript
const { createModelClient } = require("./out/modelClient.js");

async function main() {
    const { client, model } = createModelClient();
    const messages = [
        { role: "system", content: "You are a helpful assistant." },
        { role: "user", content: "What is the capital of France?" },
    ];
    const response = await client.chat.completions.create({ model, messages });
    const answer = response.choices[0]?.message.content;
    if (!answer) {
        throw new Error("The model returned no answer.");
    }
    console.log(answer);

    messages.push({ role: "assistant", content: answer });
    messages.push({ role: "user", content: "What about Spain?" });
    const stream = await client.chat.completions.create({ model, messages, stream: true });
    for await (const chunk of stream) {
        process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
    }
}

main().catch(error => {
    console.error(error);
    process.exitCode = 1;
});
```

این کارخانه از بسته‌های پین‌شده `openai` و `@azure/identity` استفاده می‌کند. `.env` را به طور خودکار خارج از اشکال‌زدای VS Code بارگذاری نمی‌کند. برای اجرای کامل شرکت‌کننده Copilot Chat مستندات [افزونه](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) را ببینید.

## REST

برای استنتاج ابری به طور پیش‌فرض از توکن کوتاه‌مدت Entra استفاده کنید. در bash با نصب و ورود به Azure CLI:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

برای چت چندمرحله‌ای، پیام‌های کاربر و دستیار مکالمه را همانند نمونه پایتون ارسال کنید. برای استریم، `"stream": true` را به بدنه JSON اضافه کنید و از `curl --no-buffer` استفاده کنید.

برای حالت جایگزین کلید API صریح، هدر bearer را با `-H "api-key: $FOUNDRY_API_KEY"` جایگزین کنید. توکن‌ها را چاپ نکنید و ردیابی شل را فعال نکنید. برای استنتاج محلی، از `FOUNDRY_LOCAL_ENDPOINT` و `FOUNDRY_LOCAL_MODEL` استفاده کنید و کل هدر احراز هویت را حذف کنید.

## استفاده مسئولانه و منابع

خروجی مدل ممکن است نادرست باشد. محتوای تولیدشده را بازبینی کنید و فیلترهای محتوایی استقرار ابری را برای نیازهای خود پیکربندی کنید.

- [الگوهای کنونی مهاجرت OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [نقطه پایانی، نسخه‌بندی، دامنه توکن و RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [دستور توکن Azure CLI](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [دستورات Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->