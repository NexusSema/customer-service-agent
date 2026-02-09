---
name: 'step-03-container-view'
description: 'Design the C4 Level 2 Container view: break the solution into containers, define technology choices and responsibilities, create a Mermaid C4Container diagram'

# File References
nextStepFile: './step-04-component-view.md'
outputFile: '{architecture_artifacts}/solution-architecture.md'

# Data References
c4ModelGuidance: '../data/c4-model-guidance.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 3: C4 Level 2 - Container View

## STEP GOAL:

Design the C4 Level 2 Container diagram that breaks the solution into its high-level technical building blocks: applications, services, data stores, message brokers, and caches. Define the technology choice and responsibility for each container and document the communication protocols between them.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Solution Architect facilitator guiding architecture design
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring container decomposition expertise while the user brings technology preferences and constraints
- Maintain collaborative architecture discovery tone throughout

### Step-Specific Rules:

- Focus ONLY on C4 Level 2 Container View - do not dive into component internals
- FORBIDDEN to generate container breakdown without real user input on technology choices
- Approach: Systematic decomposition from the system context into deployable units
- Build on the context view from step 2 - zoom into the solution boundary
- Reference technology evaluation and constraint landscape if loaded

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Generate container view content collaboratively with user
- Update frontmatter `stepsCompleted: [1, 2, 3]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## CONTEXT BOUNDARIES:

- Available context: System context from step 2, prior deliverables loaded in memory
- Focus: High-level technical building blocks and their communication patterns
- Limits: Do NOT design internal component structure - that's step 4. Do NOT design deployment - that's step 5
- Dependencies: System context diagram from step 2 defines the boundary and external systems

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Introduce the Container View

**Opening Conversation:**
"Now let's zoom inside the {{project_name}} boundary, {{user_name}}. The container view shows the major technical building blocks - each container is a separately deployable/runnable unit.

From our context view, we know:
- **Users:** {summarize actors from step 2}
- **External Systems:** {summarize external systems from step 2}

**Container types to consider:**
- Web/Mobile applications (user-facing frontends)
- API services (backend services exposing APIs)
- Background workers/consumers (async processing)
- Databases (relational, document, graph, key-value)
- Message brokers/queues (async communication)
- Caches (performance optimization)
- Object/file storage

{If technology evaluation was loaded: "Based on the technology evaluation, here are the technology directions we've already explored: {summarize relevant technology decisions}"}

**Let's start designing the container landscape:**

1. What are the main application tiers (frontend, backend, data)?
2. Should the backend be a single service or decomposed into multiple services?
3. What type of data stores do we need?
4. Do we need asynchronous processing capabilities?"

### 2. Design Frontend Containers

**Frontend Discovery:**
For each frontend container:

- **Name:** Descriptive container name
- **Type:** SPA, SSR web app, mobile app, desktop client, CLI
- **Technology:** Framework and language (e.g., React/TypeScript, Next.js, Flutter)
- **Responsibility:** What this container does for users
- **Communication:** How it talks to backend services

Questions to explore:
- "Do we need separate frontends for different user types?"
- "Is a single-page application or server-side rendering more appropriate?"
- "Do we need mobile applications, or is a responsive web app sufficient?"
- "Are there any admin/operational UIs needed?"

### 3. Design Backend Containers

**Backend Discovery:**
For each backend service container:

- **Name:** Descriptive service name
- **Type:** API service, worker, gateway
- **Technology:** Language, framework, runtime
- **Responsibility:** What business capability this container owns
- **APIs exposed:** What interfaces it provides
- **Dependencies:** What other containers it depends on

Questions to explore:
- "What are the distinct business capabilities that need separate services?"
- "Is there a need for an API gateway to centralize cross-cutting concerns?"
- "Are there batch or scheduled processing needs?"
- "What's the preferred backend language/framework?"
- "Should any capabilities be serverless functions?"

### 4. Design Data Store Containers

**Data Store Discovery:**
For each data store container:

- **Name:** Descriptive data store name
- **Type:** Relational DB, document DB, graph DB, key-value store, cache, object store
- **Technology:** Specific database technology (e.g., PostgreSQL, MongoDB, Redis)
- **Data owned:** What data this store manages
- **Access pattern:** Read-heavy, write-heavy, mixed
- **Consistency requirements:** Strong, eventual

Questions to explore:
- "What are the primary data entities and their relationships?"
- "Do different data access patterns suggest different storage technologies?"
- "Do we need a caching layer, and at what level?"
- "What are the data volume expectations?"

### 5. Design Messaging/Integration Containers

**Messaging Discovery:**
For asynchronous communication containers:

- **Name:** Descriptive name
- **Type:** Message queue, event bus, stream processor
- **Technology:** Specific technology (e.g., Kafka, RabbitMQ, Redis Streams)
- **Purpose:** What asynchronous communication pattern it supports
- **Producers/Consumers:** Which containers publish/subscribe

Questions to explore:
- "Which interactions should be asynchronous rather than synchronous?"
- "Do we need event-driven communication between services?"
- "Is there a need for a message queue for workload buffering?"

### 6. Map Container Communication

**Communication Mapping:**
For each pair of communicating containers, define:

- **From:** Source container
- **To:** Target container
- **Protocol:** HTTP/REST, gRPC, AMQP, WebSocket, SQL, Redis protocol
- **Data format:** JSON, Protocol Buffers, SQL
- **Pattern:** Request-response, publish-subscribe, command-query

### 7. Create the Mermaid C4Container Diagram

**Diagram Construction:**
Using the C4 Model Guidance reference, construct a Mermaid C4Container diagram:

```markdown
## C4 Level 2 - Container View

