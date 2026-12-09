# הרצת דוגמאות Phi שהועברו ל-Microsoft Foundry

דוגמאות אלה משתמשות כברירת מחדל ב-OpenAI SDK עם Microsoft Foundry Models, או ב-Microsoft Foundry Local במכשיר שלכם. אוסף דוגמאות זה השתמש בעבר ב-GitHub Models, שהשירות שלו הופסק ביולי 2026.

## הגדרת הסקה בענן

1. השתמשו במינוי Azure וצרו משאב ופרויקט ב-[Microsoft Foundry](https://ai.azure.com). פעלו לפי [פריסת מודלי Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) כדי לפרוס מודל שיחה. פרסו גם מודל התומך בתמונות עבור דוגמאות הראייה.
2. בקשו ממנהל המשאב להעניק לזהות שלכם הרשאת **Cognitive Services OpenAI User** במשאב עבור נקודת הקצה OpenAI v1, כמתואר ב[דרישות המוקדמות של v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). גישה לפרויקט בלבד אינה מספיקה להסקה ברמת המשאב.
3. התקינו את [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) והיכנסו באמצעות `az login`. בחרו את המינוי שמכיל את המשאב שלכם באמצעות `az account set --subscription <subscription-id>`.
4. העתיקו את נקודת הקצה התואמת ל-OpenAI של המשאב מתוך פרטי הפריסה שלו. השתמשו ב-`https://<resource>.openai.azure.com/openai/v1/` או ב-`https://<resource>.services.ai.azure.com/openai/v1/`, ולא בכתובת URL של פרויקט או בנקודת קצה ישנה להסקה.
5. במסוף שממנו תפעילו את שרת המחברות או את VS Code, הגדירו את המשתנים הבאים. החליפו את מצייני המקום בשמות המשאב והפריסות שלכם.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

ב-bash, השתמשו ב-`export NAME="value"` עבור אותם משתנים. פונקציות העזר משתמשות ב-`DefaultAzureCredential` ובספק אסימונים מתחדש עם `https://ai.azure.com/.default`. גרסת [ממשק ה-API של v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) מוטמעת בכתובת ה-URL: אין צורך בפרמטר שאילתה `api-version` הכולל תאריך.

אם הסביבה שלכם דורשת מפתח, הגדירו במפורש את `FOUNDRY_AUTH=api-key` וספקו את `FOUNDRY_API_KEY` דרך סביבת התהליך או מאגר סודות. מפתח קיים לעולם אינו גובר אוטומטית על Entra ID. אל תשמרו מפתחות בהגדרות VS Code, במחברות, בתאי פלט או בבקרת מקור. [תבנית הסביבה](../../../code/.env.sample) מכילה מצייני מקום בלבד; Python קורא משתני תהליך ואינו קורא קובצי `.env` באופן אוטומטי.

## בחירת מודל מקביל

שמות פריסות הם שמות שאתם בוחרים, ולא מזהי קטלוג. הזמינות וסוגי הפריסה משתנים בין אזורים; ודאו שהפריסה שבחרתם חושפת את ממשק Chat Completions API של v1 לפני הרצת דוגמה.

| המודל הקודם | פריסת ענן להגדרה | בחירה מקומית |
|---|---|---|
| `Phi-3.5-mini-instruct` | פריסה של `Phi-4-mini-instruct`, או מודל שיחת טקסט מקביל ונתמך | הכינוי `phi-4-mini` |
| `Phi-3.5-vision-instruct` | פריסה של `Phi-4-multimodal-instruct`, או מודל מקביל ונתמך לקלט תמונה | מודל ראייה שהוגדר במפורש, כגון `qwen3.5-9b` אם הוא מופיע עם תמיכה בראייה |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | פריסה של מודל ההסקה המתאים | מודל הסקה מהקטלוג; `phi-4-mini` הוא רק מודל בסיס מסוג instruct ואינו תחליף שקול למודל הסקה |

[קטלוג המודלים של Microsoft](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) מתעד את יכולות הקלט של Phi. מודלים התומכים בטקסט בלבד אינם יכולים להחליף מודלי ראייה. לדוגמת Copilot אין כלי קריאה לפונקציות: הפקודות `/gen` ו-`/image` שולחות בקשות שיחה, ואילו `/help` ממשיכה להשתמש ב-API של מודל השפה של VS Code Copilot.

> [!IMPORTANT]
> בדקו את [לוח הזמנים להפסקת מודלים](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) לפני הקצאת משאבים לסדנה. לפי הבדיקה מ-4 בדצמבר 2026, הצעות הענן המפורטות של Phi-4 מתוכננות לצאת משימוש ב-17 בינואר 2027. מיפויים אלה מתארים יכולות נוכחיות ואינם מבטיחים זמינות ללא הגבלת זמן. החלופה המוצעת של Managed Compute אינה נקודת קצה resource-v1 שניתן להחליף בה ישירות את הקיימת עבור factory זה. בחרו פריסת ענן זמינה ותואמת או השתמשו ב-Foundry Local, ואמתו מחדש את יכולות המודלים לפני הסדנה.

<a id="set-up-local-inference"></a>

## הגדרת הסקה מקומית

פעלו לפי [מדריך העזר ל-CLI של Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). ב-Windows, התקינו באמצעות `winget install Microsoft.FoundryLocal` ולאחר מכן פתחו מחדש את המסוף. ב-macOS עם Apple Silicon, השתמשו ב-`brew tap microsoft/foundrylocal` ואחריו ב-`brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

לחלופין, `foundry run phi-4-mini` מוריד מודל ומתחיל שיחה אינטראקטיבית. ה-CLI הנוכחי משתמש ב-`foundry model load` להסקה בשרת; אין פקודת `foundry model run`. העתיקו את כתובת ה-API הציבורית ואת המזהה המלא של המודל שנטען, כולל סיומת גרסה אם קיימת, במקום להעביר את הכינוי ל-OpenAI SDK.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

נקודת הקצה חייבת להיות כתובת HTTP מסוג loopback. בקשות מקומיות משתמשות במפתח SDK מדומה ולעולם אינן שולחות פרטי אימות לענן או עוברות לענן באופן שקט. אין צורך במינוי Azure לצורך הסקת מודל מקומית.

עבור `/image` או מחברת ראייה, בדקו תחילה את `foundry model info qwen3.5-9b`. אם הקטלוג מדווח על תמיכה בראייה והחומרה שלכם מסוגלת לטעון את המודל, הריצו את `foundry model load qwen3.5-9b` והגדירו את `FOUNDRY_LOCAL_VISION_MODEL` למזהה המלא של המודל שנטען. ללא משתנה זה, בקשות תמונה נכשלות עם שגיאת תצורה. מודל Phi התומך בטקסט בלבד אינו תחליף להבנת תמונות.

### חומרה

השתמשו במכשיר נתמך עם Windows x64/Arm64 או macOS עם Apple Silicon. גרסת CPU תואמת אינה דורשת GPU או NPU ייעודיים; ראו [דרישות מוקדמות של Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

לסדנה זו, תכננו **זיכרון RAM של 16 GB למערכת** ומספיק שטח פנוי בדיסק עבור המודל וסביבת הריצה שנבחרו. זו המלצה לדוגמה, ולא דרישת מינימום שאושרה בידי היצרן. הקטלוג שנבדק מציג הורדה של כ-4.8 GB לגרסת CPU של Phi-4-mini והורדה של כ-7 GB לגרסת CUDA של Qwen3.5-9B. לבדיקת תקינות ראשונית קטנה יותר, בטקסט בלבד, גרסת `qwen2.5-0.5b-instruct-generic-cpu:4` היא בגודל של כ-822 MB ואינה תלויה במנהלי התקנים של GPU; היא אינה שקולה ל-Phi או לאיכות ההסקה שלו. גודל ההורדה אינו מייצג את שיא השימוש ב-RAM או ב-VRAM: אורך ההקשר, קלטי תמונה וספק הביצוע מוסיפים תקורה. הדפים הרשמיים אינם מציינים דרישת מינימום אחידה לכל מודל; בדקו את `foundry model info <alias>` וודאו שהמודל נטען בחומרת היעד.

גרסת CUDA של Qwen3.5-9B נטענה במחשב הבדיקה, אך ההסקה נכשלה עם שגיאת cuDNN Flash Attention. חלופה קטנה יותר, `qwen3.5-0.8b-generic-cpu:3`, בגודל של כ-1 GB, החזירה טקסט אך ציינה שלא סופקה תמונה, הן עם נתוני תמונה משולבים והן עם בקשת כתובת התמונה של ההרחבה. אף אחד ממסלולי הראייה לא עבר בהצלחה בסביבת הריצה המותקנת של Foundry Local. השתמשו בפריסת ענן מאומתת שתומכת בתמונות עבור ההדרכה בנושא ראייה, עד שתאמתו הבנת תמונות מקומית בסביבת הריצה המיועדת שלכם. טעינה מוצלחת של מודל או תגובת HTTP 200 אינן הוכחה להבנת תמונות.

## הרצת מחברות Python

מתיקיית השורש של המאגר, צרו סביבה וירטואלית של Python 3.12 ואילך ולאחר מכן התקינו את יחסי התלות של ההסקה המקובעים לגרסאות מסוימות:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

ב-macOS או ב-Linux, הפעילו באמצעות `source .venv/bin/activate`. הגדירו את משתני הספק לפני הפעלת שרת המחברות. פתחו את המחברת מעותק המאגר הזה ובחרו את הליבה של סביבה זו. כל מחברת שהועברה מאתרת את [foundry_client.py](../../../code/foundry_client.py) מתיקיית העבודה הנוכחית שלה, שחייבת להיות בתוך עותק המאגר. הריצו את התאים לפי הסדר. חבילות נוספות המקובעות לגרסאות מסוימות מותקנות בתא ההגדרה של המחברת, לפי הצורך.

בדקו קוד שנוצר לפני הרצתו, במיוחד את התא `exec` של הדגמת הראייה. הוא אינו פועל בסביבה מבודדת.

כדי להריץ את בדיקות הנסיגה הלא מקוונות של ה-factory ושל RAG מתיקיית השורש של המאגר:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

בדיקות אלה משתמשות ברכיבים מדומים להסקה בענן ולחיפוש. הן אינן מחליפות בדיקה מעשית של פריסה או אינדקס פעילים.

## Codespaces ואינטגרציה רציפה

מכל הפיתוח של המאגר מספק Python, אך לא את כל כלי הפיתוח להרחבות. עבור דוגמת TypeScript, התקינו תחילה את Node.js 22 LTS ואת Azure CLI בסביבת הפיתוח. היכנסו באמצעות `az login` בתוך Codespaces, והגדירו את אותם משתנים של נקודת הקצה והפריסה שאינם מכילים סודות. הסקה בענן כרוכה בחיובי Azure; ‏Codespaces אינו מספק הסקת מודלים בחינם.

Foundry Local פועל במחשב שמארח את ההרחבה או את ליבת המחברת, ולא במחשב שבו פועל הדפדפן שלכם. אל תפנו את `localhost` של Codespace למודל שפועל במחשב הנייד שלכם. השתמשו במערכת הפעלה מקומית נתמכת לצורך הרצה במכשיר.

אף תהליך עבודה בדוגמאות אינו דורש סוד של מודל. לבדיקות ענן ללא השגחה, השתמשו בזהות עומס עבודה מאוחדת עם RBAC מתאים ותצורת סביבה מתאימה; אל תוסיפו אסימון גישה אישי. השאירו את הבדיקות הלא מקוונות נפרדות מבדיקות חיות בתשלום שמופעלות מבחירה.

## מדריכי עזר רשמיים ל-API

| פריט | מקור העזר שנבדק |
|---|---|
| העברה ל-OpenAI SDK וחבילות Python ו-JavaScript | [מדריך ההעברה](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| נקודת קצה, ניהול גרסאות, טווח האסימון ו-RBAC | [ממשק OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| שמות פריסות Phi ושימוש ב-resource-v1 | [פריסת מודלים באמצעות Azure CLI או Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| מחזור החיים הנוכחי של הצעות הענן | [לוח זמנים להפסקת מודלים](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, ‏`getBearerTokenProvider` ולקוח JavaScript | [שפות נתמכות](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| התקנת `foundry`, טעינת מודלים, מזהים ו-API מקומי | [מדריך עזר ל-CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| מפעל לקוחות Python ובדיקות ממוקדות | [מימוש](../../../code/foundry_client.py), [בדיקות](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**: התרגום הוכן בסיוע בינה מלאכותית. במקרה של הבדל, יש להסתמך על המקור באנגלית.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->