# เรียกใช้ตัวอย่าง Phi ที่ย้ายแล้วด้วย Microsoft Foundry

โดยค่าเริ่มต้น ตัวอย่างเหล่านี้ใช้ OpenAI SDK กับ Microsoft Foundry Models หรือใช้ Microsoft Foundry Local บนอุปกรณ์ของคุณ ก่อนหน้านี้ชุดตัวอย่างนี้ใช้ GitHub Models ซึ่งยุติการให้บริการในเดือนกรกฎาคม 2026

## ตั้งค่าการอนุมานบนคลาวด์

1. ใช้การสมัครใช้งาน Azure แล้วสร้างทรัพยากรและโปรเจกต์ใน [Microsoft Foundry](https://ai.azure.com) ทำตาม[คู่มือการปรับใช้ Foundry Models](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models)เพื่อปรับใช้โมเดลแชต และปรับใช้โมเดลที่รองรับรูปภาพสำหรับตัวอย่างด้านภาพด้วย
2. ขอให้ผู้ดูแลระบบทรัพยากรมอบสิทธิ์ **Cognitive Services OpenAI User** บนทรัพยากรให้กับข้อมูลประจำตัวของคุณสำหรับปลายทาง OpenAI v1 ตามที่อธิบายไว้ใน[ข้อกำหนดเบื้องต้นของ v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) การเข้าถึงโปรเจกต์เพียงอย่างเดียวไม่เพียงพอสำหรับการอนุมานระดับทรัพยากร
3. ติดตั้ง [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) และลงชื่อเข้าใช้ด้วย `az login` เลือกการสมัครใช้งานที่มีทรัพยากรของคุณด้วย `az account set --subscription <subscription-id>`
4. คัดลอกปลายทางที่เข้ากันได้กับ OpenAI ของทรัพยากรจากรายละเอียดการปรับใช้ ใช้ `https://<resource>.openai.azure.com/openai/v1/` หรือ `https://<resource>.services.ai.azure.com/openai/v1/` ไม่ใช่ URL ของโปรเจกต์หรือปลายทางการอนุมานแบบเดิม
5. ในเทอร์มินัลที่จะใช้เริ่มเซิร์ฟเวอร์โน้ตบุ๊กหรือ VS Code ให้ตั้งค่าตัวแปรต่อไปนี้ โดยแทนที่ตัวยึดตำแหน่งด้วยชื่อทรัพยากรและการปรับใช้ของคุณ

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

ใน bash ให้ใช้ `export NAME="value"` สำหรับตัวแปรเดียวกัน ฟังก์ชันช่วยใช้ `DefaultAzureCredential` และตัวให้บริการโทเคนที่รีเฟรชได้ร่วมกับ `https://ai.azure.com/.default` โดย [v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) ระบุเวอร์ชันไว้ใน URL จึงไม่จำเป็นต้องมีพารามิเตอร์คิวรี `api-version` ที่ระบุวันที่

หากสภาพแวดล้อมของคุณต้องใช้คีย์ ให้ตั้งค่า `FOUNDRY_AUTH=api-key` อย่างชัดเจนและระบุ `FOUNDRY_API_KEY` ผ่านสภาพแวดล้อมของโปรเซสหรือที่เก็บข้อมูลลับ คีย์ที่มีอยู่จะไม่แทนที่ Entra ID โดยอัตโนมัติ ห้ามใส่คีย์ในการตั้งค่า VS Code, โน้ตบุ๊ก, เซลล์ผลลัพธ์ หรือระบบควบคุมซอร์ส [เทมเพลตสภาพแวดล้อม](../../../code/.env.sample) มีเพียงตัวยึดตำแหน่งเท่านั้น Python อ่านตัวแปรของโปรเซส และไม่อ่านไฟล์ `.env` โดยอัตโนมัติ

## เลือกโมเดลที่เทียบเท่า

ชื่อการปรับใช้เป็นชื่อที่คุณกำหนดเอง ไม่ใช่ ID ในแค็ตตาล็อก ความพร้อมใช้งานและประเภทการปรับใช้แตกต่างกันตามภูมิภาค โปรดตรวจสอบว่าการปรับใช้ที่เลือกเปิดให้ใช้ v1 Chat Completions API ก่อนเรียกใช้ตัวอย่าง

| โมเดลเดิม | การปรับใช้บนคลาวด์ที่ต้องกำหนดค่า | ตัวเลือกในเครื่อง |
|---|---|---|
| `Phi-3.5-mini-instruct` | การปรับใช้ `Phi-4-mini-instruct` หรือโมเดลแชตข้อความที่เทียบเท่าและรองรับ | ชื่อแทน `phi-4-mini` |
| `Phi-3.5-vision-instruct` | การปรับใช้ `Phi-4-multimodal-instruct` หรือโมเดลที่รองรับข้อมูลเข้าประเภทรูปภาพและเทียบเท่ากัน | โมเดลภาพที่กำหนดค่าไว้อย่างชัดเจน เช่น `qwen3.5-9b` หากระบุว่ารองรับภาพ |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | การปรับใช้โมเดลเหตุผลที่สอดคล้องกัน | โมเดลเหตุผลในแค็ตตาล็อก โดย `phi-4-mini` เป็นเพียงโมเดลพื้นฐานแบบ instruct ไม่ใช่โมเดลทดแทนที่มีความสามารถด้านเหตุผลเทียบเท่า |

[แค็ตตาล็อกโมเดลของ Microsoft](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) อธิบายความสามารถในการรับข้อมูลเข้าของ Phi โมเดลที่รองรับเฉพาะข้อความไม่สามารถแทนที่โมเดลภาพได้ ตัวอย่าง Copilot ไม่มีเครื่องมือเรียกใช้ฟังก์ชัน โดย `/gen` และ `/image` ส่งคำขอแชต ส่วน `/help` ยังคงใช้ API โมเดลภาษาของ VS Code Copilot

> [!IMPORTANT]
> ตรวจสอบ[กำหนดการยุติการให้บริการโมเดล](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community)ก่อนจัดเตรียมเวิร์กช็อป จากการตรวจสอบเมื่อวันที่ 4 ธันวาคม 2026 ข้อเสนอบนคลาวด์ของ Phi-4 ที่แสดงมีกำหนดยุติการให้บริการในวันที่ 17 มกราคม 2027 การแมปเหล่านี้อธิบายความสามารถปัจจุบัน ไม่ได้หมายความว่าจะพร้อมใช้งานตลอดไป Managed Compute ที่แนะนำให้ใช้แทนไม่ใช่ปลายทาง resource-v1 ที่นำมาใช้แทนกับแฟกทอรีนี้ได้ทันที ให้เลือกการปรับใช้บนคลาวด์ที่พร้อมใช้งานและเข้ากันได้ หรือใช้ Foundry Local แล้วตรวจสอบความสามารถของโมเดลอีกครั้งก่อนเวิร์กช็อป

<a id="set-up-local-inference"></a>

## ตั้งค่าการอนุมานในเครื่อง

ทำตาม[ข้อมูลอ้างอิง Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) บน Windows ให้ติดตั้งด้วย `winget install Microsoft.FoundryLocal` แล้วเปิดเทอร์มินัลใหม่ บน macOS ที่ใช้ Apple Silicon ให้ใช้ `brew tap microsoft/foundrylocal` ตามด้วย `brew install foundrylocal`

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

อีกทางหนึ่ง `foundry run phi-4-mini` จะดาวน์โหลดและเริ่มแชตแบบโต้ตอบ CLI ปัจจุบันใช้ `foundry model load` สำหรับการอนุมานผ่านเซิร์ฟเวอร์ และไม่มีคำสั่ง `foundry model run` ให้คัดลอก URL ของ API สาธารณะและ ID แบบเต็มของโมเดลที่โหลด รวมถึงส่วนต่อท้ายเวอร์ชันหากมี แทนการส่งชื่อแทนให้ OpenAI SDK

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

ปลายทางต้องเป็น HTTP แบบ loopback คำขอในเครื่องใช้คีย์ SDK จำลอง และจะไม่ส่งข้อมูลประจำตัวสำหรับคลาวด์หรือสลับไปใช้คลาวด์โดยไม่แจ้งให้ทราบ การอนุมานโมเดลในเครื่องไม่ต้องใช้การสมัครใช้งาน Azure

สำหรับ `/image` หรือโน้ตบุ๊กด้านภาพ ให้ตรวจสอบ `foundry model info qwen3.5-9b` ก่อน หากแค็ตตาล็อกระบุว่ารองรับภาพและฮาร์ดแวร์ของคุณโหลดได้ ให้เรียกใช้ `foundry model load qwen3.5-9b` แล้วตั้งค่า `FOUNDRY_LOCAL_VISION_MODEL` เป็น ID แบบเต็มของโมเดลที่โหลด หากไม่มีตัวแปรนี้ คำขอรูปภาพจะล้มเหลวพร้อมข้อผิดพลาดในการกำหนดค่า โมเดล Phi ที่รองรับเฉพาะข้อความใช้แทนโมเดลที่เข้าใจรูปภาพไม่ได้

### ฮาร์ดแวร์

ใช้อุปกรณ์ Windows x64/Arm64 หรือ macOS ที่ใช้ Apple Silicon ซึ่งรองรับ รุ่นที่เข้ากันได้กับ CPU ไม่จำเป็นต้องมี GPU หรือ NPU แยก โปรดดู[ข้อกำหนดเบื้องต้นของ Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites)

สำหรับเวิร์กช็อปนี้ ควรเตรียม **RAM ของระบบ 16 GB** และพื้นที่ว่างบนดิสก์ให้เพียงพอสำหรับโมเดลและรันไทม์ที่เลือก นี่เป็นคำแนะนำสำหรับตัวอย่าง ไม่ใช่ข้อกำหนดขั้นต่ำที่ผู้ผลิตรับรอง แค็ตตาล็อกที่ตรวจสอบระบุว่ารุ่น Phi-4-mini สำหรับ CPU มีขนาดดาวน์โหลดประมาณ 4.8 GB และรุ่น Qwen3.5-9B สำหรับ CUDA ประมาณ 7 GB สำหรับการทดสอบเบื้องต้นด้วยข้อความขนาดเล็ก รุ่น `qwen2.5-0.5b-instruct-generic-cpu:4` มีขนาดประมาณ 822 MB และไม่ต้องพึ่งพาไดรเวอร์ GPU แต่ไม่เทียบเท่า Phi หรือคุณภาพการใช้เหตุผลของ Phi ขนาดดาวน์โหลดไม่ใช่ปริมาณ RAM หรือ VRAM สูงสุดที่ใช้ โดยความยาวบริบท ข้อมูลเข้าประเภทรูปภาพ และผู้ให้บริการประมวลผลทำให้ใช้ทรัพยากรเพิ่มขึ้น หน้าเอกสารทางการไม่ได้ระบุข้อกำหนดขั้นต่ำต่อโมเดลที่ใช้ได้กับทุกกรณี ให้ตรวจสอบ `foundry model info <alias>` และทดลองโหลดบนฮาร์ดแวร์เป้าหมาย

รุ่น Qwen3.5-9B สำหรับ CUDA โหลดได้บนเครื่องที่ใช้ตรวจสอบ แต่การอนุมานล้มเหลวด้วยข้อผิดพลาด cuDNN Flash Attention ตัวเลือก `qwen3.5-0.8b-generic-cpu:3` ที่เล็กกว่าและมีขนาดประมาณ 1 GB ส่งคืนข้อความแต่ระบุว่าไม่มีการส่งรูปภาพมา ทั้งเมื่อใช้ข้อมูลรูปภาพแบบอินไลน์และคำขอ URL รูปภาพของส่วนขยาย แนวทางด้านภาพทั้งสองแบบไม่ผ่านบนรันไทม์ Foundry Local ที่ติดตั้งไว้ ให้ใช้การปรับใช้บนคลาวด์ที่ตรวจสอบแล้วว่ารองรับรูปภาพสำหรับขั้นตอนด้านภาพ จนกว่าจะตรวจสอบความสามารถในการเข้าใจรูปภาพบนรันไทม์เป้าหมายของคุณได้ การโหลดโมเดลสำเร็จหรือการตอบกลับ HTTP 200 ไม่ได้ยืนยันว่าโมเดลเข้าใจรูปภาพ

## เรียกใช้โน้ตบุ๊ก Python

จากรูทของรีโพซิทอรี ให้สร้างสภาพแวดล้อมเสมือน Python 3.12 ขึ้นไป แล้วติดตั้งแพ็กเกจที่จำเป็นสำหรับการอนุมานซึ่งตรึงเวอร์ชันไว้:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

บน macOS หรือ Linux ให้เปิดใช้งานด้วย `source .venv/bin/activate` ตั้งค่าตัวแปรผู้ให้บริการก่อนเริ่มเซิร์ฟเวอร์โน้ตบุ๊ก เปิดโน้ตบุ๊กจากสำเนารีโพซิทอรีที่เช็กเอาต์ไว้นี้ แล้วเลือกเคอร์เนลของสภาพแวดล้อมนี้ โน้ตบุ๊กที่ย้ายแล้วแต่ละรายการจะค้นหา [foundry_client.py](../../../code/foundry_client.py) จากไดเรกทอรีการทำงานปัจจุบัน ซึ่งต้องอยู่ภายในสำเนารีโพซิทอรีที่เช็กเอาต์ไว้ เรียกใช้เซลล์ตามลำดับ เซลล์ตั้งค่าของโน้ตบุ๊กจะติดตั้งแพ็กเกจเพิ่มเติมที่ตรึงเวอร์ชันไว้เมื่อจำเป็น

ตรวจทานโค้ดที่สร้างขึ้นก่อนเรียกใช้ โดยเฉพาะเซลล์ `exec` ของตัวอย่างด้านภาพ เนื่องจากไม่ได้ทำงานในแซนด์บ็อกซ์

หากต้องการเรียกใช้การตรวจสอบการถดถอยของแฟกทอรีและ RAG แบบออฟไลน์จากรูทของรีโพซิทอรี:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

การตรวจสอบเหล่านี้ใช้ตัวจำลองสำหรับการอนุมานบนคลาวด์และการค้นหา จึงใช้แทนการทดสอบกับการปรับใช้หรือดัชนีจริงไม่ได้

## Codespaces และการผสานรวมอย่างต่อเนื่อง

devcontainer ของรีโพซิทอรีมี Python ให้ แต่ไม่ได้มีเครื่องมือพัฒนาส่วนขยายครบทั้งหมด สำหรับตัวอย่าง TypeScript ให้ติดตั้ง Node.js 22 LTS และ Azure CLI ในสภาพแวดล้อมการพัฒนาก่อน ลงชื่อเข้าใช้ด้วย `az login` ภายใน Codespaces และกำหนดค่าตัวแปรปลายทางและการปรับใช้ที่ไม่ใช่ข้อมูลลับเช่นเดียวกัน การอนุมานบนคลาวด์มีค่าใช้จ่าย Azure โดย Codespaces ไม่ได้ให้บริการอนุมานโมเดลฟรี

Foundry Local ทำงานบนเครื่องที่โฮสต์ส่วนขยายหรือเคอร์เนลของโน้ตบุ๊ก ไม่ใช่เครื่องที่ใช้เปิดเบราว์เซอร์ อย่าตั้งค่า `localhost` ของ Codespace ให้ชี้ไปยังโมเดลที่ทำงานบนแล็ปท็อปของคุณ ใช้ระบบปฏิบัติการในเครื่องที่รองรับสำหรับการทำงานบนอุปกรณ์

เวิร์กโฟลว์ตัวอย่างทั้งหมดไม่จำเป็นต้องใช้ข้อมูลลับของโมเดล สำหรับการทดสอบบนคลาวด์แบบไม่ต้องมีผู้ดูแล ให้ใช้ข้อมูลประจำตัวของเวิร์กโหลดแบบรวมศูนย์ที่มี RBAC และการกำหนดค่าสภาพแวดล้อมที่เหมาะสม โดยไม่ต้องเพิ่มโทเคนการเข้าถึงส่วนบุคคล แยกการทดสอบออฟไลน์ออกจากการทดสอบจริงที่เลือกเข้าร่วมและมีค่าใช้จ่าย

## ข้อมูลอ้างอิง API อย่างเป็นทางการ

| รายการ | ข้อมูลอ้างอิงที่ตรวจสอบ |
|---|---|
| การย้ายไปใช้ OpenAI SDK และแพ็กเกจ Python กับ JavaScript | [คู่มือการย้าย](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| ปลายทาง การกำหนดเวอร์ชัน ขอบเขตโทเคน และ RBAC | [OpenAI v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| ชื่อการปรับใช้ Phi และการใช้งาน resource-v1 | [ปรับใช้โมเดลด้วย Azure CLI หรือ Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| วงจรชีวิตปัจจุบันของข้อเสนอบนคลาวด์ | [กำหนดการยุติการให้บริการโมเดล](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` และไคลเอ็นต์ JavaScript | [ภาษาที่รองรับ](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| การติดตั้ง `foundry`, การโหลดโมเดล, ID และ API ในเครื่อง | [ข้อมูลอ้างอิง CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| แฟกทอรีไคลเอ็นต์ Python และการตรวจสอบเฉพาะส่วน | [การนำไปใช้](../../../code/foundry_client.py), [การทดสอบ](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**: คำแปลนี้จัดทำโดยมี AI ช่วย หากมีความแตกต่าง ให้ยึดเอกสารต้นฉบับภาษาอังกฤษ
<!-- CO-OP TRANSLATOR DISCLAIMER END -->