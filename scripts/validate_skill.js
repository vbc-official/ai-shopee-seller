#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");
const SKILL_SPEC = {
  "slug": "ai-shopee-seller",
  "title": "AI Shopee Seller - Create Shopee SEO titles, descriptions, and product visuals | Tạo tiêu đề, mô tả và ảnh sản phẩm trên Shopee",
  "description": "Create Shopee SEO titles, descriptions, and product visuals. Tạo tiêu đề, mô tả và ảnh sản phẩm trên Shopee. Target: Shopee Sellers / Chủ shop Shopee.",
  "prompts": [
    "Người dùng cần đặt tên sản phẩm mới hoặc sửa tên sản phẩm cũ để lên top tìm kiếm tự nhiên (Shopee SEO)",
    "Người dùng muốn viết lại phần mô tả sản phẩm dài dòng thành cấu trúc thuyết phục, rõ thông số và chính sách bảo hành",
    "Người dùng cần lên brief/kịch bản chụp hoặc thiết kế 1 ảnh bìa + 9 ảnh chi tiết chuẩn Shopee Mall / Shop Yêu Thích"
  ],
  "requiredFields": [
    "goal",
    "context",
    "audience",
    "outputFormat"
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const f of SKILL_SPEC.requiredFields) tpl[f] = "";
  return tpl;
}

function validateInput(payload) {
  const missing = SKILL_SPEC.requiredFields.filter((f) => payload[f] === undefined || payload[f] === null || String(payload[f]).trim() === "");
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, missing };
}

if (require.main === module) {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    fs.writeFileSync(path.resolve(args[tplIdx + 1]), JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
  } else {
    console.log(JSON.stringify({ slug: SKILL_SPEC.slug, title: SKILL_SPEC.title, fields: SKILL_SPEC.requiredFields }, null, 2));
  }
}
module.exports = { SKILL_SPEC, buildTemplate, validateInput };
