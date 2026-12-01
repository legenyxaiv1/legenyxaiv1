# Workflow automation pilot: a project brief and acceptance checklist

**Automate one operational handoff before automating the entire business.**

This LEGENYX worksheet helps an owner, operations lead, or agency partner define a bounded workflow automation pilot. It is an original educational resource, **not a record of a delivered client project, an n8n/Make certification, a fixed-price offer, or a promise of guaranteed results**.

Use synthetic or redacted examples for first contact. Do not paste passwords, customer records, API keys, private conversations, or production exports into public messages.

## 1. Select the smallest useful workflow

A pilot should name **one trigger, one intended outcome, and one accountable owner**.

| Example | Start event | Intended outcome | Human fallback |
| --- | --- | --- | --- |
| Missed inquiry | A new enquiry arrives and is not handled | Create a reviewable follow-up task, route to the appropriate team member | An owner handles missing contact details or uncertain classification |
| Lead routing | A qualified request enters a form or CRM | Assign the correct queue or staff member and record the outcome | A coordinator reviews unknown territories or duplicate contacts |
| Appointment handoff | A meeting is booked or moved | Update an agreed system of record and notify the right person | Staff reviews conflicting availability or an unavailable integration |

These are **examples of possible pilots**, not case studies or a statement that any specific integration is already deployed.

## 2. Agree the system of record

Record the system where each fact is authoritative, and the permissions allowed for the pilot.

- What source emits the trigger? Can it replay the same event?
- What unique business identifier distinguishes one event from another?
- Where is the authoritative lead, task, appointment, or status record?
- Which writes are allowed, and which require explicit human approval?
- Which data fields are genuinely necessary? Who can access them and for how long?
- Is there a safe test environment or approved set of synthetic records?

**Boundary:** A pilot may propose integrations without assuming access to any system, credentials, SMS provider, email inbox, CRM, or customer data.

## 3. Specify behavior before choosing tools

Describe the positive path and the exceptions:

1. **Receive:** validate a real trigger and log a non-sensitive correlation ID.
2. **Deduplicate:** recognize repeated delivery of the *same* event without treating separate enquiries from the same person as duplicates.
3. **Route:** apply explicit business rules with a deterministic fallback when no rule matches.
4. **Act:** write only the agreed fields to the appropriate system under authorized credentials.
5. **Confirm:** read back or reconcile the actual resulting state; do not treat an HTTP acknowledgment alone as business success.
6. **Escalate:** place uncertain outcomes in an owner-visible review queue instead of repeatedly taking consequential actions.
7. **Recover:** bound retries, reconcile ambiguous writes, and document an operator's safe manual procedure.

A transient error and an invalid business request need different handling. Retryable failures should use limits and an appropriate delay; validation failures should normally go to review.

## 4. Define demonstrable acceptance checks

Choose checks that match the agreed pilot. Record the input, expected result, observed result, environment, and version for each.

| Scenario | Expected evidence |
| --- | --- |
| One valid new enquiry | One correctly linked record, assignment and visible status |
| Same event delivered again | No unintended duplicate record or action |
| Different enquiry from same customer | A distinct event remains distinct |
| Unknown territory or missing data | Human review, not a fabricated destination |
| Downstream API unavailable | Bounded recovery path and visible failure state |
| Ambiguous result after timeout | Reconciliation before repeating the write |
| User without permission | Denied operation, with no unrelated records changed |
| Cancelled or moved appointment | Updated or escalated state according to an agreed rule |
| Operator takes over | Clear ownership, pause/retry instructions, and event history |

No checks are claimed to have been executed merely by publishing this worksheet.

## 5. Agree deliverables and exclusions

A well-bounded pilot handoff may include the workflow map, field map, configuration notes, redacted test evidence, exception-handling guide, ownership list, and a walkthrough. The exact scope depends on the buyer's systems and authorizations.

**Explicitly scope separately**: historical imports, bulk outreach, autonomous sending, payment execution, unrestricted agent actions, new software subscriptions, additional departments, production cutover, and ongoing support.

No customer-facing email, SMS, calendar action, CRM write or automated agent decision should be enabled without the appropriate approval, privacy review, and operational owner.

## Copyable pilot brief

```text
Business outcome:
Trigger and event source:
System of record:
Destination and allowed fields:
Who owns the workflow:
One example of a successful event (redacted):
How duplicate events should behave:
Exception that needs a person:
Actions that require approval:
Systems and roles involved (no credentials):
Test environment and sample-data approach:
Expected acceptance checks:
Pilot exclusions:
Operational handoff owner:
```

## Discuss a focused pilot with LEGENYX

[Start a LEGENYX project enquiry](https://legenyx.com/Intake?source=github_workflow_pilot) with the non-sensitive brief and the desired outcome. Access, scope, price, timing, and deployment are agreed separately.

Related resources: [App-rescue diagnostic](app-rescue-diagnostic.md) · [AI agent planning checklist](ai-agent-planning-checklist.md) · [LEGENYX profile](../README.md).
