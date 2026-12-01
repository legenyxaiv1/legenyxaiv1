# AI agent planning checklist

An agent needs a defined job, approved information, permitted actions, and a way to recover when a step fails. Use this checklist to turn a promising demonstration into a concrete implementation brief.

This is a planning aid. The controls, evaluation depth, and release requirements depend on the system and its risks.

## 1. Define the job

- [ ] Write the workflow in plain language: what starts it, what should happen, and what completes it.
- [ ] Identify the person who owns the workflow and the person who can resolve exceptions.
- [ ] Name the existing system of record for each important state, such as an order, task, approval, or document.
- [ ] Choose an outcome you can observe, such as completed work, review effort, or correctly routed exceptions.

**Deliverable:** a workflow map with a clear start, completion condition, and owner.

## 2. Separate reasoning from permission

- [ ] List each tool the agent needs and the exact operations it may perform.
- [ ] Separate read access from write access and define which records each operation can affect.
- [ ] Put authorization in the application or backend that executes the action.
- [ ] Treat retrieved documents, web pages, messages, and model outputs as untrusted input.
- [ ] Define which actions need human approval, and bind each approval to the actual action and data under review.

**Deliverable:** a table of allowed tools, data scope, approvals, and denied actions.

## 3. Define the data boundaries

- [ ] Identify what information may leave the application and which providers may receive it.
- [ ] Decide what the agent may retain in memory, for how long, and how it can be corrected or removed.
- [ ] Keep secrets out of prompts and logs; pass credentials through the appropriate server-side mechanism.
- [ ] Define how a user can tell which source a result came from and whether it is current.

**Deliverable:** a simple data-flow diagram and ownership record.

## 4. Evaluate the whole workflow

- [ ] Test representative work, incomplete inputs, conflicting sources, and unavailable tools.
- [ ] Include attempts to make the agent follow instructions hidden in retrieved content.
- [ ] Verify that denied actions remain denied and that approval steps cannot be skipped.
- [ ] Review actual tool calls and resulting application state as well as the final response.
- [ ] Record the model, instructions, tool definitions, and application version used for the evaluation.

**Deliverable:** an evaluation set with expected outcomes and release criteria.

## 5. Plan for failure and operation

- [ ] Decide what happens after a timeout, rate limit, partial completion, or provider failure.
- [ ] Make retries safe where an action could otherwise create duplicate records or messages.
- [ ] Keep enough task state to identify what completed and what remains uncertain.
- [ ] Set limits for execution time, tool calls, and cost according to the workflow.
- [ ] Define monitoring, human escalation, and a way to stop further actions.
- [ ] Document rollback or recovery for writes, and identify actions that cannot be reversed.

**Deliverable:** an operating guide with escalation and recovery steps.

## A useful first brief

Capture these seven items before choosing an agent framework:

1. The workflow and its owner.
2. The tools and systems of record.
3. The approved data and provider boundaries.
4. The actions the agent may take.
5. The decisions that need human approval.
6. The evaluation and release criteria.
7. The failure, escalation, and recovery plan.

LEGENYX engineers AI agents, custom software, integrations, and private model infrastructure around these operating requirements. [Discuss your workflow with LEGENYX](https://legenyx.com/Contact?utm_source=github&utm_medium=resource&utm_campaign=agent-planning).

Related LEGENYX resources: [Capabilities](https://legenyx.com/Capabilities), [Architecture](https://legenyx.com/SIArchitecture), [Trust Center](https://legenyx.com/Trust).
