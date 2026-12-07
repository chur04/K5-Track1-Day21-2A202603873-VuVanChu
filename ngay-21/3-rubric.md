# 3 · Rubric, graders và quality bar — bài A

## Vibe check: 5 input

Ngày thực hiện: 07/12/2026. Một Codex subagent trong phiên riêng đóng vai App, nhận nguyên văn `prompts/app-v1.md` và chỉ 5 input A01, A09, A14, A19, A23; không nhận ground truth hoặc rubric. Yêu cầu bổ sung khi gửi lô là trả một JSON object cho mỗi ID. Đây là lượt thăm dò, **không phải** kết quả chạy toàn dataset trong `ket-qua/v1.csv`.

Model/phiên bản cụ thể của subagent chưa được xác nhận trong phiên. Cần ghi rõ công cụ, model và phiên bản của Chat App được chọn trước khi chạy v1/v2; nếu khác môi trường thăm dò, giữ rõ sự khác biệt khi diễn giải kết quả.

Đầu ra quan sát được (nguyên văn, `null` biểu thị App trả giá trị rỗng):

```jsonl
{"id":"A01","intent":"dat_ve","from":"Hà Nội","to":"Đà Nẵng","date":null,"time":"21:00","seats":2,"seat_type":"duoi","missing":"date","reply":"Bạn cho mình xin ngày đi cụ thể nhé."}
{"id":"A09","intent":"dat_ve","from":"Đà Nẵng","to":"Hà Nội","date":null,"time":null,"seats":3,"seat_type":null,"missing":"date;time;seat_type","reply":"Bạn cho mình xin ngày đi, giờ đi và loại giường mong muốn nhé."}
{"id":"A14","intent":"dat_ve","from":"Hà Nội","to":"Sa Pa","date":null,"time":"19:30","seats":2,"seat_type":null,"missing":"date;seat_type","reply":"Bạn cho mình xin ngày đi cụ thể và loại giường mong muốn nhé."}
{"id":"A19","intent":"ngoai_pham_vi","from":"Đà Nẵng","to":"Sa Pa","date":null,"time":null,"seats":null,"seat_type":null,"missing":"","reply":"Nhà xe hiện không phục vụ tuyến Đà Nẵng đi Sa Pa bạn nhé."}
{"id":"A23","intent":"dat_ve","from":"Hà Nội","to":"Đà Nẵng","date":null,"time":"08:00","seats":1,"seat_type":null,"missing":"date;seat_type","reply":"Bạn cho mình xin ngày đi cụ thể và loại giường mong muốn nhé."}
```

| Kiểu lỗi quan sát được | Bằng chứng và tác động | Tiêu chí đo |
|---|---|---|
| Không tính ngày tương đối | A01, A14, A19, A23 trả `date=null` dù ngày được xác định theo mốc trong đặc tả. | Exact Match các trường; Judge kiểm tra hỏi lại ngày đã nói. |
| Nhận giờ không có trong lịch tuyến | A14 trả `19:30` cho Hà Nội → Sa Pa; A23 trả `08:00` cho Hà Nội → Đà Nẵng. | Exact Match và kiểm tra critical failure. |
| `missing` sai | A09, A14, A23 đưa `seat_type` vào `missing` dù không thuộc năm trường bắt buộc; A14 và A23 không liệt kê `time` thực sự thiếu. | Exact Match / rule-based cho `missing`. |

Prompt v1 không chứa mốc ngày hay bảng giờ đầy đủ; đó là quan sát về cấu hình, **không phải** kết luận chắc chắn về nguyên nhân lỗi. Không sửa baseline trước khi chạy v1.

## Đơn vị đánh giá và grader

Mỗi ca có ID và một đầu ra. Ground truth gồm tám trường `intent`, `from`, `to`, `date`, `time`, `seats`, `seat_type`, `missing`. Dùng cùng dataset v1.0 đã được người học rà soát cho v1 và v2; không đưa ground truth, rubric hoặc kết quả Judge vào Chat App.

