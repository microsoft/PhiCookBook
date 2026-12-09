# เริ่มต้นใช้งาน Phi อย่างรวดเร็วด้วย Microsoft Foundry และ OpenAI SDK

ส่งคำขอแชตแบบพื้นฐาน หลายรอบ และสตรีมด้วย Microsoft Foundry Models หรือใช้ Microsoft Foundry Local บนอุปกรณ์ของคุณ

ก่อนหน้านี้ตัวอย่างเหล่านี้ใช้ GitHub Models ซึ่งยุติการให้บริการในเดือนกรกฎาคม 2026

## ตั้งค่าผู้ให้บริการ

ทำตาม[คู่มือการตั้งค่า Foundry ที่ใช้ร่วมกัน](../../code/README-foundry.md)ให้เสร็จก่อน โดยครอบคลุมข้อกำหนดเบื้องต้นของการสมัครใช้งานและโปรเจกต์ Azure, การปรับใช้, RBAC ของ **Cognitive Services OpenAI User**, `az login`, การติดตั้งในเครื่อง และฮาร์ดแวร์ ตั้งค่า `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` และตัวแปรการปรับใช้ในสภาพแวดล้อมของโปรเซสก่อนเริ่มใช้ตัวอย่าง

ใช้ปลายทางทรัพยากร `/openai/v1/` สำหรับการอนุมานบนคลาวด์ เวอร์ชัน API นี้เป็นส่วนหนึ่งของ URL อยู่แล้ว จึงไม่ต้องเพิ่มพารามิเตอร์คิวรี `api-version` ที่ระบุวันที่ สำหรับการอนุมานในเครื่อง ให้คัดลอกปลายทาง `/v1/` สาธารณะและ ID แบบเต็มของโมเดลที่โหลดจาก CLI

## Python

จากรูทของรีโพซิทอรี ให้ติดตั้งแพ็กเกจที่จำเป็นซึ่งตรึงเวอร์ชันไว้ และตั้งค่าให้นำเข้าฟังก์ชันช่วยที่ใช้ร่วมกันได้:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

ใน bash ให้ใช้ `export PYTHONPATH="$PWD/code"` บันทึกโค้ดแต่ละชุดเป็น `sample.py` แล้วเรียกใช้ `python sample.py` จากเทอร์มินัลนี้

### ส่งคำขอพื้นฐาน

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

### สนทนาต่อ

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

### สตรีมคำตอบ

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

## JavaScript และ TypeScript

ใช้[แฟกทอรีไคลเอ็นต์ TypeScript](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts)ที่ผ่านการทดสอบแล้วเพื่อเลือกผู้ให้บริการและรับรองความถูกต้องในลักษณะเดียวกัน ใน[โฟลเดอร์ส่วนขยาย](../../../../code/09.UpdateSamples/Aug/vscode/phiext/) ให้เรียกใช้:

```powershell
npm ci
npm run compile-tests
```

บันทึกตัวอย่าง JavaScript นี้เป็น `sample.cjs` ในโฟลเดอร์ดังกล่าว แล้วเรียกใช้ `node sample.cjs` จากเทอร์มินัลที่คุณกำหนดค่าตัวแปรสภาพแวดล้อมไว้:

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

แฟกทอรีใช้แพ็กเกจ `openai` และ `@azure/identity` ที่ตรึงเวอร์ชันไว้ โดยจะไม่โหลด `.env` อัตโนมัติเมื่ออยู่นอกดีบักเกอร์ VS Code โปรดดู [README ของส่วนขยาย](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) เพื่อเรียกใช้ผู้เข้าร่วม Copilot Chat แบบเต็ม

## REST

สำหรับการอนุมานบนคลาวด์ โดยค่าเริ่มต้นให้ใช้โทเคน Entra อายุสั้น ใน bash ที่ติดตั้ง Azure CLI และลงชื่อเข้าใช้แล้ว:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

สำหรับแชตหลายรอบ ให้ส่งข้อความของผู้ใช้และผู้ช่วยในการสนทนาตามตัวอย่าง Python หากต้องการสตรีม ให้เพิ่ม `"stream": true` ในเนื้อหา JSON และใช้ `curl --no-buffer`

หากเลือกใช้ API key เป็นทางเลือกสำรองอย่างชัดเจน ให้แทนที่ส่วนหัว bearer ด้วย `-H "api-key: $FOUNDRY_API_KEY"` อย่าพิมพ์โทเคนหรือเปิดการติดตามคำสั่งของเชลล์ สำหรับการอนุมานในเครื่อง ให้ใช้ `FOUNDRY_LOCAL_ENDPOINT` และ `FOUNDRY_LOCAL_MODEL` โดยไม่ต้องส่งส่วนหัวสำหรับการรับรองความถูกต้อง

## การใช้งานอย่างรับผิดชอบและข้อมูลอ้างอิง

ผลลัพธ์จากโมเดลอาจไม่ถูกต้อง โปรดตรวจทานเนื้อหาที่สร้างขึ้นและกำหนดค่าตัวกรองเนื้อหาของการปรับใช้บนคลาวด์ให้ตรงตามความต้องการของคุณ

- [รูปแบบการย้ายไปใช้ OpenAI SDK ในปัจจุบัน](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration)
- [ปลายทาง การกำหนดเวอร์ชัน ขอบเขตโทเคน และ RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [คำสั่งโทเคนของ Azure CLI](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token)
- [คำสั่ง Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**: คำแปลนี้จัดทำโดยมี AI ช่วย หากมีความแตกต่าง ให้ยึดเอกสารต้นฉบับภาษาอังกฤษ
<!-- CO-OP TRANSLATOR DISCLAIMER END -->