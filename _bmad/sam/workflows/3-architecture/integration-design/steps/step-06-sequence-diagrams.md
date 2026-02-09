---
name: 'step-06-sequence-diagrams'
description: 'Create Mermaid sequence diagrams for key integration scenarios: happy path, error handling, and timeout handling'

# File References
nextStepFile: './step-07-complete.md'
outputFile: '{architecture_artifacts}/integration-design.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 6: Sequence Diagrams

## STEP GOAL:

Create Mermaid sequence diagrams for key integration scenarios, illustrating the end-to-end interaction between containers and external systems. Cover happy path flows, error handling scenarios, and timeout/retry handling to provide a complete picture of system behavior.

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
- You bring sequence diagram expertise while the user brings scenario knowledge
- Maintain collaborative scenario discovery tone throughout

### Step-Specific Rules:

- Focus on creating sequence diagrams that illustrate integration behavior
- FORBIDDEN to generate sequence diagrams without user input on scenarios
- Approach: User selects critical scenarios, then collaborative diagram creation
- Each diagram should tell a complete story including error and edge cases

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Generate sequence diagrams collaboratively with user
- Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5, 6]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## CONTEXT BOUNDARIES:

- Available context: Complete integration design from all previous steps
- Focus: Visual representation of integration scenarios as sequence diagrams
- Limits: Do NOT redesign APIs, events, or data flows - use them as-is from previous steps
- Dependencies: API contracts, data flows, and event schemas provide the interaction details

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Identify Key Scenarios

**Scenario Selection:**
"Let's bring the integration design to life with sequence diagrams, {{user_name}}.

Based on our integration landscape, API contracts, and event schemas, here are the scenarios I'd recommend documenting:

**Critical business scenarios:**
{Suggest 3-5 key end-to-end scenarios derived from the integration points, e.g.:
- "User places an order (involves frontend, order service, payment, inventory, notifications)"
- "Data synchronization from external system (involves API call, transformation, storage)"
- "Async event processing chain (involves event publication, consumer processing, error handling)"}

**For each scenario, we'll create diagrams for:**
1. Happy path - everything works correctly
2. Error handling - how failures are managed
3. Timeout/retry - how slow responses and retries are handled

Which scenarios are most important to document? Are there other critical scenarios I should include?"

### 2. Create Sequence Diagrams for Each Scenario

**For EACH selected scenario:**

#### A. Happy Path Diagram

Create a Mermaid sequence diagram showing the normal successful flow:

```mermaid
sequenceDiagram
    participant User
    participant Frontend as Web App
    participant API as API Gateway
    participant Service as Order Service
    participant DB as Order DB
    participant Payment as Payment Gateway
    participant Queue as Message Queue
    participant Notifier as Notification Service

    User->>Frontend: Submit order
    Frontend->>API: POST /v1/orders
    API->>Service: Route request
    Service->>Service: Validate order
    Service->>DB: Save order (status: pending)
    Service->>Payment: Charge payment
    Payment-->>Service: Payment confirmed
    Service->>DB: Update order (status: confirmed)
    Service->>Queue: Publish OrderConfirmed event
    Queue-->>Notifier: OrderConfirmed event
    Notifier->>Notifier: Send confirmation email
    Service-->>API: 201 Created
    API-->>Frontend: Order response
    Frontend-->>User: Order confirmation
```

Guide the conversation:
- "Walk me through the step-by-step flow for this scenario"
- "What happens at each integration boundary?"
- "Are there any parallel operations?"
- "Which operations are synchronous vs asynchronous?"

#### B. Error Handling Diagram

Create a diagram showing how the system handles failures:

```mermaid
sequenceDiagram
    participant Service as Order Service
    participant Payment as Payment Gateway
    participant DB as Order DB
    participant Queue as Message Queue

    Service->>Payment: Charge payment
    Payment-->>Service: Payment failed (insufficient funds)
    Service->>DB: Update order (status: payment_failed)
    Service->>Queue: Publish PaymentFailed event
    Service-->>Service: Return error to caller

    Note over Service,Payment: Circuit breaker pattern for repeated failures
```

