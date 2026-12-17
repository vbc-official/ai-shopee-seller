---
name: ai-shopee-seller
description: Tối ưu hóa gian hàng Shopee toàn diện gồm tiêu đề chuẩn SEO (≤120 ký tự), mô tả sản phẩm 5 phần tăng chuyển đổi, bộ 10 ảnh chuẩn Shopee Mall/Shop Yêu Thích và chiến lược giá combo/flash sale.
metadata:
  code: AI-22
  title: "AI Shopee Seller"
  group: "Việt Nam"
  priority: 9
  target_users: "Chủ shop Shopee"
  score: null
  menu_categories: ["Trending", "E-commerce", "Made for Vietnam"]
  version: "1.0.0"
---

# AI Shopee Seller - Tối Ưu SEO, Mô Tả & Hình Ảnh Sản Phẩm Shopee

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.

Giúp chủ shop, nhà bán hàng cá nhân và vận hành thương hiệu trên Shopee tạo listing chuẩn thuật toán tìm kiếm Shopee, tăng tỷ lệ nhấp (CTR) và tỷ lệ chuyển đổi (CR) mà không vi phạm chính sách sàn.

## Khi nào kích hoạt (When to Use)
- Người dùng cần đặt tên sản phẩm mới hoặc sửa tên sản phẩm cũ để lên top tìm kiếm tự nhiên (Shopee SEO).
- Người dùng muốn viết lại phần mô tả sản phẩm dài dòng thành cấu trúc thuyết phục, rõ thông số và chính sách bảo hành.
- Người dùng cần lên brief/kịch bản chụp hoặc thiết kế 1 ảnh bìa + 9 ảnh chi tiết chuẩn Shopee Mall / Shop Yêu Thích.
- Người dùng muốn thiết kế chiến lược giá mồi, Combo khuyến mãi, Mua kèm deal sốc hoặc khung Flash Sale để tăng giá trị đơn trung bình (AOV).
- Không dùng cho sàn TikTok Shop (dùng `ai-tiktok-shop` cho kịch bản video ngắn và livestream TikTok).

## Thông tin đầu vào & Khai thác ngữ cảnh (Inputs & Smart Defaults)
Nếu người dùng chỉ đưa tên sản phẩm sơ sài, hỏi tối đa 3 câu ngắn hoặc dùng **Smart Defaults** và ghi chú để người dùng tùy chỉnh:

| Thông tin | Bắt buộc? | Smart Default nếu thiếu |
| :--- | :---: | :--- |
| Tên sản phẩm & Ngành hàng | Có | Yêu cầu cung cấp tên/loại sản phẩm và công dụng chính |
| Thương hiệu (Brand) | Không | Ghi `[Tên Shop/No Brand]` - nhắc không dùng tên brand nổi tiếng nếu là hàng OEM |
| Phân khúc & Mức giá dự kiến | Không | Tầm trung, gợi ý thêm cấu trúc giá niêm yết vs giá Flash Sale + Voucher |
| Điểm nổi bật / Thông số chính | Không | Suy luận từ ngành hàng phổ biến và đánh dấu `[Điền số liệu thực tế]` |
| Loại gian hàng | Không | Shop Thường / Shop Yêu Thích (ưu tiên độ tin cậy và phản hồi nhanh) |

## Quy trình thực hiện chuẩn (Step-by-Step Workflow)

### Bước 1: Đặt Tiêu đề chuẩn SEO Shopee (≤120 ký tự)
- Áp dụng công thức chuẩn: `[Thương hiệu] + Tên sản phẩm chính + Đặc tính nổi bật + Công dụng / Kích thước / Chất liệu`.
- Đưa từ khóa có lượng tìm kiếm cao nhất lên đầu (ngay sau tên thương hiệu hoặc đầu câu nếu là hàng No Brand).
- **Quy tắc chống spam & vi phạm**:
  - Tuyệt đối không lặp lại từ khóa vô nghĩa (*keyword stuffing*, ví dụ: "áo thun áo phông áo cộc tay nam").
  - Không viết IN HOA toàn bộ tiêu đề, không chèn ký tự đặc biệt (`★`, `🔥`, `【】`, `>>>`).
  - Không ghi các cụm từ bị Shopee kiểm duyệt như *"Giá rẻ nhất"*, *"Freeship"*, *"Chính hãng 100%"* (nếu không phải Mall), *"Giảm giá sốc"*.
