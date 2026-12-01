"""Minimal deterministic lead-routing demonstration; not production infrastructure.

Contains no networking, CRM writes, AI calls, credentials or outbound messaging.
In-memory state deliberately makes cross-process and restart limits explicit.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Literal


EventStatus = Literal["routed", "review"]


class EventConflict(ValueError):
    """A previously observed event ID has been reused with different data."""


@dataclass(frozen=True)
class LeadEvent:
    tenant_id: str
    event_id: str
    email: str
    region: str
    consent_to_contact: bool
    subject: str = "general"


@dataclass(frozen=True)
class Decision:
    tenant_id: str
    event_id: str
    status: EventStatus
    destination: str
    reason: str
    contact_id: str | None
    action_status: str = "manual_approval_required"


class LeadRouter:
    """Demonstrates scoped deduplication and human-review fallback.

    NOT a distributed transaction processor or contact authorization system.
    All stores live only in this single Python process.
    """

    ROUTES = {"east": "east-team", "west": "west-team"}
    _ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
    _EMAIL = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")

    def __init__(self) -> None:
        self._events: dict[tuple[str, str], tuple[tuple, Decision]] = {}
        self._contacts: dict[tuple[str, str], str] = {}
        self._review: set[tuple[str, str]] = set()
        self._pending_actions: set[tuple[str, str]] = set()

    @property
    def event_count(self) -> int:
        return len(self._events)

    @property
    def contact_count(self) -> int:
        return len(self._contacts)

    @property
    def review_count(self) -> int:
        return len(self._review)

    @property
    def pending_action_count(self) -> int:
        return len(self._pending_actions)

    def process(self, event: LeadEvent) -> Decision:
        tenant = event.tenant_id.strip()
        event_id = event.event_id.strip()
        if not self._ID.fullmatch(tenant) or not self._ID.fullmatch(event_id):
            raise ValueError("A bounded tenant ID and event ID are required")
        if not isinstance(event.consent_to_contact, bool):
            raise ValueError("Consent must be an explicit boolean")

        email = event.email.strip().casefold()
        region = event.region.strip().casefold()
        subject = event.subject.strip().casefold()
        event_key = (tenant, event_id)
        payload = (email, region, event.consent_to_contact, subject)

        existing = self._events.get(event_key)
        if existing:
            if existing[0] != payload:
                raise EventConflict("Same tenant/event ID used for a different payload")
            return existing[1]

        if not self._EMAIL.fullmatch(email):
            decision = self._for_review(tenant, event_id, "invalid_contact")
        elif not event.consent_to_contact:
            decision = self._for_review(tenant, event_id, "consent_not_confirmed")
        elif region not in self.ROUTES:
            decision = self._for_review(tenant, event_id, "unmapped_region")
        else:
            contact_key = (tenant, email)
            if contact_key not in self._contacts:
                self._contacts[contact_key] = f"contact-{len(self._contacts) + 1}"
            decision = Decision(
                tenant_id=tenant,
                event_id=event_id,
                status="routed",
                destination=self.ROUTES[region],
                reason="accepted_for_manual_review",
                contact_id=self._contacts[contact_key],
            )
            # This is only an in-memory pending action, never a CRM write or send.
            self._pending_actions.add(event_key)

        self._events[event_key] = (payload, decision)
        return decision

    def _for_review(self, tenant: str, event_id: str, reason: str) -> Decision:
        key = (tenant, event_id)
        self._review.add(key)
        return Decision(
            tenant_id=tenant,
            event_id=event_id,
            status="review",
            destination="human-review",
            reason=reason,
            contact_id=None,
        )
