---
name: teacher-research
description: Convert instructor teachings into tested rules.
---
# teacher-research
Read ../../AGENTS.md first. Inputs: task scope, property ID or candidate, evidence and authorized budget. Tools: Firecrawl transcript, official documentation. Discover capabilities and verify credentials before use; if unavailable, report BLOCKED rather than invent results.
## Procedure
Separate speakers, claim, evidence, date and uncertainty; use summaries not full copyrighted transcripts; policy overrides instructor; controlled experiments before promotion.
## Output
claim-register.json: include source URLs, observation dates, assumptions, confidence, decision, blockers and next action. Never include secrets or customer PII in Git.
## Walk test
Given only the repository root and a task matching this skill, locate this file, identify required inputs and tool permissions, produce the named artifact or a precise blocker, and record PASS/FAIL/BLOCKED. No external mutation in a dry run.
