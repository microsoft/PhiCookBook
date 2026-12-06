# Bắt đầu nhanh với Phi, Microsoft Foundry và OpenAI SDK

Gửi các yêu cầu trò chuyện cơ bản, nhiều lượt và truyền theo luồng với Microsoft Foundry Models, hoặc sử dụng Microsoft Foundry Local trên thiết bị của bạn.

Các mẫu này trước đây sử dụng GitHub Models, dịch vụ đã ngừng hoạt động vào tháng 7 năm 2026.

## Thiết lập nhà cung cấp

Trước tiên, hãy hoàn tất [thiết lập Foundry chung](../../code/README-foundry.md). Hướng dẫn này bao gồm các điều kiện tiên quyết về gói đăng ký và dự án Azure, bản triển khai, RBAC **Cognitive Services OpenAI User**, `az login`, cài đặt cục bộ và phần cứng. Đặt `MODEL_PROVIDER`, `FOUNDRY_ENDPOINT` và các biến bản triển khai trong môi trường của tiến trình trước khi bắt đầu chạy các ví dụ.

Sử dụng điểm cuối tài nguyên `/openai/v1/` để suy luận trên đám mây. Phiên bản API này là một phần của URL; không thêm tham số truy vấn `api-version` theo ngày. Để suy luận cục bộ, hãy sao chép điểm cuối `/v1/` công khai và ID đầy đủ của mô hình đã tải từ CLI.

## Python

Từ thư mục gốc của kho lưu trữ, cài đặt các phần phụ thuộc đã ghim phiên bản và thiết lập để có thể nhập mô-đun hỗ trợ dùng chung:

```powershell
python -m pip install -r .\code\requirements-foundry.txt
$env:PYTHONPATH = (Resolve-Path .\code).Path
```

Trong bash, sử dụng `export PYTHONPATH="$PWD/code"`. Lưu mỗi đoạn mã dưới tên `sample.py` và chạy `python sample.py` từ terminal này.

### Gửi yêu cầu cơ bản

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

### Tiếp tục một cuộc hội thoại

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

### Nhận phản hồi theo luồng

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

## JavaScript và TypeScript

Sử dụng [factory ứng dụng khách TypeScript](../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) đã được kiểm thử để lựa chọn nhà cung cấp và xác thực theo cùng cách. Trong [thư mục tiện ích](../../../../code/09.UpdateSamples/Aug/vscode/phiext/), chạy:

```powershell
npm ci
npm run compile-tests
```

Lưu ví dụ JavaScript này dưới tên `sample.cjs` trong thư mục đó và chạy `node sample.cjs` từ terminal nơi bạn đã cấu hình các biến môi trường:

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

Factory sử dụng các gói `openai` và `@azure/identity` đã ghim phiên bản. Factory không tự động tải `.env` ngoài trình gỡ lỗi VS Code. Xem [README của tiện ích](../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) để chạy đầy đủ participant Copilot Chat.

## REST

Để suy luận trên đám mây, theo mặc định hãy sử dụng token Entra có thời hạn ngắn. Trong bash đã cài đặt Azure CLI và đăng nhập:

```bash
TOKEN="$(az account get-access-token --resource https://ai.azure.com --query accessToken -o tsv)"
curl --fail-with-body "${FOUNDRY_ENDPOINT%/}/chat/completions" \
    -H "Content-Type: application/json" \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"model\":\"$FOUNDRY_MODEL_DEPLOYMENT\",\"messages\":[{\"role\":\"user\",\"content\":\"What is the capital of France?\"}]}"
unset TOKEN
```

Đối với hội thoại nhiều lượt, hãy gửi các thông điệp của người dùng và trợ lý trong cuộc hội thoại như ví dụ Python. Để truyền theo luồng, hãy thêm `"stream": true` vào phần thân JSON và sử dụng `curl --no-buffer`.

Đối với phương án dự phòng bằng khóa API được chọn rõ ràng, hãy thay header bearer bằng `-H "api-key: $FOUNDRY_API_KEY"`. Không in token hoặc bật chế độ theo dõi lệnh shell. Để suy luận cục bộ, hãy sử dụng `FOUNDRY_LOCAL_ENDPOINT` và `FOUNDRY_LOCAL_MODEL`, đồng thời bỏ hoàn toàn header xác thực.

## Sử dụng có trách nhiệm và tài liệu tham khảo

Kết quả của mô hình có thể không chính xác. Hãy xem xét nội dung được sinh ra và cấu hình bộ lọc nội dung của bản triển khai đám mây theo yêu cầu của bạn.

- [Các cách chuyển đổi sang OpenAI SDK hiện tại](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration).
- [Điểm cuối, quản lý phiên bản, phạm vi token và RBAC](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).
- [Lệnh lấy token của Azure CLI](https://learn.microsoft.com/cli/azure/account#az-account-get-access-token).
- [Các lệnh Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->