---
name: release-review
description: Independent review and reversible release.
---
# release-review
Read ../../AGENTS.md first. Inputs: task scope, property ID or candidate, evidence and authorized budget. Tools: Existing CI, browser checks, SEO audit. Discover capabilities and verify credentials before use; if unavailable, report BLOCKED rather than invent results.
## Procedure
Verify build, forms, security, accessibility, policy, ownership, rollback and approval; reviewer distinct from builder; no production deployment without owner approval.
## Output
release-receipt.json: include source URLs, observation dates, assumptions, confidence, decision, blockers and next action. Never include secrets or customer PII in Git.
## Walk test
Given only the repository root and a task matching this skill, locate this file, identify required inputs and tool permissions, produce the named artifact or a precise blocker, and record PASS/FAIL/BLOCKED. No external mutation in a dry run.
