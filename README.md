# Digital Landlord OS

A reusable system for evaluating and operating local lead-generation properties. Start with one real service, one city, one qualified contractor and a traceable inquiry, not a portfolio of unproven sites.

## Where to start
- [Agent entry](AGENTS.md), [skill routing](skills/INDEX.md), and [mandatory gates](policies/GATES.md).
- [Market discovery](skills/market-discovery/SKILL.md) → [competitor intelligence](skills/competitor-intelligence/SKILL.md) → [underwriting](skills/investment-underwriting/SKILL.md) → [contractor qualification](skills/contractor-qualification/SKILL.md) → [lead operations](skills/lead-operations/SKILL.md).
- [Pauli Claude SEO](https://github.com/executiveusa/pauli-claude-seo) handles SEO analysis; Digital Landlord handles business selection, evidence comparisons and lead economics.
- Found First is the proposed first commercial test, not proof of a paying customer or live lead flow.

## Visibility monitoring (review candidate)
The [visibility-monitor skill](skills/visibility-monitor/SKILL.md) provides a Python/SQLite ledger for repeated organic rank, Google Maps rank and AI citations. Each check fixes query, location, device, target, provider and depth; evidence is dated; examples and real observations stay separate. Unknown is not a failed rank. Current-week coverage is reported.

Run Python 3.10+ (standard library) from the repository root:

```sh
python -m unittest discover -s tests -v
python scripts/visibility_monitor.py --plan fixtures/everett-demo.json --db /tmp/visibility-demo.sqlite due
python scripts/visibility_monitor.py --plan fixtures/everett-demo.json --db /tmp/visibility-demo.sqlite report
```

The fixture is synthetic, not actual Everett search data. The CLI records operator-provided observations. It does not fetch providers or run on a schedule. Paid calls are disabled; quote counts remain unknown pending an authorized lead receipt. Use the skill instructions for real manual records and keep all client data outside Git.

## Status and safety
- The visibility code is a reviewed-in-progress candidate; 12 focused offline tests passed. Independent review and runtime integration remain required before release. See [review evidence](docs/visibility-monitor-review.md).
- The separate Zola control-center draft (#2) contains a dashboard scaffold. Authentication, upstream build/security and live Hermes integration are not verified.
- No promised rankings, revenue, fake Google Business Profiles, outreach, spending, publishing or deployment without required approval. No credentials or customer data in this public repository.
