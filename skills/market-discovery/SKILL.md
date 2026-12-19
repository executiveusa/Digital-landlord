---
name: market-discovery
description: Discover service/city pairs worldwide, starting Washington; English-first.
---
# market-discovery
Read ../../AGENTS.md first. Inputs: task scope, property ID or candidate, evidence and authorized budget. Tools: Google Trends, authorized keyword API, census and local government sources. Discover capabilities and verify credentials before use; if unavailable, report BLOCKED rather than invent results.
## Procedure
Record country, locale, currency, demand range, seasonality, source dates; expand broad services into high-value sub-niches; reject unsupported demand.
## Output
market-dossier.json: include source URLs, observation dates, assumptions, confidence, decision, blockers and next action. Never include secrets or customer PII in Git.
## Walk test
Given only the repository root and a task matching this skill, locate this file, identify required inputs and tool permissions, produce the named artifact or a precise blocker, and record PASS/FAIL/BLOCKED. No external mutation in a dry run.
