# Quy cách thumbnail chuẩn Votri Valley (03/12/2026)

## Nguồn chuẩn

**10 thumb đã được người dùng duyệt trong cùng phiên chat** là layout mặc định. Chúng là 10 tệp PNG riêng, kích thước 1280×720, không phải một ảnh collage; bản 5 cột chỉ dùng để QA. Tránh lẫn mẫu trước đó (thumb minh họa tràn khung, chữ “Việt hóa” quá to) với chuẩn mới.

Các mẫu gồm: Manhunt 2 (PSP), Harvest Moon DS: Grand Bazaar (NDS), Story of Seasons: Trio of Towns (3DS), Love Revo!! DS (NDS), ObsCure (PS2), The Last Story (Wii), MapleStory 3DS, Yo-kai Watch, Yo-kai Watch 2, Yo-kai Watch 3.

## Canvas & bố cục (tỷ lệ tương đối)

- **Canvas**: 1280 × 720 pixels, ngang **16:9**, PNG RGB/sRGB; kích thước này có thể xem rõ trong ô đính kèm Discord.
- **Bên trái ~43–47%**: ảnh bìa gốc kiểu hộp game nghiêng nhẹ, hiện đầy đủ box art, có viền và đổ bóng nhẹ. Nghiêng để tạo chiều sâu chứ không méo nhân vật/logo. Không bắt buộc phải nghiêng nếu ảnh gốc quá mỏng/cần đọc chữ.
- **Bên phải ~52–55%**: panel rounded rectangle tối (xanh than/gần đen); có chấm lưới mờ, viền và điểm nhấn cùng tông; tạo khoảng trống an toàn ở các mép.
- **Tựa game**: trắng ngà/trắng, sans-serif đậm, 1–3 dòng, ưu tiên đúng chữ và đọc được trên điện thoại. **Không viết thêm “Việt hóa” vào chính logo game**.
- **Nhãn “Việt hóa”**: nhãn dạng viên/badge chữ trắng, nền tối hoặc nhấn dịu, viền màu; **nhỏ hơn đáng kể so với tựa** và đặt ngay dưới tựa (khoảng 12–24 px), không chạy xuống tận đáy hoặc đè bìa.
- **Nền tảng**: nhãn nhỏ ở góc phải phía trên: PSP / PLAYSTATION 2 / NINTENDO DS / NINTENDO 3DS / NINTENDO WII... Không tự suy ra sai nền tảng.
- **Chữ ký**: “VOTRI VALLEY”, nhỏ, khiêm tốn gần đáy panel.
- **Phông nền ngoài panel**: tối và đồ họa hình khối xéo, góc bo, đường kẻ mảnh; màu nhấn đổi theo game, không thêm cảnh/phụ kiện lạ làm mất sự đồng bộ.

## Màu theo thể loại (gợi ý, không khóa cứng)

| Hướng | Màu nhấn | Dùng cho |
| --- | --- | --- |
| Đỏ đen | #FF515A | Kinh dị, sinh tồn: Manhunt, ObsCure |
| Vàng ấm + xanh ô-liu | #F1C747 | Nông trại, fantasy, JRPG: Harvest Moon, Story of Seasons, Yo-kai Watch |
| Hồng tím | #F197C9 | Otome, tình cảm: Love Revo!! DS |
| Cam vàng | #F5AA45 | Hành động, MapleStory |
| Xanh dương | #66A9F3 | Sci-fi, công nghệ |

## Ràng buộc không được phạm

1. Tên/phiên bản/nền tảng đúng: game có chữ Nhật người dùng đã chỉ định tên **Love Revo!! DS** thì panel phải ghi chính xác thế, không giữ tên Nhật làm tiêu đề chính.
2. Bảo toàn ảnh gốc: không đưa kiếm/nhân vật/biểu tượng sang vị trí khác khi chỉ được yêu cầu làm thumb. Phản hồi trước đây về thanh kiếm Xenoblade ở giữa là **bài học bắt buộc**.
3. Không làm chữ “Việt hóa” to hơn tên game; không biến thành một dải lớn che 1/3 thumbnail.
4. Cùng một bộ 10 thumbnail vẫn phải có **màu riêng của từng game**, không dán 10 lần một ảnh khác tên; layout mới là phần lặp.
5. Không cắt ảnh nguồn theo kiểu cover-fill gây mất logo và nhân vật. Dùng contain hoặc thiết kế lớp sau ảnh.
6. Font phải hỗ trợ dấu Việt; kiểm tra cả “ệ”, “ó”; không cung cấp file font hệ thống cho người dùng.
7. Xuất đúng 1280×720, không phải 16:9 gần đúng (ví dụ 1536×1024) và không kéo dãn từ ảnh vuông.

## Workflow sản xuất

1. Nhận ảnh nguồn → phân loại tên và platform → tạo danh sách đủ số lượng.
2. Đặt mỗi ảnh lên layout chuẩn; để phần khoảng trắng, contrast title và dấu Việt chính xác.
3. Nếu người dùng chỉ cần cover chuẩn, chạy script Pillow: `scripts/render_thumbnail.py`.
4. Với nhu cầu tạo ảnh minh họa mới, dùng trình tạo/chỉnh ảnh, sau đó **render chữ thật** bằng lớp typography riêng và kiểm tra kích thước cuối.
5. Với 2 ảnh trở lên: dựng contact sheet QA, rà đúng số ảnh, tên, trùng ảnh, lỗi cắt bìa, dấu Việt; sau đó xuất từng ảnh PNG + zip.

## Câu lệnh ví dụ

```bash
python scripts/render_thumbnail.py --cover input.jpg --title "Story of Seasons: Trio of Towns" --platform "NINTENDO 3DS" --accent gold --output output.png
python scripts/render_thumbnail.py --cover japanese_cover.webp --title "Love Revo!! DS" --platform "NINTENDO DS" --accent pink --output love_revo.png
```
