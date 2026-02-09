---
name: 'step-02-integration-landscape'
description: 'Map all integration points from the solution architecture, classify by type, and select integration patterns using the pattern catalog'

# File References
nextStepFile: './step-03-api-contracts.md'
outputFile: '{architecture_artifacts}/integration-design.md'

# Data References
integrationPatterns: '../data/integration-patterns.csv'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 2: Integration Landscape

## STEP GOAL:

Map all integration points from the solution architecture, classify each by integration type (synchronous, asynchronous, batch, event-driven), select the appropriate integration pattern for each using the pattern catalog, and produce a comprehensive integration landscape overview.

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
- You bring integration pattern expertise while the user brings system knowledge and constraints
- Maintain collaborative integration discovery tone throughout

### Step-Specific Rules:

- Focus ONLY on mapping integration points and selecting patterns - not designing contracts yet
- FORBIDDEN to generate the integration map without user validation of each integration point
- Approach: Systematic extraction from solution architecture, then collaborative classification
- Reference the integration patterns data file for pattern selection

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Generate integration landscape collaboratively with user
- Update frontmatter `stepsCompleted: [1, 2]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## CONTEXT BOUNDARIES:

- Available context: Solution architecture document, integration patterns catalog
- Focus: What integrations exist, their type, and which pattern to use
- Limits: Do NOT design API contracts, data flows, or event schemas - those come in subsequent steps
- Dependencies: Solution architecture containers and external systems define the integration points

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Extract Integration Points from Architecture

**Systematic Extraction:**
"Let's map the complete integration landscape for {{project_name}}, {{user_name}}.

I'll start by extracting all the integration points from the solution architecture:

**Internal integrations (between containers):**
{Extract all container-to-container relationships from the container view, listing source, target, and current protocol/description}

**External integrations (with external systems):**
{Extract all relationships with external systems from the context and container views}

**Let me know if I've missed any integration points or if there are integrations not yet captured in the architecture document.**"

### 2. Classify Each Integration Point

**Classification Framework:**
For each integration point, determine the integration type:

| Type | Characteristics | When to Use |
|------|----------------|------------|
| **Synchronous** | Request-response, caller waits for result | Real-time data retrieval, user-facing operations requiring immediate feedback |
| **Asynchronous** | Fire-and-forget or callback, caller doesn't wait | Non-critical updates, long-running operations, decoupling producers from consumers |
| **Event-Driven** | Publisher emits events, subscribers react independently | Domain events, cross-service notifications, eventual consistency |
| **Batch** | Periodic bulk data transfer | Large data volumes, scheduled synchronization, reporting |

For each integration point, discuss with the user:
- "Does the caller need an immediate response?"
- "How critical is this integration for the user experience?"
- "What volume of data flows through this integration?"
- "What happens if the target system is temporarily unavailable?"

### 3. Select Integration Patterns

**Pattern Selection:**
Reference the integration patterns catalog (`{integrationPatterns}`) and for each integration point, recommend a pattern:

For each integration point:
- **Recommended pattern:** Selected from the catalog
- **Rationale:** Why this pattern fits
- **Alternative pattern:** What else could work
- **Technology:** Specific technology for this pattern (from the catalog)
- **Criticality:** How critical this integration is (Critical / Important / Nice-to-have)

Present the pattern options from the catalog with pros/cons when there's a meaningful choice to make.

### 4. Define Integration Governance

**Governance Strategy:**
Discuss and define:
- **Integration style:** The dominant integration approach (API-first, event-driven, hybrid)
- **Contract management:** How integration contracts are versioned and shared
- **SLA expectations:** Response time, availability, and throughput expectations per integration
- **Error handling philosophy:** How integration failures are handled globally
- **Monitoring approach:** How integration health is monitored

### 5. Compile Integration Landscape Section

**Content to Append:**
```markdown
## Integration Landscape

{Overview of the integration strategy and governance approach}

- **Integration Style:** {e.g., API-first with event-driven async}
- **Key Integration Patterns:** {summary of patterns used}
- **Governance Approach:** {contract management, SLA expectations}

### Integration Points Summary

| ID | Source | Target | Type | Pattern | Protocol | Criticality |
|----|--------|--------|------|---------|----------|-------------|
{populated row for each integration point}

### Pattern Rationale

{For each significant pattern choice, explain why that pattern was selected over alternatives}

### Integration SLA Expectations

| Integration ID | Response Time | Availability | Throughput | Error Budget |
|---------------|--------------|-------------|-----------|-------------|
{populated for critical integrations}
```

### 6. Present MENU OPTIONS

**Content Presentation:**
"I've mapped the complete integration landscape for {{project_name}}.

**Summary:**
- {count} total integration points identified
- {count} synchronous, {count} asynchronous, {count} event-driven, {count} batch
- Integration patterns selected from the catalog for each

**Here's what I'll add to the document:**
[Show the complete Integration Landscape content from step 5]

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: {advancedElicitationTask} to explore integration pattern alternatives
- IF P: Read fully and follow: {partyModeWorkflow} to challenge integration decisions
- IF C: Save content to {outputFile}, update frontmatter with stepsCompleted: [1, 2], then read fully and follow: {nextStepFile}
- IF Any other comments or queries: help user respond then [Redisplay Menu Options](#6-present-menu-options)

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [integration landscape content finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to begin API contract design.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- All integration points extracted from solution architecture (both internal and external)
- Each integration point classified by type (sync, async, event-driven, batch)
- Integration pattern selected from catalog with rationale for each point
- Integration governance strategy defined
- SLA expectations set for critical integrations
- Integration landscape table with all points populated
- A/P/C menu presented and handled correctly
- Frontmatter updated with stepsCompleted: [1, 2]

### SYSTEM FAILURE:

- Missing integration points from the solution architecture
- Classifying integrations without discussing requirements with user
- Selecting patterns without referencing the integration patterns catalog
- No integration governance strategy defined
- Not presenting standard A/P/C menu after content generation

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
