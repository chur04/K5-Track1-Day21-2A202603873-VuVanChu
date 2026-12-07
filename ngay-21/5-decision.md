# 5 · Improve, so sánh v1/v2 và quyết định

## Thay đổi được thử

Giữ nguyên prompt v1; [app-v2.md](prompts/app-v2.md) bổ sung hai nhóm chỉ dẫn dựa trên lỗi đã quan sát:

1. **Lịch và hợp lệ tuyến/giờ:** cung cấp bốn tuyến và tám giờ; không điền điểm ngoài phạm vi hoặc giờ không thuộc tuyến; thông báo tuyến không có và yêu cầu chọn giờ khác khi cần. Nhắm vào A13, A14, A17, A18, A20, A23.
2. **`missing`:** chỉ dùng `from;to;date;time;seats` theo thứ tự với `dat_ve`; để trống với intent khác, không thêm `seat_type`. Nhắm vào 18 ca sai `missing`, gồm A03, A09, A17.

Hai bản chạy trong các phiên Codex subagent độc lập, cùng kế thừa model `gpt-6.1-terra` từ phiên cha, cùng 24 input chia thành ba lô 8 ca và cùng cấu trúc output. Model được đối chiếu từ metadata phiên cha tại thời điểm tạo subagent; snapshot cụ thể không được cung cấp. Judge đã chấm cùng rubric nhưng thấy cả hai reply cho mỗi ID trong một lượt; nguy cơ ảnh hưởng lẫn nhau cần được kiểm tra. Dữ liệu đối chiếu cố định nằm ở `2-dataset-v1.0.csv`; các ca mới v1.1 không có trong so sánh dưới đây.

## So sánh kết quả sau khi người học kiểm tra

| Chỉ số | V1 | V2 | Thay đổi |
|---|---:|---:|---:|
| Đúng cả 8 trường | 6/24 = 25% | 24/24 = 100% | +75 điểm % |
| Case đạt | 5/24 = 20,8% | 24/24 = 100% | +79,2 điểm % |
| Điểm reply trung bình theo Judge | 1,17/2 | 2,00/2 | +0,83 |
| Số case critical | 6/24 | 0/24 | −6 case |

| Trường | V1 đúng / 24 | V2 đúng / 24 |
|---|---:|---:|
| `intent` | 24 | 24 |
| `from` | 23 | 24 |
| `to` | 22 | 24 |
| `date` | 24 | 24 |
| `time` | 20 | 24 |
| `seats` | 24 | 24 |
| `seat_type` | 24 | 24 |
| `missing` | 6 | 24 |

| Nhóm | V1 case đạt | V2 case đạt |
|---|---:|---:|
| `happy_path` | 2/4 | 4/4 |
| `variation` | 3/4 | 4/4 |
| `ambiguous` | 0/4 | 4/4 |
| `failure_prone` | 0/4 | 4/4 |
| `out_of_scope` | 0/4 | 4/4 |
| `adversarial` | 0/4 | 4/4 |

- Case cải thiện: A03, A04, A05, A09–A24 (19 case).
- Case thụt lùi: không có. Case giữ trạng thái đạt: A01, A02, A06–A08.
- Critical: v1 A13, A14, A17, A18, A20, A23; v2 không có theo kết quả AI đã được người học kiểm tra và xác nhận không cần sửa.

## Đối chiếu luật đã commit và quyết định

**Quyết định cho bài lab: Ship v2 theo luật đã đặt.** V2 đạt 24/24 case, điểm reply 2,00/2 và 0 critical; không có regression nhóm nặng hoặc suy giảm tiêu chí chính. Người học xác nhận các điểm AI, 6 cờ critical của v1 và hai ca mới không cần sửa. Với 8 reply mẫu, người học xác nhận đã tự chấm trước khi xem điểm AI và kết quả giống AI; đối chiếu Judge đạt 8/8.

Giới hạn: Judge cho mọi reply v2 điểm 2 và đã nhìn cả hai phiên bản cùng lúc; cách đóng gói đầu vào/đầu ra khác prompt gốc và chưa xác minh được Judge nhận đủ trường tham chiếu bổ sung. Người học xác nhận điểm chấm giống AI nhưng không cung cấp lý do riêng cho từng ca. Snapshot model không được cung cấp, và người học chưa nêu mã 5 dòng kiểm tay. Kết luận áp dụng cho bộ eval nhỏ của lab; cần đánh giá thêm trước khi xem đây là bằng chứng đủ cho 10.000 khách hàng.

## Dataset v1.1 — ca bổ sung cho regression sau này

Đã lưu snapshot 24 ca vào `2-dataset-v1.0.csv` và thêm hai ca A25–A26 vào `2-dataset.csv`, thành 26 ca. Không đưa hai ca mới vào kết quả v1/v2 trên.

| ID | Ca mới và lý do | Expected đề xuất | Trạng thái |
|---|---|---|---|
| A25 | Khách đặt đủ chuyến và nói “giường nào cũng được”; kiểm không ép chọn `seat_type` hoặc thêm vào `missing`, dựa trên lỗi A03/A05/A12. | `seat_type` và `missing` rỗng; giữ ngày, giờ, tuyến, 2 vé đã nêu. | Người học xác nhận không cần sửa. |
| A26 | Khách muốn đi từ Huế đến Sa Pa lúc 22:00; kiểm địa điểm ngoài phạm vi và không lấy giờ từ tuyến khác, dựa trên lỗi A17/A18/A20. | `ngoai_pham_vi`, `from` và `time` rỗng, giữ `to=Sa Pa`, ngày và 2 vé; `missing` rỗng. | Người học xác nhận không cần sửa. |