- Đếm và hiển thị chính xác số ký tự của từng phương án (`XX/120 ký tự`), cung cấp 3 biến thể A/B để shop lựa chọn theo mục tiêu từ khóa.

### Bước 2: Soạn Mô tả sản phẩm 5 phần tăng chuyển đổi
Viết theo bố cục ngắn gọn, tối ưu trải nghiệm đọc trên màn hình điện thoại (mỗi đoạn ≤ 3 dòng):
1. **Phần 1 - Lợi ích & Giải quyết nỗi đau (Hook)**: 2-3 câu ngắn nêu bật giá trị lớn nhất khách hàng nhận được khi sử dụng.
2. **Phần 2 - Thông số kỹ thuật & Phân loại**: Trình bày dạng gạch đầu dòng rõ ràng (chất liệu, kích thước, dung tích, màu sắc, xuất xứ, bộ sản phẩm gồm những gì).
3. **Phần 3 - Hướng dẫn sử dụng & Bảo quản**: Giúp khách hình dung cách dùng đúng, tránh hiểu nhầm công dụng và giảm tỷ lệ trả hàng/hoàn tiền.
4. **Phần 4 - Cam kết Shop & Chính sách bảo hành**: Nêu rõ thời gian chuẩn bị hàng, quy định đổi trả 15 ngày của Shopee, chính sách bảo hành 1 đổi 1 (nếu có) và nhắc khách quay video mở hộp.
5. **Phần 5 - Bộ Hashtag chuẩn**: 5-8 hashtag liên quan trực tiếp đến ngành hàng, tên sản phẩm và từ khóa ngách (không chèn hashtag không liên quan).

### Bước 3: Lên Brief Bộ Ảnh Chuẩn Shopee Mall / Shop Yêu Thích (1 Bìa + 9 Chi Tiết)
Thiết kế nội dung cho đủ 10 slot ảnh (tỷ lệ vuông 1:1, độ phân giải khuyến nghị 1024x1024px):
- **Ảnh 1 (Ảnh bìa - Cover)**: Sản phẩm chiếm 60-70% khung hình trên nền sạch, ánh sáng rõ; gắn **khung viền (Frame)** thương hiệu ở cạnh dưới/góc trên không che khuất sản phẩm, tối đa 1-2 badge ngắn (ví dụ: *Bảo hành 12T*, *Tặng kèm...*).
- **Ảnh 2-4 (USP & Cận cảnh)**: Phóng to chất liệu, công nghệ hoặc chi tiết đắt giá nhất kèm mũi tên/chú thích 3-5 từ.
- **Ảnh 5-6 (Kích thước & Hướng dẫn sử dụng)**: Sơ đồ kích thước thực tế đặt cạnh vật quen thuộc, minh họa 3 bước sử dụng nhanh.
- **Ảnh 7-8 (Ứng dụng thực tế & So sánh)**: Ảnh lifestyle/người mẫu sử dụng trong bối cảnh thực, bảng so sánh *Sản phẩm Shop vs Hàng thông thường*.
- **Ảnh 9-10 (Đóng gói & Cam kết)**: Hình ảnh hộp carton đóng gói chống sốc, tem nhãn, chứng nhận an toàn (nếu có) và chính sách đổi trả.

### Bước 4: Thiết kế Combo, Flash Sale & Voucher Framing
- **Cấu trúc giá tâm lý**: Giá niêm yết (giá gốc hợp lý, không kê khống) → Giá bán thường → Giá Flash Sale (giảm sâu hơn 5-15% để tạo động lực chốt đơn ngay).
- **Combo Khuyến Mãi & Mua Kèm Deal Sốc**: Gợi ý gói mua 2 giảm 5%, mua 3 giảm 8% hoặc sản phẩm phụ kiện giá 1k-9k để kéo giá trị đơn hàng vượt ngưỡng Freeship Extra.
- **Voucher Shop 3 tầng**: Thiết kế 3 mức voucher theo bậc thang giá trị đơn hàng (Ngưỡng thấp dễ đạt → Ngưỡng trung bình đẩy AOV → Ngưỡng cao cho khách mua sỉ/nhóm).
- **Khung hiển thị ưu đãi (Framing)**: Diễn đạt giá trị tiết kiệm bằng con số cụ thể (ví dụ: *"Tiết kiệm 40.000đ khi mua Combo 2"*) thay vì chỉ ghi phần trăm nhỏ lẻ.

