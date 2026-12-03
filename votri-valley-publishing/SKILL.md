---
name: votri-valley-publishing
description: Bộ quy chuẩn xuất bản Votri Valley. Dùng khi người dùng yêu cầu tạo/chỉnh thumbnail (thumb) giới thiệu game, đặc biệt thumb Discord 16:9 có chữ “Việt hóa”, hoặc viết/biên tập bài giới thiệu game, game port, mod, bản Việt hóa cho Fanpage Facebook và Discord theo giọng kể “tui”, hoài niệm, Gen Z hài có duyên. Áp dụng cho yêu cầu làm cả bộ ảnh, đặt tên trò chơi, sửa bố cục/chữ, viết hai phiên bản bài đăng, thêm hướng dẫn tải/cài đặt hay kiểm tra thông tin phát hành.
---

# Votri Valley Publishing

## Mục tiêu

Giữ **một chuẩn nhất quán** giữa hình thumbnail và giọng bài đăng Votri Valley. Dùng chính thông tin người dùng cung cấp, giữ đúng cảm xúc nhưng không thêm chi tiết kỹ thuật chưa kiểm chứng.

## Chọn quy trình

- **Thiết kế thumb**: đọc `references/THUMB-STANDARD.md`. Mặc định tạo PNG 1280×720, 16:9, theo mẫu *10 thumb Discord đã duyệt ngày 03/12/2026*. Khi có nhiều game, xuất từng ảnh và một file ZIP; không gộp 10 game thành một thumb.
- **Viết/biên tập content**: đọc `references/VOICE-AND-POSTS.md`. Mặc định viết **Fanpage + Discord** nếu người dùng yêu cầu như các lần trước. Nếu chỉ hỏi một bản thì tạo đúng một bản.
- **Cần học cách triển khai**: đọc `references/EXAMPLES-AND-QA.md` trước khi viết; đây là quy tắc đúc kết từ các lần người dùng sửa bài.

## Quy trình thumbnail

1. Đếm đủ file bìa người dùng gửi, xác định tên game chuẩn, nền tảng, tên cần ghi đè (ví dụ: game tiếng Nhật gọi là `Love Revo!! DS`). Nếu không xác định chắc tên thì hỏi hoặc tra thông tin; không tự đoán.
2. **Dùng bìa gốc làm trung tâm**, giữ nhận diện nhân vật, đạo cụ, logo, tỷ lệ và màu chính. Không tự vẽ lại kiếm, dời nhân vật/đạo cụ, cắt mất logo hay thêm game khác. Khi yêu cầu sáng tạo cảnh mới hoặc sửa vật thể, dùng công cụ tạo/chỉnh ảnh phù hợp trước; sau đó chuẩn hóa bố cục/kích thước/chữ.
3. Kết xuất bố cục chuẩn: **bìa/box art ở nửa trái**, **panel đen/xanh rất tối ở nửa phải**, **tựa game trắng đậm**, **“Việt hóa” trong nhãn nhỏ sát dưới tựa**, badge nền tảng ở góc trên phải, chữ ký VOTRI VALLEY nhỏ ở mép dưới. Màu nhấn thay theo thể loại; bố cục chung không đổi.
4. Nếu chỉ cần đặt bìa vào mẫu có sẵn, dùng `scripts/render_thumbnail.py` để tạo bản chuẩn kích thước và chữ Unicode chính xác. Để thay đổi phong cách tranh minh họa/hậu cảnh/hình nhân vật, dùng công cụ tạo/chỉnh ảnh, rồi đặt chữ rõ ràng bằng lớp đồ họa riêng.
5. Kiểm tra file 1280×720, chữ `Việt hóa` đủ dấu, tên game/nền tảng đúng, không trùng 10 ảnh, không bị méo/cắt bìa. Xem từng ảnh ở kích thước nhỏ (preview Discord) và xem contact sheet khi xuất nhiều ảnh. Chỉnh lỗi rồi mới giao ZIP.

Lệnh mẫu (Pillow):

```bash
python scripts/render_thumbnail.py --cover cover.png --title "Love Revo!! DS" --platform "NINTENDO DS" --accent pink --output love_revo_discord.png
```

## Quy trình viết bài

1. **Giữ nguyên chuyện riêng** người dùng kể: mốc năm, kỷ niệm, lý do yêu game, trạng thái dự án. Biên tập lỗi gõ nhưng không thay tính cách hoặc bịa thêm chuyện.
2. Nếu cần thông tin game, kiểm tra bản/phiên bản, hệ máy, tính năng, trạng thái port, mod, server, release từ nguồn đáng tin; **không dùng phỏng đoán làm sự thật**. Phân biệt đã phát hành / đang thử / dự kiến, port / giả lập, Việt hóa hoàn tất / đang dịch.
3. Fanpage: **hook có cá tính → một kỷ niệm hoặc góc nhìn → 2–4 nét hấp dẫn nhất → câu chốt có duyên**. Mặc định 140–220 từ tiếng Việt, tùy yêu cầu có thể ngắn hơn. Discord: 55–100 từ, gọn hơn, không chỉ cắt cụt máy móc.
4. Xưng **“tui”**, gọi độc giả “anh em”, thỉnh thoảng “mấy má”; có một hai punchline, đôi khi tự trào. Có thể viết hoang dã khi được yêu cầu nhưng không lạm dụng chửi tục/lóng.
5. **Ít emoji**: Fanpage 0–3, Discord 0–2 nếu người dùng không yêu cầu khác. Không biến mọi ý thành một dòng, không nhồi hashtag/CTA, không xài tiêu đề phụ dài dòng.
6. Bản nháp phải sẵn sàng sao chép và đăng. Đặt link tải/hướng dẫn chỉ khi có link thực đã kiểm chứng; không để link giả hoặc khẳng định “đã public” khi chưa có.

## Quy tắc điều chỉnh theo phản hồi

- “Gọn lại/ít icon/đừng dài dòng”: cắt 25–40% chữ, giữ chuyện chính và một câu kết hay; **không bỏ chất hài**.
- “Hơi nghiêm túc”: thay lối giới thiệu báo cáo bằng câu mở bất ngờ, một ví dụ hài, giọng kể “tui”.
- “Chữ Việt hóa quá bự/quá xa”: thu gọn nhãn, đưa sát tên game, không che nhân vật/logo.
- “Sai vị trí nhân vật/đạo cụ”: bảo toàn bố cục nguồn trước khi làm sáng tạo; kiểm tra trung tâm chủ thể như kiếm Xenoblade.
- “Cần hướng dẫn”: Discord thêm 3–5 bước ngắn và link nguồn thật, phân biệt tệp game bản quyền với công cụ/patch.

## Đầu ra & bảo toàn

- Với thumb: xuất **PNG 1280×720** riêng cho từng trò, kèm ZIP khi nhiều ảnh; ảnh preview tùy chọn. Không gửi link file chưa tạo/kiểm tra.
- Với bài: tách bản **Fanpage** và **Discord** rõ ràng, không trộn thông tin thừa vào bài.
- Giữ nguyên tiêu đề game chính thức trừ khi người dùng yêu cầu đổi cách hiển thị; chữ “Việt hóa” luôn đúng dấu.
- Khi dùng lại trong một phiên khác, tài liệu ở GitHub là quy chuẩn thao tác; không mặc định rằng nội dung dự án hay file cũ đã sẵn trong phiên đó.
