# Synthetic release-readiness report — reproducible example

**Prepared by LEGENYX | 2026-12-02 | Educational sample only**

> **Not a client engagement or independent commercial audit.** This report documents a small synthetic Python lead-routing demo owned and published by LEGENYX, not a customer's private system. It does not establish LEGENYX personnel's years of commercial QA experience, product certifications, or results on any third-party application.

## 1. Decision summary

| Decision | Value |
| --- | --- |
| Scope | Single-process Python demonstration of lead-event routing, duplicate handling, tenant-scoped contact keys and manual review |
| Source | [Public lead-routing sample](../examples/lead-routing/README.md) |
| Local test environment | Python 3.13.5, standard library `unittest`, local process; no external service |
| Executed checks | **16 / 16 passed** |
| Production recommendation | **DO NOT SHIP** as a real customer-communications, regulated-data or multi-tenant service |
| Educational artifact recommendation | Suitable for a clearly labelled code example and test-method discussion |
| Runtime/UI review | Not applicable to the local Python example; no browser, production network or persistence exercised |

**Why the split decision matters:** Passing the local unit tests verifies only the behaviors asserted by those tests. It cannot prove that live credentials, actual CRM writes, durable idempotency, tenant authentication, concurrency, recovery or deployment work.

## 2. Evidence provenance

The evidence run was performed on 2026-12-02 against the same lead-routing source files included in the public example.

- Command: `python -m unittest discover -s tests -v`
- Result: `Ran 16 tests in 0.001s — OK`
- Demonstration command: `python demo.py`
- SHA-256 of local `lead_router.py`: `eae8d075750355cd3a73ad1de1001189adf1dc16f11b63b097319892990416cd`
- SHA-256 of local `tests/test_lead_router.py`: `ba718eb71d68b3cc9f5c9308992bcec696a687902974ea1403710a95000d05cc`
- SHA-256 of captured local test output: `fef5e88b183d20929ffba332648a8a6276ee1a419e73fd58a5d64571aa4286e6`
- Test definitions: [open source tests](../examples/lead-routing/tests/test_lead_router.py) — rerun independently with Python 3.11+.

No production secrets, live customer records, CRM accounts, emails, payments, webhooks or external AI models were used.

## 3. Compact coverage matrix

| Area | Test intent | Result |
| --- | --- | --- |
| Event acceptance | Valid event records team destination and pending manual action | PASS — unit test |
| Duplicate event delivery | Exact same event replay doesn't duplicate records/actions | PASS — unit test |
| Event ID conflict | Reused ID with changed payload is rejected | PASS — unit test |
| Same-contact follow-up | Distinct events preserve separate event identity and one contact within tenant | PASS — unit test |
| Tenant-key separation | Same email/event ID across different tenant strings has separate in-memory state | PASS — unit test |
| Input validation | Missing or invalid event/tenant IDs, invalid contact, non-boolean consent | PASS — unit tests |
| Human review | Unmapped region, absent region, unconfirmed consent and replayed review | PASS — unit tests |
| Restart behavior | Fresh instance loses in-memory state as designed | PASS — unit test; **product limitation** |
| Authenticated tenant ownership | Server validates identity-to-tenant access | **NOT IMPLEMENTED / NOT TESTED** |
| Durable concurrency and recovery | Crash/restart, multi-worker replays, transactional write reconciliation | **NOT IMPLEMENTED / NOT TESTED** |
| Actual sends and CRM integration | Provider request, API failure, duplicate prevention after timeout | **NOT IMPLEMENTED / NOT TESTED** |
| Accessibility, browser, mobile and production availability | User interface and deployed runtime | **OUT OF SCOPE** |

The 16 passing tests should never be displayed as a percentage of overall production readiness.

## 4. Findings register

### RR-001 — No persistent idempotency or event store

**Severity:** Critical for production use.  
**Evidence:** `LeadRouter` keeps `_events`, `_contacts` and `_pending_actions` as Python instance collections; the fresh-router test confirms state resets.  
**Business risk:** A restart or second worker could process an earlier event again, leading to duplicate sends or incorrect CRM actions if these were added.  
**Recommended fix:** Durable relational unique constraints on (authorized_tenant, event_id), transactional outbox, idempotent provider operations, reconciliation after ambiguous results, retention policy and controlled multi-worker/kill-restart tests.  
**Current status:** Open by design; no production claim.

### RR-002 — Tenant IDs are inputs, not authorization

**Severity:** Critical for multi-tenant production use.  
**Evidence:** The routing object accepts a supplied `tenant_id`; tenant-key separation in a dictionary does not verify the caller's identity or rights.  
**Business risk:** A caller who can choose another tenant ID could operate in the other tenant's logical namespace if published as an API without a separate identity/authorization layer.  
**Recommended fix:** Bind tenant identity to an authenticated principal server-side; enforce database policies; run positive and independent cross-tenant denial tests; reject foreign resource identifiers.  
**Current status:** Not implemented; unit tests do not demonstrate real security isolation.

### RR-003 — Consent and contact validation are only input-level

**Severity:** High for messaging operations.  
**Evidence:** `consent_to_contact` is a supplied Boolean; email validation is format-only; no origin/proof, unsubscribe, legal-basis or suppression check exists.  
**Business risk:** A valid-shaped event could be interpreted as permission to message an unconsenting person if an outbound connector were added.  
**Recommended fix:** Verify consent provenance and suppression against authorized systems; define manual approval, audit trail, data retention, and negative consent tests.  
**Current status:** No messaging is performed; educational sample only.

### RR-004 — No real integrations, errors, privacy or deployment tests

**Severity:** High for any production rollout claim.  
**Evidence:** No outbound calls, retries, monitoring, secure storage, production identity, CRM or deployed endpoint exist in this sample.  
**Business risk:** Live requirements cannot be inferred from passing local tests.  
**Recommended fix:** Create separate integration and operational test plans only after system contracts, budget, permissions and deployment model are agreed.  
**Current status:** Out of scope.

## 5. Owner handoff and gate

**Decision for the educational example:** Keep public with synthetic data, test instructions, clear limitations and no implied customer deployment.

**Decision for a hypothetical production product:** **DO NOT SHIP** without authentication/tenant binding, durable event/outbox design, consent provenance, policy/permission tests, provider integration tests, recovery and observability evidence. No production changes are made by this report.

This document illustrates **report structure, traceability, severity assignment and evidence-bound release recommendations**. A commercial acceptance review would require the client's actual authorized code, identified release SHA, scope/acceptance plan, controlled test identities, runtime evidence, independent reviewer and explicit approved sign-off.
