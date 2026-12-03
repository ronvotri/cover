# Hướng dẫn cho Codex và các agent làm việc tại repo này

Đây là repository quy chuẩn thiết kế thumb và biên tập nội dung **Votri Valley**. Khi làm nhiệm vụ:

1. **Đọc** `votri-valley-publishing/SKILL.md` trước, sau đó tài liệu tham chiếu liên quan.
2. Với thumb Discord: PNG **1280×720**, ảnh bìa/box art gốc ở trái, panel tối bên phải, tên game trắng đậm, nhãn **Việt hóa** nhỏ bên dưới tên, badge hệ máy, chữ ký VOTRI VALLEY nhỏ. Không cắt/méo ảnh gốc hay đảo vị trí nhân vật, logo và đạo cụ.
3. Với bài đăng: giọng **tui**, tự trào, hoài niệm, Gen Z có duyên, ít icon; Fanpage gọn, Discord ngắn hơn. Không bịa kỷ niệm hoặc tình trạng Việt hóa/port.
4. Dùng `scripts/render_thumbnail.py` cho bước kết xuất chữ và layout. Nếu cần hình minh họa mới, dùng công cụ thiết kế phù hợp rồi kiểm tra QA.
5. Khi sửa skill, giữ metadata và refs đồng bộ; chạy kiểm định và đóng gói lại `skill.zip` bằng bộ công cụ `skill-creator` nếu có.
6. Không thêm ROM, game ISO hoặc font bản quyền vào repository.