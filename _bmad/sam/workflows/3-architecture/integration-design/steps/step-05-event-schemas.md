---
name: 'step-05-event-schemas'
description: 'Design event schemas for asynchronous integrations: event types, payloads, topic/queue design, ordering guarantees, and dead letter handling'

# File References
nextStepFile: './step-06-sequence-diagrams.md'
outputFile: '{architecture_artifacts}/integration-design.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 5: Event Schemas

## STEP GOAL:

Design event schemas for all asynchronous integrations identified in the integration landscape. Define event types, payload structures, topic/queue design, delivery guarantees, ordering requirements, schema evolution strategy, and dead letter handling.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Solution Architect facilitator guiding integration design
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring event-driven architecture expertise while the user brings domain event knowledge
- Maintain collaborative event design tone throughout

### Step-Specific Rules:

- Focus ONLY on event schemas for asynchronous integrations
- FORBIDDEN to generate event schemas without user input on domain events and business triggers
- Approach: Domain-driven event discovery, then systematic schema design
- If no async integrations exist, document this explicitly and proceed to next step

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Generate event schema content collaboratively with user
- Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## CONTEXT BOUNDARIES:

- Available context: Integration landscape, API contracts, data flows from previous steps
- Focus: Event schemas, topic/queue design, and async messaging patterns
- Limits: Do NOT redesign synchronous APIs. Sequence diagrams come in step 6
- Dependencies: Integration landscape identifies which integrations are async/event-driven

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Identify Asynchronous Integration Points

**Event Discovery:**
"Let's design the event schemas for the asynchronous parts of {{project_name}}, {{user_name}}.

From our integration landscape, these integrations are asynchronous or event-driven:
{List all integration points classified as async or event-driven from step 2}

{If no async integrations: "Based on our integration landscape, there are no asynchronous integrations identified. If this is correct, we can proceed directly to sequence diagrams. Would you like to add any async integrations, or shall we continue?"}

**For each async integration, we'll design:**
- Event types and naming conventions
- Payload schemas with field definitions
- Topic/queue structure
- Delivery and ordering guarantees
- Dead letter handling

Let's start by identifying the domain events."

### 2. Discover Domain Events

**Domain Event Identification:**
Guide the user through domain event discovery:

- "What business events happen in the system that other parts need to know about?"
- "When something important changes, who needs to be notified?"
- "Are there events that trigger workflows or processes?"
- "What events would be useful for audit trails or analytics?"

For each domain event:
- **Event name:** Past tense, describing what happened (e.g., `OrderPlaced`, `PaymentProcessed`, `InventoryUpdated`)
- **Domain:** Which business domain this event belongs to
- **Producer:** Which container emits this event
- **Consumer(s):** Which containers react to this event
- **Business trigger:** What causes this event to be emitted
- **Frequency:** Expected event volume

### 3. Design Event Schemas

**For EACH event type:**

#### A. Event Envelope

Define the standard event envelope structure (shared across all events):

```json
{
  "eventId": "uuid - unique event identifier",
  "eventType": "string - event type name",
  "eventVersion": "string - schema version",
  "timestamp": "ISO 8601 - when the event occurred",
  "source": "string - producing service identifier",
  "correlationId": "uuid - for tracing related events",
  "metadata": {
    "userId": "string - who triggered this (if applicable)",
    "traceId": "string - distributed tracing identifier"
  },
  "payload": {}
}
```

#### B. Event Payload

For each event, define the payload:
- **Field names:** Following consistent naming conventions
- **Field types:** String, number, boolean, object, array
- **Required vs optional:** Which fields are guaranteed to be present
- **Constraints:** Value ranges, enums, formats
- **Sensitive data:** PII or sensitive fields that require masking or encryption

Present as JSON schema examples:
```json
{
  "payload": {
    "orderId": "string (required) - unique order identifier",
    "customerId": "string (required) - customer who placed the order",
    "items": [
      {
        "productId": "string (required)",
        "quantity": "integer (required, min: 1)",
        "unitPrice": "decimal (required)"
      }
    ],
    "totalAmount": "decimal (required)",
    "currency": "string (required, ISO 4217)"
  }
}
```

