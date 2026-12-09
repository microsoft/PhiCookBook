# AGENTS.md

## Tổng quan dự án

PhiCookBook là một kho sách nấu ăn toàn diện chứa các ví dụ thực hành, hướng dẫn và tài liệu để làm việc với dòng sản phẩm Small Language Models (SLMs) của Microsoft thuộc họ Phi. Kho lưu trữ trình bày nhiều trường hợp sử dụng khác nhau bao gồm suy luận, tinh chỉnh, định lượng, các triển khai RAG, và các ứng dụng đa phương thức trên nhiều nền tảng và khung làm việc khác nhau.

**Công nghệ chính:**
- **Ngôn ngữ:** Python, C#/.NET, JavaScript/Node.js
- **Khung làm việc:** ONNX Runtime, PyTorch, Transformers, MLX, OpenVINO, Semantic Kernel
- **Nền tảng:** Microsoft Foundry, Foundry Local, Hugging Face, Ollama
- **Loại mô hình:** Phi-3, Phi-3.5, Phi-4 (biến thể văn bản, thị giác, đa phương thức, suy luận)

**Cấu trúc kho lưu trữ:**
- `/code/` - Ví dụ mã làm việc và triển khai mẫu
- `/md/` - Tài liệu chi tiết, hướng dẫn và chỉ dẫn cách làm  
- `/translations/` - Dịch đa ngôn ngữ (hơn 50 ngôn ngữ thông qua quy trình tự động)
- `/.devcontainer/` - Cấu hình container phát triển (Python 3.12 với Ollama)

## Thiết lập môi trường phát triển

### Sử dụng GitHub Codespaces hoặc Dev Containers (Khuyến nghị)

1. Mở trong GitHub Codespaces (nhanh nhất):
   - Nhấp vào huy hiệu "Open in GitHub Codespaces" trong README
   - Container tự động cấu hình với Python 3.12 và Ollama với Phi-3

2. Mở trong VS Code Dev Containers:
   - Sử dụng huy hiệu "Open in Dev Containers" từ README
   - Container yêu cầu tối thiểu 16GB bộ nhớ máy chủ

### Thiết lập cục bộ

