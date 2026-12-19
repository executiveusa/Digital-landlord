---
name: investment-underwriting
description: Estimate risk-adjusted property economics.
---
# investment-underwriting
Read ../../AGENTS.md first. Inputs: task scope, property ID or candidate, evidence and authorized budget. Tools: Spreadsheet or local calculation; market evidence. Discover capabilities and verify credentials before use; if unavailable, report BLOCKED rather than invent results.
## Procedure
Model qualified leads × close rate × job value × commission; compare rent and pay-per-lead; include costs, downside and break-even; label assumptions and confidence; reject weak fulfillment.
## Output
investment-memo.json: include source URLs, observation dates, assumptions, confidence, decision, blockers and next action. Never include secrets or customer PII in Git.
## Walk test
Given only the repository root and a task matching this skill, locate this file, identify required inputs and tool permissions, produce the named artifact or a precise blocker, and record PASS/FAIL/BLOCKED. No external mutation in a dry run.
