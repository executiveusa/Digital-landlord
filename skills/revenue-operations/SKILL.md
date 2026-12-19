---
name: revenue-operations
description: Track actual collected rent and commissions.
---
# revenue-operations
Read ../../AGENTS.md first. Inputs: task scope, property ID or candidate, evidence and authorized budget. Tools: GOAT revenue ledger or approved accounting system. Discover capabilities and verify credentials before use; if unavailable, report BLOCKED rather than invent results.
## Procedure
Reconcile lead/job/contract/payment, disputes, costs and net profit; separate forecasts from cash; no charges or contract changes without approval.
## Output
revenue-report.json: include source URLs, observation dates, assumptions, confidence, decision, blockers and next action. Never include secrets or customer PII in Git.
## Walk test
Given only the repository root and a task matching this skill, locate this file, identify required inputs and tool permissions, produce the named artifact or a precise blocker, and record PASS/FAIL/BLOCKED. No external mutation in a dry run.