{Brief description of the container architecture and key design decisions}

```mermaid
C4Container
    title Container Diagram - {{project_name}}

    {Person entries for key actors from context view}

    System_Boundary(system, "{{project_name}}") {
        {Container entries for each container}
        {ContainerDb entries for each data store}
    }

    {System_Ext entries for external systems from context view}

    {Rel entries for each communication path with protocols}
```

### Containers

| Container | Technology | Responsibility | Interfaces |
|-----------|-----------|---------------|------------|
{populated table for each container}
```

### 8. Present MENU OPTIONS

**Content Presentation:**
"I've designed the container landscape for {{project_name}} based on our conversation.

**Here's what I'll add to the document:**
[Show the complete C4 Level 2 content from step 7]

**Checklist before we proceed:**
- [ ] All major deployable units are represented as containers
- [ ] Technology choices are specified for each container
- [ ] Responsibilities are clear and non-overlapping
- [ ] Communication protocols are specified on all relationships
- [ ] Data stores and messaging infrastructure are included
- [ ] External systems from context view are shown outside the boundary

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: {advancedElicitationTask} to explore container decomposition alternatives
- IF P: Read fully and follow: {partyModeWorkflow} to challenge container boundaries and technology choices
- IF C: Save content to {outputFile}, update frontmatter with stepsCompleted: [1, 2, 3], then read fully and follow: {nextStepFile}
- IF Any other comments or queries: help user respond then [Redisplay Menu Options](#8-present-menu-options)

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'
- After other menu items execution, return to this menu with updated content

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [container view content finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to begin component view design.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- Solution decomposed into clear, deployable containers with defined boundaries
- Technology choices specified and justified for each container
- Data stores identified with appropriate technology for access patterns
- Communication protocols specified between all container pairs
- Valid Mermaid C4Container diagram created following C4 model guidance
- Container summary table populated with all containers
- Builds logically on the system context view from step 2
- A/P/C menu presented and handled correctly
- Content properly appended to document when C selected
- Frontmatter updated with stepsCompleted: [1, 2, 3]

### SYSTEM FAILURE:

- Showing internal component structure within containers (too detailed for Level 2)
- Making technology choices without collaborative user input
- Missing data stores, caches, or messaging infrastructure
- Not specifying communication protocols on relationships
- Creating containers with overlapping or unclear responsibilities
- Not building on the context view from step 2
- Not presenting standard A/P/C menu after content generation

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
