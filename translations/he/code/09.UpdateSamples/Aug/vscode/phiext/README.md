# עוזר תכנות של Phi עבור Visual Studio Code

צרו משתתף Copilot Chat שיוצר קוד מטקסט או מתמונת תרשים. Microsoft Foundry Models הוא ספק ברירת המחדל; Microsoft Foundry Local הוא הספק האופציונלי שפועל במכשיר.

דוגמה זו השתמשה בעבר ב-GitHub Models, שהשירות שלו הופסק ביולי 2026.

## דרישות מוקדמות

התקינו את Node.js 22 LTS, את npm ואת Visual Studio Code בגרסה 1.102 ואילך, עם גישה ל-GitHub Copilot Chat. ערכות ה-SDK המקובעות לגרסאות מסוימות דורשות את Node.js 22, גם בסביבת האירוח של ההרחבה. הפקודה `/help` משתמשת במודל של Copilot; הפקודות `/gen` ו-`/image` משתמשות בספק Foundry שבחרתם.

להסקה בענן נדרשים מינוי Azure, משאב ופרויקט ב-Foundry, פריסות תואמות של מודלי טקסט וראייה, Azure CLI והרשאת **Cognitive Services OpenAI User** במשאב. פעלו לפי [מדריך ההגדרה המשותף של Foundry](../../../../README-foundry.md) לקבלת הוראות לפריסה, ל-RBAC, לאימות באמצעות Entra ID, למיפוי מודלים, להתקנה מקומית, לחומרה ול-Codespaces.

## הגדרה והרצה

1. במסוף, פתחו את התיקייה הזו מתוך עותק המאגר שלכם:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. ערכו את `.env` וציינו את נקודת הקצה של המשאב ואת שמות הפריסות. השאירו את `MODEL_PROVIDER=foundry` ואת `FOUNDRY_AUTH=entra`. היכנסו באמצעות `az login` בסביבה זו. מנפה הבאגים קורא את `.env`; מפתחות אינם נשמרים בהגדרות VS Code. נקודת הקצה v1 אינה דורשת הגדרת גרסת API הכוללת תאריך.
3. פתחו את התיקייה הזו ב-VS Code. הריצו את `npm run compile` ולאחר מכן הקישו על **F5** כדי להפעיל את Extension Development Host.
4. בחלון החדש, פתחו את Copilot Chat ונסו את `@phicoding /help`, את `@phicoding /gen Write a Python sorting function` ואת `@phicoding /image https://YOUR-HOST/chart.png`. השתמשו בכתובת URL נגישה של קובץ PNG או JPG שמכיל נתונים לדוגמה שאינם רגישים.

לאימות באמצעות מפתח, רק כאשר הוא נדרש, הגדירו במפורש את `FOUNDRY_AUTH=api-key` ואת `FOUNDRY_API_KEY` בתוך `.env` המוחרג ממעקב. לעולם אל תבצעו commit לקובץ.

## שימוש ב-Foundry Local

התקינו את ה-CLI ובדקו את הקטלוג כמתואר ב[מדריך ההגדרה המקומית](../../../../README-foundry.md#set-up-local-inference). הריצו את `foundry server start`, את `foundry model load phi-4-mini`, את `foundry server status` ואת `foundry model list --loaded --verbose`. עדכנו את `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

החליפו את `PORT` ואת מזהה המודל בערכים מפלט ה-CLI, ואז הפעילו מחדש את Extension Development Host. המודל Phi-4-mini תומך בטקסט בלבד. עבור `/image`, טענו מודל שפלט `foundry model info` שלו מאשר תמיכה בראייה, לדוגמה `qwen3.5-9b` אם הוא זמין, והגדירו את `FOUNDRY_LOCAL_VISION_MODEL` למזהה המלא של המודל שנטען. ללא הגדרה זו, הפקודה מדווחת על תצורה חסרה במקום לשלוח תמונות למודל טקסט או לענן.

## בדיקת הדוגמה

```powershell
npm run test:unit
npm run lint
npm run package
```

בדיקות היחידה בודקות את ה-factory ואת כל שלושת מטפלי הפקודות באמצעות נקודת קצה מקומית מדומה של HTTP ו-API מדומה של VS Code. הן אינן מעידות על הסקה בפועל של מודל או על הפעלה אמיתית של Copilot. הריצו ידנית את שלוש הפקודות שלעיל מול הפריסות והמודלים המקומיים שלכם כדי לבדוק את הפלט שנוצר. הפקודות `/gen` ו-`/image` מחזירות קוד; הן אינן מריצות את הפונקציות שנוצרו.

[נדרש צילום מסך: תצורת Foundry עם אימות Entra והפלט של /gen.]

[נדרש צילום מסך: תצורת מודל הראייה של Foundry Local והפלט של /image.]

## מימוש ומקורות עזר

ב-[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) נשמרות הפקודות וההנחיות. הקובץ [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) מרכז את בחירת הספק, פרטי האימות ושמות המודלים. הגדרות האסימונים הישנות הוסרו.

ראו את [מדריך ההעברה ל-OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), את [מדריך העזר לאימות ב-v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), את [מדריך העזר ל-CLI של Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) ואת [ממשק ה-Chat API של VS Code](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**: התרגום הוכן בסיוע בינה מלאכותית. במקרה של הבדל, יש להסתמך על המקור באנגלית.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->