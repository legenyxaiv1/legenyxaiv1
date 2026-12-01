"""Run synthetic events locally without credentials or external side effects."""

import json
from dataclasses import asdict

from lead_router import LeadEvent, LeadRouter


router = LeadRouter()
synthetic = [
    LeadEvent("business-A", "evt-1", "demo@example.invalid", "east", True),
    LeadEvent("business-A", "evt-1", "demo@example.invalid", "east", True),
    LeadEvent("business-A", "evt-2", "missing@example.invalid", "other", True),
    LeadEvent("business-B", "evt-1", "demo@example.invalid", "west", True),
]
for event in synthetic:
    print(json.dumps(asdict(router.process(event)), sort_keys=True))
print(json.dumps({"events": router.event_count, "contacts": router.contact_count,
                  "pending_actions": router.pending_action_count,
                  "human_reviews": router.review_count}, sort_keys=True))
