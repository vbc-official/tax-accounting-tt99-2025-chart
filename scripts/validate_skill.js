#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
