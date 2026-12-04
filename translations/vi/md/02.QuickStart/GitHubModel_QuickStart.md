## Mô hình GitHub (đã ngừng) - Phi Quickstart với OpenAI SDK

> [!IMPORTANT]
> **Mô hình GitHub đã ngừng vào ngày 30 tháng 7 năm 2026** ([GitHub changelog](https://github.blog/changelog/2026-07-30-github-models-is-now-retired/)). Playground, danh mục mô hình và API suy luận không còn khả dụng, vì vậy các điểm cuối `https://models.inference.ai.azure.com` và `https://models.github.ai/inference` cũ không còn hoạt động. SDK Azure AI Inference beta (`azure-ai-inference`) mà các phiên bản trước của trang này sử dụng cũng đã [ngừng vào ngày 26 tháng 8 năm 2026](https://learn.microsoft.com/azure/foundry-classic/foundry-models/supported-languages).
>
> Các ví dụ dưới đây hiện sử dụng [OpenAI SDK](https://github.com/openai/openai-python) với điểm cuối tương thích OpenAI. Bạn có thể sử dụng:
> - **Microsoft Foundry** (đám mây, yêu cầu đăng ký Azure): triển khai một mô hình Phi và sử dụng `https://<resource>.openai.azure.com/openai/v1/`. Xem [Bắt đầu với Microsoft Foundry](./AzureAIFoundry_QuickStart.md) và [Chuyển từ Azure AI Inference SDK sang OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
> - **Foundry Local** (chạy trên thiết bị của bạn, không cần đăng ký Azure): xem [Phi trong Foundry Local](../01.Introduction/02/07.FoundryLocal.md).

## Thiết lập

Các ví dụ đọc ba biến môi trường:

| Biến | Microsoft Foundry | Foundry Local |
| --- | --- | --- |
| `OPENAI_BASE_URL` | `https://<resource>.openai.azure.com/openai/v1/` | `http://localhost:<port>/v1` (lấy cổng từ `foundry server status`) |
| `OPENAI_API_KEY` | Khóa API của tài nguyên Foundry của bạn | Bất kỳ giá trị không rỗng nào, ví dụ `none` |
| `MODEL` | Tên triển khai của bạn, ví dụ một triển khai của `Phi-4-mini-instruct` | ID mô hình hiển thị bởi `foundry model list --loaded --verbose`, sau khi bạn khởi động mô hình như `foundry run phi-4-mini` |

Nếu bạn dùng bash:
```
export OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
export OPENAI_API_KEY="<your-api-key>"
export MODEL="<your-phi-deployment-name>"
```
Nếu bạn dùng powershell:

```
$Env:OPENAI_BASE_URL="https://<resource>.openai.azure.com/openai/v1/"
$Env:OPENAI_API_KEY="<your-api-key>"
$Env:MODEL="<your-phi-deployment-name>"
```

Nếu bạn dùng command prompt Windows:

```
set OPENAI_BASE_URL=https://<resource>.openai.azure.com/openai/v1/
set OPENAI_API_KEY=<your-api-key>
set MODEL=<your-phi-deployment-name>
```

Để sử dụng Microsoft Entra ID thay cho khóa API với Microsoft Foundry, xem [hướng dẫn chuyển đổi](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).

## Ví dụ Python

### Cài đặt phụ thuộc
Cài đặt OpenAI SDK bằng pip:

```
pip install openai
```
### Chạy ví dụ mã cơ bản

Ví dụ này minh họa gọi cơ bản đến API hoàn thiện trò chuyện. Cuộc gọi là đồng bộ.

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

### Chạy cuộc trò chuyện nhiều lượt

Ví dụ này minh họa cuộc trò chuyện nhiều lượt với API hoàn thiện trò chuyện. Khi dùng mô hình cho ứng dụng trò chuyện, bạn cần quản lý lịch sử cuộc trò chuyện đó và gửi các tin nhắn mới nhất đến mô hình.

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

### Phát luồng đầu ra

Để có trải nghiệm người dùng tốt hơn, bạn muốn phát luồng phản hồi của mô hình để token đầu tiên xuất hiện sớm và tránh chờ đợi phản hồi lâu.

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

### Cài đặt phụ thuộc

Cài đặt Node.js, sau đó mở terminal trong thư mục của bạn và chạy:

```
npm install openai
```

Với mỗi đoạn mã dưới đây, sao chép nội dung vào tệp sample.mjs và chạy bằng node sample.mjs.

### Chạy ví dụ mã cơ bản

Ví dụ này minh họa gọi cơ bản đến API hoàn thiện trò chuyện.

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

### Chạy cuộc trò chuyện nhiều lượt

Ví dụ này minh họa cuộc trò chuyện nhiều lượt với API hoàn thiện trò chuyện. Khi dùng mô hình cho ứng dụng trò chuyện, bạn cần quản lý lịch sử cuộc trò chuyện đó và gửi các tin nhắn mới nhất đến mô hình.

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

### Phát luồng đầu ra
Để có trải nghiệm người dùng tốt hơn, bạn muốn phát luồng phản hồi của mô hình để token đầu tiên xuất hiện sớm và tránh chờ đợi phản hồi lâu.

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

### Chạy ví dụ mã cơ bản

Dán đoạn sau vào shell bash. Microsoft Foundry đọc khóa từ header `api-key`; Foundry Local bỏ qua nó.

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
### Chạy cuộc trò chuyện nhiều lượt

Gọi API hoàn thiện trò chuyện và truyền lịch sử trò chuyện:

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
### Phát luồng đầu ra

Đây là ví dụ gọi điểm cuối và phát luồng phản hồi.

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

### Thông báo

Hãy nhớ khi tương tác với mô hình là bạn đang thử nghiệm với AI, nên có thể có sai sót nội dung.

Nếu bạn sử dụng Microsoft Foundry, cấu hình bộ lọc nội dung cho triển khai của bạn phù hợp với yêu cầu của bạn.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->