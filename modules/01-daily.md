# 01 · Điều phối 300 phút

Mỗi ngày mục tiêu 4 dòng sản phẩm khác nhau và tối đa 2 dự phòng. Có thể chọn lại sản phẩm hôm trước. Không cần chủ kênh duyệt lựa chọn. Khung giờ do chủ kênh cung cấp, có thể dùng lịch đã chốt. 5 giờ dành cho nghiên cứu và ghi bàn giao. MA2 sản xuất sau đó.

## Quy tắc thời gian
Ghi run ASCII như PF-20261227-000000 và thời điểm bắt đầu theo Asia/Ho_Chi_Minh. Tra request ID và nhật ký trước mọi thao tác để tránh tạo hai ca cùng lệnh. Giữ nguyên giờ bắt đầu khi nối lại. Một tác nhân ghi Drive. Cập nhật checkpoint sau mỗi bước (trạng thái, ID, phút đã dùng, việc kế, lỗi, bằng chứng). So phiên bản trước khi ghi, gộp theo ID khi có thay đổi. Nếu không ghi bền vững, không gửi dựng.
Đồng hồ thực là căn cứ. Trên Remote có thể kiểm bằng python -B collector.py clock "2026-12-27T00:00:00+07:00" với giờ bắt đầu thật. Đó là công cụ kiểm tra mốc, MUSE phải chủ động ngắt việc và theo dõi tiến trình dài. Không bắt buộc chờ hết một bước. Tính cả thời gian Remote chờ và thời gian phục hồi.

| Phút kế hoạch | Việc cần hoàn tất | Đầu ra |
|---|---|---|
| 0–8 | Kiểm tra phiên, giới hạn, Neon và Drive. Xác nhận lại chế độ GMV | Cấu hình ca |
| 8–20 | Đọc hôm qua, 7 ngày gần nhất, video đang chờ đăng và khả năng dùng lại | Danh sách cũ đủ điều kiện |
| 20–60 | Lấy 20–30 ứng viên, ưu tiên nguồn chưa quét và cập nhật thay đổi | Dòng sản phẩm và lý do |
| 60–75 | Loại trùng, cấm, không thể làm phim, giá mồi chưa rõ | 10–12 ứng viên |
| 75–145 | Kiểm Affiliate, SKU, giá, hoa hồng, rating, còn hàng, quảng cáo | Bằng chứng và danh sách ngắn |
| 145–190 | 6 ứng viên × tối đa 3 video. Chỉ đọc bình luận khi giúp phân định, kiểm chiến dịch và nhu cầu | input.json |
| 190–230 | Một đợt Neon Medium. Kiểm JSON, hợp nhất, chạy Python, phân tích trường hợp trái chiều | Bảng điểm, lý do và ứng viên dự phòng |
| 230–245 | MUSE chỉ xác minh dữ liệu thay đổi hoặc hết hạn. Cập nhật lại điểm nếu cần | 0–4 lựa chọn |
| 245–255 | Ghi báo cáo, đọc lại, chuyển MA2 | Mã việc và trạng thái |
| 255–300 | Dự phòng tổng cộng 45 phút, dùng sớm khi cần | Dừng tuyệt đối ở phút 300 |

Mốc phút 190 nếu chưa đủ 6 thì gửi các ứng viên đã có. Mốc 230 không mở rộng tìm kiếm. Khi trễ ưu tiên hoàn thành ứng viên đủ chứng cứ, giảm số nguồn công khai và ứng viên mới, không cắt cổng an toàn. Từ phút 275 chỉ kiểm tra thiết yếu và ghi dữ liệu. Phút 290 đóng danh sách, giữ 10 phút ghi báo cáo. Phút 300 dừng kể cả khi chưa đủ 4. Nếu Remote còn chạy thì ghi TIMEOUT với mã phiên, không tạo ca thứ hai, không tự gửi kết quả trễ để dựng. Không đợi hết 5 giờ khi đã xong.

## Tối ưu thao tác
Dùng trung vị giây mỗi listing ở bước 00. Số listing có thể kiểm tra trong 70 phút là min(12, floor(4200 / trung vị giây)). Nếu chưa đo được, thử 2 listing và tính lại. Tách tab nghiên cứu công khai khỏi tài khoản TikTok. Ưu tiên MUSE tìm nhanh bằng web sẵn có. Khi nguồn công khai quá chậm, gom thành một yêu cầu sớm cho Neon đọc từ trình duyệt công khai riêng trong lúc MUSE kiểm Affiliate, chỉ khi hai phiên thật sự độc lập. Không ghép phiên hoặc gửi cookie. Mặc định chỉ có một lần gửi phân tích chính. Dịch vụ trả phí hoặc giới hạn quyền → bỏ qua và đánh dấu.

## Lệnh gợi ý gửi Neon Medium
“Đọc module 02–05 của MA2 Product Filter 1.1 trong thư mục đã xác minh. Nhận run và input.json qua kênh riêng. Xác nhận không dùng demo. Đối chiếu đúng SKU, nguồn, độ mới và các điểm mâu thuẫn. Chỉ điền dữ liệu có căn cứ. Đọc nguồn bổ sung tối thiểu khi cần. Không cộng điểm bằng cảm giác. Chạy python -B -X utf8 filter.py input.json result-r01 trong thư mục riêng với đường dẫn tuyệt đối tới filter.py. Trả mã thoát, tên thư mục, danh sách chọn/dự phòng, cảnh báo, dữ liệu còn thiếu và tệp audit, briefs, ranking, ma2-draft, report. Ghi về Drive riêng đã cấp. Không tự dựng hoặc đăng. Nếu đầu vào đổi chạy vào result-r02, giữ cùng run và chỉ dùng kết quả cuối đã kiểm chứng.”

Tắt phiên hoặc lỗi chuyển tệp → truy vấn trạng thái cũ trước. Mỗi thao tác đọc phụ chỉ thử lại một lần khi lỗi tạm thời. Không tự lặp xác thực. Không đưa đầu vào thô dài vào chat khi đã có file.
