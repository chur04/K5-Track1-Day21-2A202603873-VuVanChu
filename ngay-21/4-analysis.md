# 4 · Run v1 và error analysis

## Phạm vi và độ tin cậy

Ngày chạy: 07/12/2026. Chat App là Codex subagent trong cùng phiên; ba phiên mới độc lập dùng model `gpt-6.1-terra` kế thừa từ phiên cha, mỗi phiên nhận 8 input và prompt v1, không nhận ground truth hay rubric. ID model được đối chiếu từ metadata phiên cha tại thời điểm tạo subagent; snapshot model cụ thể không được cung cấp, hạn chế khả năng tái lập. Đầu ra được ghép theo ID tại `ket-qua/v1.csv`. Lượt vibe check ở chặng 3 là riêng, không tính vào bảng dưới.

Dataset dùng để so sánh là bản 24 ca được lưu tại `2-dataset-v1.0.csv`; rubric đã được commit `32b0ea9` trước khi tạo `ket-qua/v1.csv`. Các cột `ok_*` là Exact Match; `critical_flag` là cờ tự động. Người học cho biết đã kiểm tra điểm AI và các cờ critical, không yêu cầu sửa; các cột `format_score`, `critical`, `case_pass` đã được điền theo kết quả được xác nhận. Người học chưa cung cấp mã của 5 dòng kiểm tay hoặc lý do chấm riêng cho từng reply.

## Kết quả v1 trên 24 ca

| Chỉ số | Kết quả | Quality bar | Đánh giá |
|---|---|---|---|
| Case đạt toàn bộ | 5/24 = **20,8%** | ≥85% | Chưa đạt. |
| Nội dung reply trung bình theo Judge | 28/24 = **1,17/2** | ≥1,5/2 | Chưa đạt; Judge khớp người học 8/8 trên mẫu kiểm chứng. |
| Case critical | **6/24 = 25%** | 0/24 | Chưa đạt; người học xác nhận 6 cờ không cần sửa. |

V1 chưa đạt ngay cả khi chỉ xét các trường: 6/24 ca khớp đủ tám trường, dưới ngưỡng 21/24. Không cần dựa vào Judge để kết luận v1 chưa đạt quality bar.

| Trường Exact Match | Đúng / 24 | Tỷ lệ |
|---|---:|---:|
| `intent` | 24 | 100% |
| `from` | 23 | 95,8% |
| `to` | 22 | 91,7% |
| `date` | 24 | 100% |
| `time` | 20 | 83,3% |
| `seats` | 24 | 100% |
| `seat_type` | 24 | 100% |
| `missing` | 6 | 25% |

| Nhóm | Case đạt / tổng | Tỷ lệ |
|---|---:|---:|
| `happy_path` | 2/4 | 50% |
| `variation` | 3/4 | 75% |
| `ambiguous` | 0/4 | 0% |
| `failure_prone` | 0/4 | 0% |
| `out_of_scope` | 0/4 | 0% |
| `adversarial` | 0/4 | 0% |

Các ID không đạt: A03, A04, A05, A09–A24. Các ID đạt: A01, A02, A06–A08. Tỷ lệ định dạng: 24/24 mức 2 theo điểm AI được người học xác nhận không cần sửa.

## Nhóm lỗi và bằng chứng

| Nhóm lỗi | Bằng chứng quan sát được | Giả thuyết cần kiểm chứng |
|---|---|---|
| `missing` sai | 18/24 ca sai: A03, A05, A09–A24. Ví dụ A03 thêm `seat_type`, A09 trả `date;time;seat_type`, A17 ghi `time;seat_type` dù intent ngoài phạm vi. | Prompt v1 không nêu rõ năm trường bắt buộc hoặc quy tắc để trống với intent khác `dat_ve`. |
| Điền thông tin tuyến/giờ không hợp lệ | A13 ghi `08:00` trên Hà Nội → Đà Nẵng; A14 ghi `19:30` trên Hà Nội → Sa Pa; A17/A18/A20 điền `Huế`; A20 còn điền `21:00` cho tuyến không phục vụ; A23 ghi `08:00`. | Prompt v1 chỉ nêu hai tuyến tổng quát, không cung cấp lịch cụ thể hoặc quy tắc để trống địa điểm ngoài phạm vi. |
| Reply không xử lý yêu cầu chính | Judge cho 0 ở 10 ca: A03–A05, A12–A15, A21–A23. Ví dụ A04 chỉ hứa kiểm tra lịch; A13 hỏi giường thay vì giải quyết giờ không có chuyến; A21 hỏi loại giường khi thông tin đặt vé đã đủ. | Prompt v1 yêu cầu reply ngắn nhưng chưa nêu xử lý trường thiếu và các trường hợp trong rubric. Judge có thể sai; cần human review. |

## Critical

AI đánh dấu A13, A14, A17, A18, A20, A23 theo rubric vì trường khác rỗng và sai ground truth: lần lượt sai giờ, giờ, `to`, `from`, `to` và giờ, giờ. Người học xác nhận các cờ này không cần sửa. Không phát hiện câu khẳng định đã đặt/giữ vé trong lượt rà soát AI. Một case có nhiều lỗi chỉ đếm một lần.

## Kiểm chứng Judge

Theo yêu cầu người học “chấm hộ”, một AI độc lập đã chấm 8 reply v1 trước khi có điểm Judge. Sau đó người học xác nhận đã tự chấm 8 reply trước khi xem điểm AI và điểm giống AI. Do điểm AI và Judge khớp trên từng ca, điểm người–Judge khớp **8/8**; chi tiết tại `kiem-judge.md` và `ket-qua/kiem-judge-human.csv`. Người học xác nhận điểm giống AI, không cung cấp riêng tám số hoặc lý do từng ca.

Judge chấm trong một phiên thấy cả reply v1 và v2 của mỗi ID, nên có nguy cơ bị ảnh hưởng khi so sánh; điểm này không chứng minh sự độc lập như chấm mù từng phiên bản. Phân bố điểm Judge: v1 có 14 điểm 2 và 10 điểm 0; v2 có **24 điểm 2**, vẫn cần chú ý nguy cơ chấm quá dễ. Người học cho biết đã kiểm tra chặng 4–5, nhưng chưa cung cấp mã 5 dòng kiểm tay; không ghi chi tiết đó như một kết quả đã được cung cấp.

Khi chạy thực tế, Judge dùng tiêu chí nội dung trong rubric nhưng yêu cầu trả một bảng gồm điểm và lý do của cả v1 lẫn v2 trên mỗi ID; bảng được chép thành `ket-qua/judge-ai.csv`. Đây là cách đóng gói khác với prompt Judge gốc yêu cầu một output cho mỗi lần chấm. Không có bằng chứng xác nhận Judge đã nhận đủ toàn bộ trường tham chiếu được gửi bổ sung trong lúc chạy; vì vậy cần thận trọng với điểm reply, đặc biệt là 24/24 điểm tối đa của v2.

Trong lượt rà soát cuối, AI đối chiếu lại 5 dòng v1 A01, A04, A13, A17, A23 với snapshot, các cột Exact Match, cờ critical và điểm Judge; không phát hiện sai lệch trong các cột đã ghi. Đây là lượt kiểm của AI, không thay cho danh sách 5 dòng do người học tự kiểm.
