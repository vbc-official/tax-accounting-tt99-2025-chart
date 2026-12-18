#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="046"
SKILL_SLUG="tax-accounting-tt99-2025-chart"
REPO_URL="https://github.com/vbc-official/tax-accounting-tt99-2025-chart.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Bảng cân đối tài khoản 31/12/2025" "Số dư cuối kỳ chi tiết đến cấp tiểu khoản của tất cả tài khoản theo TT 200/2014/TT-BTC."
  printf '  - %s: %s\n' "Phần mềm kế toán đang dùng" "Phiên bản phần mềm và khả năng hỗ trợ chuyển đổi danh mục tài khoản, mẫu BCTC theo TT 99/2025/TT-BTC."
  printf '  - %s: %s\n' "Đặc thù nghiệp vụ DN" "Các nghiệp vụ phát sinh thường xuyên: tài sản sinh học, bất động sản đầu tư, ngoại tệ, công cụ tài chính, thuế TNDN hoãn lại."
  printf '  - %s: %s\n' "Quy chế tài chính nội bộ" "Quy chế phân quyền, phê duyệt chứng từ và chính sách kế toán đang áp dụng."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng mapping chi tiết Hệ thống tài khoản từ TT 200/2014 sang TT 99/2025/TT-BTC."
  printf '%s\n' "2. [ ] Biên bản chuyển số dư đầu kỳ 01/01/2026 cân đối 100%."
  printf '%s\n' "3. [ ] Quy chế kế toán nội bộ cập nhật theo Thông tư 99/2025/TT-BTC."
  printf '%s\n' "4. [ ] Bộ mẫu biểu Báo cáo tài chính năm 2026 chuẩn hóa trên phần mềm kế toán."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
