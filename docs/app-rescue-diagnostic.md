# App-rescue diagnostic and project brief

**Start with the blocked workflow, not an automatic rebuild.**

Use this LEGENYX planning guide when an application looks promising but a real user cannot complete an important task. It applies to an existing AI-assisted prototype or a conventionally developed application. Adapt the checks to the system rather than treating every item as a requirement for every project.

This is an original planning resource, not a completed client case study, a security audit, a platform credential, or a quotation. No tests are claimed to have been performed on your application by publishing this checklist.

## 1. Describe one observable failure

Choose the person, starting point, action, and expected result. Keep the first diagnostic narrow enough to reproduce.

| Capture | Useful detail |
| --- | --- |
| User and role | Who is affected, and what should that role be allowed to do? |
| Starting state | Which page, record, account type, or prior step is needed? |
| Steps | The smallest repeatable sequence, not just "the app is broken." |
| Expected outcome | A visible state change, saved record, or other agreed result. |
| Actual outcome | What happened instead, including any visible error. |
| Environment | Preview or production, application version, browser, and device. |
| Impact | Who is blocked and whether there is a temporary workaround. |

Use synthetic or redacted examples. Do not put passwords, access tokens, private repository contents, customer records, or unredacted screenshots in a public issue or initial enquiry.

## 2. Identify the current source and operating boundaries

Before anyone changes the application, agree which implementation is authoritative and what can be touched.

- Record the repository or builder project, branch or revision, and deployed version when available. Do not assume the preview and production versions match.
- Identify the authoritative data store and the services involved in the failed workflow.
- Record existing uncommitted work and other active editors so a repair does not overwrite their changes.
- Separate access for investigation from permission to modify or publish.
- Agree an isolated test environment, permitted sample data, and a recovery point before write tests.

**Output:** an exact starting-state record, an access boundary, and a named owner for the repair. A live production issue may need containment before ordinary diagnostic work; agree that separately rather than silently expanding the engagement.

## 3. Follow the workflow across its boundaries

Record observations instead of inferring success from a button click or a loading indicator.

| Boundary | Diagnostic question | Evidence to retain |
| --- | --- | --- |
| Interface | Did the action produce the intended state, and are controls usable at the agreed screen sizes? | Reproduction steps and redacted captures. |
| Session and access | Can the correct test user act, and are disallowed users or records rejected? | Positive and negative checks using authorized test identities. |
| Application service | Was the expected request handled, and is the failure visible? | Redacted request or correlation identifiers and relevant errors. |
| Data | Was the correct record changed once, without affecting unrelated records? | Before/after values from the approved test data. |
| External integration | What happens when a provider rejects, times out, or responds late? | Controlled failure and recovery outcomes. |
| Operation | Can the owner detect the problem, stop further actions, and recover? | Recovery instructions and remaining manual steps. |

Not every application uses all of these boundaries. An unavailable layer is an evidence gap, not a passed check. Never test another tenant, a third-party system, or production data without specific authorization.

## 4. Agree pass/fail checks before the repair

Select a small set tied to the actual defect. For each check, record the starting state, action, expected outcome, actual outcome, and tested version.

Examples to adapt:

- The intended test user completes the selected journey and sees the expected saved state after a reload.
- A different authorized test user cannot read or modify a record outside their allowed scope.
- Replaying the same submission does not create an unintended duplicate; a genuinely different submission remains distinct.
- A simulated integration failure produces a visible error or review state instead of a false success.
- A retry has an agreed limit, and an ambiguous result is reconciled before repeating a consequential action.
- Relevant controls remain reachable with a keyboard and at the agreed narrow-screen size.
- The repair can be rolled back or recovered according to the agreed procedure.

These are candidate acceptance checks, not a promise that a generic checklist establishes security, accessibility compliance, or complete reliability.

## 5. Choose the smallest supported next step

The diagnostic should support a decision, not require a rebuild by default.

**Repair in place** when the evidence supports a bounded change to the existing implementation. **Refactor a defined area** when a recurring local design problem needs a clearer boundary. **Evaluate a rebuild separately** when the current system cannot reasonably support the agreed requirements. Explain the evidence, costs, migration implications, and uncertainties behind that recommendation before committing.

Keep unrelated features, historical-data imports, additional integrations, production rollout, and ongoing support outside the repair unless they are explicitly included.

## 6. Make the handoff reviewable

A scoped handoff should state:

1. The starting revision and the exact changed files or builder checkpoint.
2. What was repaired and what was deliberately left unchanged.
3. Which checks ran, their results, and which checks were not possible.
4. The preview or release state, known limitations, and approval still needed.
5. The recovery point, operating instructions, and next owner.

A preview, a passing build, and an approved production release are different outcomes. Describe the outcome actually demonstrated.

## Copyable initial project brief

Copy this into your own notes or a private enquiry. Leave out sensitive details; describe the access that would be needed instead of sending credentials.

```text
Application/platform:
Business workflow:
User and role affected:
Expected result:
Actual result:
Smallest reproduction steps:
Preview or production:
Known version or builder checkpoint:
Systems involved, without secrets:
Business impact and workaround:
Constraints and changes not allowed:
Sample data available:
Who can approve scope and access:
Outcome you want from a diagnostic:
```

## Discuss the workflow with LEGENYX

[Contact LEGENYX](https://legenyx.com/Contact?utm_source=github&utm_medium=resource&utm_campaign=app-rescue) with the workflow, existing tools, and desired outcome. Begin with the non-sensitive brief above. Investigation access, scope, price, timing, and any production action are agreed separately.

For agent-specific work, also use the [AI agent planning checklist](ai-agent-planning-checklist.md). [Return to the LEGENYX profile](../README.md).
