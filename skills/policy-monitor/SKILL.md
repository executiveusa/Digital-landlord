---
name: policy-monitor
description: Track official search policies and prevent violations.
---
# policy-monitor
Read ../../AGENTS.md first. Inputs: task scope, property ID or candidate, evidence and authorized budget. Tools: Google Search Central, Search Status Dashboard, Bing Webmaster guidelines. Discover capabilities and verify credentials before use; if unavailable, report BLOCKED rather than invent results.
## Procedure
Snapshot dated sources and diff changes; block doorway abuse, scaled low-value content, link spam, cloaking, fake GBP and deceptive verification; assess affected properties; no automatic mass rewrites.
## Output
policy-diff.md: include source URLs, observation dates, assumptions, confidence, decision, blockers and next action. Never include secrets or customer PII in Git.
## Walk test
Given only the repository root and a task matching this skill, locate this file, identify required inputs and tool permissions, produce the named artifact or a precise blocker, and record PASS/FAIL/BLOCKED. No external mutation in a dry run.
