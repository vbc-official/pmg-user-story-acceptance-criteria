---
name: pmg-user-story-acceptance-criteria
description: >-
  Use when: Breaking a PRD or epic into sprint-ready backlog tickets for engineering and QA. Transforms broad product requirements into vertically sliced, INVEST-compliant user stories paired with unambiguous Given-When-Then (Gherkin) acceptance criteria ready for engineering and QA automation. Produces: Vertically sliced user story with specific persona, action, and outcome statement. | Kích hoạt khi cần: Viết User Story chuẩn INVEST và tiêu chí nghiệm thu Given-When-Then - Chuyển hóa yêu cầu sản phẩm tổng quát thành các User Story cắt dọc đạt chuẩn INVEST kèm tiêu chí nghiệm thu Given-When-Then (Gherkin) rõ ràng cho đội kỹ thuật và QA tự động hóa..
---

# Crafting Testable User Stories and Given-When-Then Acceptance Criteria (Viết User Story chuẩn INVEST và tiêu chí nghiệm thu Given-When-Then)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Product Management & Agile | **Repository:** `vbc-official/pmg-user-story-acceptance-criteria`
> **VI Summary:** Chuyển hóa yêu cầu sản phẩm tổng quát thành các User Story cắt dọc đạt chuẩn INVEST kèm tiêu chí nghiệm thu Given-When-Then (Gherkin) rõ ràng cho đội kỹ thuật và QA tự động hóa.

## 1. When to Use / Khi nào kích hoạt
- Breaking a PRD or epic into sprint-ready backlog tickets for engineering and QA.
- Resolving vague tickets that cause back-and-forth clarifications during sprint execution.
- Ensuring stories deliver end-to-end user value rather than horizontal technical-only layers.
- Writing deterministic acceptance tests for complex validation, permission, or state-transition rules.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Slice vertically so every story delivers a small, verifiable increment of end-to-end user or system behavior.
- Follow the INVEST criteria: Independent, Negotiable, Valuable, Estimable, Small, and Testable.
- Express acceptance criteria in concrete Given-When-Then scenarios covering both happy paths and boundary failures.
- Keep implementation details out of the story goal while linking technical notes separately when constraints exist.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Parent Epic or PRD Section** | Link or summary of the higher-level requirement and business outcome this story supports. |
| **Actor & Role Permissions** | Specific user persona or system actor, including authentication and authorization level. |
| **Business Rules & Validations** | Exact input limits, state transitions, pricing/tier gates, and error message expectations. |
| **Design & API References** | Links to UI mockups, copy strings, or API contract endpoints relevant to the slice. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- INVEST Check: If a story exceeds 5 days of effort or cannot be demoed independently, split it further.
- Gherkin Atomicity: Each Given-When-Then scenario tests exactly one behavior or rule; avoid chaining multiple 'When' actions.
- Zero Subjective Adjectives: Replace words like 'fast', 'intuitive', or 'clean' with concrete thresholds (e.g., '< 300ms', 'inline red error text').
- 3-Scenario Minimum: Non-trivial stories require at least Happy Path, Validation/Error Path, and Unauthorized/Empty State.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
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
