# LEGENYX | Agency engineering collaboration brief

**Custom application engineering, API integrations and workflow automation for agencies with client delivery requirements.**

LEGENYX LLC is a Maryland-based systems engineering and software business. This page is an invitation to discuss possible **scoped collaboration**; it is not a claim that LEGENYX is a certified partner of any marketplace or that a particular agency is already a client.

## When to bring us into a project

| Client need | Possible initial engagement | What the agency can review |
| --- | --- | --- |
| Existing app has a broken user journey | One-workflow diagnostic, followed by a separately agreed repair | Reproduction record, source/version boundaries, prioritized findings and candidate acceptance checks |
| CRM, form or booking data must move reliably between tools | Bounded integration or automation pilot | Event and field map, duplicate/failure behavior, controlled test record and handoff |
| Prototype AI agent needs safer tool use | Agent workflow and authorization review | Tool-action inventory, human approval points, failure/retry policy and evaluation plan |
| Custom internal workflow needs an API or dashboard | Discovery and architecture for one defined role-based task | Scope assumptions, interface/data contracts, testing approach and implementation proposal |

These are **proposed service patterns**. A project is not accepted, priced or scheduled until fit, capacity, authorization, boundaries and commercial terms are agreed.

## How we work with another agency

1. **Define the owner and outcome.** Identify the business problem, affected user, existing systems and what would count as an accepted result.
2. **Establish delivery and confidentiality boundaries.** Agree whether work is subcontracted, referred, jointly scoped or performed directly for the client. Clarify brand use, contact permissions, intellectual-property rights and who can approve a change.
3. **Baseline the implementation.** Record the actual project/repository version and runtime, current symptoms, permitted test accounts and recovery point. An inaccessible layer is an evidence gap, not a passed test.
4. **Propose a bounded phase.** Specify deliverables, acceptance checks, exclusions, price, availability and response ownership before implementation begins.
5. **Verify and hand over.** Record observed test results, remaining limitations, deployed versus preview state, ownership and what still requires sign-off.

We avoid copying client code, using production credentials in public channels or initiating consequential automated messages without appropriate authorization.

## Public, independently inspectable technical samples

- [Replay-safe lead-routing example](../examples/lead-routing/README.md): original synthetic Python reference showing in-memory event replay handling, tenant-scoped contact keys, exception routing and manual-review boundaries. It includes **16 local unit tests**. It does **not** demonstrate n8n proficiency, distributed persistence, verified tenant authorization or a deployed customer system.
- [App-rescue diagnostic guide](app-rescue-diagnostic.md): a reproducible scope and acceptance-check worksheet. Educational material, not a completed client repair or security certification.
- [Workflow automation pilot brief](workflow-automation-pilot.md): suggested field mappings, retry/ambiguity decisions and owner-visible exception handling. No production workflow is claimed.
- [AI-agent planning checklist](ai-agent-planning-checklist.md): tool access, data boundaries, approvals and recovery questions.

[Browse LEGENYX's public project index](https://legenyx.com/Projects) for descriptions published by LEGENYX. Website status labels are editorial and should not be mistaken for independent production validation, client endorsement, or permission to reuse proprietary project assets.

### Questions we resolve before accepting overflow work

- **Who contracts and owns delivery?** Agreed per engagement; no default white-label, subcontractor, referral or payment arrangement is implied.
- **Can LEGENYX use our client systems?** Only under explicit authorization, least-privilege access, an agreed test environment and confidentiality requirements.
- **Can a client case study be published?** Only with verified contribution/outcome and specific permission to use names, logos, screenshots or quotes.
- **Does LEGENYX guarantee a timeframe or fee from this brief?** No. Scope, price and timeline are set in writing after discovery.

For an example of report format and risk-based release judgement, review the [synthetic release-readiness assessment](synthetic-release-readiness-sample.md). It is a public internal code sample, **not a previous customer audit or a claim of commercial release sign-off**.

## Start an agency fit discussion

Use [LEGENYX's project intake](https://legenyx.com/Intake?source=github_agency_brief). Select the closest project type and share a **non-sensitive summary** of the business workflow, systems involved, urgency and desired acceptance outcome. Mention the agency relationship and the delivery model under consideration.

**Do not include credentials, customer records, production secrets or confidential repository contents in the initial enquiry.**