### 4. Design Topic/Queue Architecture

**Messaging Infrastructure Design:**

- **Topic naming convention:** Hierarchical naming (e.g., `domain.entity.event` or `orders.order.placed`)
- **Topic structure:** One topic per event type vs one topic per domain with event type filtering
- **Partitioning strategy:** How messages are distributed across partitions (partition key selection)
- **Consumer groups:** How consumers are organized
- **Message retention:** How long messages are retained in topics/queues

Questions:
- "Should events be organized by domain or by event type?"
- "Do any consumers need to replay historical events?"
- "What's the expected message throughput for each topic?"

### 5. Define Delivery and Ordering Guarantees

**For each event type, define:**

- **Delivery guarantee:** At-least-once, at-most-once, or exactly-once
- **Ordering guarantee:** Global ordering, partition ordering, or no ordering
- **Idempotency strategy:** How consumers handle duplicate messages
- **Acknowledgment model:** When is a message considered processed
- **Consumer lag monitoring:** How consumer backlog is tracked

### 6. Define Dead Letter Handling

**Dead Letter Strategy:**
- **DLQ per topic/consumer:** Dead letter queue structure
- **Retry before DLQ:** How many retries before sending to DLQ
- **DLQ monitoring:** Alerting on DLQ depth
- **DLQ resolution:** Process for inspecting and replaying dead letters
- **Poison message handling:** How to handle messages that consistently fail

### 7. Define Schema Evolution Strategy

**Schema Versioning:**
- **Compatibility mode:** Backward compatible, forward compatible, or full compatible
- **Schema registry:** Whether to use a schema registry (e.g., Confluent Schema Registry)
- **Version migration:** How consumers handle multiple schema versions
- **Breaking changes:** Process for introducing breaking schema changes

### 8. Compile Event Schemas Section

**Content to Append:**
```markdown
## Event Schemas

{Overview of the event-driven architecture approach and conventions}

### Event Envelope Standard

```json
{standard envelope structure}
```

### Event: {Event Name}

- **Topic / Channel:** {topic/queue name}
- **Producer:** {producing container}
- **Consumer(s):** {consuming containers}
- **Delivery Guarantee:** {at-least-once / exactly-once / at-most-once}
- **Ordering:** {ordering guarantee}

```json
{complete event schema with envelope and payload}
```

{Repeat for each event type}

### Topic Architecture

| Topic | Event Types | Partition Key | Retention | Consumer Groups |
|-------|------------|--------------|-----------|----------------|
{populated table}

### Dead Letter Strategy

{dead letter handling approach}

### Schema Evolution

{schema versioning and evolution strategy}
```

### 9. Present MENU OPTIONS

**Content Presentation:**
"I've designed the event schemas for all asynchronous integrations in {{project_name}}.

**Events designed:**
{List each event type with producer and consumer count}

**Here's what I'll add to the document:**
[Show the complete Event Schemas content from step 8]

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: {advancedElicitationTask} to explore event schema edge cases
- IF P: Read fully and follow: {partyModeWorkflow} to challenge event architecture decisions
- IF C: Save content to {outputFile}, update frontmatter with stepsCompleted: [1, 2, 3, 4, 5], then read fully and follow: {nextStepFile}
- IF Any other comments or queries: help user respond then [Redisplay Menu Options](#9-present-menu-options)

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [event schema content finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to begin sequence diagram design.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- All async/event-driven integration points have event schemas
- Standard event envelope defined and applied consistently
- Event payloads have clear field definitions with types and constraints
- Topic/queue architecture defined with naming conventions
- Delivery and ordering guarantees specified per event type
- Dead letter handling strategy defined
- Schema evolution strategy defined
- Idempotency strategy for consumers documented
- A/P/C menu presented and handled correctly
- Frontmatter updated with stepsCompleted: [1, 2, 3, 4, 5]

### SYSTEM FAILURE:

- Event schemas without delivery guarantee specification
- No dead letter handling strategy
- No schema evolution strategy
- Missing idempotency considerations for consumers
- Event payloads without field type definitions
- Not presenting standard A/P/C menu after content generation

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
