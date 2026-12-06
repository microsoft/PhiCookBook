# Trợ lý lập trình Phi cho Visual Studio Code

Tạo một participant Copilot Chat để sinh mã từ văn bản hoặc hình ảnh biểu đồ. Microsoft Foundry Models là nhà cung cấp mặc định; Microsoft Foundry Local là nhà cung cấp tùy chọn chạy trên thiết bị.

Mẫu này trước đây sử dụng GitHub Models, dịch vụ đã ngừng hoạt động vào tháng 7 năm 2026.

## Điều kiện tiên quyết

Cài đặt Node.js 22 LTS, npm và Visual Studio Code phiên bản 1.102 trở lên, đồng thời có quyền truy cập GitHub Copilot Chat. Các SDK được ghim phiên bản yêu cầu Node.js 22, kể cả trong extension host. Lệnh `/help` sử dụng một mô hình Copilot; các lệnh `/gen` và `/image` sử dụng nhà cung cấp Foundry bạn đã chọn.

Để suy luận trên đám mây, bạn cần một gói đăng ký Azure, một tài nguyên và dự án Foundry, các bản triển khai mô hình văn bản và thị giác tương thích, Azure CLI và quyền truy cập **Cognitive Services OpenAI User** trên tài nguyên. Làm theo [hướng dẫn thiết lập Foundry chung](../../../../README-foundry.md) để triển khai, cấu hình RBAC, xác thực Entra ID, ánh xạ mô hình, cài đặt cục bộ, chuẩn bị phần cứng và làm theo hướng dẫn Codespaces.

## Cấu hình và chạy

1. Trong terminal, mở thư mục này từ bản sao kho lưu trữ của bạn:

   ```powershell
   cd .\code\09.UpdateSamples\Aug\vscode\phiext
   npm ci
   Copy-Item .env.sample .env
   ```

2. Chỉnh sửa `.env` bằng điểm cuối tài nguyên và tên các bản triển khai của bạn. Giữ nguyên `MODEL_PROVIDER=foundry` và `FOUNDRY_AUTH=entra`. Đăng nhập bằng `az login` trong môi trường này. Trình gỡ lỗi đọc `.env`; khóa không được lưu trong phần cài đặt VS Code. Điểm cuối v1 không yêu cầu cài đặt phiên bản API theo ngày.
3. Mở thư mục này trong VS Code. Chạy `npm run compile`, sau đó nhấn **F5** để khởi chạy Extension Development Host.
4. Trong cửa sổ mới, mở Copilot Chat và thử `@phicoding /help`, `@phicoding /gen Write a Python sorting function` và `@phicoding /image https://YOUR-HOST/chart.png`. Sử dụng URL PNG hoặc JPG có thể truy cập được và chứa dữ liệu mẫu không nhạy cảm.

Chỉ khi bắt buộc phải xác thực bằng khóa, hãy đặt rõ ràng `FOUNDRY_AUTH=api-key` và `FOUNDRY_API_KEY` trong `.env` đã được loại khỏi kiểm soát phiên bản. Không bao giờ commit tệp này.

## Sử dụng Foundry Local

Cài đặt CLI và xem danh mục như mô tả trong [hướng dẫn thiết lập cục bộ](../../../../README-foundry.md#set-up-local-inference). Chạy `foundry server start`, `foundry model load phi-4-mini`, `foundry server status` và `foundry model list --loaded --verbose`. Cập nhật `.env`:

```dotenv
MODEL_PROVIDER=foundry-local
FOUNDRY_LOCAL_ENDPOINT=http://127.0.0.1:PORT/v1/
FOUNDRY_LOCAL_MODEL=YOUR-LOADED-MODEL-ID
```

Thay `PORT` và ID mô hình bằng kết quả từ CLI, sau đó khởi động lại Extension Development Host. Phi-4-mini chỉ hỗ trợ văn bản. Với `/image`, hãy tải một mô hình mà kết quả `foundry model info` xác nhận có hỗ trợ thị giác, ví dụ `qwen3.5-9b` nếu có, và đặt `FOUNDRY_LOCAL_VISION_MODEL` thành ID đầy đủ của mô hình đã tải. Nếu thiếu cấu hình này, lệnh sẽ báo lỗi cấu hình thay vì gửi hình ảnh đến mô hình văn bản hoặc lên đám mây.

## Kiểm tra mẫu

```powershell
npm run test:unit
npm run lint
npm run package
```

Các bài kiểm thử đơn vị kiểm tra factory và cả ba trình xử lý lệnh bằng một điểm cuối HTTP cục bộ giả lập và API VS Code giả lập. Các bài kiểm thử này không chứng minh rằng suy luận mô hình thực tế hoặc phiên Copilot thực tế đã diễn ra. Hãy chạy thủ công cả ba lệnh ở trên với các bản triển khai và mô hình cục bộ của bạn để kiểm tra kết quả sinh ra. `/gen` và `/image` trả về mã; chúng không thực thi các hàm được sinh ra.

[CẦN ẢNH CHỤP MÀN HÌNH: Cấu hình Foundry xác thực bằng Entra và kết quả của /gen.]

[CẦN ẢNH CHỤP MÀN HÌNH: Cấu hình mô hình thị giác Foundry Local và kết quả của /image.]

## Triển khai và tài liệu tham khảo

[extension.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts) chứa các lệnh và prompt. [modelClient.ts](../../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) tập trung việc lựa chọn nhà cung cấp, thông tin xác thực và tên mô hình. Các cài đặt token cũ đã được xóa.

Xem [hướng dẫn chuyển đổi sang OpenAI SDK](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration), [tài liệu tham khảo xác thực v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle), [tài liệu tham khảo Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) và [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**: Bản dịch này được thực hiện với sự hỗ trợ của AI. Nếu có khác biệt, hãy tham khảo bản gốc tiếng Anh.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->