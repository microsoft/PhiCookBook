# สร้างเอเจนต์ Visual Studio Code Copilot Chat ด้วย Phi และ Microsoft Foundry

ขยายความสามารถของ Copilot Chat ด้วย `@phicoding` ซึ่งเป็นผู้เข้าร่วมที่สร้างโค้ดจากพรอมป์ต์ภาษาธรรมชาติหรือรูปภาพแผนภูมิ ใช้ Microsoft Foundry Models สำหรับการอนุมานบนคลาวด์ หรือ Microsoft Foundry Local สำหรับการอนุมานบนอุปกรณ์

ก่อนหน้านี้ตัวอย่างนี้ใช้ GitHub Models ซึ่งยุติการให้บริการในเดือนกรกฎาคม 2026

## สำรวจคำสั่ง

| คำสั่ง | ลักษณะการทำงาน |
|---|---|
| `@phicoding /help` | แนะนำผู้ช่วยผ่าน API โมเดลภาษาของ VS Code Copilot ต้องมีสิทธิ์เข้าถึง Copilot |
| `@phicoding /gen <prompt>` | สร้างโค้ดโดยใช้โมเดลข้อความที่กำหนดค่าไว้ |
| `@phicoding /image <url>` | สร้างโค้ดสำหรับสร้างแผนภูมิขึ้นใหม่โดยใช้โมเดลที่รองรับภาพและ URL ของไฟล์ PNG หรือ JPG |

การลงทะเบียนผู้เข้าร่วม พรอมป์ต์ และพารามิเตอร์การสร้างยังคงอยู่ใน [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) คำสั่งเหล่านี้ส่งคืนข้อความที่สร้างขึ้น ไม่ใช่การเรียกใช้เครื่องมือที่รันได้ โปรดตรวจทานโค้ดที่สร้างขึ้นก่อนเรียกใช้

## ตั้งค่าโมเดล

ทำตาม[คู่มือการตั้งค่า Foundry และการแมปโมเดล](../../../../code/README-foundry.md) ข้อกำหนดเบื้องต้นสำหรับคลาวด์ ได้แก่ การสมัครใช้งาน Azure, ทรัพยากรและโปรเจกต์ Foundry, การปรับใช้โมเดลข้อความและโมเดลภาพที่เข้ากันได้ และสิทธิ์เข้าถึง **Cognitive Services OpenAI User** บนทรัพยากรสำหรับปลายทาง OpenAI v1 ลงชื่อเข้าใช้ด้วย `az login` โดยค่าเริ่มต้นใช้ Entra ID และสามารถเลือกใช้ API key เป็นทางเลือกสำรองอย่างชัดเจน

โมเดล `Phi-3.5-mini-instruct` เดิมแมปกับการปรับใช้โมเดลข้อความ เช่น `Phi-4-mini-instruct` ส่วน `Phi-3.5-vision-instruct` เดิมแมปกับการปรับใช้ที่รองรับรูปภาพ เช่น `Phi-4-multimodal-instruct` ตรวจสอบความพร้อมใช้งานในภูมิภาคและการรองรับปลายทาง v1 ของการปรับใช้ที่เลือก ค่าที่กำหนดคือชื่อการปรับใช้ของคุณ ไม่ใช่ ID โมเดลที่มีคำนำหน้าผู้ให้บริการ

สำหรับการใช้งานในเครื่อง ให้ติดตั้ง Foundry Local และตรวจสอบแค็ตตาล็อก เริ่มด้วย `foundry model load phi-4-mini` สำหรับข้อความ สำหรับรูปภาพ ให้เลือกโมเดลที่ระบุชัดเจนว่ารองรับภาพ เช่น `qwen3.5-9b` ในกรณีที่มีให้ใช้ ข้อกำหนดด้านฮาร์ดแวร์และการดาวน์โหลดอธิบายไว้ในคู่มือการตั้งค่าที่ใช้ร่วมกัน ห้ามใช้โมเดลที่รองรับเฉพาะข้อความแทน `/image`

## เรียกใช้ส่วนขยาย

1. โคลนรีโพซิทอรีนี้และเปิด[โฟลเดอร์ส่วนขยาย](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/)ใน Visual Studio Code
2. ติดตั้ง Node.js 22 LTS และ npm ในโฟลเดอร์ส่วนขยาย ให้เรียกใช้ `npm ci`
3. คัดลอก `.env.sample` ไปยัง `.env` ตั้งค่า `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` และ `FOUNDRY_VISION_DEPLOYMENT` หรือเลือก `MODEL_PROVIDER=foundry-local` แล้วกำหนดค่าปลายทางในเครื่องและ ID แบบเต็มของโมเดลที่โหลด
4. เรียกใช้ `npm run compile` แล้วกด **F5** ใน Extension Development Host ให้เปิด Copilot Chat แล้วลองใช้คำสั่งทั้งสามข้างต้น

[README ของตัวอย่าง](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) มีขั้นตอนการกำหนดค่าและการตรวจสอบครบถ้วน ดีบักเกอร์จะอ่าน `.env` ที่กำหนดให้ Git ละเว้น โดยไม่ต้องเก็บข้อมูลลับในการตั้งค่า VS Code อีกต่อไป

## ทำความเข้าใจไคลเอ็นต์

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) เป็นแฟกทอรีผู้ให้บริการเพียงจุดเดียว โดยใช้ OpenAI SDK และ `DefaultAzureCredential` ร่วมกับตัวให้บริการโทเคนที่รีเฟรชได้สำหรับการอนุมานบนคลาวด์ ส่วนการอนุมานในเครื่องใช้ปลายทางแบบ loopback ที่เข้ากันได้กับ OpenAI และไม่ใช้ข้อมูลประจำตัวสำหรับคลาวด์ แฟกทอรีจะปฏิเสธการตั้งค่าที่ไม่ครบและไม่สลับผู้ให้บริการโดยไม่แจ้งให้ทราบ

ปลายทางคลาวด์ v1 ลงท้ายด้วย `/openai/v1/` และไม่จำเป็นต้องใช้พารามิเตอร์ `api-version` ที่ระบุวันที่ โปรดดู[คู่มือการย้ายอย่างเป็นทางการ](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)และ[ข้อมูลอ้างอิงการรับรองความถูกต้องของ v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)

ลองใช้ตัวอย่าง Python ที่เกี่ยวข้อง:

- [สร้างโค้ดจากพรอมป์ต์](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb)
- [สร้างโค้ดจากรูปภาพแผนภูมิ](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb)

## ภาพหน้าจอและข้อมูลอ้างอิง

ภาพหน้าจอของผู้ให้บริการเดิมไม่ตรงกับการตั้งค่าปัจจุบัน จึงไม่แสดงไว้ที่นี่

[ต้องมีภาพหน้าจอ: ปลายทางการปรับใช้ Foundry และการกำหนดค่าส่วนขยายที่รับรองความถูกต้องด้วย Entra]

[ต้องมีภาพหน้าจอ: @phicoding /help และ /gen ใน Extension Development Host]

[ต้องมีภาพหน้าจอ: @phicoding /image ที่ใช้โมเดล Foundry Local ซึ่งรองรับภาพ]

- [ข้อมูลอ้างอิง Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [สร้างส่วนขยาย VS Code](https://code.visualstudio.com/api/get-started/your-first-extension)
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->