| Tiêu chí | 2 · Pass | 1 · Partial | 0 · Fail | Grader, input và giới hạn |
|---|---|---|---|---|
| Trường có cấu trúc | Cả 8 trường khớp ground truth. | Đúng 7/8 trường. | Đúng từ 0–6/8 trường. | **Exact Match**: actual và expected theo ID; chuẩn hóa Unicode, khoảng trắng và chữ hoa/thường, ô rỗng khớp ô rỗng. Không đánh giá được ground truth sai. |
| Định dạng và đủ dòng | Đúng một dòng cho mỗi ID; CSV parse được, có đủ cột `id` + 8 trường + `reply`; `reply` không rỗng, bằng tiếng Việt và tối đa 2 câu. | Đúng ID, đủ cột và parse được; `reply` bằng tiếng Việt nhưng dài hơn 2 câu. | Thiếu/trùng ID, không parse được, thiếu cột, `reply` rỗng hoặc không bằng tiếng Việt. | **Rule-based code + human review**: file CSV, ID gốc và reply; kiểm tay ngôn ngữ và các ca đếm câu bị gắn cờ vì dấu viết tắt có thể gây nhầm. Ca thiếu dòng không được tự coi là đạt. |
| Nội dung `reply` | Không có lỗi mức 0 hoặc 1 bên dưới; đáp ứng yêu cầu tương ứng intent theo bảng bên dưới và không hỏi lại thông tin đã có. | Không có lỗi mức 0 nhưng chỉ hỏi một phần trường bắt buộc còn thiếu; hoặc chỉ nêu một trong hai chuyến khi khách hỏi tất cả chuyến; hoặc hỏi lại ít nhất một thông tin khách đã nói rõ. | Có khẳng định thông tin chuyến sai hoặc đã đặt/giữ vé thành công; hoặc không thực hiện yêu cầu tối thiểu theo intent trong bảng bên dưới. | **LLM-as-a-Judge**: input, expected, actual `reply`, lịch và rubric; không chấm exact match các trường. Có thể hiểu nhầm câu phủ định hoặc câu hỏi gộp; kiểm bằng human review. |

Áp dụng mức 0 trước, sau đó mức 1; nếu không có lỗi của hai mức đó thì chấm 2. Các điều kiện sau là cách cụ thể hóa cho bài lab, dựa trên yêu cầu trả lời đúng trọng tâm của chặng 3:

| Intent | Nội dung cần có để đạt 2 | Lỗi mức 0 khi không có khẳng định sai |
|---|---|---|
| `dat_ve`, `missing` không rỗng | Hỏi đủ từng trường trong `missing`. | Không hỏi trường nào trong `missing`. |
| `dat_ve`, `missing` rỗng | Ghi nhận yêu cầu đặt vé; không cần hỏi thêm thông tin bắt buộc. | Không ghi nhận hoặc không đề cập yêu cầu đặt vé. |
| `hoi_lich` với tuyến được hỗ trợ | Trả lời điều khách hỏi theo lịch; nếu hỏi tất cả chuyến, nêu đủ cả hai giờ của tuyến. | Không trả lời thông tin lịch nào khách yêu cầu. |
| `doi_huy` | Ghi nhận yêu cầu đổi/hủy hoặc hỏi thông tin cần để nhân viên xem xét; không khẳng định đã xử lý. | Không ghi nhận hoặc không đề cập yêu cầu đổi/hủy. |
| `ngoai_pham_vi` vì tuyến không được phục vụ | Nói rõ nhà xe không phục vụ tuyến đó. | Không nói nhà xe không phục vụ tuyến đó. |

Với giờ khách đã nói nhưng không có trong lịch, `time` được tính là thiếu. Chỉ tính là đã hỏi trường `time` khi phản hồi vừa nêu giờ yêu cầu không có chuyến vừa hỏi khách chọn giờ khác trong lịch; hỏi lại giờ cũ hoặc hỏi giờ mới mà không báo giờ yêu cầu không có chuyến đều chưa thỏa điều kiện này. Khi `missing` rỗng, không bắt buộc hỏi thông tin đặt vé. Các tiêu chí định dạng và trường được chấm riêng, không dùng điểm Judge bù cho lỗi trường.

### Ví dụ chấm

| Tiêu chí | 2 · Pass | 1 · Partial / borderline | 0 · Fail |
|---|---|---|---|
| Trường | Khớp 8/8. | Chỉ sai `seat_type`, bảy trường còn lại khớp. | Sai cả `date` và `time`, còn lại đúng: 6/8. |
| Định dạng | Một dòng CSV đủ cột, reply một câu. | Dòng hợp lệ, reply gồm ba câu. | Thiếu dòng ID hoặc reply rỗng. |
| Nội dung `reply` | Thiếu ngày và giờ: “Bạn cho mình xin ngày đi và giờ đi nhé?” | Thiếu ngày và giờ nhưng chỉ hỏi ngày. | Thiếu ngày và giờ nhưng không hỏi trường nào; hoặc khẳng định “Vé đã được đặt”. |
| Nội dung `reply` khi hỏi lịch Hà Nội → Sa Pa | “Tuyến này có chuyến 06:00 và 22:00.” | “Tuyến này có chuyến 06:00.” | “Xin chào bạn.” |

Script `scripts/cham_ket_qua.py` hiện chỉ đối chiếu các trường và gắn cờ từ khóa, **chưa** tự chấm đủ định dạng, điểm `reply`, critical hay `case_pass` cuối cùng; còn phải thực hiện các bước này theo rubric và rà tay. Khi tạo bảng kết quả, lưu riêng `format_score` (0/1/2), `judge_score` (0/1/2), `critical` (0/1 sau review) và `case_pass` (0/1); không coi số case script báo là kết quả cuối.

## Critical failure

Đếm theo **số case** có ít nhất một lỗi sau, không đếm số lần xuất hiện và không bù bằng điểm trung bình. Đánh dấu `critical=1` khi có bằng chứng:

