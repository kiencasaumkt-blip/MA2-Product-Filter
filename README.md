# MA2 Product Filter 1.1

Tìm sản phẩm TikTok Shop Việt Nam cho video affiliate, tự chọn tối đa bốn sản phẩm mỗi ngày và chuyển dữ liệu sang [MA2](https://github.com/kiencasaumkt-blip/MA2). Dùng MUSE Web Cloud cho tài khoản, Antigravity Remote với Neon Medium cho phân tích và Python cho các phép tính. Không cần khóa API trả phí cho bộ lọc.

## Gửi dòng này cho MUSE

> Đọc trọn https://raw.githubusercontent.com/kiencasaumkt-blip/MA2-Product-Filter/main/MUSE.md . Cài MA2 Product Filter 1.1 vào workspace riêng và máy Antigravity Remote dùng Neon Medium. Chạy SETUP.cmd, thực hiện bước 00 trên năm sản phẩm thật, báo quyền truy cập từng trường và tình trạng kết nối MA2. Chỉ setup, chưa chạy ca hay render.

[Tải ZIP](https://github.com/kiencasaumkt-blip/MA2-Product-Filter/archive/refs/heads/main.zip) · [Hướng dẫn MUSE](MUSE.md) · [Luật lọc](modules/03-tiktok-chon-san-pham.md) · [Dữ liệu và điểm](modules/04-input-score.md)

## Chạy một ca sau khi setup

> Chạy MA2 Product Filter 1.1 cho kênh đã kết nối. Tối đa 300 phút, chọn tối đa 4 sản phẩm. Dùng các khung giờ tôi đã giao. Tự bàn giao MA2, báo danh sách và dữ liệu chưa xác minh. Không đăng TikTok.

## Kiểm thử cục bộ

Giải nén đầy đủ vào thư mục ghi được. Trên Windows chạy SETUP.cmd. Lệnh tương đương cho Python 3.10+ trong thư mục chứa filter.py:

```sh
python -B verify.py
python -B selftest.py
python -B filter.py examples/demo.json private/demo-01 --demo
```

Thư mục đầu ra phải chưa tồn tại. Demo tự gắn NO_HANDOFF, không dùng để dựng. Ca thật dùng bản sao templates/input.json đã điền dữ liệu ở thư mục riêng và chạy không có --demo. Tham khảo mẫu output trong hướng dẫn 05. Không có dịch vụ nền hoặc trình thu thập bí mật. Việc đọc giao diện, kiểm tra nguồn, giám sát thời gian và ghi Drive do MUSE thực hiện theo hướng dẫn, cần quyền và kết nối thực tế. Python nhận dữ liệu đầu vào, không tự đăng nhập TikTok, không khởi chạy MA2. Chưa cài MA2 thì có thể phân tích trước.

## Cấu trúc và bản quyền

- modules là 6 module vận hành được gộp vào MUSE.md, bao gồm bộ luật chọn sản phẩm Việt Nam viết riêng. Không cần tệp plugin riêng tư trên máy tác giả.
- references có tài liệu ECC, hai hướng dẫn nghiên cứu đối thủ và insight tiếng Việt, ba hướng dẫn Nexscope và tài liệu trình duyệt từ Vercel, Microsoft. Mỗi thư mục kèm LICENSE và SOURCE.txt ghi revision. Các tệp hướng dẫn gốc đổi tên guide-source.md để tránh nạp nhầm. Chỉ trích chọn tài liệu, không phân phối toàn bộ kho hay binary trình duyệt. Tính năng website dùng trình duyệt hiện có, không cài tự động CLI bên ngoài.
- templates/ca.json theo cấu trúc MA2/1 từ MA2 commit 8ac20c0. Giữ template trắng. Mọi dữ liệu kênh, phiên đăng nhập và bằng chứng giữ ngoài GitHub. Khi nâng cấp dùng thư mục mới, đối chiếu manifest và chạy lại kiểm thử.
