## דגמי GitHub (פרישה) - התחלה מהירה עם OpenAI SDK של Phi

> [!IMPORTANT]
> **דגמי GitHub הוסרו ב-30 ביולי 2026** ([יומן השינויים של GitHub](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)). המגרש, קטלוג המודלים ו-API ההסקה אינם זמינים עוד, ולכן נקודות הקצה הישנות `https://models.inference.ai.azure.com` ו-`https://models.github.ai/inference` אינן פועלות יותר. קיט הפיתוח הבטא של Azure AI Inference (`azure-ai-inference`) שגרסאות מוקדמות יותר של דף זה השתמשו בו גם הוא [הוסרה ב-26 באוגוסט 2026](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> הדוגמאות למטה משתמשות כעת ב-[OpenAI SDK](https://github.com/openai/openai-python) מול נקודת קצה התואמת ל-OpenAI. ניתן להשתמש באחד מאלה:
> - **Microsoft Foundry** (ענן, דורש מנוי Azure): לפרוס מודל Phi ולהשתמש ב-`https://<resource>.openai.azure.com/openai/v1/`. ראו [התחלה עם Microsoft Foundry](./AzureAIFoundry_QuickStart.md) ו-[הסבה מ-Azure AI Inference SDK ל-OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
> - **Foundry Local** (ריצה במכשיר שלך, ללא צורך במנוי Azure): ראו [Phi ב-Foundry Local](../01.Introduction/02/07.FoundryLocal.md).

## התקנה

הדוגמאות קוראות לשלושה משתני סביבה:

| משתנה | Microsoft Foundry | Foundry Local |
| --- | --- | --- |
| `OPENAI_BASE_URL` | `https://<resource>.openai.azure.com/openai/v1/` | `http://localhost:<port>/v1` (קבל את הפורט מ-`foundry server status`) |
| `OPENAI_API_KEY` | מפתח ה-API של המשאב שלך ב-Foundry | כל ערך לא ריק, לדוגמה `none` |
| `MODEL` | שם הפריסה שלך, לדוגמה פריסת `Phi-4-mini-instruct` | המזהה של המודל שמוצג על ידי `foundry model list --loaded --verbose`, לאחר שהפעלת מודל כמו `foundry run phi-4-mini` |

אם אתה משתמש ב-bash:
```
export OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
export OPENAI_API_KEY="<your-api-key>"
export MODEL="<your-phi-deployment-name>"
```
אם אתה נמצא ב-powershell:

```
$Env:OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
$Env:OPENAI_API_KEY="<your-api-key>"
$Env:MODEL="<your-phi-deployment-name>"
```

אם אתה משתמש ב-windows command prompt:

```
set OPENAI_BASE_URL=https://<resource>.openai.azure.com/openai/v1/
set OPENAI_API_KEY=<your-api-key>
set MODEL=<your-phi-deployment-name>
```

לשימוש ב-Microsoft Entra ID במקום מפתח API עם Microsoft Foundry, ראה את [מדריך ההסבה](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).

## דוגמת Python

### התקן תלותים
התקן את OpenAI SDK באמצעות pip:

```
pip install openai
```
### הרץ דוגמת קוד בסיסית

דוגמה זו ממחישה קריאה בסיסית ל-API של השלמת שיחה. הקריאה היא סינכרונית.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

response = client.chat.completions.create(
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is the capital of France?"},
    ],
    model=os.environ["MODEL"],
    temperature=1.,
    max_tokens=1000,
    top_p=1.
)

print(response.choices[0].message.content)
```

### הרץ שיחה מרובת סבבים

דוגמה זו ממחישה שיחה מרובת סבבים באמצעות API ההשלמה לשיחה. כאשר משתמשים במודל לאפליקציית שיחה, תצטרך לנהל את היסטוריית השיחה ולשלוח למודל את ההודעות האחרונות.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

messages = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What is the capital of France?"},
    {"role": "assistant", "content": "The capital of France is Paris."},
    {"role": "user", "content": "What about Spain?"},
]

response = client.chat.completions.create(messages=messages, model=os.environ["MODEL"])

print(response.choices[0].message.content)
```

### סטרימינג של הפלט

לחוויית משתמש טובה יותר, תרצה לזרם את תגובת המודל כך שהטוקן הראשון יופיע מוקדם ותמנע המתנה לתגובות ארוכות.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url=os.environ["OPENAI_BASE_URL"],
    api_key=os.environ["OPENAI_API_KEY"],
)

response = client.chat.completions.create(
    stream=True,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Give me 5 good reasons why I should exercise every day."},
    ],
    model=os.environ["MODEL"],
)

