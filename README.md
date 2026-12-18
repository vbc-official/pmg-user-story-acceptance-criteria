# Crafting Testable User Stories and Given-When-Then Acceptance Criteria (Viết User Story chuẩn INVEST và tiêu chí nghiệm thu Given-When-Then)

> **Category / Danh mục:** Product Management & Agile | **Repository:** `vbc-official/pmg-user-story-acceptance-criteria` | **License:** MIT

- **EN:** Transforms broad product requirements into vertically sliced, INVEST-compliant user stories paired with unambiguous Given-When-Then (Gherkin) acceptance criteria ready for engineering and QA automation.
- **VI:** **Viết User Story chuẩn INVEST và tiêu chí nghiệm thu Given-When-Then** - Chuyển hóa yêu cầu sản phẩm tổng quát thành các User Story cắt dọc đạt chuẩn INVEST kèm tiêu chí nghiệm thu Given-When-Then (Gherkin) rõ ràng cho đội kỹ thuật và QA tự động hóa.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Crafting Testable User Stories and Given-When-Then Acceptance Criteria** (**Viết User Story chuẩn INVEST và tiêu chí nghiệm thu Given-When-Then**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Breaking a PRD or epic into sprint-ready backlog tickets for engineering and QA.
- Resolving vague tickets that cause back-and-forth clarifications during sprint execution.
- Ensuring stories deliver end-to-end user value rather than horizontal technical-only layers.
- Writing deterministic acceptance tests for complex validation, permission, or state-transition rules.

**Sample Prompts (EN / VI):**
- *"Use `pmg-user-story-acceptance-criteria` to execute Crafting Testable User Stories and Given-When-Then Acceptance Criteria for my current project."*
- *"Áp dụng skill `pmg-user-story-acceptance-criteria` (Viết User Story chuẩn INVEST và tiêu chí nghiệm thu Given-When-Then) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Crafting Testable User Stories and Given-When-Then Acceptance Criteria."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Slice vertically so every story delivers a small, verifiable increment of end-to-end user or system behavior.
- Follow the INVEST criteria: Independent, Negotiable, Valuable, Estimable, Small, and Testable.
- Express acceptance criteria in concrete Given-When-Then scenarios covering both happy paths and boundary failures.
- Keep implementation details out of the story goal while linking technical notes separately when constraints exist.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Parent Epic or PRD Section** | Link or summary of the higher-level requirement and business outcome this story supports. |
| **Actor & Role Permissions** | Specific user persona or system actor, including authentication and authorization level. |
| **Business Rules & Validations** | Exact input limits, state transitions, pricing/tier gates, and error message expectations. |
| **Design & API References** | Links to UI mockups, copy strings, or API contract endpoints relevant to the slice. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Parent Epic or PRD Section": "<Link or summary of the higher-level requirement >",
  "Actor & Role Permissions": "<Specific user persona or system actor, including>",
  "Business Rules & Validations": "<Exact input limits, state transitions, pricing/t>",
  "Design & API References": "<Links to UI mockups, copy strings, or API contra>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Slice the Requirement Vertically
  - Split large features by workflow step, user role, or happy-path vs. edge-case rather than frontend-vs-backend tickets.
  - Verify each slice can be completed, tested, and demonstrated within a single sprint (ideally 1 to 3 days of work).

### Step 2: Write the User Story Statement
  - Draft the 'As a [specific role], I want [action], so that [measurable benefit]' statement without generic 'As a user' phrasing.
  - Add a concise Context block explaining why this slice matters and what is explicitly out of scope for this ticket.

### Step 3: Author Given-When-Then Acceptance Criteria
  - Write at least one Happy Path scenario specifying initial state (Given), user/system trigger (When), and observable outcome (Then).
  - Add Negative, Boundary, and Permission scenarios covering invalid inputs, unauthorized roles, and network or concurrency errors.

### Step 4: Attach Non-Functional and Telemetry Notes
  - Specify required analytics events, accessibility expectations (keyboard focus, ARIA labels), and latency targets if applicable.
  - Run the Three Amigos check (PM, Dev, QA) to confirm zero ambiguity before moving the story to Ready.

### Step 5: Validate Testability and Dependencies
  - Ensure every 'Then' clause can be verified by an automated test or deterministic manual QA step.
  - Flag any upstream ticket dependencies and link blocking/blocked relationships in the issue tracker.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- INVEST Check: If a story exceeds 5 days of effort or cannot be demoed independently, split it further.
- Gherkin Atomicity: Each Given-When-Then scenario tests exactly one behavior or rule; avoid chaining multiple 'When' actions.
- Zero Subjective Adjectives: Replace words like 'fast', 'intuitive', or 'clean' with concrete thresholds (e.g., '< 300ms', 'inline red error text').
- 3-Scenario Minimum: Non-trivial stories require at least Happy Path, Validation/Error Path, and Unauthorized/Empty State.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Writing horizontal tickets like 'Build database table' or 'Create React form' that deliver no testable user value alone.
- [!] Using vague acceptance criteria such as 'User can edit profile' without specifying field limits, save feedback, or failure behavior.
- [!] Bundling five unrelated edge enhancements into one story, inflating estimates and delaying code review.
- [!] Omitting role-based access rules until QA discovers an unauthorized user can trigger the endpoint.

### Verification Checklist
- [ ] Vertically sliced user story with specific persona, action, and outcome statement.
- [ ] Numbered Given-When-Then scenarios covering happy path, validation errors, and permission boundaries.
- [ ] Explicit out-of-scope note and linked dependencies.
- [ ] Definition of Ready confirmation from Engineering and QA.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/pmg-user-story-acceptance-criteria.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\pmg-user-story-acceptance-criteria` (Windows) or `~/.gemini/config/plugins/pmg-user-story-acceptance-criteria` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/pmg-user-story-acceptance-criteria/` into `.agents/skills/pmg-user-story-acceptance-criteria` or `.claude/skills/pmg-user-story-acceptance-criteria`.

### Repository Layout / Cấu trúc tệp
```text
pmg-user-story-acceptance-criteria/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/pmg-user-story-acceptance-criteria/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
