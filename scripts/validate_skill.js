#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
