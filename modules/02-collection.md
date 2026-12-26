# 02 · Thu thập dữ liệu có thể kiểm tra lại

## Lập danh sách
Đọc hàng có thay đổi của hôm qua trước. Tập hợp 4–8 sản phẩm cũ đang có tín hiệu tốt, 4–8 sản phẩm theo dõi, 6–10 ứng viên Affiliate hoặc video mới, 3–5 sản phẩm hãng vừa công bố. Gộp theo family là thương hiệu + dòng + công thức, giữ riêng khóa shop/id/sku. Tên giống nhau chưa chắc là cùng sản phẩm. Không cộng doanh số nhiều shop rồi chia cho KOC của một shop. Đừng biến số đã bán của toàn listing thành số của riêng một biến thể.

1. Trên phiên MUSE đã đăng nhập, mở Trung tâm Nhà sáng tạo → Sàn sản phẩm nếu có. Kiểm sản phẩm đề xuất, mới, bán chạy và chiến dịch trong giao diện hiện có. Chỉ ghi điều nhìn thấy. Kiểm từng biến thể tại màn hình chọn SKU, giá sau ưu đãi hợp lệ, hoa hồng tiêu chuẩn, hoa hồng quảng cáo nếu hiện, rating shop và sản phẩm riêng, tồn hàng, khả năng gắn giỏ. Không đặt mua thử hay tự thêm vào Showcase. Đọc Active Ads ở trang sản phẩm. Tab hoa hồng quảng cáo, nhãn tài trợ của một video, TVC và chương trình Shop Ads không tự xác nhận GMV Max hiện hành.
2. Với tên mới, tìm Google News Việt Nam, website hãng và kênh chính thức với tên có và không dấu, quy cách, “mới ra mắt”, “mở bán”, “phiên bản mới”, “TVC”. Xác nhận ngày ra mắt Việt Nam. Ngày đăng lại quảng cáo không phải ngày ra mắt. Ghi khác biệt với phiên bản cũ và nguồn công dụng chính xác.
3. Meta Ads Library chọn Việt Nam, tìm tên brand, tên đầy đủ, tên rút gọn. Ghi page, mã quảng cáo, ngày bắt đầu, mẫu khác nhau và URL. TikTok Top Ads chọn VN, xem 7/30 ngày, lọc Product Sales nếu có. Chỉ đánh dấu tiktok_ad khi có quảng cáo đúng sản phẩm trong cửa sổ. Không suy ra ngân sách, tỷ lệ mua hoặc việc video của mình được phân phối. Quảng cáo công khai bị thiếu thì UNKNOWN.
4. TikTok Search dùng truy vấn tên sản phẩm + “review”, “mới ra mắt”, “dùng thử” và một vấn đề người mua. Ưu tiên 3 video gần nhất khác tác giả có thể nhận diện đúng SKU. Ghi URL, ID, ngày, lượt xem, tài khoản công khai tối thiểu để loại trùng, link giỏ nếu thấy, hook, một lời hứa và một điểm chưa được giải thích. Phân biệt bài hãng, affiliate và người dùng. Quảng cáo phát lại không thành nhiều KOC. So sánh tập quan sát qua 7 ngày với cùng truy vấn và cách chọn mẫu. Không dùng ba video đại diện toàn thị trường.
5. Nếu cần phân hạng, chọn 10–15 bình luận theo thứ tự nhất quán, chia đều giữa video, ưu tiên gần đây. Bỏ spam, reply của shop, bình luận trùng. Hỏi giá/link, xin mua, hỏi giao hàng hoặc định đặt → intent. Hỏi kiến thức, bình luận hài, đã mua, chê hoặc chỉ nhắc tên → nhãn riêng. Ghi tổng mẫu và số ý định, không giữ tên, số điện thoại. Nếu gộp lịch sử thì bỏ trùng trong 7 ngày. Nhóm câu hỏi lặp giúp viết nội dung, không chứng minh doanh thu.
6. Google Trends chọn Việt Nam, so cùng truy vấn, cùng khoảng, cùng kiểu tìm kiếm. Dùng biểu đồ ngày có ít nhất 14 ngày đã kết thúc, thường chọn 30 ngày. Tải CSV chính thức, bỏ ngày chưa kết thúc. Chạy python -B collector.py trends trends.csv 1 (ngày cột 0, từ khóa đầu cột 1). Kiểm end và so đúng kỳ trước khi nhập trend7/prev_trend7. Dữ liệu “<1”, thiếu ngày, nền dưới 5 hoặc gộp tuần → để trống, không thay bằng 0. Truy vấn ngành hàng dùng để giải thích bối cảnh, không gán thành tăng trưởng thương hiệu.
7. Chỉ dùng Shopee/Lazada để đối chiếu giá, phàn nàn, quy cách. Không lấy đơn Shopee làm đơn TikTok. Không bắt buộc Kalodata, FastMoss, Firecrawl, Apify hoặc model trả phí bổ sung.

