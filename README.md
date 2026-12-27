# Votri Valley Cover & Editorial Skill

Bộ quy cách thumbnail và nội dung Votri Valley, được hệ thống hóa từ các lần làm việc và chỉnh sửa thực tế trong phiên ChatGPT tháng 11–12/2026.

## Có gì?

- **Thumb Discord chuẩn**: PNG 1280×720 (16:9), bìa gốc bên trái, panel tối với tựa game bên phải, nhãn **Việt hóa** nhỏ bên dưới, badge nền tảng và tông màu theo game.
- **Giọng viết**: hai phiên bản Fanpage + Discord, xưng “tui”, hoài niệm Gen Z dí dỏm, ít emoji, tránh dài dòng; không bịa fact hoặc trạng thái bản dịch.
- **Công cụ**: script Pillow tạo thumb từ bìa nguồn và tên game chính xác.

## Cấu trúc

- `votri-valley-publishing/SKILL.md`: hướng dẫn kích hoạt và quy trình cốt lõi.
- `votri-valley-publishing/references/THUMB-STANDARD.md`: chi tiết layout thumb, màu, QA.
- `votri-valley-publishing/references/VOICE-AND-POSTS.md`: giọng văn và công thức Fanpage/Discord.
- `votri-valley-publishing/references/EXAMPLES-AND-QA.md`: ví dụ theo các bài từng viết.
- `votri-valley-publishing/scripts/render_thumbnail.py`: tạo PNG đúng kích thước.

## Tạo thumb (không cần công cụ thiết kế)

Yêu cầu Python + Pillow:

```bash
python -m pip install Pillow
python votri-valley-publishing/scripts/render_thumbnail.py --cover my_box_art.png --title "Love Revo!! DS" --platform "NINTENDO DS" --accent pink --output Love_Revo_Viet_Hoa.png
```

Script dùng font Unicode có sẵn trong hệ thống. Không đóng gói hay phát tán font thương mại. Script là cách kết xuất bố cục và chữ chính xác; các yêu cầu tạo mới/biến đổi artwork cần công cụ minh họa phù hợp.

## Cài Skill trong ChatGPT

Tải file `skill.zip` từ bản đóng gói, tải lên khu vực Skills của ChatGPT. Khi sử dụng prompt như “Cho tui thumb Discord Việt hóa cho game này”, “Viết bài Fanpage & Discord về game này”, quy chuẩn sẽ được áp dụng.

## Lưu ý

Đây là **bộ quy tắc**; không chứa ROM, ISO, bản quyền game hay các ảnh bìa gốc của nhà phát hành. Tên game/ảnh nguồn do người dùng đưa cho từng yêu cầu. Khi chỉnh sửa từ nguồn gốc phải giữ đúng logo/nhân vật/bố cục.

## Bàn giao phiên bài đăng & thumb cho Claude (27/12/2026)

Đọc [HANDOFF_CONTENT_THUMBS_2026-12-27.md](HANDOFF_CONTENT_THUMBS_2026-12-27.md) để nắm **các bài đã viết, yêu cầu giọng văn, các game gần đây, lỗi thiết kế cần tránh** và câu lệnh tiếp quản. Đây là tài liệu cho workflow **Fanpage + Discord + thumbnail**, không phải bàn giao code game.
