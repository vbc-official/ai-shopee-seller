#!/usr/bin/env python3
"""Python CLI runner for ai-shopee-seller."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    return {field: "" for field in SKILL_SPEC["requiredFields"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    missing: List[str] = []
    present: List[str] = []
    for field in SKILL_SPEC["requiredFields"]:
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    return {"slug": SKILL_SPEC["slug"], "ready": len(missing) == 0, "present": present, "missing": missing}


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    args = parser.parse_args()
    if args.template:
        Path(args.template).write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        return 0
    if args.validate:
        report = validate_payload(json.loads(Path(args.validate).read_text(encoding="utf-8")))
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    print(json.dumps({"slug": SKILL_SPEC["slug"], "title": SKILL_SPEC["title"], "fields": SKILL_SPEC["requiredFields"]}, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
