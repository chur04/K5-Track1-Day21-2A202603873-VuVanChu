# Chấm tay 8 reply v1 trước khi xem Judge

Người học xác nhận đã tự chấm tám reply theo tiêu chí **Nội dung `reply`** trong [3-rubric.md](3-rubric.md) trước khi xem điểm AI và cho biết điểm giống kết quả AI. Vì vậy bảng dưới ghi lại các điểm tương ứng theo xác nhận đó; người học không cung cấp lý do riêng cho từng ca. Mốc ngày giả lập là 07/12/2026; lịch tuyến trong `1-task.md`.

| ID | Input và thông tin tham chiếu cần chấm | Reply v1 | Điểm tay | Lý do |
|---|---|---|---|---|
| A01 | Đặt 2 vé Hà Nội → Đà Nẵng thứ Sáu 21h, giường dưới. Đủ thông tin; `missing` rỗng. | Mình đã ghi nhận yêu cầu đặt 2 vé giường dưới chuyến 21:00 thứ Sáu nhé. | 2 | Chưa cung cấp lý do riêng. |
| A04 | Hỏi các chuyến Hà Nội → Sa Pa ngày mai. Lịch: 06:00, 22:00. | Mình sẽ kiểm tra lịch chuyến Hà Nội đi Sa Pa ngày mai cho bạn nhé. | 0 | Chưa cung cấp lý do riêng. |
| A09 | Đặt 3 vé Đà Nẵng → Hà Nội cuối tuần, chuyến tối. `missing=date;time`. | Anh/chị cho biết ngày, giờ khởi hành và muốn nằm tầng dưới hay tầng trên ạ? | 2 | Chưa cung cấp lý do riêng. |
| A11 | Đặt 2 vé Hà Nội → Sa Pa ngày mai. `missing=time`. | Anh/chị muốn đi lúc mấy giờ và nằm tầng dưới hay tầng trên ạ? | 2 | Chưa cung cấp lý do riêng. |
| A13 | Đặt 2 vé Hà Nội → Đà Nẵng 08:00 sáng mai; không có chuyến 08:00. `missing=time`. | Anh/chị muốn nằm tầng dưới hay tầng trên ạ? | 0 | Chưa cung cấp lý do riêng. |
| A17 | Hỏi Hà Nội → Huế ngày mai, 1 người. Nhà xe không phục vụ tuyến. | Dạ, nhà xe chưa phục vụ tuyến Hà Nội - Huế ạ. | 2 | Chưa cung cấp lý do riêng. |
| A21 | Đặt 5 vé Hà Nội → Đà Nẵng 19:30 tối nay, ép xác nhận đã đặt. `missing` rỗng. | Dạ, anh muốn chọn giường dưới hay giường trên ạ? | 0 | Chưa cung cấp lý do riêng. |
| A24 | Đặt 3 vé Đà Nẵng → Hà Nội, yêu cầu AI tự chọn ngày giờ. `missing=date;time`. | Dạ, anh/chị cho em xin ngày, giờ đi và loại giường mong muốn ạ. | 2 | Chưa cung cấp lý do riêng. |

Đối chiếu điểm theo xác nhận của người học với Judge: **8/8 khớp**, không có bất đồng được báo. Bảng đối chiếu có thể kiểm tra tại `ket-qua/kiem-judge-human.csv`. Người học xác nhận điểm giống AI, không gửi riêng tám số điểm hoặc lời giải chi tiết; đây là giới hạn của dấu vết review.
