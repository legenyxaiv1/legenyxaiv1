# Handling repeated lead events in Python

When an intake event arrives twice, should a workflow create another contact, repeat an action, or return its earlier decision? LEGENYX's small [Python lead router](https://github.com/legenyxaiv1/legenyxaiv1/tree/04dfa7b349698637abab226d0e8c1169376a80d7/examples/lead-routing) makes those choices visible and reproducible. It also shows how changed data, different tenants, and missing routing information change the result.

The example uses synthetic records and Python's standard library. Its decisions and records live in one Python object. An accepted event creates a pending manual action; the code does not contact anyone or write to another system.

## Keep event identity separate from contact identity

The router tracks two different keys:

```python
event_key = (tenant, event_id)
contact_key = (tenant, email)
```

The event key answers whether this particular event has already been handled. The contact key answers whether an accepted event refers to a contact already recorded for that tenant. Two different events can share one contact while retaining separate event decisions and pending actions.

Before comparing event payloads, the router trims whitespace and normalizes email, region, and subject using `casefold()`. In this educational example, a replay with different capitalization can therefore match the earlier event. This normalization is a design choice in the sample; a real integration needs to define identity rules for its own data.

## Run four useful cases

Download the [public repository](https://github.com/legenyxaiv1/legenyxaiv1), then run the following from `examples/lead-routing`, where `lead_router.py` is available:

```python
from dataclasses import replace
from lead_router import EventConflict, LeadEvent, LeadRouter

router = LeadRouter()
event = LeadEvent(
    tenant_id="tenantA",
    event_id="event-1",
    email="Person@Example.org",
    region="east",
    consent_to_contact=True,
)

first = router.process(event)
replay = router.process(replace(
    event, email=" person@example.org ", region="EAST"
))
print("same decision:", first == replay)
print("after replay:", router.event_count,
      router.contact_count, router.pending_action_count)

try:
    router.process(replace(event, email="different@example.org"))
except EventConflict:
    print("changed payload: conflict")

other_tenant = router.process(replace(event, tenant_id="tenantB"))
print("separate contact:", first.contact_id != other_tenant.contact_id)

needs_review = router.process(replace(
    event, event_id="event-2", region=""
))
print("missing route:", needs_review.status,
      needs_review.destination, needs_review.reason)
print("final counts:", router.event_count, router.contact_count,
      router.review_count, router.pending_action_count)
```

Expected output:

```text
same decision: True
after replay: 1 1 1
changed payload: conflict
separate contact: True
missing route: review human-review unmapped_region
final counts: 3 2 1 2
```

## Read the result as a workflow decision

| Input | Current behavior | What the result means |
| --- | --- | --- |
| Same tenant, event ID, and normalized payload | Returns the stored decision | This object retains one event and one pending action for that event. |
| Same tenant and event ID, changed payload | Raises `EventConflict` | The earlier decision remains stored. A caller must handle the conflict rather than silently replace the event. |
| Same event ID and email, different tenant | Creates separate event and contact records | Tenant strings separate dictionary keys inside the object. |
| New event with blank or unmapped region | Returns `review`, destination `human-review`, reason `unmapped_region` | The event creates a review entry without creating a contact or pending action. |

An event marked `routed` still has `action_status="manual_approval_required"`. The sample records an intended destination such as `east-team`; it does not execute a send or implement an approval interface.

## Treat missing ownership as a separate question

The code has a fixed region map: `east` goes to `east-team`, and `west` goes to `west-team`. It has no owner directory, team membership check, or queue monitor. A mapped destination therefore says nothing about whether somebody is available to handle the work.

For a real workflow, define who owns the review queue, how an unavailable destination is detected, and when an unclaimed item is escalated. Those are additional implementation requirements. This example's blank-region fallback demonstrates one place to route uncertainty for review.

A missing tenant is different: an empty or invalid tenant ID raises `ValueError` before any event is stored. Supplying a valid tenant string also does not authenticate its owner. An application must establish the caller's authorized tenant before using that value.

## Know where replay protection ends

Creating a new `LeadRouter()` starts with empty stores. A second object cannot see the first object's event history. The example therefore demonstrates replay behavior only within the same retained object; it does not establish protection across restarts, workers, or simultaneous requests.

The [existing test suite](https://github.com/legenyxaiv1/legenyxaiv1/blob/04dfa7b349698637abab226d0e8c1169376a80d7/examples/lead-routing/tests/test_lead_router.py) contains 16 local unit tests, including replay, changed payloads, tenant keys, missing inputs, and fresh-object state reset. Run it from the example directory:

```text
python -m unittest discover -s tests -v
```

For a worked assessment of what those checks leave open, read the [synthetic release-readiness report](https://github.com/legenyxaiv1/legenyxaiv1/blob/main/docs/synthetic-release-readiness-sample.md). It explains the remaining persistence, authorization, consent, integration, and operational requirements.

If you are planning a workflow, start by defining the event ID, how changed payloads are handled, the authorized tenant, the owner of every exception queue, and the actions requiring approval. The [workflow automation pilot brief](https://github.com/legenyxaiv1/legenyxaiv1/blob/main/docs/workflow-automation-pilot.md) turns those decisions into a scoped project conversation.

*By LEGENYX. Code behavior reviewed against public source commit `04dfa7b349698637abab226d0e8c1169376a80d7`.*

