# AI Shopee Seller

> **EN:** Create Shopee SEO titles, descriptions, and product visuals | **VI:** Tạo tiêu đề, mô tả và ảnh sản phẩm trên Shopee
> **Target Users / Đối tượng:** Shopee Sellers / Chủ shop Shopee | **Group:** Priority #9 (AI Shopee & TikTok) | **Categories:** `Trending, E-commerce, Made for Vietnam`

Create Shopee SEO titles, descriptions, and product visuals. Tạo tiêu đề, mô tả và ảnh sản phẩm trên Shopee.

---

## When to Use / Khi nào sử dụng

- Người dùng cần đặt tên sản phẩm mới hoặc sửa tên sản phẩm cũ để lên top tìm kiếm tự nhiên (Shopee SEO).
- Người dùng muốn viết lại phần mô tả sản phẩm dài dòng thành cấu trúc thuyết phục, rõ thông số và chính sách bảo hành.
- Người dùng cần lên brief/kịch bản chụp hoặc thiết kế 1 ảnh bìa + 9 ảnh chi tiết chuẩn Shopee Mall / Shop Yêu Thích.
- Người dùng muốn thiết kế chiến lược giá mồi, Combo khuyến mãi, Mua kèm deal sốc hoặc khung Flash Sale để tăng giá trị đơn trung bình (AOV).
- Không dùng cho sàn TikTok Shop (dùng `ai-tiktok-shop` cho kịch bản video ngắn và livestream TikTok).

## Workflow / Quy trình thực hiện

1. Đặt Tiêu đề chuẩn SEO Shopee (≤120 ký tự)
2. Soạn Mô tả sản phẩm 5 phần tăng chuyển đổi
3. Lên Brief Bộ Ảnh Chuẩn Shopee Mall / Shop Yêu Thích (1 Bìa + 9 Chi Tiết)
4. Thiết kế Combo, Flash Sale & Voucher Framing
5. Tối Ưu Thuộc Tính (Attributes) & Phân Loại Hàng (Variations)
6. Kiểm Soát Rủi Ro & Tránh Khóa Sản Phẩm

## Inside This Skill / Tài liệu bên trong

- [skills/ai-shopee-seller/SKILL.md](./skills/ai-shopee-seller/SKILL.md) - Operating manual, Smart Defaults, output blueprint, and validation checklist.
- [skills/ai-shopee-seller/references/templates.md](./skills/ai-shopee-seller/references/templates.md) - Copy-ready English & Vietnamese templates and worked examples.

---

## Installation / Cài đặt

```bash
git clone https://github.com/vbc-official/ai-shopee-seller.git
```

### Antigravity (Plugin)
Copy `ai-shopee-seller/` into your plugins directory / Chép thư mục `ai-shopee-seller/` vào:
- **Windows:** `%USERPROFILE%\.gemini\config\plugins\ai-shopee-seller\`
- **macOS / Linux:** `~/.gemini/config/plugins/ai-shopee-seller/`

### Antigravity / Gemini CLI / Claude Code / Codex / Cursor (Standalone Skill)
Copy `skills/ai-shopee-seller/` into `~/.gemini/config/skills/`, `~/.claude/skills/`, or `.agents/skills/` in your project.

---

## Core Capabilities & Functional Overview / Chức năng Cốt lõi

1. **Structured AI Execution:** Loads the full operating manual in `skills/ai-shopee-seller/SKILL.md` and bilingual templates in `skills/ai-shopee-seller/references/templates.md`.
2. **Input Schema Validation:** Validates required context fields (`goal`, `context`, `audience`, `outputFormat`) before execution.
3. **5-Language CLI Tooling (`scripts/`):** Ships ready-to-run utilities in **Python, TypeScript, JavaScript, Shell, and PowerShell**.

### Sample Prompts / Câu lệnh mẫu
- *"Người dùng cần đặt tên sản phẩm mới hoặc sửa tên sản phẩm cũ để lên top tìm kiếm tự nhiên (Shopee SEO)"*
- *"Người dùng muốn viết lại phần mô tả sản phẩm dài dòng thành cấu trúc thuyết phục, rõ thông số và chính sách bảo hành"*
- *"Người dùng cần lên brief/kịch bản chụp hoặc thiết kế 1 ảnh bìa + 9 ảnh chi tiết chuẩn Shopee Mall / Shop Yêu Thích"*

## Multi-Language CLI Runners (`scripts/`)

| Language | File | Sample Commands |
| :--- | :--- | :--- |
| **Python** | `scripts/run_skill.py` | `python scripts/run_skill.py --template input.json` / `--validate input.json` |
| **TypeScript** | `scripts/skill_runner.ts` | `node scripts/skill_runner.ts --validate input.json` |
| **JavaScript** | `scripts/validate_skill.js` | `node scripts/validate_skill.js --template input.json` |
| **Shell (Bash)** | `scripts/quickstart.sh` | `bash scripts/quickstart.sh --info` |
| **PowerShell** | `scripts/Invoke-Skill.ps1` | `pwsh -File scripts/Invoke-Skill.ps1 -Mode Info` |

---

## License / Giấy phép

Released under the **[MIT License](./LICENSE)** - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
Published by [Vietnam Enterprise Community Development Co., Ltd. (VBC)](https://github.com/vbc-official).