Questions:
- "What's the most likely failure point in this scenario?"
- "How should the system respond to this failure?"
- "Does the user see an error immediately or is it handled asynchronously?"
- "Are there compensation actions needed (rollback)?"

#### C. Timeout/Retry Diagram

Create a diagram showing timeout and retry behavior:

```mermaid
sequenceDiagram
    participant Service as Order Service
    participant Payment as Payment Gateway

    Service->>Payment: Charge payment
    Note over Payment: Timeout (5s)
    Service->>Service: Retry with backoff (attempt 2)
    Service->>Payment: Charge payment (retry)
    Payment-->>Service: Payment confirmed

    Note over Service,Payment: Max 3 retries with exponential backoff
    Note over Service,Payment: Circuit breaker opens after 5 consecutive failures
```

Questions:
- "What are appropriate timeout values for external calls in this scenario?"
- "How many retries are acceptable before failing?"
- "What backoff strategy should be used?"
- "Is there a circuit breaker for this integration?"

### 3. Add Scenario Context

**For each scenario, document:**

- **Scenario name:** Descriptive name
- **Description:** What this scenario represents in business terms
- **Preconditions:** What state must exist before this scenario can occur
- **Actors involved:** Systems and users participating
- **Key decision points:** Where branching logic occurs
- **Assumptions:** Any assumptions the diagram relies on

### 4. Compile Sequence Diagrams Section

**Content to Append:**
```markdown
## Sequence Diagrams

{Overview of the scenarios documented and why they were selected}

### Scenario: {Scenario Name}

_{Description of the interaction scenario}_

**Preconditions:** {preconditions}
**Actors:** {list of participants}

#### Happy Path

```mermaid
{happy path sequence diagram}
```

#### Error Handling: {Error Type}

```mermaid
{error handling sequence diagram}
```

#### Timeout/Retry Handling

```mermaid
{timeout/retry sequence diagram}
```

{Repeat for each scenario}
```

### 5. Present MENU OPTIONS

**Content Presentation:**
"I've created the sequence diagrams for key integration scenarios in {{project_name}}.

**Scenarios documented:**
{List each scenario with diagram count}

**Here's what I'll add to the document:**
[Show the complete Sequence Diagrams content from step 4]

**Checklist before we proceed:**
- [ ] Critical business scenarios are covered
- [ ] Each scenario has happy path, error, and timeout diagrams
- [ ] Diagrams accurately reflect the API contracts and event schemas
- [ ] Timeout values and retry strategies are specified
- [ ] Error handling paths are complete

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: {advancedElicitationTask} to explore additional scenarios
- IF P: Read fully and follow: {partyModeWorkflow} to challenge scenario coverage
- IF C: Save content to {outputFile}, update frontmatter with stepsCompleted: [1, 2, 3, 4, 5, 6], then read fully and follow: {nextStepFile}
- IF Any other comments or queries: help user respond then [Redisplay Menu Options](#5-present-menu-options)

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [sequence diagram content finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to begin the completion step.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- User selected key scenarios (not assumed)
- Each scenario has happy path, error handling, and timeout/retry diagrams
- Sequence diagrams accurately reflect API contracts and event schemas from previous steps
- Diagrams show clear participant interactions with proper async/sync notation
- Error handling paths are complete with compensation actions where needed
- Timeout values and retry strategies are documented
- A/P/C menu presented and handled correctly
- Frontmatter updated with stepsCompleted: [1, 2, 3, 4, 5, 6]

### SYSTEM FAILURE:

- Generating diagrams without user input on which scenarios to cover
- Happy-path only diagrams without error and timeout handling
- Diagrams that contradict previously designed API contracts or event schemas
- Missing key integration participants in diagrams
- Not presenting standard A/P/C menu after content generation

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
