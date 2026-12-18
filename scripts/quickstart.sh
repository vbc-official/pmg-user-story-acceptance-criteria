#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="252"
SKILL_SLUG="pmg-user-story-acceptance-criteria"
REPO_URL="https://github.com/vbc-official/pmg-user-story-acceptance-criteria.git"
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
  printf '  - %s: %s\n' "Parent Epic or PRD Section" "Link or summary of the higher-level requirement and business outcome this story supports."
  printf '  - %s: %s\n' "Actor & Role Permissions" "Specific user persona or system actor, including authentication and authorization level."
  printf '  - %s: %s\n' "Business Rules & Validations" "Exact input limits, state transitions, pricing/tier gates, and error message expectations."
  printf '  - %s: %s\n' "Design & API References" "Links to UI mockups, copy strings, or API contract endpoints relevant to the slice."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Vertically sliced user story with specific persona, action, and outcome statement."
  printf '%s\n' "2. [ ] Numbered Given-When-Then scenarios covering happy path, validation errors, and permission boundaries."
  printf '%s\n' "3. [ ] Explicit out-of-scope note and linked dependencies."
  printf '%s\n' "4. [ ] Definition of Ready confirmation from Engineering and QA."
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
