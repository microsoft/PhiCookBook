# Đánh giá suy luận diễn dịch và suy luận tìm lời giải thích với Phi-4-mini-reasoning

Trước khi chạy các lệnh thiết lập, hãy tải [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) và [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) rồi lưu cả hai vào cùng thư mục với notebook. Sử dụng thư mục đó làm thư mục làm việc của kernel notebook.

Mẫu này đo lường khả năng xử lý suy luận **logic** của Phi-4-mini-reasoning, không phải toán học, và chỉ ra cách phát hiện *nơi* nó thất bại. Nó sử dụng hai bộ chuẩn nhỏ, mở được xây dựng từ các sự thật và quy tắc tổng hợp:

| Nhiệm vụ | Câu hỏi | Bộ dữ liệu |
|---|---|---|
| **Diễn dịch** | Dựa trên các sự thật và quy tắc đã cho, một phát biểu là Đúng hay Sai? | [PARARULE-Plus](https://huggingface.co/datasets/qbao775/PARARULE-Plus), độ sâu 2-5 (MIT) |
| **Diễn giải ngược** | Cho các sự kiện, quy tắc và một quan sát không phù hợp, sự kiện thiếu đơn lẻ nào giải thích điều đó? | [AbductionRules](https://github.com/Strong-AI-Lab/AbductionRules), *Simple* split (MIT) |

Mã đánh giá kết nối với bất kỳ **điểm cuối tương thích OpenAI** nào, nên nó chạy nguyên bản trên [Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli), Ollama, vLLM hoặc triển khai Microsoft Foundry.

## Tệp

| Tệp | Công dụng |
|---|---|
| [phi4_logical_reasoning_eval.ipynb](./phi4_logical_reasoning_eval.ipynb) | 📓 Hướng dẫn từng bước: chọn điểm cuối, tải dữ liệu, chạy, đọc phân tích độ chính xác và lỗi (80 mục, vài phút trên một GPU) |
| [reasoning_eval.py](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/reasoning_eval.py) | Tải dữ liệu, lời nhắc, phân tích câu trả lời, chấm điểm và phân loại lỗi. Cũng là công cụ dòng lệnh cho các lần chạy lớn hơn |
| [requirements.txt](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/requirements.txt) | `openai`, `pandas` |

## Bắt đầu nhanh

Thực hiện các bước bắt đầu nhanh từ thư mục `md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval` trong kho mã. Thư mục này chứa `reasoning_eval.py` và `requirements.txt`. Mở [sổ tay gốc](./phi4_logical_reasoning_eval.ipynb) để chạy bài đánh giá từ thư mục đó. Nếu mở sổ tay đã dịch, hãy đặt thư mục làm việc của kernel thành thư mục trên trước khi chạy các ô.

Chạy các lệnh CLI độc lập từ thư mục bài học gốc [LogicalReasoningEval](../../../../../../../md/02.Application/03.AdvancedReasoning/Phi4/LogicalReasoningEval/).

```bash
pip install -r requirements.txt

# 1. Start an OpenAI-compatible server, for example with vLLM
vllm serve microsoft/Phi-4-mini-reasoning --max-model-len 16384 --served-model-name phi-4-mini-reasoning

# 2. Run the full evaluation (200 deductive + 200 abductive items)
python reasoning_eval.py --model phi-4-mini-reasoning --base-url http://localhost:8000/v1 \
    --per-depth 50 --per-domain 100 \
    --temperature 0.8 --top-p 0.95 --max-tokens 12288 --out results.jsonl
```

Với Foundry Local hoặc Ollama, xem ô đầu tiên của notebook. Tệp kiểm thử được tải một lần từ các nguồn trên và lưu trong `./data`. Mẫu được lấy với hạt giống cố định, nên mỗi mô hình thấy cùng các mục.

## Kết quả

Chạy đầy đủ: 200 mục suy diễn (50 mỗi độ sâu, cân bằng Đúng/Sai) và 200 mục diễn giải ngược (100 Động vật, 100 Con người), phục vụ bằng vLLM trên một A100.

* **Phi-4-mini-reasoning**: cài đặt lấy mẫu từ thẻ mô hình (nhiệt độ 0.8, top-p 0.95), `max_tokens` 12288, trung bình ± độ lệch chuẩn qua 3 lần chạy.
* **Phi-4-mini-instruct**: cùng lời nhắc, giải mã tham lam, `max_tokens` 4096, 1 lần chạy, đưa vào làm cơ sở không suy diễn.

| Phân đoạn | n | Phi-4-mini-reasoning | Phi-4-mini-instruct |
|---|---:|---:|---:|
| **Diễn giải ngược (tất cả)** | 200 | **88.2 ± 3.3** | 64.0 |
| Diễn giải ngược / Động vật | 100 | 87.3 ± 7.2 | 66.0 |
| Diễn giải ngược / Con người | 100 | 89.0 ± 1.7 | 62.0 |
| **Suy diễn (tất cả)** | 200 | 74.0 ± 2.8 | **78.5** |
| Suy diễn / độ sâu 2 | 50 | 82.0 ± 2.0 | 80.0 |
| Suy diễn / độ sâu 3 | 50 | 78.0 ± 6.0 | 74.0 |
| Suy diễn / độ sâu 4 | 50 | 66.0 ± 4.0 | 84.0 |
| Suy diễn / độ sâu 5 | 50 | 70.0 ± 4.0 | 76.0 |
| Suy diễn / quy tắc **có phủ định** | 93 | **56.3 ± 3.8** | 64.5 |
| Suy luận / luật không phủ định | 107 | 89.4 ± 1.9 | 90.7 |

Đây là các mẫu nhỏ (n = 50 cho mỗi độ sâu), nên coi sự khác biệt vài điểm là tiếng ồn.

### Những gì các con số thể hiện

1. **Phép suy luận abduction là nơi mô hình suy luận thực sự hữu ích** (+24 điểm). Lỗi chính của mô hình chỉ dẫn không phải là đoán sai. Trong 52 trên 200 trường hợp, nó trả lời `None`, khăng khăng rằng quan sát đã theo trước và từ chối tiền đề của nhiệm vụ. Phi-4-mini-reasoning gần như không bao giờ làm vậy.
2. **Phủ định là điểm yếu của suy luận suy diễn.** Không có phủ định, hai mô hình gần đạt 90%. Với các quy tắc như `If someone is not big then they are poor`, phải được đọc dưới giả thiết thế giới đóng (*không thể suy ra* nghĩa là *sai*), Phi-4-mini-reasoning giảm xuống 56%, gần như ngẫu nhiên. Các dấu vết cho thấy nó pha trộn cách đọc thế giới đóng và mở ("con mèo có thể không mạnh") trong cùng một chuỗi.
3. **Nghĩ nhiều hơn là dấu hiệu cảnh báo.** Qua ba lần chạy, chiều dài hoàn thành trung vị của các câu trả lời *sai* là 2.6× câu trả lời đúng đối với các mục suy diễn (3,912 so với 1,516 token) và 4.2× đối với các mục abduction (7,076 so với 1,667). Ngân sách token là tín hiệu tin cậy rẻ tiền: các dấu vết dài đáng được xem xét lại hoặc thử lại.
4. **Cắt bớt hiếm xảy ra ở 12k token** (4-8 trên 400 lần chạy mỗi lần). Với ngân sách `max_tokens` nhỏ hơn, nó trở thành nguồn lỗi thực sự, vì vậy hãy kiểm tra `finish_reason` trước khi đổ lỗi cho mô hình. Một phản hồi bị cắt ở `max_tokens` chỉ được tính nếu nó đã viết xong dòng trả lời cuối cùng của mình.
5. **Phân tích cú pháp một cách đề phòng.** Trong 2-5% phản hồi, Phi-4-mini-reasoning đóng suy luận của nó bằng một thẻ bị lỗi cú pháp (ví dụ `</roll`) rồi sau đó đưa ra một dòng `Final answer:` bình thường. Trình phân tích cú pháp đọc dòng trả lời cuối cùng thay vì dựa vào một `</think>` đúng dạng, và chúng hoạt động dù máy chủ có trả thẻ `<think>` mở hay không.

## Các loại lỗi

`reasoning_eval.py` đánh dấu mọi câu trả lời sai, do đó bạn có thể đếm các chế độ lỗi thay vì phải đọc 400 dấu vết:

| Nhiệm vụ | Loại lỗi | Ý nghĩa |
|---|---|---|
| suy diễn | `false_positive` / `false_negative` | trả lời Đúng cho câu sai / Sai cho câu đúng |
| abduction | `wrong_attribute` | đúng thực thể, sai thuộc tính |
| abduction | `wrong_entity` | một sự kiện về thực thể khác |
| abduction | `restated_known_fact` | "giải thích" quan sát bằng một sự kiện đã có trong ngữ cảnh |
| abduction | `denied_missing_fact` | trả lời "Không có", cho rằng quan sát đã theo |
| cả hai | `truncated` / `no_answer` | dừng tại `max_tokens`, hoặc không có dòng cuối cùng phân tích được |

## Điều chỉnh mẫu

* **Mô hình khác**: thay đổi `MODEL` (hoặc `--model`). Phi-4-reasoning, Phi-4-reasoning-plus và các điểm kiểm tra tinh chỉnh hoạt động miễn là chúng được phục vụ qua API tương thích với OpenAI.
* **Dữ liệu của bạn**: viết một bộ tải trả về các đối tượng `Example` (`context`, `question`, `answer`). Các lời nhắc, bộ phân tích và báo cáo giữ nguyên.
* **Chạy lớn hơn**: tăng `per_depth` / `per_domain`. Mỗi độ sâu PARARULE-Plus có khoảng 2.700 mục kiểm tra và mỗi miền AbductionRules có khoảng 600 ngữ cảnh.

## Hạn chế

* Dữ liệu dựa trên quy tắc tổng hợp kiểm tra việc tuân theo quy tắc, không phải kiến thức thế giới. Không đọc điểm số như khả năng lập luận tổng quát.
* Điểm abductive là sự khớp chính xác sau khi chuẩn hóa. Phần *Simple* có một lời giải thích hợp lệ duy nhất cho mỗi quan sát, điều này giữ cho kết quả công bằng, nhưng các phần bị nhiễu sẽ cần một bộ kiểm tra xác minh xem một thực tế dự đoán có thực sự hàm nghĩa quan sát hay không.
* Kết quả trên đến từ một mẫu lời nhắc duy nhất. Cách diễn đạt lời nhắc ảnh hưởng đến cả hai mô hình, đặc biệt là cách giải thích giả định thế giới đóng.

## Tham khảo

* Qiming Bao, Alex Yuxuan Peng, Tim Hartill, Neset Tan, Zhenyun Deng, Michael Witbrock and Jiamou Liu. 2022. *Multi-Step Deductive Reasoning Over Natural Language: An Empirical Study on Out-of-Distribution Generalisation.* IJCLR-NeSy 2022. (PARARULE-Plus)
* Nathan Young, Qiming Bao, Joshua Bensemann and Michael Witbrock. 2022. *AbductionRules: Training Transformers to Explain Unexpected Inputs.* Findings of ACL 2022.
* [Thẻ mô hình Phi-4-mini-reasoning](https://huggingface.co/microsoft/Phi-4-mini-reasoning) và [báo cáo kỹ thuật](https://huggingface.co/microsoft/Phi-4-mini-reasoning/blob/main/Phi-4-Mini-Reasoning.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->