**Yêu cầu trước:**
- Python 3.12 hoặc mới hơn
- .NET 8.0 SDK (cho ví dụ C#)
- Node.js 18+ và npm (cho ví dụ JavaScript)
- Khuyến cáo tối thiểu 16GB RAM

**Cài đặt:**
```bash
git clone https://github.com/microsoft/PhiCookBook.git
cd PhiCookBook
```

**Cho ví dụ Python:**
Điều hướng đến các thư mục ví dụ cụ thể và cài đặt các phụ thuộc:
```bash
cd code/<example-directory>
pip install -r requirements.txt  # if requirements.txt exists
```

**Cho ví dụ .NET:**
```bash
cd md/04.HOL/dotnet/src
dotnet restore LabsPhi.sln
dotnet build LabsPhi.sln
```

**Cho ví dụ JavaScript/Web:**
```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Start development server
npm run build  # Build for production
```

## Tổ chức kho lưu trữ

### Ví dụ mã (`/code/`)

- **01.Introduce/** - Mẫu giới thiệu cơ bản và bắt đầu sử dụng
- **03.Finetuning/** và **04.Finetuning/** - Ví dụ tinh chỉnh với nhiều phương pháp
- **03.Inference/** - Ví dụ suy luận trên các phần cứng khác nhau (AIPC, MLX)
- **06.E2E/** - Mẫu ứng dụng đầu-cuối
- **07.Lab/** - Triển khai phòng thí nghiệm/thử nghiệm
- **08.RAG/** - Mẫu Tạo sinh Tăng cường Truy xuất
- **09.UpdateSamples/** - Mẫu cập nhật mới nhất

### Tài liệu (`/md/`)

- **01.Introduction/** - Hướng dẫn giới thiệu, thiết lập môi trường, hướng dẫn nền tảng
- **02.Application/** - Mẫu ứng dụng theo loại (Văn bản, Mã, Thị giác, Âm thanh, vv)
- **02.QuickStart/** - Hướng dẫn bắt đầu nhanh cho Microsoft Foundry và OpenAI SDK (`GitHubModel_QuickStart.md` đã được di chuyển sau khi GitHub Models nghỉ hưu)
- **03.FineTuning/** - Tài liệu và hướng dẫn tinh chỉnh
- **04.HOL/** - Phòng thí nghiệm thực hành (bao gồm ví dụ .NET)

### Định dạng tệp tin

- **Jupyter Notebooks (`.ipynb`)** - Hướng dẫn Python tương tác được đánh dấu 📓 trong README
- **Python Scripts (`.py`)** - Ví dụ Python độc lập
- **C# Projects (`.csproj`, `.sln`)** - Ứng dụng và mẫu .NET
- **JavaScript (`.js`, `package.json`)** - Ví dụ web và Node.js
- **Markdown (`.md`)** - Tài liệu và hướng dẫn

## Làm việc với các ví dụ

### Chạy Jupyter Notebooks

Hầu hết các ví dụ được cung cấp dưới dạng Jupyter notebooks:
```bash
pip install jupyter notebook
jupyter notebook  # Opens browser interface
# Navigate to desired .ipynb file
```

### Chạy Python Scripts

```bash
cd code/<example-directory>
pip install -r requirements.txt
python <script-name>.py
```

### Chạy ví dụ .NET

```bash
cd md/04.HOL/dotnet/src/<project-name>
dotnet run
```

Hoặc xây dựng toàn bộ giải pháp:
```bash
cd md/04.HOL/dotnet/src
dotnet run --project <project-name>
```

### Chạy ví dụ JavaScript/Web

```bash
cd code/08.RAG/rag_webgpu_chat
npm install
npm run dev  # Development with hot reload
```

## Kiểm thử

Kho lưu trữ này chứa mã ví dụ và hướng dẫn thay vì một dự án phần mềm truyền thống có các bài kiểm tra đơn vị. Việc xác thực thường được thực hiện bằng:

1. **Chạy các ví dụ** - Mỗi ví dụ nên chạy không lỗi
2. **Xác minh đầu ra** - Kiểm tra phản hồi của mô hình có phù hợp
3. **Theo dõi hướng dẫn** - Các hướng dẫn từng bước nên hoạt động như tài liệu

**Phương pháp xác thực phổ biến:**
- Thử thực thi ví dụ trong môi trường mục tiêu
- Xác minh các phụ thuộc được cài đặt đúng
- Kiểm tra mô hình được tải/xuống thành công
- Xác nhận hành vi mong đợi khớp với tài liệu

## Phong cách mã và Quy ước

### Hướng dẫn chung

- Ví dụ phải rõ ràng, có chú thích đầy đủ, mang tính giáo dục
- Tuân theo quy ước ngôn ngữ cụ thể (PEP 8 cho Python, chuẩn C# cho .NET)
- Giữ ví dụ tập trung vào minh họa các khả năng cụ thể của mô hình Phi
- Bao gồm chú thích giải thích các khái niệm chính và tham số riêng của mô hình

### Tiêu chuẩn tài liệu

**Định dạng URL:**
- Sử dụng định dạng `[text](../../url)` không có khoảng trắng thừa
- Liên kết tương đối: Dùng `./` cho thư mục hiện tại, `../` cho thư mục cha
- Không dùng khu vực quốc gia trong URLs (tránh `/en-us/`, `/en/`)

**Hình ảnh:**
- Lưu tất cả hình ảnh trong thư mục `/imgs/`
- Dùng tên mô tả với ký tự tiếng Anh, số và dấu gạch ngang
- Ví dụ: `phi-3-architecture.png`

**Tệp Markdown:**
- Tham chiếu các ví dụ làm việc thực tế trong thư mục `/code/`
- Duy trì tài liệu đồng bộ với thay đổi mã
- Dùng biểu tượng 📓 để đánh dấu liên kết notebook Jupyter trong README

### Tổ chức tệp

- Ví dụ mã trong thư mục `/code/` được tổ chức theo chủ đề/tính năng
- Tài liệu trong `/md/` phản ánh cấu trúc mã khi có thể
- Giữ các tệp liên quan (notebook, script, cấu hình) cùng nhau trong các thư mục con

## Hướng dẫn Pull Request

### Trước khi gửi

1. **Fork kho lưu trữ** vào tài khoản của bạn
2. **Phân loại PR theo loại:**
   - Sửa lỗi trong một PR
   - Cập nhật tài liệu trong PR khác
   - Ví dụ mới tạo các PR riêng biệt
   - Sửa lỗi chính tả có thể gộp chung

3. **Giải quyết xung đột hợp nhất:**
   - Cập nhật nhánh `main` cục bộ trước khi sửa đổi
   - Đồng bộ thường xuyên với nhánh gốc

4. **PR dịch thuật:**
   - Phải bao gồm bản dịch cho TẤT CẢ các tệp trong thư mục
   - Duy trì cấu trúc đồng nhất với ngôn ngữ gốc

### Các kiểm tra bắt buộc

PR tự động chạy các workflow GitHub để xác nhận:

1. **Xác nhận đường dẫn tương đối** - Tất cả liên kết nội bộ phải hoạt động
   - Kiểm tra liên kết cục bộ: Ctrl+Click trong VS Code
   - Dùng gợi ý đường dẫn từ VS Code (`./` hoặc `../`)

2. **Kiểm tra khu vực URL** - URL web không được chứa khu vực quốc gia
   - Loại bỏ `/en-us/`, `/en/` hoặc mã ngôn ngữ khác
   - Dùng URL quốc tế chung

3. **Kiểm tra URL hỏng** - Tất cả URL phải trả về trạng thái 200
   - Xác minh liên kết có thể truy cập trước khi gửi
   - Lưu ý: Một số lỗi có thể do hạn chế mạng

### Định dạng tiêu đề PR

```
[component] Brief description
```

Ví dụ:
- `[docs] Add Phi-4 inference tutorial`
- `[code] Fix ONNX Runtime integration example`
- `[translation] Add Japanese translation for intro guides`

## Mẫu phát triển phổ biến

### Làm việc với mô hình Phi

**Tải mô hình:**
- Ví dụ sử dụng nhiều khung: Transformers, ONNX Runtime, MLX, OpenVINO
- Mô hình thường được tải xuống từ Hugging Face hoặc Azure, hoặc chạy cục bộ với Foundry Local
- Kiểm tra khả năng tương thích của mô hình với phần cứng của bạn (CPU, GPU, NPU)

**Mẫu suy luận:**
- Sinh văn bản: Hầu hết ví dụ dùng biến thể chat/hướng dẫn
- Thị giác: Phi-3-vision và Phi-4-multimodal cho nhận thức hình ảnh
- Âm thanh: Phi-4-multimodal hỗ trợ đầu vào âm thanh
- Suy luận: biến thể Phi-4-reasoning cho các tác vụ suy luận nâng cao

### Ghi chú theo nền tảng

**Microsoft Foundry:**
- Yêu cầu đăng ký Azure và khóa API
- Xem `/md/02.QuickStart/AzureAIFoundry_QuickStart.md`

**GitHub Models (đã nghỉ hưu):**
- GitHub Models nghỉ hưu vào ngày 30 tháng 7 năm 2026, và SDK beta `azure-ai-inference` vào ngày 26 tháng 8 năm 2026; không thêm mẫu mới dùng chúng
- Thay vào đó sử dụng SDK `openai` với endpoint Microsoft Foundry (`https://<resource>.openai.azure.com/openai/v1/`) hoặc Foundry Local
- Xem `/md/02.QuickStart/GitHubModel_QuickStart.md`

**Suy luận cục bộ:**
- ONNX Runtime: Đa nền tảng, tối ưu hóa suy luận
- Ollama: Quản lý mô hình cục bộ dễ dàng (cấu hình sẵn trong container dev)
- Apple MLX: Tối ưu cho Apple Silicon

## Xử lý sự cố

### Vấn đề phổ biến

**Vấn đề bộ nhớ:**
- Mô hình Phi yêu cầu RAM lớn (đặc biệt quan trọng với biến thể thị giác/đa phương thức)
- Dùng mô hình đã định lượng cho môi trường hạn chế tài nguyên
- Xem `/md/01.Introduction/04/QuantifyingPhi.md`

**Xung đột phụ thuộc:**
- Ví dụ Python có thể yêu cầu phiên bản cụ thể
- Sử dụng môi trường ảo cho từng ví dụ
- Kiểm tra các file `requirements.txt` riêng lẻ

**Lỗi tải mô hình:**
- Mô hình lớn có thể hết thời gian chờ trên kết nối chậm
- Cân nhắc dùng môi trường đám mây (Codespaces, Azure)
- Kiểm tra bộ nhớ đệm Hugging Face: `~/.cache/huggingface/`

**Vấn đề dự án .NET:**
- Đảm bảo đã cài đặt .NET 8.0 SDK
- Dùng `dotnet restore` trước khi xây dựng
- Một số dự án có cấu hình cụ thể cho CUDA (Debug_Cuda)

**Ví dụ JavaScript/Web:**
- Dùng Node.js 18+ để tương thích
- Xóa `node_modules` và cài đặt lại nếu vấn đề vẫn còn
- Kiểm tra bảng điều khiển trình duyệt về vấn đề tương thích WebGPU

### Nhận trợ giúp

- **Discord:** Tham gia Microsoft Foundry Community Discord
- **GitHub Issues:** Báo lỗi và vấn đề trong kho lưu trữ
- **GitHub Discussions:** Hỏi đáp và chia sẻ kiến thức

## Bối cảnh bổ sung

### AI có trách nhiệm

Tất cả việc sử dụng mô hình Phi phải tuân theo các nguyên tắc AI có trách nhiệm của Microsoft:
- Công bằng, đáng tin cậy, an toàn
- Quyền riêng tư và bảo mật  
- Bao gồm, minh bạch, có trách nhiệm giải trình
- Dùng Azure AI Content Safety cho các ứng dụng sản xuất
- Xem `/md/01.Introduction/01/01.AISafety.md`

### Dịch thuật

- Hỗ trợ hơn 50 ngôn ngữ thông qua GitHub Action tự động
- Bản dịch trong thư mục `/translations/`
- Được duy trì bởi quy trình hợp tác dịch thuật
- Không chỉnh sửa thủ công các tệp dịch (tự động tạo)

### Đóng góp

- Tuân thủ hướng dẫn trong `CONTRIBUTING.md`
- Đồng ý thỏa thuận giấy phép đóng góp (CLA)
- Tuân thủ quy tắc ứng xử mã nguồn mở của Microsoft
- Giữ bảo mật và thông tin nhạy cảm không nằm trong các commit

### Hỗ trợ đa ngôn ngữ

Đây là kho đa ngôn ngữ với các ví dụ trong:
- **Python** - Quy trình ML/AI, notebook Jupyter, tinh chỉnh
- **C#/.NET** - Ứng dụng doanh nghiệp, tích hợp ONNX Runtime
- **JavaScript** - AI trên web, suy luận trình duyệt với WebGPU

Chọn ngôn ngữ phù hợp nhất với trường hợp sử dụng và mục tiêu triển khai của bạn.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->