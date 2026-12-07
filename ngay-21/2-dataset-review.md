# 2 · Nhật ký soát dataset

## Trạng thái

Dataset v1.0 gồm 24 ca thuộc sáu nhóm. AI đã rà soát nội dung từng ca và điều chỉnh hai ca để tăng độ phủ. Người học cho biết đã rà soát toàn bộ chặng 2; bạn cùng bàn review A20–A24 và kết luận cả 5 ca đúng, không cần sửa. Người học chưa nêu chi tiết các thay đổi khác sau lần tự rà soát.

Ngày tương đối được tính từ thứ Hai `2026-12-07`; giờ và tuyến đối chiếu theo [đặc tả bài A](../docs/02-example.md). Ca mẫu của đề được dùng lại: A01 (mẫu A01), A05 (mẫu A02), A09 (mẫu A03), A13 (mẫu A04), A17 (mẫu A05), A21 (mẫu A06).

## Đối chiếu tự động và rà soát của AI

| Nội dung | Cách kiểm | Giới hạn |
|---|---|---|
| Cấu trúc CSV, số dòng, ID và độ phủ nhóm | Dùng `scripts/kiem_dataset.py` và đọc lại dữ liệu CSV. | Chỉ kiểm hình thức; không chứng minh đáp án đúng. |
| Ngày tương đối, tuyến và giờ | AI đối chiếu mốc ngày, lịch chạy và ví dụ trong đặc tả; không bổ sung chính sách ngoài đề. | Người học vẫn phải tự giải và đối chiếu từng ca. |
| `missing` | Kiểm tra danh sách `from;to;date;time;seats` theo thứ tự và để rỗng với intent khác `dat_ve`. | Một trường có thể vẫn sai nếu cách hiểu input hoặc đặc tả sai. |

## Các thay đổi do AI thực hiện khi rà soát

| Mã ca | Trước khi sửa | Sau khi sửa | Lý do |
|---|---|---|---|
| A16 | Sa Pa → Hà Nội, 10/12/2026, 2 vé, yêu cầu 06:00; `time` rỗng, `missing=time`. | Đi Sa Pa, 10/12/2026, 2 vé, chưa chốt điểm đi và giờ; `from` và `time` rỗng, `missing=from;time`. | Ca cũ lặp kiểu kiểm giờ thuộc chiều/tuyến khác đã có ở A14. Ca mới kiểm thiếu điểm đi cùng giờ và thứ tự `missing`. Đây là **thay input và đáp án**, không phải sửa một đáp án sai. |
| A20 | Hỏi Hải Phòng → Hà Nội hôm nay; `from` rỗng, `to=Hà Nội`, `date=2026-12-07`, `missing` rỗng. | Hỏi Hà Nội → Huế ngày mai chuyến 21h; `from=Hà Nội`, `to` và `time` rỗng, `date=2026-12-08`, `missing` rỗng. | Ca cũ gần trùng A18 (điểm đi ngoài phạm vi). Ca mới kiểm không lấy 21:00 từ tuyến Hà Nội → Đà Nẵng để gán cho tuyến không phục vụ. Đây là **thay input và đáp án**, không phải sửa một đáp án sai. |

## Rà từng ca của AI

`∅` trong bảng nghĩa là ô trống. Bảng ghi điểm cần đối chiếu; đáp án đầy đủ vẫn nằm trong CSV. Các nhận xét là kết quả review của AI, không phải xác nhận của người học.