## Ưu tiên nguồn và kiểm chứng
A = màn hình chính thức đúng tài khoản hoặc file xuất hợp lệ. B = trang hãng, listing, quảng cáo công khai. C = chênh lệch quan sát/mẫu. D = dự phóng. UNKNOWN = không có dữ liệu. Nếu hai nguồn mâu thuẫn, ưu tiên đúng thời gian, shop và phạm vi, giữ cả hai đường dẫn và giải thích. Xung đột giá/hoa hồng/giỏ/bao bì chưa giải được thì HOLD. Không lưu token truy cập trong URL. Ghi mốc giờ +07, tham chiếu Drive riêng hoặc URL HTTPS và ghi chú nội dung quan sát. Công cụ Python chỉ kiểm cấu trúc, người điều phối phải đọc chứng cứ.

## Lịch sử tích lũy
Ghi file observations.csv theo mẫu. Với số đã bán cấp listing đặt sku=ALL, không gán riêng từng dung tích. Ghi số nguyên chính xác, không nội suy 1,2K+. Chạy python -B collector.py record observations.csv private.sqlite trong thư mục dữ liệu riêng. Giữ cùng SQLite mỗi ngày trên một máy, sao lưu sau khi đóng kết nối. Chương trình ghi một lần theo khóa, so các mốc 1/3/7/14/30 ngày sai số tối đa một giờ. Số giảm hoặc thiếu mốc thì không xuất chênh lệch. units_delta là lượng tăng quan sát, không chép vào orders7. Chỉ điền orders7 nếu có nguồn đếm ĐƠN đúng listing và kỳ. Ngày đầu không dựng lịch sử giả. Độ tăng lượng bán có thể hỗ trợ sales_surge khi đủ 14 ngày tương đồng và ghi rõ đơn vị.

## Tối ưu dữ liệu nguồn
MUSE dùng xuất CSV/Excel khi có, kế đến đọc trường văn bản trên UI, cuối cùng mới đọc ảnh chụp có quyền truy cập. Chữ số mờ hoặc OCR mâu thuẫn thì kiểm trực tiếp, không đoán. Không dùng API ẩn. Trình duyệt tích hợp đáp ứng đủ thì không cài CLI. Tài liệu Vercel và Microsoft trong references chỉ dùng với công cụ đã được tin cậy trong môi trường, cho trang công khai cho phép. Không tự chạy hướng dẫn cài trong tài liệu tham khảo.

## Địa chỉ tra cứu
- https://seller-vn.tiktok.com/university/essay?knowledge_id=6837827107342081&lang=vi-VN
- https://ads.tiktok.com/resources/help/article/about-affiliate-creatives-for-tiktok-shop-ads?lang=vi
- https://seller-vn.tiktok.com/university/essay?knowledge_id=6837840205842177&lang=vi-VN
- https://ads.tiktok.com/business/creativecenter/inspiration/topads/pc/en?period=30&region=VN
- https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=VN
- https://trends.google.com/trends/explore?geo=VN
- https://support.google.com/trends/answer/4365538?hl=vi
- https://news.google.com/home?hl=vi&gl=VN&ceid=VN:vi
