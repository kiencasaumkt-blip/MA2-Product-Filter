# 03 · Luật chọn sản phẩm cho Creator Việt Nam

Bộ quy tắc độc lập kế thừa nghiệp vụ tiktok-chon-san-pham. Đây là quy tắc chủ kênh chốt cho bản 1.1. Không dùng phương án hoa hồng B, lịch 10 video, chia 6/4, tự thêm Showcase hoặc tự tham gia chiến dịch trong tài liệu cũ.

## Trước khi tốn thời gian đọc sâu
- Xác minh sản phẩm có thể diễn hoạt, đúng listing và được phép bán/phát hành theo chính sách hiện hành. Đọc nguồn chính thức khi có thay đổi. Kiểm danh sách loại trừ riêng. Hàng giả, không rõ nguồn, vật nguy hiểm, đối tượng bị cấm, nội dung vi phạm, hết hàng hoặc không gắn được giỏ → HOLD, ghi nguyên nhân. Chưa có rating → theo dõi, không bịa điểm.
- Đánh giá ý tưởng: người xem nhận ra vấn đề trong 2 giây đầu bằng hình nào? Hành động của vật thể nào gây thay đổi gì? Có thể mô tả trung thực mà không giả mạo một thí nghiệm? Nếu câu trả lời chỉ là phóng đại hiệu quả, phải tìm góc khác hoặc loại.
- Ảnh chính xác và có quyền sử dụng. Giữ hãng, nhãn, quy cách, dung tích. Không dùng kết quả AI làm bằng chứng trước/sau hoặc giả trải nghiệm, bác sĩ, chuyên gia. Với mỹ phẩm, răng miệng, sức khỏe phải đối chiếu từng công dụng với nguồn. Ví dụ chải răng có thể mô tả chuyển động tiếp xúc, bọt và nước, không tự cho răng đổi trắng tuyệt đối sau một lần. Cần minh chứng thật mà chỉ có render thì chuyển góc hướng dẫn hoặc giữ lại. Thuốc, tuyên bố chữa bệnh, giảm cân, TPCN nhạy cảm mặc định không tự dựng. Chuyển lưu ý nhãn AI và công bố tiếp thị cho chủ kênh khi đăng.
- Chính sách tham chiếu: https://seller-vn.tiktok.com/university/essay?knowledge_id=6832782790018833&lang=vi-VN và https://seller-vn.tiktok.com/university/essay?knowledge_id=7416598017820417&lang=vi-VN

## Lọc thương mại
1. Chọn SKU hero thật sự xuất hiện trong phim. So bao bì, số lượng, giá và link. Mức thấp nhất 5.000đ là gói thử không thể thay giá tuýp 129.000đ. Tỷ số hero/min >1,3 xem lại, >2 hoặc min bằng 0 yêu cầu bằng chứng sku_recheck trong 3 giờ. Khác combo hợp lệ không tự động bị loại. Nếu thiếu min_price, kiểm ảnh và giá thủ công trước khi xác nhận sku_match.
2. Chỉ xét giá đủ điều kiện tính hoa hồng của SKU sau ưu đãi thực áp dụng, không cộng phí ship. C = floor(price × standard_pct / 100), dùng mức thấp hơn nếu có số hiển thị standard_vnd khác. Nếu chênh không giải thích được thì chưa xác minh. Bắt buộc đồng thời standard_pct ≥ 5 và C ≥ 5000 VND. 4% của 500.000đ vẫn loại. 5% của 100.000đ đạt. Không lấy hoa hồng quảng cáo bù thiếu. Ghi riêng ads_pct.
3. Shop ≥ 4,7/5 và sản phẩm ≥ 4,5/5. Không dùng lượt thích hoặc điểm của cửa hàng thay cho sản phẩm. Đúng biến thể, còn hàng, nguồn gốc rõ, được gắn giỏ, không bị loại trừ.
4. GMV trực tiếp: ưu tiên Active Ads hoặc xác nhận chiến dịch có thời điểm đúng sản phẩm, lưu ref. Trạng thái INACTIVE luôn loại. Bằng chứng quá 3 giờ cần làm mới để tự chọn. LAST_CONFIRMED chỉ để tham khảo.
5. Phương án C duy nhất khi TẤT CẢ đường xác minh thực sự không khả dụng theo bước 00. Không tự hạ chuẩn vì riêng một sản phẩm thiếu nhãn. Nếu một ứng viên có bằng chứng trực tiếp hiện hành, khóa C cho toàn ca. Không dùng C khi lỗi đăng nhập, mạng hay CAPTCHA. Khi C được bật vẫn bắt buộc từng sản phẩm có ADS_SCORE ≥75, bằng chứng có thể kiểm tra, và các cổng khác đều đạt. Ghi “GMV Max chưa xác minh” trên từng dòng báo cáo và hồ sơ. Không hứa video sẽ được shop chạy quảng cáo.

## ADS_SCORE trong 7 ngày
- tiktok_ad 30: mẫu quảng cáo TikTok xác nhận đúng listing/dòng và thị trường.
- creator_wave 20: tối thiểu 3 KOC độc lập mới quan sát trong 72 giờ, không phải đăng lại cùng tác giả. Lần đầu thiếu lịch sử thì cần ngày đăng và bằng chứng đợt đồng loạt, ghi là mẫu.
- brand 15: chiến dịch chính thức triển khai trong 7 ngày.
- sales_surge 15: tăng ≥50% trong hai kỳ tương đồng, nền ≥30, dùng dữ liệu đơn hoặc tăng lượng bán rõ đơn vị.
- meta 10: ít nhất 2 mẫu quảng cáo hoạt động khác nhau đúng sản phẩm tại Việt Nam.
- affiliate 10: thông báo mới về gửi mẫu, mở chiến dịch hoặc tăng tỷ lệ hoa hồng đã đối chiếu.
Dùng true khi đạt và có chứng cứ, false khi đã kiểm tra không đạt, null khi chưa biết. Không đếm một hình chụp quảng cáo làm cả chiến dịch hãng lẫn làn sóng creator. Nếu chỉ xác nhận được một nguồn thì không dùng fallback. Rà lại kết quả sau 7 ngày, không tự đổi ngưỡng.

## Lặp sản phẩm
Đọc lịch sử theo family trên cùng kênh, gộp cả thay đổi shop hoặc combo tương đương. Chưa đăng thật → pending_upload=true, không làm trùng. Thời gian tính từ posted của bài đã đăng. 0–24 giờ chỉ quan sát, 24–48 giờ kiểm click, 48–72 giờ đọc đơn tạm tính, sau 72 giờ mới đánh giá không đơn. Tối đa 2 video/72 giờ khi chưa có đơn, không quá 2 ngày liền. Nếu video mới nhất đủ 72 giờ, 0 đơn và có ≥3000 view hoặc ≥100 click: lưu thời điểm START_COOLDOWN_7D đúng một lần trong zero_review_at, nghỉ 7 ngày từ lúc đánh giá. Thiếu mẫu có thể thử góc khác sau thời gian nghỉ. Có đơn tạm thời tối đa 3 ngày liền, EPM đã quyết toán tốt tối đa 4, không quá 5 video/7 ngày. Khi có đơn mới kiểm lại lịch sử. Không gán không đơn nếu số liệu chưa hiển thị. Ghi riêng ngày đăng, thời điểm nhận đơn và thời điểm quyết toán.
