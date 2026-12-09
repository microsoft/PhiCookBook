# **การอนุมาน Phi-3 บน Android**

มาสำรวจวิธีการอนุมานด้วย Phi-3-mini บนอุปกรณ์ Android กัน Phi-3-mini เป็นโมเดลซีรีส์ใหม่จาก Microsoft ที่ช่วยให้สามารถนำ Large Language Models (LLMs) ไปใช้งานบนอุปกรณ์เอดจ์และอุปกรณ์ IoT ได้

## Semantic Kernel และการอนุมาน

[Semantic Kernel](https://github.com/microsoft/semantic-kernel) เป็นเฟรมเวิร์กแอปพลิเคชันที่ช่วยให้คุณสร้างแอปพลิเคชันที่เข้ากันได้กับ Azure OpenAI Service, โมเดล OpenAI และแม้แต่โมเดลในเครื่อง หากคุณเพิ่งเริ่มใช้ Semantic Kernel เราขอแนะนำให้ดู [ตำราอาหาร Semantic Kernel](https://github.com/microsoft/SemanticKernelCookBook?WT.mc_id=aiml-138114-kinfeylo)

### เข้าถึง Phi-3-mini โดยใช้ Semantic Kernel

คุณสามารถใช้งานร่วมกับ Hugging Face Connector ใน Semantic Kernel ได้ ดู [โค้ดตัวอย่าง](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/semantickernel?WT.mc_id=aiml-138114-kinfeylo)

โดยค่าเริ่มต้น จะสอดคล้องกับรหัสโมเดลบน Hugging Face อย่างไรก็ตาม คุณยังสามารถเชื่อมต่อกับเซิร์ฟเวอร์โมเดล Phi-3-mini ที่สร้างไว้ในเครื่องได้

### เรียกใช้โมเดลแบบควอนไทซ์ด้วย Ollama หรือ LlamaEdge

ผู้ใช้จำนวนมากนิยมใช้โมเดลแบบควอนไทซ์เพื่อเรียกใช้โมเดลในเครื่อง [Ollama](https://ollama.com/) และ [LlamaEdge](https://llamaedge.com) ช่วยให้ผู้ใช้แต่ละรายเรียกใช้โมเดลแบบควอนไทซ์ที่แตกต่างกันได้:

#### Ollama

คุณสามารถเรียกใช้ `ollama run Phi-3` ได้โดยตรง หรือกำหนดค่าให้ทำงานแบบออฟไลน์โดยสร้าง `Modelfile` พร้อมระบุเส้นทางไปยังไฟล์ `.gguf` ของคุณ

```gguf
FROM {Add your gguf file path}
TEMPLATE \"\"\"<|user|> .Prompt<|end|> <|assistant|>\"\"\"
PARAMETER stop <|end|>
PARAMETER num_ctx 4096
```

[โค้ดตัวอย่าง](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/ollama?WT.mc_id=aiml-138114-kinfeylo)

#### LlamaEdge

หากคุณต้องการใช้ไฟล์ `.gguf` ทั้งบนคลาวด์และอุปกรณ์เอดจ์พร้อมกัน LlamaEdge เป็นตัวเลือกที่ยอดเยี่ยม คุณสามารถดู [โค้ดตัวอย่างนี้](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/wasm?WT.mc_id=aiml-138114-kinfeylo) เพื่อเริ่มต้นใช้งาน

### ติดตั้งและเรียกใช้บนโทรศัพท์ Android

1. **ดาวน์โหลดแอป MLC Chat** (ฟรี) สำหรับโทรศัพท์ Android
2. ดาวน์โหลดไฟล์ APK (148MB) แล้วติดตั้งลงในอุปกรณ์ของคุณ
3. เปิดแอป MLC Chat คุณจะเห็นรายการโมเดล AI ซึ่งมี Phi-3-mini รวมอยู่ด้วย

### เรียกใช้ Phi-4-mini-reasoning ด้วย LiteRT-LM

[Phi-4-mini-reasoning](https://huggingface.co/litert-community/Phi-4-mini-reasoning) มีให้ใช้งานในรูปแบบบันเดิล `.litertlm` แบบ int4 ที่ชุมชนแปลงไว้ สำหรับรันไทม์บนอุปกรณ์ของ Google [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) บน Android สามารถเรียกใช้บน CPU หรือ GPU ผ่านแอป [Google AI Edge Gallery](https://github.com/google-ai-edge/gallery) (นำเข้าบันเดิลจาก Hugging Face ภายในแอป) หรือผ่าน LiteRT-LM Kotlin API ได้ บันเดิลเดียวกันนี้ยังใช้งานได้บน iOS, macOS, Linux และ Windows การ์ดโมเดลระบุความเร็วที่วัดได้และคำสั่งสำหรับเรียกใช้

โดยสรุป Phi-3-mini เปิดโอกาสที่น่าตื่นเต้นสำหรับ Generative AI บนอุปกรณ์เอดจ์ และคุณสามารถเริ่มสำรวจความสามารถของโมเดลนี้บน Android ได้

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->