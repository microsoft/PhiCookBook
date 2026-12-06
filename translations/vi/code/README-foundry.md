# Chạy các mẫu Phi đã chuyển đổi với Microsoft Foundry

Theo mặc định, các mẫu này sử dụng OpenAI SDK với Microsoft Foundry Models, hoặc Microsoft Foundry Local trên thiết bị của bạn. Bộ mẫu này trước đây sử dụng GitHub Models, dịch vụ đã ngừng hoạt động vào tháng 7 năm 2026.

## Thiết lập suy luận trên đám mây

1. Sử dụng một gói đăng ký Azure và tạo tài nguyên cùng dự án trong [Microsoft Foundry](https://ai.azure.com). Làm theo hướng dẫn [Triển khai Foundry Models](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models) để triển khai một mô hình trò chuyện. Đồng thời triển khai một mô hình hỗ trợ hình ảnh cho các ví dụ về thị giác.
2. Yêu cầu quản trị viên tài nguyên cấp cho danh tính của bạn quyền **Cognitive Services OpenAI User** trên tài nguyên để sử dụng điểm cuối OpenAI v1, như mô tả trong [các điều kiện tiên quyết của v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle). Chỉ có quyền truy cập dự án là không đủ để suy luận ở cấp tài nguyên.
3. Cài đặt [Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli) và đăng nhập bằng `az login`. Chọn gói đăng ký chứa tài nguyên của bạn bằng `az account set --subscription <subscription-id>`.
4. Sao chép điểm cuối tương thích với OpenAI của tài nguyên từ thông tin chi tiết bản triển khai. Sử dụng `https://<resource>.openai.azure.com/openai/v1/` hoặc `https://<resource>.services.ai.azure.com/openai/v1/`, không dùng URL dự án hay điểm cuối suy luận cũ.
5. Trong terminal sẽ dùng để khởi động máy chủ notebook hoặc VS Code, hãy đặt các biến sau. Thay các giá trị giữ chỗ bằng tên tài nguyên và bản triển khai của bạn.

```powershell
$env:MODEL_PROVIDER = "foundry"
$env:FOUNDRY_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-TEXT-OR-REASONING-DEPLOYMENT"
$env:FOUNDRY_VISION_DEPLOYMENT = "YOUR-VISION-DEPLOYMENT"
$env:FOUNDRY_AUTH = "entra"
```

Trong bash, sử dụng `export NAME="value"` cho các biến tương tự. Các hàm hỗ trợ sử dụng `DefaultAzureCredential` và một bộ cung cấp token tự làm mới với `https://ai.azure.com/.default`. [API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) nhúng phiên bản trong URL nên không cần tham số truy vấn `api-version` theo ngày.

Nếu môi trường của bạn yêu cầu khóa, hãy đặt rõ ràng `FOUNDRY_AUTH=api-key` và cung cấp `FOUNDRY_API_KEY` thông qua môi trường của tiến trình hoặc kho lưu trữ bí mật. Khóa có sẵn không bao giờ tự động ghi đè Entra ID. Không đặt khóa trong cài đặt VS Code, notebook, ô kết quả hoặc hệ thống quản lý mã nguồn. [Mẫu môi trường](../../../code/.env.sample) chỉ chứa các giá trị giữ chỗ; Python đọc các biến của tiến trình và không tự động đọc tệp `.env`.

## Chọn mô hình tương đương

Tên bản triển khai là tên do bạn chọn, không phải ID trong danh mục. Tính khả dụng và loại bản triển khai khác nhau tùy khu vực; hãy xác minh bản triển khai đã chọn cung cấp API Chat Completions v1 trước khi chạy mẫu.

| Mô hình trước đây | Bản triển khai đám mây cần cấu hình | Lựa chọn cục bộ |
|---|---|---|
| `Phi-3.5-mini-instruct` | Bản triển khai của `Phi-4-mini-instruct` hoặc mô hình trò chuyện văn bản tương đương được hỗ trợ | Bí danh `phi-4-mini` |
| `Phi-3.5-vision-instruct` | Bản triển khai của `Phi-4-multimodal-instruct` hoặc mô hình tương đương hỗ trợ đầu vào hình ảnh | Mô hình thị giác được cấu hình rõ ràng, chẳng hạn `qwen3.5-9b` nếu được liệt kê là có hỗ trợ thị giác |
| `Phi-4-reasoning` / `Phi-4-mini-reasoning` | Bản triển khai của mô hình suy luận tương ứng | Một mô hình suy luận trong danh mục; `phi-4-mini` chỉ là mô hình instruct cơ sở, không phải lựa chọn thay thế tương đương về khả năng suy luận |

[Danh mục mô hình Microsoft](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-from-partners#microsoft) mô tả các khả năng đầu vào của Phi. Mô hình chỉ hỗ trợ văn bản không thể thay thế mô hình thị giác. Mẫu Copilot không có công cụ gọi hàm: `/gen` và `/image` gửi yêu cầu trò chuyện, trong khi `/help` tiếp tục sử dụng API mô hình ngôn ngữ VS Code Copilot.

> [!IMPORTANT]
> Kiểm tra [lịch ngừng cung cấp mô hình](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule#foundry-models-from-partners-and-community) trước khi chuẩn bị hội thảo. Theo thông tin được kiểm tra ngày 4 tháng 12 năm 2026, các dịch vụ Phi-4 trên đám mây được liệt kê dự kiến ngừng cung cấp vào ngày 17 tháng 1 năm 2027. Các ánh xạ này mô tả khả năng hiện tại, không đảm bảo tính khả dụng vô thời hạn. Lựa chọn thay thế Managed Compute được đề xuất không phải là điểm cuối resource-v1 có thể thay thế trực tiếp cho factory này. Hãy chọn một bản triển khai đám mây tương thích và khả dụng hoặc sử dụng Foundry Local, đồng thời xác minh lại khả năng của mô hình trước hội thảo.

<a id="set-up-local-inference"></a>

## Thiết lập suy luận cục bộ

Làm theo [tài liệu tham khảo Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli). Trên Windows, cài đặt bằng `winget install Microsoft.FoundryLocal`, sau đó mở lại terminal. Trên macOS Apple Silicon, sử dụng `brew tap microsoft/foundrylocal` rồi đến `brew install foundrylocal`.

```text
foundry --version
foundry model list
foundry model info phi-4-mini
foundry server start
foundry model load phi-4-mini
foundry server status
foundry model list --loaded --verbose
```

Ngoài ra, `foundry run phi-4-mini` tải xuống và bắt đầu một phiên trò chuyện tương tác. CLI hiện tại sử dụng `foundry model load` để suy luận qua máy chủ; không có lệnh `foundry model run`. Sao chép URL API công khai và ID đầy đủ của mô hình đã tải, bao gồm mọi hậu tố phiên bản, thay vì truyền bí danh cho OpenAI SDK.

```powershell
$env:MODEL_PROVIDER = "foundry-local"
$env:FOUNDRY_LOCAL_ENDPOINT = "http://127.0.0.1:PORT/v1/"
$env:FOUNDRY_LOCAL_MODEL = "YOUR-LOADED-MODEL-ID"
```

Điểm cuối phải là địa chỉ HTTP loopback. Các yêu cầu cục bộ sử dụng khóa SDK giả và không bao giờ gửi thông tin xác thực đám mây hoặc tự động chuyển sang đám mây. Không cần gói đăng ký Azure để suy luận mô hình cục bộ.

Đối với `/image` hoặc notebook thị giác, trước tiên hãy kiểm tra `foundry model info qwen3.5-9b`. Nếu danh mục cho biết mô hình hỗ trợ thị giác và phần cứng của bạn có thể tải mô hình đó, hãy chạy `foundry model load qwen3.5-9b` và đặt `FOUNDRY_LOCAL_VISION_MODEL` thành ID đầy đủ của mô hình đã tải. Nếu thiếu biến này, các yêu cầu hình ảnh sẽ thất bại với lỗi cấu hình. Mô hình Phi chỉ hỗ trợ văn bản không thể thay thế mô hình hiểu hình ảnh.

### Phần cứng

Sử dụng thiết bị Windows x64/Arm64 hoặc macOS Apple Silicon được hỗ trợ. Biến thể CPU tương thích không yêu cầu GPU hoặc NPU chuyên dụng; xem [điều kiện tiên quyết của Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started#prerequisites).

Đối với hội thảo này, hãy dự kiến **16 GB RAM hệ thống** và đủ dung lượng đĩa trống cho mô hình và môi trường chạy đã chọn. Đây là khuyến nghị cho mẫu, không phải mức tối thiểu được nhà sản xuất chứng nhận. Danh mục đã kiểm tra liệt kê bản tải xuống Phi-4-mini CPU khoảng 4.8 GB và Qwen3.5-9B CUDA khoảng 7 GB. Để kiểm tra nhanh bằng văn bản với mô hình nhỏ hơn, biến thể `qwen2.5-0.5b-instruct-generic-cpu:4` có dung lượng khoảng 822 MB và không phụ thuộc vào trình điều khiển GPU; biến thể này không tương đương Phi hoặc mô hình suy luận về chất lượng. Dung lượng tải xuống không phải là mức RAM hoặc VRAM tối đa cần dùng: độ dài ngữ cảnh, đầu vào hình ảnh và nhà cung cấp thực thi làm tăng mức sử dụng. Các trang chính thức không quy định mức tối thiểu chung cho từng mô hình; hãy kiểm tra `foundry model info <alias>` và xác minh việc tải mô hình trên phần cứng đích.

Biến thể Qwen3.5-9B CUDA đã được tải trên máy kiểm thử nhưng quá trình suy luận thất bại do lỗi cuDNN Flash Attention. Một lựa chọn thay thế `qwen3.5-0.8b-generic-cpu:3` nhỏ hơn, khoảng 1 GB, đã trả về văn bản nhưng cho biết không có hình ảnh nào được cung cấp, cả khi dùng dữ liệu hình ảnh nội tuyến lẫn yêu cầu URL hình ảnh của tiện ích. Cả hai cách xử lý thị giác đều không vượt qua kiểm thử trên môi trường chạy Foundry Local đã cài đặt. Hãy sử dụng một bản triển khai đám mây hỗ trợ hình ảnh đã được xác minh cho phần hướng dẫn thị giác cho đến khi bạn xác nhận khả năng hiểu hình ảnh cục bộ trên môi trường chạy đích. Việc tải mô hình thành công hoặc nhận phản hồi HTTP 200 không chứng minh được khả năng hiểu hình ảnh.

## Chạy các notebook Python

Từ thư mục gốc của kho lưu trữ, tạo môi trường ảo Python 3.12 trở lên, sau đó cài đặt các phần phụ thuộc suy luận đã ghim phiên bản:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r .\code\requirements-foundry.txt
python -m pip install notebook
python -m notebook
```

Trên macOS hoặc Linux, kích hoạt bằng `source .venv/bin/activate`. Đặt các biến nhà cung cấp trước khi khởi động máy chủ notebook. Mở notebook từ bản sao kho lưu trữ này và chọn kernel của môi trường này. Mỗi notebook đã chuyển đổi tìm [foundry_client.py](../../../code/foundry_client.py) từ thư mục làm việc hiện tại, và thư mục đó phải nằm trong bản sao kho lưu trữ. Chạy các ô theo thứ tự. Khi cần, ô thiết lập của notebook sẽ cài đặt thêm các gói đã ghim phiên bản.

Xem xét mã được sinh ra trước khi thực thi, đặc biệt là ô `exec` trong phần minh họa thị giác. Mã này không chạy trong sandbox.

Để chạy các bài kiểm tra hồi quy factory và RAG ngoại tuyến từ thư mục gốc của kho lưu trữ:

```powershell
python -m pip install azure-search-documents==11.6.0
python -m unittest discover -s code -p test_foundry_client.py -v
```

Các bài kiểm tra này sử dụng đối tượng giả lập cho suy luận trên đám mây và tìm kiếm. Chúng không thay thế việc kiểm tra với bản triển khai hoặc chỉ mục thực tế.

## Codespaces và tích hợp liên tục

Devcontainer của kho lưu trữ cung cấp Python nhưng không bao gồm tất cả công cụ phát triển tiện ích. Với mẫu TypeScript, trước tiên hãy cài đặt Node.js 22 LTS và Azure CLI trong môi trường phát triển. Đăng nhập bằng `az login` bên trong Codespaces và cấu hình các biến điểm cuối và bản triển khai không chứa bí mật tương tự. Suy luận trên đám mây phát sinh phí Azure; Codespaces không cung cấp khả năng suy luận mô hình miễn phí.

Foundry Local chạy trên máy lưu trữ tiện ích hoặc kernel của notebook, không phải trên máy tính đang chạy trình duyệt của bạn. Không trỏ `localhost` của Codespace đến mô hình đang chạy trên máy tính xách tay của bạn. Hãy sử dụng một hệ điều hành cục bộ được hỗ trợ cho phương án chạy trên thiết bị.

Không có quy trình mẫu nào yêu cầu thông tin bí mật của mô hình. Đối với kiểm thử đám mây không giám sát, hãy sử dụng danh tính khối lượng công việc liên kết với RBAC và cấu hình môi trường phù hợp; không đưa vào token truy cập cá nhân. Tách biệt kiểm thử ngoại tuyến với kiểm thử thực tế có tính phí chỉ chạy khi chủ động chọn.

## Tài liệu tham khảo API chính thức

| Mục | Tài liệu tham khảo đã kiểm tra |
|---|---|
| Chuyển đổi sang OpenAI SDK, các gói Python và JavaScript | [Hướng dẫn chuyển đổi](https://learn.microsoft.com/azure/foundry/how-to/model-inference-to-openai-migration) |
| Điểm cuối, quản lý phiên bản, phạm vi token và RBAC | [API OpenAI v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle) |
| Tên bản triển khai Phi và cách sử dụng resource-v1 | [Triển khai mô hình bằng Azure CLI hoặc Bicep](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/create-model-deployments) |
| Vòng đời hiện tại của dịch vụ đám mây | [Lịch ngừng cung cấp mô hình](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) |
| `DefaultAzureCredential`, `getBearerTokenProvider` và ứng dụng khách JavaScript | [Các ngôn ngữ được hỗ trợ](https://learn.microsoft.com/azure/foundry/openai/supported-languages) |
| Cài đặt `foundry`, tải mô hình, ID và API cục bộ | [Tài liệu tham khảo CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) |
| Factory ứng dụng khách Python và các bài kiểm tra chuyên biệt | [Triển khai](../../../code/foundry_client.py), [kiểm thử](../../../code/test_foundry_client.py) |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**: Bản dịch này được thực hiện với sự hỗ trợ của AI. Nếu có khác biệt, hãy tham khảo bản gốc tiếng Anh.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->