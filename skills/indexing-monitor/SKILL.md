---
name: indexing-monitor
description: Verify discovery and indexing of owned sites.
---
# indexing-monitor
Read ../../AGENTS.md first. Inputs: task scope, property ID or candidate, evidence and authorized budget. Tools: Authorized Search Console API, URL Inspection, sitemap reports. Discover capabilities and verify credentials before use; if unavailable, report BLOCKED rather than invent results.
## Procedure
Track published/discovered/crawled/indexed/impressions/clicks; respect quotas; no generic Indexing API misuse or guarantee; diagnose canonical/noindex/robots issues.
## Output
indexing-report.json: include source URLs, observation dates, assumptions, confidence, decision, blockers and next action. Never include secrets or customer PII in Git.
## Walk test
Given only the repository root and a task matching this skill, locate this file, identify required inputs and tool permissions, produce the named artifact or a precise blocker, and record PASS/FAIL/BLOCKED. No external mutation in a dry run.
