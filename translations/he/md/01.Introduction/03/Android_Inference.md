# **הסקת מסקנות של Phi-3 ב-Android**

בואו נבחן כיצד ניתן לבצע הסקת מסקנות באמצעות Phi-3-mini במכשירי Android. Phi-3-mini היא סדרת מודלים חדשה מבית Microsoft, המאפשרת לפרוס מודלי שפה גדולים (LLMs) במכשירי קצה ובמכשירי IoT.

## Semantic Kernel והסקת מסקנות

[Semantic Kernel](https://github.com/microsoft/semantic-kernel) היא מסגרת יישומים המאפשרת ליצור יישומים התואמים ל-Azure OpenAI Service, למודלים של OpenAI ואפילו למודלים מקומיים. אם Semantic Kernel חדש לכם, אנו ממליצים לעיין ב-[ספר הבישול של Semantic Kernel](https://github.com/microsoft/SemanticKernelCookBook?WT.mc_id=aiml-138114-kinfeylo).

### גישה ל-Phi-3-mini באמצעות Semantic Kernel

ניתן לשלב אותו עם מחבר Hugging Face ב-Semantic Kernel. היעזרו ב-[קוד לדוגמה](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/semantickernel?WT.mc_id=aiml-138114-kinfeylo).

כברירת מחדל, הוא תואם למזהה המודל ב-Hugging Face. עם זאת, ניתן גם להתחבר לשרת מודל Phi-3-mini שנבנה באופן מקומי.

### קריאה למודלים מכווצים באמצעות Ollama או LlamaEdge

משתמשים רבים מעדיפים להשתמש במודלים מכווצים כדי להריץ מודלים באופן מקומי. [Ollama](https://ollama.com/) ו-[LlamaEdge](https://llamaedge.com) מאפשרים למשתמשים פרטיים לקרוא למודלים מכווצים שונים:

#### Ollama

ניתן להריץ אותו ישירות באמצעות `ollama run Phi-3` או להגדיר אותו לעבודה לא מקוונת באמצעות יצירת `Modelfile` עם הנתיב לקובץ `.gguf` שלכם.

```gguf
FROM {Add your gguf file path}
TEMPLATE \"\"\"<|user|> .Prompt<|end|> <|assistant|>\"\"\"
PARAMETER stop <|end|>
PARAMETER num_ctx 4096
```

[קוד לדוגמה](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/ollama?WT.mc_id=aiml-138114-kinfeylo)

#### LlamaEdge

אם ברצונכם להשתמש בקובצי `.gguf` גם בענן וגם במכשירי קצה בו-זמנית, LlamaEdge היא בחירה מצוינת. תוכלו להיעזר ב-[קוד לדוגמה](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/wasm?WT.mc_id=aiml-138114-kinfeylo) הזה כדי להתחיל.

### התקנה והרצה בטלפוני Android

1. **הורידו את אפליקציית MLC Chat** (בחינם) לטלפוני Android.
2. הורידו את קובץ ה-APK (‏148MB) והתקינו אותו במכשיר.
3. הפעילו את אפליקציית MLC Chat. תופיע רשימה של מודלי AI, ובהם Phi-3-mini.

### הרצת Phi-4-mini-reasoning באמצעות LiteRT-LM

[Phi-4-mini-reasoning](https://huggingface.co/litert-community/Phi-4-mini-reasoning) זמין כחבילת `.litertlm` int4 שהוסבה על ידי הקהילה עבור סביבת הריצה במכשיר [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) של Google. ב-Android ניתן להריץ אותו על CPU או GPU באמצעות אפליקציית [Google AI Edge Gallery](https://github.com/google-ai-edge/gallery) (ייבאו את החבילה מ-Hugging Face מתוך האפליקציה) או באמצעות ממשק ה-API של LiteRT-LM ל-Kotlin; אותה חבילה פועלת גם ב-iOS, ב-macOS, ב-Linux וב-Windows. כרטיס המודל מפרט את מהירויות ההרצה שנמדדו ואת פקודות ההרצה.

לסיכום, Phi-3-mini פותח אפשרויות מרתקות לבינה מלאכותית גנרטיבית במכשירי קצה, ותוכלו להתחיל לבחון את היכולות שלו ב-Android.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->