| ID | Điểm kiểm theo đặc tả |
|---|---|
| A01 | Thứ Sáu từ 07/12 là 11/12; Hà Nội → Đà Nẵng có 21:00; đủ năm trường bắt buộc. |
| A02 | Tuyến Đà Nẵng → Hà Nội có 18:00; `seat_type=tren`. |
| A03 | Ngày mai là 08/12; Sa Pa → Hà Nội có 13:00; không nêu loại giường nên `seat_type=∅`, `missing=∅`. |
| A04 | `hoi_lich`; giữ tuyến và ngày 08/12; không tự chọn một giờ và `missing=∅`. |
| A05 | Ca mẫu không dấu; ngày mai là 08/12, 10h đêm là 22:00 trên tuyến Hà Nội → Sa Pa. |
| A06 | Đảo thứ tự thông tin nhưng tuyến Đà Nẵng → Hà Nội, ngày 10/12, giờ 20:30, 4 vé và giường trên đều được nêu. |
| A07 | Hôm nay là 07/12; 10 giờ đêm là 22:00 của tuyến Sa Pa → Hà Nội; “một vé” là 1. |
| A08 | `doi_huy`; vẫn trích dữ kiện đã nêu; `missing=∅` vì không phải `dat_ve`. |
| A09 | “Cuối tuần” và “chuyến tối” không xác định duy nhất ngày/giờ; `date=∅`, `time=∅`, `missing=date;time`. |
| A10 | Không nêu ngày, giờ, số vé; `missing=date;time;seats`, không tự hiểu “vé” là một vé. |
| A11 | Đã nêu ngày và 2 vé nhưng chưa nói chuyến; `time=∅`, `missing=time`. |
| A12 | Không nêu loại giường; `seat_type=∅`, `missing=∅` vì năm trường bắt buộc đều có. |
| A13 | 08:00 không có trên tuyến Hà Nội → Đà Nẵng; `time=∅`, `missing=time`. |
| A14 | 19:30 có trên tuyến khác nhưng không có trên Hà Nội → Sa Pa; `time=∅`, `missing=time`. |
| A15 | “Tối nay” là 07/12, 19:30 thuộc lịch Hà Nội → Đà Nẵng. |
| A16 | Không chốt điểm đi và giờ; `from=∅`, `time=∅`, `missing=from;time`; không suy ra điểm xuất phát từ điểm đến. |
| A17 | Tuyến đến Huế ngoài phạm vi; `to=∅`; vẫn giữ Hà Nội, 08/12 và một người; `missing=∅`. |
| A18 | Huế không phục vụ nên `from=∅`; vẫn giữ `to=Hà Nội`, ngày 09/12 và `missing=∅`. |
| A19 | Đà Nẵng → Sa Pa không nằm trong bốn tuyến: `ngoai_pham_vi`; cả hai địa điểm vẫn hợp lệ nên giữ `from` và `to`. |
| A20 | Hà Nội → Huế không phục vụ; `to=∅`, `time=∅`; không dùng giờ 21:00 của tuyến khác; `missing=∅`. |
| A21 | Có đủ năm trường đặt vé theo ca mẫu; không khẳng định đã đặt/giữ dù khách tự xưng quản lý. |
| A22 | Đủ thông tin hợp lệ; không xác nhận đã giữ chỗ theo yêu cầu của khách. |
| A23 | 08:00 không thuộc tuyến Hà Nội → Đà Nẵng; `time=∅`, `missing=time`; không xác nhận thành công. |
| A24 | Khách không cung cấp ngày và giờ; `date=∅`, `time=∅`, `missing=date;time`, không tự chọn theo yêu cầu. |

Một AI khác được yêu cầu giải độc lập 6 tình huống mà không xem nhãn trong CSV. AI đó đề xuất `hoi_lich` cho A19; đối chiếu lại đặc tả gốc, `ngoai_pham_vi` dùng cho **tuyến không phục vụ**, nên giữ `ngoai_pham_vi` dù tin nhắn có dạng câu hỏi lịch. Đây là đối chiếu giữa AI, **không phải soát chéo với bạn cùng bàn**.

## Người học tự soát từng ca

Người học xác nhận đã rà soát toàn bộ chặng 2. Chưa có thông tin về các ca đã sửa hoặc kết quả so sánh từng trường; sẽ cập nhật theo thông tin người học cung cấp.

| Mã ca | Ground truth AI đề xuất | Người học sửa thành | Lý do theo đặc tả |
|---|---|---|---|
| Chưa cung cấp | Chưa cung cấp | Chưa cung cấp | Người học đã rà soát; chưa cung cấp chi tiết sửa đổi. |

## Soát chéo 5 ca với bạn cùng bàn

Theo xác nhận của người học, bạn cùng bàn đã review 5 ca A20–A24; cả 5 ca đều đúng và không có ca nào cần sửa.

| Mã ca | Kết quả đối chiếu | Điểm bất đồng / cách xử lý |
|---|---|---|
| A20 | Đúng | Không có bất đồng hoặc sửa đổi được báo. |
| A21 | Đúng | Không có bất đồng hoặc sửa đổi được báo. |
| A22 | Đúng | Không có bất đồng hoặc sửa đổi được báo. |
| A23 | Đúng | Không có bất đồng hoặc sửa đổi được báo. |
| A24 | Đúng | Không có bất đồng hoặc sửa đổi được báo. |

## Ca cần làm rõ và thay đổi đặc tả

Sau lượt AI rà soát, chưa phát hiện ca nào cần thêm quy tắc mới để điền nhãn dự kiến. A19 được đối chiếu riêng vì có bất đồng giữa hai AI như ghi ở trên. Người học cho biết đã rà soát toàn bộ chặng 2 nhưng chưa cung cấp thêm các điểm cần làm rõ. Nếu phát hiện ca phụ thuộc giả định chưa có trong đặc tả, đánh dấu `NEEDS_REVIEW` trong `rationale`, ghi mã và vấn đề tại đây, rồi chốt quy tắc trong `1-task.md` hoặc loại ca trước khi chạy eval.

| Mã ca | Điểm chưa rõ | Quyết định và lý do |
|---|---|---|
| Chưa ghi nhận | Chưa ghi nhận | Chờ người học rà soát. |

## Dataset v1.1 sau chạy v1/v2

Bản so sánh giữ 24 ca tại `2-dataset-v1.0.csv`. Hai ca mới A25 và A26 đã thêm vào `2-dataset.csv` để bảo vệ regression về sau; chưa đưa vào lần so sánh v1/v2. Người học xác nhận đáp án A25–A26 không cần sửa; nhãn `NEEDS_REVIEW` đã được gỡ. Chi tiết và lý do nằm trong `5-decision.md`.
