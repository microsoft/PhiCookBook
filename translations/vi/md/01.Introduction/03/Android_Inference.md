# **Suy luận Phi-3 trên Android**

Hãy cùng khám phá cách bạn có thể thực hiện suy luận với Phi-3-mini trên các thiết bị Android. Phi-3-mini là một dòng mô hình mới của Microsoft, cho phép triển khai các Mô hình Ngôn ngữ Lớn (LLM) trên các thiết bị biên và thiết bị IoT.

## Semantic Kernel và suy luận

[Semantic Kernel](https://github.com/microsoft/semantic-kernel) là một khung ứng dụng cho phép bạn tạo các ứng dụng tương thích với Azure OpenAI Service, các mô hình OpenAI và thậm chí cả các mô hình cục bộ. Nếu bạn chưa biết về Semantic Kernel, chúng tôi khuyên bạn nên xem [Sổ tay công thức Semantic Kernel](https://github.com/microsoft/SemanticKernelCookBook?WT.mc_id=aiml-138114-kinfeylo).

### Truy cập Phi-3-mini bằng Semantic Kernel

Bạn có thể kết hợp mô hình này với Hugging Face Connector trong Semantic Kernel. Tham khảo [Mã mẫu](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/semantickernel?WT.mc_id=aiml-138114-kinfeylo) này.

Theo mặc định, mã này tương ứng với ID mô hình trên Hugging Face. Tuy nhiên, bạn cũng có thể kết nối với một máy chủ mô hình Phi-3-mini được xây dựng cục bộ.

### Gọi các mô hình lượng tử hóa bằng Ollama hoặc LlamaEdge

Nhiều người dùng thích sử dụng các mô hình lượng tử hóa để chạy mô hình cục bộ. [Ollama](https://ollama.com/) và [LlamaEdge](https://llamaedge.com) cho phép người dùng cá nhân gọi các mô hình lượng tử hóa khác nhau:

#### Ollama

Bạn có thể chạy trực tiếp `ollama run Phi-3` hoặc cấu hình ngoại tuyến bằng cách tạo `Modelfile` với đường dẫn đến tệp `.gguf` của bạn.

```gguf
FROM {Add your gguf file path}
TEMPLATE \"\"\"<|user|> .Prompt<|end|> <|assistant|>\"\"\"
PARAMETER stop <|end|>
PARAMETER num_ctx 4096
```

[Mã mẫu](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/ollama?WT.mc_id=aiml-138114-kinfeylo)

#### LlamaEdge

Nếu bạn muốn sử dụng đồng thời các tệp `.gguf` trên đám mây và trên thiết bị biên, LlamaEdge là một lựa chọn tuyệt vời. Bạn có thể tham khảo [mã mẫu](https://github.com/Azure-Samples/Phi-3MiniSamples/tree/main/wasm?WT.mc_id=aiml-138114-kinfeylo) này để bắt đầu.

### Cài đặt và chạy trên điện thoại Android

1. **Tải ứng dụng MLC Chat** (Miễn phí) dành cho điện thoại Android.
2. Tải tệp APK (148MB) và cài đặt trên thiết bị của bạn.
3. Khởi chạy ứng dụng MLC Chat. Bạn sẽ thấy danh sách các mô hình AI, bao gồm Phi-3-mini.

### Chạy Phi-4-mini-reasoning với LiteRT-LM

[Phi-4-mini-reasoning](https://huggingface.co/litert-community/Phi-4-mini-reasoning) hiện có dưới dạng gói `.litertlm` int4 do cộng đồng chuyển đổi, dành cho môi trường chạy trên thiết bị [LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM) của Google. Trên Android, mô hình chạy trên CPU hoặc GPU thông qua ứng dụng [Google AI Edge Gallery](https://github.com/google-ai-edge/gallery) (nhập gói từ Hugging Face ngay trong ứng dụng) hoặc thông qua API Kotlin của LiteRT-LM; cùng gói này cũng chạy trên iOS, macOS, Linux và Windows. Thẻ mô hình liệt kê tốc độ đo được và các lệnh chạy.

Tóm lại, Phi-3-mini mở ra những khả năng thú vị cho AI tạo sinh trên các thiết bị biên, và bạn có thể bắt đầu khám phá các tính năng của mô hình này trên Android.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->