for update in response:
    if update.choices:
        print(update.choices[0].delta.content or "", end="")

client.close()
```
## JavaScript 

### התקן תלותים

התקן Node.js, פתח מסוף בתיקייתך והריץ:

```
npm install openai
```

עבור כל קטעי הקוד למטה, העתיק את התוכן לקובץ sample.mjs והריץ עם node sample.mjs.

### הרץ דוגמת קוד בסיסית

דוגמה זו ממחישה קריאה בסיסית ל-API של השלמת שיחה.

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env["OPENAI_BASE_URL"],
  apiKey: process.env["OPENAI_API_KEY"],
});

const response = await client.chat.completions.create({
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "What is the capital of France?" }
  ],
  model: process.env["MODEL"],
  temperature: 1.,
  max_tokens: 1000,
  top_p: 1.
});

console.log(response.choices[0].message.content);
```

### הרץ שיחה מרובת סבבים

דוגמה זו ממחישה שיחה מרובת סבבים עם API השלמת שיחה. כאשר משתמשים במודל לאפליקציית שיחה, תצטרך לנהל את היסטוריית השיחה ולשלוח למודל את ההודעות האחרונות.

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env["OPENAI_BASE_URL"],
  apiKey: process.env["OPENAI_API_KEY"],
});

const response = await client.chat.completions.create({
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "What is the capital of France?" },
    { role: "assistant", content: "The capital of France is Paris." },
    { role: "user", content: "What about Spain?" },
  ],
  model: process.env["MODEL"],
});

for (const choice of response.choices) {
  console.log(choice.message.content);
}
```

### סטרימינג של הפלט
לחוויית משתמש טובה יותר, תרצה לזרם את תגובת המודל כך שהטוקן הראשון יופיע מוקדם ותמנע המתנה לתגובות ארוכות.

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: process.env["OPENAI_BASE_URL"],
  apiKey: process.env["OPENAI_API_KEY"],
});

const stream = await client.chat.completions.create({
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Give me 5 good reasons why I should exercise every day." },
  ],
  model: process.env["MODEL"],
  stream: true
});

for await (const chunk of stream) {
  process.stdout.write(chunk.choices[0]?.delta?.content ?? "");
}
```

## REST 

### הרץ דוגמת קוד בסיסית

הדבק את הבא ב-shell bash. Microsoft Foundry קורא את המפתח מהכותרת `api-key`; Foundry Local מתעלם ממנה.

```
curl -X POST "${OPENAI_BASE_URL%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "api-key: $OPENAI_API_KEY" \
    -d '{
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "What is the capital of France?"
            }
        ],
        "model": "'"$MODEL"'"
    }'
```
### הרץ שיחה מרובת סבבים

קרא ל-API השלמת השיחה ושלח את היסטוריית השיחה:

```
curl -X POST "${OPENAI_BASE_URL%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "api-key: $OPENAI_API_KEY" \
    -d '{
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "What is the capital of France?"
            },
            {
                "role": "assistant",
                "content": "The capital of France is Paris."
            },
            {
                "role": "user",
                "content": "What about Spain?"
            }
        ],
        "model": "'"$MODEL"'"
    }'
```
### סטרימינג של הפלט

זהו דוגמה לקריאה לנקודת הקצה וזרימת תגובה.

```
curl -X POST "${OPENAI_BASE_URL%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "api-key: $OPENAI_API_KEY" \
    -d '{
        "messages": [
            {
                "role": "system",
                "content": "You are a helpful assistant."
            },
            {
                "role": "user",
                "content": "Give me 5 good reasons why I should exercise every day."
            }
        ],
        "stream": true,
        "model": "'"$MODEL"'"
    }'
```

### גילויים

זכור שכאשר אתה מקיים אינטראקציה עם מודל, אתה מתנסה בבינה מלאכותית, ולכן שגיאות בתוכן אפשריות.

אם אתה משתמש ב-Microsoft Foundry, הגדר את מסנני התוכן של הפריסה שלך בהתאם לדרישותיך.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->