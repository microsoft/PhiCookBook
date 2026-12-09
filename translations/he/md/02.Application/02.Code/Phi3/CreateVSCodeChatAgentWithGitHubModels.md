# יצירת סוכן Copilot Chat ב-Visual Studio Code עם Phi ו-Microsoft Foundry

הרחיבו את Copilot Chat באמצעות `@phicoding`, משתתף שיוצר קוד מהנחיה בשפה טבעית או מתמונת תרשים. השתמשו ב-Microsoft Foundry Models להסקה בענן, או ב-Microsoft Foundry Local להסקה במכשיר.

דוגמה זו השתמשה בעבר ב-GitHub Models, שהשירות שלו הופסק ביולי 2026.

## היכרות עם הפקודות

| פקודה | התנהגות |
|---|---|
| `@phicoding /help` | מציגה את העוזר באמצעות ה-API של מודל השפה של VS Code Copilot. דורשת גישה ל-Copilot. |
| `@phicoding /gen <prompt>` | יוצרת קוד באמצעות מודל הטקסט שהוגדר. |
| `@phicoding /image <url>` | יוצרת קוד לשחזור תרשים באמצעות מודל התומך בראייה וכתובת URL של PNG או JPG. |

רישום המשתתף, ההנחיות ופרמטרי היצירה נשארים ב-[extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). פקודות אלה מחזירות טקסט שנוצר, ולא קריאות כלי שניתנות להרצה. בדקו את הקוד שנוצר לפני הרצתו.

## הגדרת המודלים

פעלו לפי [מדריך ההגדרה ומיפוי המודלים של Foundry](../../../../code/README-foundry.md). הדרישות המוקדמות לענן הן מינוי Azure, משאב ופרויקט ב-Foundry, פריסות תואמות של מודלי טקסט ותמונה והרשאת **Cognitive Services OpenAI User** במשאב עבור נקודת הקצה OpenAI v1. היכנסו באמצעות `az login`. ‏Entra ID הוא ברירת המחדל; מפתח API הוא אפשרות חלופית מפורשת.

המודל הקודם `Phi-3.5-mini-instruct` ממופה לפריסת טקסט כגון `Phi-4-mini-instruct`. המודל הקודם `Phi-3.5-vision-instruct` ממופה לפריסה התומכת בתמונות כגון `Phi-4-multimodal-instruct`. בדקו את הזמינות האזורית ואת התמיכה בנקודת הקצה v1 עבור הפריסה שתבחרו; הערך המוגדר הוא שם הפריסה שלכם, ולא מזהה מודל עם קידומת ספק.

לשימוש מקומי, התקינו את Foundry Local ובדקו את הקטלוג שלו. התחילו עם `foundry model load phi-4-mini` לטקסט. לתמונות, בחרו מודל שמציין במפורש תמיכה בראייה, כגון `qwen3.5-9b` אם הוא זמין. דרישות החומרה וההורדה מתוארות במדריך ההגדרה המשותף; אל תחליפו את `/image` במודל התומך בטקסט בלבד.

## הרצת ההרחבה

1. שכפלו את המאגר ופתחו את [תיקיית ההרחבה](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) ב-Visual Studio Code.
2. התקינו את Node.js 22 LTS ואת npm. בתיקיית ההרחבה, הריצו את `npm ci`.
3. העתיקו את `.env.sample` אל `.env`. הגדירו את `FOUNDRY_ENDPOINT`, את `FOUNDRY_MODEL_DEPLOYMENT` ואת `FOUNDRY_VISION_DEPLOYMENT`, או בחרו ב-`MODEL_PROVIDER=foundry-local` והגדירו את נקודת הקצה המקומית ואת המזהים המלאים של המודלים שנטענו.
4. הריצו את `npm run compile` ולאחר מכן הקישו על **F5**. ב-Extension Development Host, פתחו את Copilot Chat ונסו את שלוש הפקודות שלעיל.

ה-[README של הדוגמה](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) מכיל את שלבי התצורה והאימות המלאים. מנפה הבאגים קורא את `.env` המוחרג ממעקב; אין עוד לשמור סודות בהגדרות VS Code.

## הבנת הלקוח

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) הוא ה-factory היחיד לספקים. הוא משתמש ב-OpenAI SDK וב-`DefaultAzureCredential` עם ספק אסימונים מתחדש לצורך הסקה בענן. הסקה מקומית משתמשת בנקודת קצה מסוג loopback התואמת ל-OpenAI ואינה משתמשת בפרטי אימות לענן. ה-factory דוחה הגדרות חסרות ולעולם אינו עובר בין ספקים באופן שקט.

נקודת הקצה בענן של v1 מסתיימת ב-`/openai/v1/`; אין צורך בפרמטר `api-version` הכולל תאריך. ראו את [מדריך ההעברה הרשמי](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) ואת [מדריך העזר לאימות ב-v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

נסו את הדוגמאות הקשורות ב-Python:

- [יצירת קוד מהנחיה](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [יצירת קוד מתמונת תרשים](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## צילומי מסך ומקורות עזר

צילומי המסך של הספק הישן אינם מתארים עוד את התצורה ואינם מוצגים כאן.

[נדרש צילום מסך: נקודת הקצה של פריסת Foundry ותצורת ההרחבה עם אימות Entra.]

[נדרש צילום מסך: @phicoding /help ו-/gen ב-Extension Development Host.]

[נדרש צילום מסך: @phicoding /image עם מודל Foundry Local התומך בראייה.]

- [מדריך העזר ל-CLI של Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [יצירת הרחבה ל-VS Code](https://code.visualstudio.com/api/get-started/your-first-extension).
- [ממשק ה-Chat API של VS Code](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->