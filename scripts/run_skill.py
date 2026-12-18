#!/usr/bin/env python3
"""Python runner and input validator for pmg-user-story-acceptance-criteria."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "252",
  "slug": "pmg-user-story-acceptance-criteria",
  "title": "Crafting Testable User Stories and Given-When-Then Acceptance Criteria",
  "description": "Transforms broad product requirements into vertically sliced, INVEST-compliant user stories paired with unambiguous Given-When-Then (Gherkin) acceptance criteria ready for engineering and QA automation.",
  "category": "Product Management & Agile",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Parent Epic or PRD Section",
      "detail": "Link or summary of the higher-level requirement and business outcome this story supports."
    },
    {
      "field": "Actor & Role Permissions",
      "detail": "Specific user persona or system actor, including authentication and authorization level."
    },
    {
      "field": "Business Rules & Validations",
      "detail": "Exact input limits, state transitions, pricing/tier gates, and error message expectations."
    },
    {
      "field": "Design & API References",
      "detail": "Links to UI mockups, copy strings, or API contract endpoints relevant to the slice."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Slice the Requirement Vertically",
      "actions": [
        "Split large features by workflow step, user role, or happy-path vs. edge-case rather than frontend-vs-backend tickets.",
        "Verify each slice can be completed, tested, and demonstrated within a single sprint (ideally 1 to 3 days of work)."
      ]
    },
    {
      "stepTitle": "Write the User Story Statement",
      "actions": [
        "Draft the 'As a [specific role], I want [action], so that [measurable benefit]' statement without generic 'As a user' phrasing.",
        "Add a concise Context block explaining why this slice matters and what is explicitly out of scope for this ticket."
      ]
    },
    {
      "stepTitle": "Author Given-When-Then Acceptance Criteria",
      "actions": [
        "Write at least one Happy Path scenario specifying initial state (Given), user/system trigger (When), and observable outcome (Then).",
        "Add Negative, Boundary, and Permission scenarios covering invalid inputs, unauthorized roles, and network or concurrency errors."
      ]
    },
    {
      "stepTitle": "Attach Non-Functional and Telemetry Notes",
      "actions": [
        "Specify required analytics events, accessibility expectations (keyboard focus, ARIA labels), and latency targets if applicable.",
        "Run the Three Amigos check (PM, Dev, QA) to confirm zero ambiguity before moving the story to Ready."
      ]
    },
    {
      "stepTitle": "Validate Testability and Dependencies",
      "actions": [
        "Ensure every 'Then' clause can be verified by an automated test or deterministic manual QA step.",
        "Flag any upstream ticket dependencies and link blocking/blocked relationships in the issue tracker."
      ]
    }
  ],
  "rules": [
    "INVEST Check: If a story exceeds 5 days of effort or cannot be demoed independently, split it further.",
    "Gherkin Atomicity: Each Given-When-Then scenario tests exactly one behavior or rule; avoid chaining multiple 'When' actions.",
    "Zero Subjective Adjectives: Replace words like 'fast', 'intuitive', or 'clean' with concrete thresholds (e.g., '< 300ms', 'inline red error text').",
    "3-Scenario Minimum: Non-trivial stories require at least Happy Path, Validation/Error Path, and Unauthorized/Empty State."
  ],
  "pitfalls": [
    "Writing horizontal tickets like 'Build database table' or 'Create React form' that deliver no testable user value alone.",
    "Using vague acceptance criteria such as 'User can edit profile' without specifying field limits, save feedback, or failure behavior.",
    "Bundling five unrelated edge enhancements into one story, inflating estimates and delaying code review.",
    "Omitting role-based access rules until QA discovers an unauthorized user can trigger the endpoint."
  ],
  "checklist": [
    "Vertically sliced user story with specific persona, action, and outcome statement.",
    "Numbered Given-When-Then scenarios covering happy path, validation errors, and permission boundaries.",
    "Explicit out-of-scope note and linked dependencies.",
    "Definition of Ready confirmation from Engineering and QA."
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
