---
name: content-research
description: Produce accurate local service content.
---
# content-research
Read ../../AGENTS.md first. Inputs: task scope, property ID or candidate, evidence and authorized budget. Tools: Firecrawl, municipal sources, manufacturer docs, authorized expert input. Discover capabilities and verify credentials before use; if unavailable, report BLOCKED rather than invent results.
## Procedure
Cite evidence; verify local facts and service claims; no fake photos, reviews, licenses or addresses; every page must serve distinct user need.
## Output
content-brief.md: include source URLs, observation dates, assumptions, confidence, decision, blockers and next action. Never include secrets or customer PII in Git.
## Walk test
Given only the repository root and a task matching this skill, locate this file, identify required inputs and tool permissions, produce the named artifact or a precise blocker, and record PASS/FAIL/BLOCKED. No external mutation in a dry run.
