# Tạo tác tử Visual Studio Code Copilot Chat với Phi và Microsoft Foundry

Mở rộng Copilot Chat bằng `@phicoding`, một participant sinh mã từ prompt ngôn ngữ tự nhiên hoặc hình ảnh biểu đồ. Sử dụng Microsoft Foundry Models để suy luận trên đám mây hoặc Microsoft Foundry Local để suy luận trên thiết bị.

Mẫu này trước đây sử dụng GitHub Models, dịch vụ đã ngừng hoạt động vào tháng 7 năm 2026.

## Khám phá các lệnh

| Lệnh | Chức năng |
|---|---|
| `@phicoding /help` | Giới thiệu trợ lý thông qua API mô hình ngôn ngữ VS Code Copilot. Yêu cầu quyền truy cập Copilot. |
| `@phicoding /gen <prompt>` | Sinh mã bằng mô hình văn bản đã cấu hình. |
| `@phicoding /image <url>` | Sinh mã để tạo lại biểu đồ bằng mô hình hỗ trợ thị giác và URL PNG hoặc JPG. |

Phần đăng ký participant, prompt và các tham số sinh vẫn nằm trong [extension.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/extension.ts). Các lệnh này trả về văn bản được sinh ra, không phải lời gọi công cụ có thể thực thi. Hãy xem xét mã được sinh ra trước khi chạy.

## Thiết lập các mô hình

Làm theo [hướng dẫn thiết lập Foundry và ánh xạ mô hình](../../../../code/README-foundry.md). Các điều kiện tiên quyết trên đám mây gồm một gói đăng ký Azure, một tài nguyên và dự án Foundry, các bản triển khai mô hình văn bản và hình ảnh tương thích, cùng quyền truy cập **Cognitive Services OpenAI User** trên tài nguyên cho điểm cuối OpenAI v1. Đăng nhập bằng `az login`. Entra ID là phương thức mặc định; khóa API là phương án dự phòng được chọn rõ ràng.

Mô hình `Phi-3.5-mini-instruct` trước đây được ánh xạ sang một bản triển khai văn bản như `Phi-4-mini-instruct`. Mô hình `Phi-3.5-vision-instruct` trước đây được ánh xạ sang một bản triển khai hỗ trợ hình ảnh như `Phi-4-multimodal-instruct`. Kiểm tra tính khả dụng theo khu vực và khả năng hỗ trợ điểm cuối v1 của bản triển khai bạn chọn; giá trị được cấu hình là tên bản triển khai của bạn, không phải ID mô hình có tiền tố nhà cung cấp.

Để sử dụng cục bộ, hãy cài đặt Foundry Local và xem danh mục của nó. Bắt đầu với `foundry model load phi-4-mini` cho văn bản. Đối với hình ảnh, hãy chọn một mô hình được công bố rõ là hỗ trợ thị giác, chẳng hạn `qwen3.5-9b` nếu có. Các yêu cầu về phần cứng và tải xuống được mô tả trong hướng dẫn thiết lập chung; không thay `/image` bằng mô hình chỉ hỗ trợ văn bản.

## Chạy tiện ích

1. Sao chép kho lưu trữ này và mở [thư mục tiện ích](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/) trong Visual Studio Code.
2. Cài đặt Node.js 22 LTS và npm. Trong thư mục tiện ích, chạy `npm ci`.
3. Sao chép `.env.sample` thành `.env`. Đặt `FOUNDRY_ENDPOINT`, `FOUNDRY_MODEL_DEPLOYMENT` và `FOUNDRY_VISION_DEPLOYMENT`, hoặc chọn `MODEL_PROVIDER=foundry-local` rồi cấu hình điểm cuối cục bộ và ID đầy đủ của các mô hình đã tải.
4. Chạy `npm run compile`, sau đó nhấn **F5**. Trong Extension Development Host, mở Copilot Chat và thử ba lệnh ở trên.

[README của mẫu](../../../../code/09.UpdateSamples/Aug/vscode/phiext/README.md) chứa đầy đủ các bước cấu hình và kiểm tra. Trình gỡ lỗi đọc `.env` đã được loại khỏi kiểm soát phiên bản; thông tin bí mật không còn được đặt trong cài đặt VS Code.

## Tìm hiểu ứng dụng khách

[modelClient.ts](../../../../../../code/09.UpdateSamples/Aug/vscode/phiext/src/modelClient.ts) là factory nhà cung cấp duy nhất. Factory này sử dụng OpenAI SDK và `DefaultAzureCredential` với bộ cung cấp token tự làm mới để suy luận trên đám mây. Suy luận cục bộ sử dụng điểm cuối loopback tương thích với OpenAI và không dùng thông tin xác thực đám mây. Factory từ chối cấu hình bị thiếu và không bao giờ tự động chuyển đổi giữa các nhà cung cấp.

Điểm cuối đám mây v1 kết thúc bằng `/openai/v1/`; không cần tham số `api-version` theo ngày. Xem [hướng dẫn chuyển đổi chính thức](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) và [tài liệu tham khảo xác thực v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

Thử các ví dụ minh họa Python liên quan:

- [Sinh mã từ prompt](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_instruct_demo.ipynb).
- [Sinh mã từ hình ảnh biểu đồ](../../../../code/09.UpdateSamples/Aug/ghmodel_phi35_vision_demo.ipynb).

## Ảnh chụp màn hình và tài liệu tham khảo

Các ảnh chụp màn hình của nhà cung cấp cũ không còn phản ánh cấu hình hiện tại và không được hiển thị ở đây.

[CẦN ẢNH CHỤP MÀN HÌNH: Điểm cuối bản triển khai Foundry và cấu hình tiện ích xác thực bằng Entra.]

[CẦN ẢNH CHỤP MÀN HÌNH: @phicoding /help và /gen trong Extension Development Host.]

[CẦN ẢNH CHỤP MÀN HÌNH: @phicoding /image sử dụng mô hình Foundry Local hỗ trợ thị giác.]

- [Tài liệu tham khảo Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli).
- [Tạo tiện ích VS Code](https://code.visualstudio.com/api/get-started/your-first-extension).
- [VS Code Chat API](https://code.visualstudio.com/api/extension-guides/chat).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->