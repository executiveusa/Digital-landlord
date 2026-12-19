---
name: contractor-qualification
description: Verify fulfillment partners before routing.
---
# contractor-qualification
Read ../../AGENTS.md first. Inputs: task scope, property ID or candidate, evidence and authorized budget. Tools: Public license registries, approved CRM, human relationship owner. Discover capabilities and verify credentials before use; if unavailable, report BLOCKED rather than invent results.
## Procedure
Check service area, licensing where required, insurance, capacity, response and terms; no unsolicited outreach without approval; consent before sharing customer details.
## Output
partner-dossier.json: include source URLs, observation dates, assumptions, confidence, decision, blockers and next action. Never include secrets or customer PII in Git.
## Walk test
Given only the repository root and a task matching this skill, locate this file, identify required inputs and tool permissions, produce the named artifact or a precise blocker, and record PASS/FAIL/BLOCKED. No external mutation in a dry run.
