# Replay-safe lead routing: tested educational reference

Original LEGENYX demonstration of single-process lead event replay safety, contact deduplication, tenant separation, explicit consent review and human handoff. It contains **no networking, CRM writes, AI calls, credentials or outbound communication**.

This is **not a deployed customer project, commercial client testimonial, audited multi-tenant service, n8n certification, or production guarantee**. All data in the demo is synthetic.

## Reproduce the checks

Requires Python 3.11+ with no third-party dependencies.

Run from the example directory:
- `python -m unittest discover -s tests -v`
- `python demo.py`

Expected final summary from `python demo.py`:

```json
{"contacts": 2, "events": 3, "human_reviews": 1, "pending_actions": 2}
```

The four synthetic inputs include one identical replay, so they produce three distinct tenant/event keys.

The published test suite contains **16 local unit tests** for accepted events, idempotent replay, event ID collisions, same-contact reuse, cross-tenant isolation, invalid input, consent review, unmapped routing and state reset on a fresh router instance. They were run locally before publication; this is not a CI or production test claim.

## Important limitations before real implementation

All stores are in-memory. Multiple workers, restarts, races and ambiguous remote writes require durable transactions, database unique constraints, a transactional outbox and recovery procedures. Tenant authorization is **not** provided by passing a tenant ID; it must be enforced by the application. Consent represented by an input Boolean is not independently verified. A simple email syntax check is not verified contact information. Real systems need authenticated access, audited tenant isolation, privacy and retention controls, production observability, human authorization for sends and bounded retries.

## Next steps

[Handling repeated lead events in Python](../../docs/handling-repeated-lead-events-in-python.md) walks through replay, changed payload conflicts, tenant keys, and review fallbacks with runnable code and expected output.

[LEGENYX workflow automation pilot brief](../../docs/workflow-automation-pilot.md) · [AI agent planning checklist](../../docs/ai-agent-planning-checklist.md) · [Start a scoped project discussion](https://legenyx.com/Intake?source=github_routing_reference&utm_source=github&utm_medium=resource&utm_campaign=lead-routing).
