#!/usr/bin/env python3
"""Python runner and input validator for tax-accounting-tt99-2025-chart."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "046",
  "slug": "tax-accounting-tt99-2025-chart",
  "title": "Chuyển đổi và hạch toán theo Chế độ kế toán Thông tư 99/2025/TT-BTC",
  "description": "Hướng dẫn doanh nghiệp chuyển đổi hệ thống tài khoản, quy chế tài chính, sổ sách và mẫu biểu Báo cáo tài chính từ Thông tư 200/2014/TT-BTC sang Chế độ kế toán doanh nghiệp mới theo Thông tư 99/2025/TT-BTC (áp dụng từ 01/01/2026).",
  "category": "Thuế & Kế toán Doanh nghiệp 2026",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Bảng cân đối tài khoản 31/12/2025",
      "detail": "Số dư cuối kỳ chi tiết đến cấp tiểu khoản của tất cả tài khoản theo TT 200/2014/TT-BTC."
    },
    {
      "field": "Phần mềm kế toán đang dùng",
      "detail": "Phiên bản phần mềm và khả năng hỗ trợ chuyển đổi danh mục tài khoản, mẫu BCTC theo TT 99/2025/TT-BTC."
    },
    {
      "field": "Đặc thù nghiệp vụ DN",
      "detail": "Các nghiệp vụ phát sinh thường xuyên: tài sản sinh học, bất động sản đầu tư, ngoại tệ, công cụ tài chính, thuế TNDN hoãn lại."
    },
    {
      "field": "Quy chế tài chính nội bộ",
      "detail": "Quy chế phân quyền, phê duyệt chứng từ và chính sách kế toán đang áp dụng."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Đối chiếu bảng mapping Hệ thống tài khoản TT 200 vs TT 99/2025",
      "actions": [
        "Rà soát toàn bộ danh mục tài khoản bị bãi bỏ, đổi tên, gộp hoặc bổ sung mới theo Thông tư 99/2025/TT-BTC.",
        "Lập bảng mapping 1-1 hoặc 1-N từ số dư cuối kỳ 31/12/2025 sang số dư đầu kỳ 01/01/2026."
      ]
    },
    {
      "stepTitle": "Cập nhật chính sách kế toán và Quy chế tài chính nội bộ",
      "actions": [
        "Soạn thảo/cập nhật Quy chế hạch toán kế toán (nêu rõ các tài khoản tự mở thêm, mẫu chứng từ tự thiết kế theo quyền tự chủ của TT 99/2025).",
        "Xác định đơn vị tiền tệ kế toán và quy tắc xử lý chênh lệch tỷ giá theo quy định mới."
      ]
    },
    {
      "stepTitle": "Thực hiện chuyển đổi số dư đầu kỳ 01/01/2026",
      "actions": [
        "Khóa sổ hoàn toàn năm 2025 theo TT 200/2014/TT-BTC và xuất BCTC năm 2025.",
        "Nhập số dư đầu kỳ 01/01/2026 vào hệ thống tài khoản mới TT 99/2025/TT-BTC, đảm bảo Tổng Tài sản = Tổng Nguồn vốn và khớp từng khoản mục chi tiết."
      ]
    },
    {
      "stepTitle": "Chuẩn hóa bút toán hạch toán các nghiệp vụ trọng tâm mới",
      "actions": [
        "Cập nhật các định khoản mới về ghi nhận doanh thu, giá vốn, tài sản, công cụ tài chính, dự phòng và thuế thu nhập doanh nghiệp theo hướng dẫn TT 99/2025.",
        "Kiểm tra mẫu biểu BCTC mới (Báo cáo tình hình tài chính, Báo cáo kết quả hoạt động kinh doanh, Báo cáo lưu chuyển tiền tệ, Thuyết minh BCTC)."
      ]
    },
    {
      "stepTitle": "Kiểm thử chạy thử (Dry-run) và đào tạo đội ngũ kế toán",
      "actions": [
        "Chạy thử kết chuyển cuối kỳ tháng 01/2026 trên phần mềm để kiểm tra công thức lên BCTC mới.",
        "Ban hành cẩm nang hạch toán nội bộ áp dụng thống nhất từ 01/01/2026."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc chuyển tiếp: Số dư cuối kỳ 31/12/2025 (TT 200) phải được chuyển đổi chính xác sang số dư đầu kỳ 01/01/2026 (TT 99/2025) và thuyết minh rõ trên BCTC năm 2026 (cột số đầu năm).",
    "Tính cân đối kế toán bất biến: Tổng Tài sản = Nợ phải trả + Vốn chủ sở hữu trước và sau khi chuyển đổi.",
    "Doanh nghiệp được phép bổ sung/chi tiết hóa tài khoản và tự thiết kế chứng từ miễn đảm bảo nguyên tắc kế toán và trình bày BCTC trung thực."
  ],
  "pitfalls": [
    "Vẫn sử dụng mẫu biểu và tên gọi BCTC cũ của TT 200/2014/TT-BTC cho kỳ kế toán năm 2026.",
    "Chuyển đổi số dư đầu kỳ 01/01/2026 thiếu bảng giải trình mapping, dẫn đến cột 'Số đầu năm' trên BCTC 2026 không khớp với cột 'Số cuối năm' trên BCTC 2025 đã nộp.",
    "Tự ý sửa đổi hoặc mở thêm tài khoản cấp 1 trái với quy định khung của TT 99/2025 mà không có quy chế kế toán nội bộ phê duyệt."
  ],
  "checklist": [
    "Bảng mapping chi tiết Hệ thống tài khoản từ TT 200/2014 sang TT 99/2025/TT-BTC.",
    "Biên bản chuyển số dư đầu kỳ 01/01/2026 cân đối 100%.",
    "Quy chế kế toán nội bộ cập nhật theo Thông tư 99/2025/TT-BTC.",
    "Bộ mẫu biểu Báo cáo tài chính năm 2026 chuẩn hóa trên phần mềm kế toán."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
