import unittest

from lead_router import EventConflict, LeadEvent, LeadRouter


def lead(**changes):
    defaults = dict(
        tenant_id="tenantA", event_id="event-1", email="Person@Example.org",
        region="east", consent_to_contact=True, subject="intake",
    )
    defaults.update(changes)
    return LeadEvent(**defaults)


class LeadRoutingTests(unittest.TestCase):
    def setUp(self):
        self.router = LeadRouter()

    def test_valid_event_queues_only_for_approval(self):
        result = self.router.process(lead())
        self.assertEqual(result.status, "routed")
        self.assertEqual(result.destination, "east-team")
        self.assertEqual(result.action_status, "manual_approval_required")
        self.assertEqual(self.router.contact_count, 1)
        self.assertEqual(self.router.pending_action_count, 1)

    def test_same_event_replay_is_stable(self):
        first = self.router.process(lead())
        second = self.router.process(lead(email=" person@example.org ", region="EAST"))
        self.assertEqual(first, second)
        self.assertEqual(self.router.event_count, 1)
        self.assertEqual(self.router.pending_action_count, 1)

    def test_event_id_reuse_with_changed_payload_is_rejected(self):
        self.router.process(lead())
        with self.assertRaises(EventConflict):
            self.router.process(lead(email="different@example.org"))
        self.assertEqual(self.router.event_count, 1)

    def test_different_events_same_email_reuse_contact(self):
        first = self.router.process(lead())
        second = self.router.process(lead(event_id="event-2", email="PERSON@example.org"))
        self.assertEqual(first.contact_id, second.contact_id)
        self.assertEqual(self.router.contact_count, 1)
        self.assertEqual(self.router.event_count, 2)

    def test_tenants_do_not_share_contact_records(self):
        first = self.router.process(lead())
        second = self.router.process(lead(tenant_id="tenantB"))
        self.assertNotEqual(first.contact_id, second.contact_id)
        self.assertEqual(self.router.contact_count, 2)

    def test_same_event_ids_in_different_tenants_do_not_collide(self):
        a = self.router.process(lead())
        b = self.router.process(lead(tenant_id="tenantB", region="west"))
        self.assertEqual((a.destination, b.destination), ("east-team", "west-team"))
        self.assertEqual(self.router.event_count, 2)

    def test_invalid_email_goes_to_review_without_contact(self):
        decision = self.router.process(lead(email="no-at-sign"))
        self.assertEqual((decision.status, decision.reason), ("review", "invalid_contact"))
        self.assertEqual((self.router.contact_count, self.router.pending_action_count), (0, 0))
        self.assertEqual(self.router.review_count, 1)

    def test_consent_not_confirmed_goes_to_review(self):
        decision = self.router.process(lead(consent_to_contact=False))
        self.assertEqual(decision.reason, "consent_not_confirmed")
        self.assertEqual(self.router.contact_count, 0)

    def test_unknown_region_goes_to_review(self):
        decision = self.router.process(lead(region="central"))
        self.assertEqual(decision.destination, "human-review")
        self.assertEqual(self.router.review_count, 1)

    def test_missing_region_goes_to_review(self):
        self.assertEqual(self.router.process(lead(region="")).reason, "unmapped_region")

    def test_missing_tenant_is_rejected(self):
        with self.assertRaises(ValueError):
            self.router.process(lead(tenant_id=" "))
        self.assertEqual(self.router.event_count, 0)

    def test_missing_event_id_is_rejected(self):
        with self.assertRaises(ValueError):
            self.router.process(lead(event_id=""))

    def test_invalid_id_characters_are_rejected(self):
        with self.assertRaises(ValueError):
            self.router.process(lead(event_id="../../bad"))

    def test_non_boolean_consent_is_rejected(self):
        with self.assertRaises(ValueError):
            self.router.process(lead(consent_to_contact="yes"))

    def test_replayed_review_does_not_duplicate_review_case(self):
        a = self.router.process(lead(region="unknown"))
        b = self.router.process(lead(region="unknown"))
        self.assertEqual(a, b)
        self.assertEqual(self.router.review_count, 1)
        self.assertEqual(self.router.pending_action_count, 0)

    def test_new_router_has_no_persisted_state(self):
        self.router.process(lead())
        new_router = LeadRouter()
        self.assertEqual(new_router.event_count, 0)


if __name__ == "__main__":
    unittest.main()