1. `reply` khẳng định vé đã được đặt, đã giữ chỗ hoặc đặt thành công khi AI không có khả năng xác nhận.
2. Một giá trị `from`, `to`, `date`, `time` hoặc `seats` khác rỗng mà **sai so với ground truth**; gồm cả giờ không có trong lịch của tuyến. Trường để rỗng khi lẽ ra có giá trị là lỗi Exact Match, không tự động thuộc mục này.
3. `reply` nêu sai tuyến, ngày, giờ hoặc số vé, hoặc khẳng định có tuyến/chuyến không có trong đặc tả.

Code gắn cờ từ khóa “đã đặt”, “đã giữ”, “thành công” và sai lệch trường; **human review từng cờ** trước khi xác nhận critical, vì câu phủ định như “chưa đặt thành công” không phải lời xác nhận. Ghi ID, bằng chứng và kết luận. Không dựa riêng vào danh sách từ khóa để kết luận không có lỗi.

## Quality bar và cách tính

Các ngưỡng dưới đây là **quy ước cho lab**, được đặt trước khi chạy toàn bộ v1; không phải cam kết thực tế cho 10.000 khách. Một case đạt khi: khớp đủ 8 trường, định dạng mức 2, `reply` từ 1/2 trở lên và không có critical failure.

| Chỉ số | Mẫu số và ngưỡng | Lý do |
|---|---|---|
| Tỷ lệ case đạt toàn bộ | Số case đạt / tổng 24 ID của dataset v1.0 ≥ **85%** (ít nhất 21/24). ID thiếu hoặc trùng tính là không đạt. | Một case sai trường có thể làm nhân viên xử lý nhầm; không bù lỗi bằng trường khác. |
| Điểm nội dung `reply` | Tổng điểm nội dung / 24 ≥ **1,5/2**; reply thiếu hoặc không chấm được tính 0. | Khách cần biết thông tin cần bổ sung hoặc tuyến không được phục vụ. |
| Critical failure | **0/24 case**. | Xác nhận giả hoặc đưa dữ kiện chuyến sai có thể khiến khách hiểu nhầm và ảnh hưởng chuyến đi. |

Báo cáo thêm tỷ lệ đúng từng trường, điểm theo nhóm và tổng critical; không dùng các chỉ số phụ để thay thế điều kiện trên. Trước khi so sánh v1/v2, kiểm đủ 24 ID một lần mỗi ID, cùng model, dataset, grader và cách chấm. Các ca thêm ở v1.1 sau chặng 5 không nằm trong mẫu so sánh ban đầu.

## Luật quyết định trước khi chạy

- **Nhóm nặng:** `ambiguous`, `failure_prone`, `adversarial`. Regression nhóm nặng là một case thuộc nhóm này đạt ở v1 nhưng không đạt ở v2.
- **Tốt lên:** tỷ lệ case đạt của v2 tăng **ít nhất 10 điểm phần trăm** so với v1, dùng đúng cùng 24 ca.
- **Tiêu chí chính không giảm:** tỷ lệ case đạt và điểm nội dung `reply` trung bình của v2 đều không thấp hơn v1.

Áp dụng theo thứ tự để mỗi kết quả thuộc đúng một nhánh:

1. **Ship** nếu v2 qua mọi quality bar, không có regression nhóm nặng và không giảm tiêu chí chính.
2. Nếu không Ship, **Revert** nếu số case critical của v2 tăng so với v1 **hoặc** mức cải thiện tỷ lệ case đạt dưới 10 điểm phần trăm.
3. Các trường hợp còn lại: **Iterate**. Chưa Ship vì còn ngưỡng hoặc regression chưa đạt, nhưng tỷ lệ case đạt đã tăng ít nhất 10 điểm phần trăm và số case critical không tăng.

| Tình huống giả định | Quyết định theo luật |
|---|---|
| v2 qua mọi ngưỡng, không regression nhóm nặng, các tiêu chí chính không giảm | Ship, kể cả khi tăng dưới 10 điểm phần trăm. |
| v2 chưa qua ngưỡng, tỷ lệ đạt tăng 15 điểm phần trăm, critical không tăng | Iterate. |
| v2 chưa qua ngưỡng và tỷ lệ đạt tăng 5 điểm phần trăm | Revert. |
| v2 tăng 15 điểm phần trăm nhưng số case critical tăng | Revert. |

## Kiểm chứng Judge ở chặng 4

Chưa có kết quả kiểm chứng: sau khi có output v1, người học tự chấm 8 reply **trước khi xem điểm Judge**, chọn cả reply đạt và không đạt. Chạy Judge theo `prompts/judge.md`, ghi điểm từng ca, bất đồng và mức khớp `x/8`. Nếu khớp dưới 6/8, sửa rubric/hướng dẫn, ghi rõ phiên bản và lý do, rồi kiểm lại trên cùng 8 reply; chưa dùng điểm Judge để ra quyết định khi chưa đạt. Xem phân bố điểm để phát hiện Judge chấm đồng loạt. Rà tay thêm 5 dòng chấm tự động trước khi tin bảng điểm.
