# תחילת עבודה מהירה עם Phi, ‏Microsoft Foundry ו-OpenAI SDK

שלחו בקשות שיחה בסיסיות, מרובות תורות ובהזרמה באמצעות Microsoft Foundry Models, או השתמשו ב-Microsoft Foundry Local במכשיר שלכם.

דוגמאות אלה השתמשו בעבר ב-GitHub Models, שהשירות שלו הופסק ביולי 2026.

## הגדרת הספק

השלימו תחילה את [ההגדרה המשותפת של Foundry](../../code/README-foundry.md). המדריך כולל דרישות מוקדמות למינוי ולפרויקט ב-Azure, פריסות, RBAC של **Cognitive Services OpenAI User**, ‏`az login`, התקנה מקומית וחומרה. הגדירו את `MODEL_PROVIDER`, את `FOUNDRY_ENDPOINT` ואת משתני הפריסה בסביבת התהליך לפני הפעלת הדוגמאות.

השתמשו בנקודת הקצה `/openai/v1/` של המשאב להסקה בענן. גרסת API זו היא חלק מכתובת ה-URL; אל תוסיפו פרמטר שאילתה `api-version` הכולל תאריך. להסקה מקומית, העתיקו מה-CLI את נקודת הקצה הציבורית `/v1/` ואת המזהה המלא של המודל שנטען.

## Python

מתיקיית השורש של המאגר, התקינו את יחסי התלות המקובעים לגרסאות מסוימות והגדירו את פונקציית העזר המשותפת כך שניתן יהיה לייבא אותה:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

ב-bash, השתמשו ב-`export PYTHONPATH="$PWD/code"`. שמרו כל מקטע בשם `sample.py` והריצו את `python sample.py` מהמסוף הזה.

### שליחת בקשה בסיסית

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

### המשך שיחה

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

### הזרמת תגובה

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

## JavaScript ו-TypeScript

השתמשו ב[מפעל לקוחות TypeScript](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) שנבדק כדי לקבל את אותה בחירת ספק ואותו אימות. ב[תיקיית ההרחבה](../../../../code/09.UpdateSamples/Aug/vscode/phiext/), הריצו:

```powershell
npm ci
npm run compile-tests
```

שמרו את דוגמת JavaScript זו בשם `sample.cjs` בתיקייה זו והריצו את `node sample.cjs` מהמסוף שבו הגדרתם את משתני הסביבה:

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

ה-factory משתמש בחבילות `openai` ו-`@azure/identity` המקובעות לגרסאות מסוימות. הוא אינו טוען את `.env` באופן אוטומטי מחוץ למנפה הבאגים של VS Code. ראו את [קובץ ה-README של ההרחבה](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) כדי להריץ את משתתף Copilot Chat המלא.

## REST

להסקה בענן, השתמשו כברירת מחדל באסימון Entra קצר מועד. ב-bash, כאשר Azure CLI מותקן ואתם מחוברים:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

לשיחה מרובת תורות, שלחו את הודעות המשתמש והעוזר של השיחה כפי שמוצג בדוגמת Python. להזרמה, הוסיפו את `"stream": true` לגוף ה-JSON והשתמשו ב-`curl --no-buffer`.

לשימוש מפורש במפתח API כאפשרות חלופית, החליפו את כותרת ה-bearer ב-`-H "api-key: $FOUNDRY_API_KEY"`. אל תדפיסו אסימונים ואל תפעילו מעקב פקודות במעטפת. להסקה מקומית, השתמשו ב-`FOUNDRY_LOCAL_ENDPOINT` וב-`FOUNDRY_LOCAL_MODEL` והשמיטו לחלוטין את כותרת האימות.

## שימוש אחראי ומקורות עזר

פלט המודל עלול להיות שגוי. בדקו תוכן שנוצר והגדירו את מסנני התוכן של פריסת הענן בהתאם לדרישות שלכם.

- [דפוסי ההעברה הנוכחיים ל-OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [נקודת קצה, ניהול גרסאות, טווח האסימון ו-RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [פקודת האסימון של Azure CLI](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [פקודות Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->