---
name: technical-seo
description: Audit owned and competitor sites.
---
# technical-seo
Read ../../AGENTS.md first. Inputs: task scope, property ID or candidate, evidence and authorized budget. Tools: Screaming Frog, Pauli Claude SEO, Poly SEO if located and verified, Lighthouse. Discover capabilities and verify credentials before use; if unavailable, report BLOCKED rather than invent results.
## Procedure
Import Internal All and All Links exports; inspect status, canonicals, robots, sitemap, titles, H1/H2, internal links, schema, mobile and CWV; distinguish observed vs inferred; one clear H1 is house standard.
## Output
seo-audit.json: include source URLs, observation dates, assumptions, confidence, decision, blockers and next action. Never include secrets or customer PII in Git.
## Walk test
Given only the repository root and a task matching this skill, locate this file, identify required inputs and tool permissions, produce the named artifact or a precise blocker, and record PASS/FAIL/BLOCKED. No external mutation in a dry run.
