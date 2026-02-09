# ADR-003: Human-in-the-Loop Design Pattern

## Status
**Accepted** — 2026-02-08

**Deciders:** CTO, CCO, Platform Engineering Lead, Head of Risk Management

## Context
Banking regulations (GDPR Art. 22, AML/BSA, internal risk policies) require human review and approval for consequential automated decisions — loan approvals above thresholds, fraud account blocks, compliance escalations, and any decision materially affecting a customer. The HITL mechanism must integrate with the LangGraph workflow engine, preserve full decision context for the reviewer, track approval SLAs, and produce audit evidence. This is both a regulatory requirement and an architectural design challenge — the HITL service becomes a critical path component with availability implications (if HITL is down, consequential decisions cannot be made).

## Decision Drivers
- Regulatory mandate: GDPR Art. 22 right to human review of automated decisions (RC-06)
- CCO requirement: Full decision context preserved and presented for human review
- Availability: HITL is critical path — if down, consequential agents cannot complete workflows
- Latency: HITL introduces async wait but should not add latency to the approval process itself
- Auditability: Every HITL decision must be recorded with reviewer identity, timestamp, and rationale

## Considered Options

### Option 1: LangGraph Native Checkpoints with Custom Approval Service
- **Description:** Use LangGraph's built-in checkpoint/interrupt mechanism to pause workflows at configured decision points. Build a custom approval service that manages queues, reviewer assignment, and context display.
- **Pros:** Native LangGraph integration; cleanest state management; workflow resumes exactly where it paused; custom approval UX tailored to banking
- **Cons:** Custom approval service is significant development effort; must handle availability independently

### Option 2: External Workflow Engine (Temporal/Camunda) for HITL
- **Description:** Delegate HITL approval workflow to an external workflow engine that manages approval queues and human tasks, with callback to LangGraph on completion.
- **Pros:** Mature workflow engines with built-in human task management; production-hardened availability
- **Cons:** Two orchestration engines adds complexity; context serialization between LangGraph and external engine; additional infrastructure

### Option 3: Simple Queue-Based (SQS/Redis) with Polling
- **Description:** Agent publishes approval request to queue; reviewer dashboard polls queue; approval response triggers agent continuation via callback.
- **Pros:** Simple implementation; few moving parts; easy to understand
- **Cons:** Limited SLA tracking; no built-in reviewer assignment; context display requires custom build anyway; polling adds latency

## Decision Outcome
**Chosen Option: Option 1 — LangGraph Native Checkpoints with Custom Approval Service**

**Rationale:** LangGraph's native checkpoint mechanism provides the cleanest integration — workflow state is preserved exactly at the decision point with zero serialization overhead. The custom approval service is necessary regardless of the orchestration choice (banking-specific approval UX cannot be off-the-shelf). External workflow engines (Option 2) add unnecessary architectural complexity and a second orchestration paradigm. Option 3 is too simple for SLA tracking and compliance requirements.

## Consequences
- **Positive:** Clean integration with LangGraph; exact state preservation; custom approval UX tailored to banking domain; single orchestration paradigm
- **Negative:** Custom approval service requires dedicated development effort (~3-4 sprints); HITL service availability must be managed independently
- **Neutral:** Approval service design can be iterative — CLI/API for PoC, web UI for production

## Review Triggers

| Trigger | Condition | Reassessment Action |
|---------|-----------|-------------------|
| HITL service availability issues | HITL availability <99.99% impacting agent workflow completion | Evaluate Temporal.io as managed workflow engine for HITL tasks specifically |
| LangGraph checkpoint limitations | Checkpoint mechanism doesn't support required features (timeout, reassignment) | Extend with custom checkpoint middleware; evaluate external workflow engine |
| Scale: >100 concurrent HITL items | Approval queue performance degrades with volume | Evaluate dedicated workflow engine for queue management |