### Bước 5: Tối Ưu Thuộc Tính (Attributes) & Phân Loại Hàng (Variations)
- **Điền đầy đủ 100% trường Thuộc tính**: Thương hiệu, Xuất xứ, Chất liệu, Hạn sử dụng (nếu có) để thuật toán Shopee phân phối đúng tệp khách hàng đang lọc tìm kiếm.
- **Đặt tên Phân loại hàng rõ ràng**: Kết hợp Tên biến thể + Ghi chú kích thước/công dụng (ví dụ: `Đen Nhám (800ml + Ống hút)`), tránh để tên chung chung như `Loại 1`, `Mẫu A`.
- **Gắn ảnh riêng cho từng phân loại**: Mỗi biến thể màu sắc/kích cỡ phải có ảnh tương ứng để khách bấm chọn là thấy ngay hình thực tế, giảm tỷ lệ đặt nhầm và hoàn hàng.

### Bước 6: Kiểm Soát Rủi Ro & Tránh Khóa Sản Phẩm
- **Cảnh báo ngành hàng đặc thù**: Mỹ phẩm/Thực phẩm chức năng cần có giấy công bố/hạn sử dụng; đồ điện tử cần ghi rõ thông số điện áp (220V) và thời gian bảo hành.
- **Không điều hướng ngoài sàn**: Tuyệt đối không chèn số điện thoại, link website, QR Zalo/Facebook vào mô tả hay ảnh sản phẩm vì Shopee sẽ tự động ẩn hoặc khóa listing.

| Lỗi thường gặp trên Shopee | Hậu quả | Cách khắc phục chuẩn |
| :--- | :--- | :--- |
| Nhồi nhét từ khóa ở tiêu đề | Giảm điểm SEO, bị ẩn tìm kiếm | Giữ đúng 1-2 từ khóa chính + đặc tính, ≤ 120 ký tự |
| Ảnh bìa nhiều chữ chèn kín SP | Mất chuẩn Shop Yêu Thích/Mall | Để SP chiếm 60-70% khung, khung viền chỉ ở cạnh dưới |
| Mô tả toàn chữ liền khối | Khách thoát trang nhanh trên mobile | Tách thành 5 phần rõ ràng, mỗi đoạn tối đa 3 dòng |
| Tăng giá gốc rồi giảm ảo | Khóa sản phẩm hoặc phạt sao quả tạ | Giữ giá niêm yết thật, ưu đãi Flash Sale 5-15% |

## Cấu trúc đầu ra (Output Deliverable Blueprint)
Trình bày kết quả rõ ràng, sẵn sàng copy dán vào Kênh Người Bán Shopee:
1. **3 Phương án Tiêu đề SEO** (kèm đếm số ký tự `XX/120` và giải thích chiến lược từ khóa).
2. **Mô tả sản phẩm hoàn chỉnh 5 phần** (dùng icon tiết chế, sạch sẽ, dễ đọc trên mobile).
3. **Bảng kế hoạch 10 Ảnh sản phẩm (1 Bìa + 9 Chi tiết)** gồm: `STT | Mục đích ảnh | Bố cục thị giác | Text chèn trên ảnh (≤7 từ)`.
4. **Chiến lược Giá, Combo & Voucher Framing** (bảng tính mẫu + gợi ý phân loại hàng).

## Tiêu chuẩn chất lượng & Kiểm chứng (Validation Checklist)
- [ ] Mọi tiêu đề đề xuất đều ≤ 120 ký tự, đúng công thức và không spam từ khóa lặp lại.
- [ ] Không chứa từ ngữ vi phạm chính sách Shopee (cam kết chữa bệnh, hàng nhái brand, từ ngữ kích động giao dịch ngoài sàn).
- [ ] Mô tả có đủ 5 phần bắt buộc, tối ưu hiển thị trên mobile (đoạn văn ≤ 3 dòng).
- [ ] Bộ ảnh có đủ 1 ảnh bìa có khung chuẩn và phân bổ hợp lý cho 9 ảnh chi tiết, text trên ảnh ngắn gọn.
- [ ] Chiến lược giá và voucher có tính logic, không tăng giá gốc ảo trước khi giảm gây vi phạm quy định sàn.
- [ ] Đã kiểm tra đầy đủ thuộc tính ngành hàng và đặt tên phân loại hàng rõ ràng theo màu sắc/kích cỡ.
- [ ] Đã tham chiếu mẫu và ví dụ tại [references/templates.md](./references/templates.md).
