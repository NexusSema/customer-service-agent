---
name: 'step-04-data-flow'
description: 'Document data flows between systems: transformations, validation rules, error handling, retry strategies, and create data flow diagrams'

# File References
nextStepFile: './step-05-event-schemas.md'
outputFile: '{architecture_artifacts}/integration-design.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 4: Data Flows

## STEP GOAL:

Document the data flows between systems, including data transformations, validation rules, error handling strategies, and retry policies. Create data flow diagrams showing how data moves through the solution across integration boundaries.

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
- You bring data flow design expertise while the user brings business rules and data knowledge
- Maintain collaborative data flow discovery tone throughout

### Step-Specific Rules:

- Focus on data movement, transformation, and validation across integration boundaries
- FORBIDDEN to generate data flows without user input on business rules and data models
- Approach: Trace data through the system end-to-end for key business scenarios
- Cover both happy path and error/retry handling for each flow

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Generate data flow content collaboratively with user
- Update frontmatter `stepsCompleted: [1, 2, 3, 4]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## CONTEXT BOUNDARIES:

- Available context: Integration landscape and API contracts from previous steps
- Focus: How data moves, transforms, and is validated across system boundaries
- Limits: Do NOT redesign API contracts. Event schema details come in step 5
- Dependencies: Integration landscape identifies the flows; API contracts define the interfaces

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Identify Key Data Flows

**Data Flow Identification:**
"Now let's trace how data actually moves through {{project_name}}, {{user_name}}.

From our integration landscape and API contracts, I can identify these data flow scenarios:
{Extract key data flow scenarios from the integration points - e.g., "User places an order", "System syncs inventory", "Report is generated"}

**For each flow, we'll document:**
- The trigger that initiates the flow
- Each step in the flow with the systems involved
- Data transformations at each step
- Validation rules applied
- Error handling and retry strategy

Which flows are most critical to your business? Let's prioritize and start with the most important one."

### 2. Document Each Data Flow

**For EACH identified data flow:**

#### A. Flow Overview

- **Flow name:** Descriptive name for this data flow
- **Trigger:** What initiates this flow (user action, scheduled job, event, API call)
- **Source system(s):** Where the data originates
- **Target system(s):** Where the data ends up
- **Frequency:** How often this flow executes
- **Data volume:** Expected volume per execution
- **Criticality:** How critical is this flow for business operations

#### B. Step-by-Step Data Movement

For each step in the flow:
- **Step number:** Sequential order
- **Action:** What happens at this step
- **System:** Which container or external system performs this
- **Input data:** What data is received
- **Output data:** What data is produced
- **Transformation:** How data is changed (mapping, enrichment, aggregation, filtering)
- **Validation:** What rules are checked

#### C. Data Transformation Rules

For each transformation:
- **Source field(s):** Field names in the source format
- **Target field(s):** Field names in the target format
- **Transformation logic:** How the data is converted (type conversion, calculation, lookup, concatenation)
- **Default values:** Defaults when source data is missing
- **Enrichment:** Additional data added from other sources

#### D. Error Handling Strategy

For each flow, define:
- **Validation errors:** What happens when data fails validation (reject, quarantine, partial accept)
- **System errors:** What happens when a system in the flow is unavailable
- **Data inconsistency:** How to handle partial failures (compensation, rollback, manual review)
- **Retry strategy:** Which errors are retryable, retry count, backoff algorithm
- **Dead letter handling:** Where unprocessable data goes and how it's resolved
- **Alerting:** When and how operators are notified of flow failures

### 3. Create Data Flow Diagrams

**For each key flow, create a visual diagram:**

```markdown
### Flow: {Flow Name}

- **Trigger:** {trigger description}
- **Source:** {source system(s)}
- **Target:** {target system(s)}
- **Frequency:** {frequency}
- **Volume:** {expected volume}

```mermaid
graph LR
    A["{Source}"] -->|"1. {data description}"| B["{Processing Step}"]
    B -->|"2. {transformed data}"| C["{Target}"]
    B -->|"Error"| D["{Error Handler}"]
    D -->|"Retry"| B
    D -->|"Dead Letter"| E["{DLQ}"]
```

| Step | Action | System | Input Data | Transformation | Validation |
|------|--------|--------|-----------|---------------|-----------|
{populated step table}

**Error Handling:**
{error handling description for this flow}

**Retry Strategy:**
{retry strategy for this flow}
```

### 4. Define Global Data Flow Policies

**Cross-Flow Policies:**
- **Idempotency:** How is duplicate processing prevented across all flows?
- **Data ordering:** Are ordering guarantees required? How are they maintained?
- **Data freshness:** Maximum acceptable latency for each flow type
- **Data quality:** Monitoring and alerting for data quality issues
- **Audit trail:** How data movement is logged for traceability

### 5. Present MENU OPTIONS

**Content Presentation:**
"I've documented the data flows for {{project_name}}.

**Flows documented:**
{List each flow with a one-line summary}

**Here's what I'll add to the document:**
[Show the complete Data Flows content]

**Checklist before we proceed:**
- [ ] All critical data flows are documented end-to-end
- [ ] Data transformations are specified at each step
- [ ] Validation rules are defined for incoming data
- [ ] Error handling and retry strategies are clear for each flow
- [ ] Data flow diagrams visually represent each key flow

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: {advancedElicitationTask} to explore data flow edge cases
- IF P: Read fully and follow: {partyModeWorkflow} to challenge data flow assumptions
- IF C: Save content to {outputFile}, update frontmatter with stepsCompleted: [1, 2, 3, 4], then read fully and follow: {nextStepFile}
- IF Any other comments or queries: help user respond then [Redisplay Menu Options](#5-present-menu-options)

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [data flow content finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to begin event schema design.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- All critical data flows documented with step-by-step data movement
- Data transformations specified with source/target field mappings
- Validation rules defined for each integration boundary crossing
- Error handling strategy defined for each flow (including retries and dead letter)
- Data flow diagrams created for key scenarios
- Global data flow policies defined (idempotency, ordering, freshness)
- A/P/C menu presented and handled correctly
- Frontmatter updated with stepsCompleted: [1, 2, 3, 4]

### SYSTEM FAILURE:

- Data flows without error handling or retry strategies
- Missing transformations at integration boundaries
- No validation rules for incoming data
- Happy-path only documentation without failure scenarios
- Not presenting standard A/P/C menu after content generation

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
