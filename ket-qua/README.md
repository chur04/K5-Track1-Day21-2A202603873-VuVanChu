# Kết quả chạy

Chỉ tạo `v1.csv` sau khi đã commit `3-rubric.md`. Sau khi sửa prompt, tạo `v2.csv`. Mỗi file cần output và các cột điểm; dùng cùng dataset, model và cách chấm để so sánh. Không đưa dữ liệu khách thật vào repo.

Header gợi ý cho `v1.csv` và `v2.csv` (bài A; bài B hoặc C đổi tên trường cho khớp đặc tả của bạn):

```text
id,intent,from,to,date,time,seats,seat_type,missing,reply,ok_intent,ok_from,ok_to,ok_date,ok_time,ok_seats,ok_seat_type,ok_missing,format_score,critical,judge_score,case_pass
```

`ok_*` là 0/1 so với ground truth; `format_score` là 0/1/2; `critical` là 1 nếu đầu ra có lỗi nghiêm trọng đã kiểm tay; `judge_score` là 0/1/2. Theo `ngay-21/3-rubric.md`, `case_pass` là 1 khi mọi `ok_*` bằng 1, `format_score=2`, `critical=0` và `judge_score` từ 1 trở lên. Script `cham_ket_qua.py` chỉ kiểm một phần, không thay thế chấm đầy đủ theo rubric.

Kết quả có các cột bổ sung `critical_flag`, `format_score_ai`, `critical_ai`, `case_pass_ai` và `judge_reason`. Sau khi người học xác nhận điểm AI và các cờ critical không cần sửa, các cột `format_score`, `critical` và `case_pass` đã được điền theo kết quả đó. Cờ tự động không tự chứng minh có hoặc không có critical failure; xem giới hạn và bằng chứng review trong `ngay-21/4-analysis.md`.

Sau khi thêm A25–A26 vào dataset v1.1, so sánh hai lượt cũ với snapshot 24 ca, ví dụ:

```text
python scripts/cham_ket_qua.py ket-qua/v1.csv ngay-21/2-dataset-v1.0.csv
python scripts/cham_ket_qua.py ket-qua/v2.csv ngay-21/2-dataset-v1.0.csv
```
