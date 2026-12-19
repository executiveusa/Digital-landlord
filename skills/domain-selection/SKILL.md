---
name: domain-selection
description: Choose memorable relevant domains without buying.
---
# domain-selection
Read ../../AGENTS.md first. Inputs: task scope, property ID or candidate, evidence and authorized budget. Tools: Hostinger availability API if authorized, registrar lookup, RDAP. Discover capabilities and verify credentials before use; if unavailable, report BLOCKED rather than invent results.
## Procedure
Generate service-city and brandable variants; check trademark, history, renewal cost, availability with registrar; RDAP absence is not proof. No exact-match ranking guarantee; require approval before purchase.
## Output
domain-shortlist.json: include source URLs, observation dates, assumptions, confidence, decision, blockers and next action. Never include secrets or customer PII in Git.
## Walk test
Given only the repository root and a task matching this skill, locate this file, identify required inputs and tool permissions, produce the named artifact or a precise blocker, and record PASS/FAIL/BLOCKED. No external mutation in a dry run.
