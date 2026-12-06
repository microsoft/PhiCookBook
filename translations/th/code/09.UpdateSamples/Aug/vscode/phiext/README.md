# ผู้ช่วยเขียนโค้ด Phi สำหรับ Visual Studio Code

สร้างผู้เข้าร่วม Copilot Chat ที่สร้างโค้ดจากข้อความหรือรูปภาพแผนภูมิ โดย Microsoft Foundry Models เป็นผู้ให้บริการเริ่มต้น ส่วน Microsoft Foundry Local เป็นผู้ให้บริการบนอุปกรณ์ที่เลือกใช้ได้

ก่อนหน้านี้ตัวอย่างนี้ใช้ GitHub Models ซึ่งยุติการให้บริการในเดือนกรกฎาคม 2026

## ข้อกำหนดเบื้องต้น

ติดตั้ง Node.js 22 LTS, npm และ Visual Studio Code เวอร์ชัน 1.102 ขึ้นไป พร้อมสิทธิ์เข้าถึง GitHub Copilot Chat SDK ที่ตรึงเวอร์ชันไว้ต้องใช้ Node.js 22 รวมถึงในโฮสต์ส่วนขยาย คำสั่ง `/help` ใช้โมเดล Copilot ส่วนคำสั่ง `/gen` และ `/image` ใช้ผู้ให้บริการ Foundry ที่คุณเลือก

สำหรับการอนุมานบนคลาวด์ คุณต้องมีการสมัครใช้งาน Azure, ทรัพยากรและโปรเจกต์ Foundry, การปรับใช้โมเดลข้อความและโมเดลภาพที่เข้ากันได้, Azure CLI และสิทธิ์เข้าถึง **Cognitive Services OpenAI User** บนทรัพยากร โปรดทำตาม[คู่มือการตั้งค่า Foundry ที่ใช้ร่วมกัน](../../../../README-foundry.md)สำหรับคำแนะนำเกี่ยวกับการปรับใช้, RBAC, การรับรองความถูกต้องด้วย Entra ID, การแมปโมเดล, การติดตั้งในเครื่อง, ฮาร์ดแวร์ และ Codespaces

## กำหนดค่าและเรียกใช้

1. ในเทอร์มินัล ให้เปิดโฟลเดอร์นี้จากสำเนารีโพซิทอรีที่เช็กเอาต์ไว้:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. แก้ไข `.env` โดยระบุปลายทางของทรัพยากรและชื่อการปรับใช้ของคุณ คง `MODEL_PROVIDER=foundry` และ `FOUNDRY_AUTH=entra` ไว้ ลงชื่อเข้าใช้ด้วย `az login` ในสภาพแวดล้อมนี้ ดีบักเกอร์จะอ่าน `.env` โดยระบบจะไม่จัดเก็บคีย์ไว้ในการตั้งค่า VS Code ปลายทาง v1 ไม่จำเป็นต้องตั้งค่าเวอร์ชัน API ที่ระบุวันที่
3. เปิดโฟลเดอร์นี้ใน VS Code เรียกใช้ `npm run compile` แล้วกด **F5** เพื่อเปิด Extension Development Host
4. ในหน้าต่างใหม่ ให้เปิด Copilot Chat แล้วลองใช้ `@phicoding /help`, `@phicoding /gen Write a Python sorting function` และ `@phicoding /image https://YOUR-HOST/chart.png` ใช้ URL ของไฟล์ PNG หรือ JPG ที่เข้าถึงได้และมีข้อมูลตัวอย่างที่ไม่ละเอียดอ่อน

หากจำเป็นต้องรับรองความถูกต้องด้วยคีย์เท่านั้น ให้ตั้งค่า `FOUNDRY_AUTH=api-key` และ `FOUNDRY_API_KEY` อย่างชัดเจนใน `.env` ที่กำหนดให้ Git ละเว้น ห้ามคอมมิตไฟล์นี้

## ใช้ Foundry Local

ติดตั้ง CLI และตรวจสอบแค็ตตาล็อกตามที่อธิบายไว้ใน[คู่มือการตั้งค่าในเครื่อง](../../../../README-foundry.md#set-up-local-inference) เรียกใช้ `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` และ `foundry model list --loaded --verbose` จากนั้นอัปเดต `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

แทนที่ `PORT` และ ID ของโมเดลด้วยผลลัพธ์จาก CLI แล้วรีสตาร์ต Extension Development Host โดย Phi-4-mini รองรับเฉพาะข้อความ สำหรับ `/image` ให้โหลดโมเดลที่ผลลัพธ์ของ `foundry model info` ยืนยันว่ารองรับภาพ เช่น `qwen3.5-9b` ในกรณีที่มีให้ใช้ แล้วตั้งค่า `FOUNDRY_LOCAL_VISION_MODEL` เป็น ID แบบเต็มของโมเดลที่โหลด หากไม่ตั้งค่านี้ คำสั่งจะรายงานว่าขาดการกำหนดค่าแทนการส่งรูปภาพไปยังโมเดลข้อความหรือคลาวด์

## ตรวจสอบตัวอย่าง

```powershell
npm run test:unit
npm run lint
npm run package
```

การทดสอบหน่วยทดสอบแฟกทอรีและตัวจัดการคำสั่งทั้งสามโดยใช้ปลายทาง HTTP ในเครื่องจำลองและ API VS Code จำลอง การทดสอบเหล่านี้ไม่ได้ยืนยันว่ามีการอนุมานด้วยโมเดลจริงหรือเซสชัน Copilot จริง ให้เรียกใช้คำสั่งทั้งสามข้างต้นด้วยตนเองกับการปรับใช้และโมเดลในเครื่องของคุณเพื่อตรวจสอบผลลัพธ์ที่สร้างขึ้น `/gen` และ `/image` ส่งคืนโค้ด แต่ไม่ได้เรียกใช้ฟังก์ชันที่สร้างขึ้น

[ต้องมีภาพหน้าจอ: การกำหนดค่า Foundry ที่รับรองความถูกต้องด้วย Entra และผลลัพธ์ของ /gen]

[ต้องมีภาพหน้าจอ: การกำหนดค่าโมเดลภาพ Foundry Local และผลลัพธ์ของ /image]

## การนำไปใช้และข้อมูลอ้างอิง

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) ยังคงเก็บคำสั่งและพรอมป์ต์ไว้ ส่วน [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) รวมการเลือกผู้ให้บริการ ข้อมูลประจำตัว และชื่อโมเดลไว้ที่เดียว โดยนำการตั้งค่าโทเคนแบบเก่าออกแล้ว

ดู[คู่มือการย้ายไปใช้ OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [ข้อมูลอ้างอิงการรับรองความถูกต้องของ v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [ข้อมูลอ้างอิง Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) และ [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**: คำแปลนี้จัดทำโดยมี AI ช่วย หากมีความแตกต่าง ให้ยึดเอกสารต้นฉบับภาษาอังกฤษ
<!-- CO-OP TRANSLATOR DISCLAIMER END -->