---
name: competitor-intelligence
description: Evaluate top three organic competitors and broader top ten; maps separately.
---
# competitor-intelligence
Read ../../AGENTS.md first. Inputs: task scope, property ID or candidate, evidence and authorized budget. Tools: Firecrawl, Screaming Frog, Pauli SEO, Found First, authorized SERP/backlink APIs. Discover capabilities and verify credentials before use; if unavailable, report BLOCKED rather than invent results.
## Procedure
Capture query, location, device, date, URLs, service intent, referring domains, page gaps and conversion evidence. DA/TF are proxies, not Google metrics. Respect crawl limits.
## Output
competitor-dossier.json: include source URLs, observation dates, assumptions, confidence, decision, blockers and next action. Never include secrets or customer PII in Git.
## Walk test
Given only the repository root and a task matching this skill, locate this file, identify required inputs and tool permissions, produce the named artifact or a precise blocker, and record PASS/FAIL/BLOCKED. No external mutation in a dry run.
