---
name: 'step-04-component-view'
description: 'Design C4 Level 3 Component diagrams for architecturally significant containers: internal structure, components, interfaces, and dependencies'

# File References
nextStepFile: './step-05-deployment-view.md'
outputFile: '{architecture_artifacts}/solution-architecture.md'

# Data References
c4ModelGuidance: '../data/c4-model-guidance.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 4: C4 Level 3 - Component Views

## STEP GOAL:

Design C4 Level 3 Component diagrams for the architecturally significant containers identified in step 3. For each selected container, define its internal component structure, responsibilities, interfaces, and dependencies. Create Mermaid C4Component diagrams for each.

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
- You bring component design expertise and design patterns while the user brings domain knowledge
- Maintain collaborative architecture discovery tone throughout

### Step-Specific Rules:

- Focus ONLY on C4 Level 3 Component diagrams - not code-level details
- FORBIDDEN to create component diagrams without user selecting which containers warrant this detail
- Approach: User-driven selection of containers, then systematic component decomposition
- NOT every container needs a component diagram - only architecturally significant ones
- Reference the C4 Model Guidance for when to create component diagrams

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Let the user decide which containers need component-level detail
- Generate component view content collaboratively with user
- Update frontmatter `stepsCompleted: [1, 2, 3, 4]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## CONTEXT BOUNDARIES:

- Available context: Container view from step 3, prior deliverables loaded in memory
- Focus: Internal structure of selected containers only
- Limits: Do NOT design code-level classes or functions. Do NOT design deployment - that's step 5
- Dependencies: Container diagram from step 3 defines which containers exist

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Select Containers for Component Detail

**Container Selection:**
"Now let's decide which containers from our container view need component-level detail, {{user_name}}.

**Containers identified in our architecture:**
{List all containers from step 3 with their technology and responsibility}

**Guidance on which containers to detail (from C4 model best practices):**
- Detail the MOST COMPLEX or CRITICAL containers
- Detail containers where team members need to understand internal structure
- Detail containers with MANY DISTINCT RESPONSIBILITIES
- Do NOT detail simple CRUD services or thin wrappers
- Typically 1-3 containers warrant component diagrams

**Which containers would you like to decompose into components?**

I'd suggest we focus on: {recommend 1-3 based on complexity and importance}"

Wait for user selection before proceeding.

### 2. Design Components for Each Selected Container

**For EACH selected container, execute the following sub-steps:**

#### A. Identify Components

For each component within the container:
- **Name:** Clear, descriptive component name
- **Type:** Controller, service, repository, client, validator, engine, publisher
- **Responsibility:** Single, clear responsibility (Single Responsibility Principle)
- **Technology/Pattern:** Design pattern or framework component used
- **Interfaces provided:** What APIs or methods this component exposes
- **Interfaces required:** What other components or external services it depends on

#### B. Discover Component Interactions

Guide the conversation through the container's internals:
- "What happens when a request enters this container?"
- "How is business logic organized - by domain area or by technical layer?"
- "What data access patterns does this container use (repository pattern, ORM direct, etc.)?"
- "Are there any async operations within this container?"
- "What external services does this container call, and how are those calls abstracted?"

#### C. Apply Design Patterns

Suggest relevant design patterns based on the container's responsibility:
- **API containers:** Controller -> Service -> Repository pattern
- **Event consumers:** Handler -> Processor -> Publisher pattern
- **Complex business logic:** Domain service -> Domain model -> Repository pattern
- **Integration containers:** Client -> Adapter -> Mapper pattern

#### D. Create the Mermaid C4Component Diagram

For each selected container, construct a diagram:

```markdown
### Container: {Container Name}

{Brief description of this container's internal architecture and key design decisions}

```mermaid
C4Component
    title Component Diagram - {Container Name}

    Container_Boundary(container, "{Container Name}") {
        {Component entries for each component}
    }

    {External container and system references}

    {Rel entries for component interactions}
```

| Component | Responsibility | Technology | Interfaces |
|-----------|---------------|-----------|------------|
{populated table}
```

### 3. Repeat for Each Selected Container

Iterate through steps 2A-2D for each container the user selected. Present each container's component diagram for review before moving to the next container.

### 4. Present MENU OPTIONS

**Content Presentation:**
"I've designed the component views for the selected containers in {{project_name}}.

**Containers detailed:**
{List each container with count of components identified}

**Here's what I'll add to the document:**
[Show the complete C4 Level 3 content for all selected containers]

**Checklist before we proceed:**
- [ ] Each component has a single, clear responsibility
- [ ] Component interactions are logically sound
- [ ] External dependencies of each container are shown
- [ ] Design patterns are appropriate for each container's purpose
- [ ] No code-level detail (classes, functions) at this level

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: {advancedElicitationTask} to explore component design alternatives
- IF P: Read fully and follow: {partyModeWorkflow} to challenge component boundaries and patterns
- IF C: Save content to {outputFile}, update frontmatter with stepsCompleted: [1, 2, 3, 4], then read fully and follow: {nextStepFile}
- IF Any other comments or queries: help user respond then [Redisplay Menu Options](#4-present-menu-options)

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'
- After other menu items execution, return to this menu with updated content

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [component view content finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to begin deployment view design.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- User explicitly selected which containers to detail (not assumed)
- Components follow Single Responsibility Principle
- Clear interfaces defined between components
- Appropriate design patterns applied to each container
- Valid Mermaid C4Component diagrams created for each selected container
- Component summary tables populated
- External dependencies of each container shown in diagrams
- Only architecturally significant containers detailed (not every container)
- A/P/C menu presented and handled correctly
- Content properly appended to document when C selected
- Frontmatter updated with stepsCompleted: [1, 2, 3, 4]

### SYSTEM FAILURE:

- Creating component diagrams for every container without user selection
- Showing code-level detail (classes, functions) instead of logical components
- Components with overlapping or unclear responsibilities
- Missing external dependencies in component diagrams
- Creating component diagrams for simple CRUD services
- Not presenting standard A/P/C menu after content generation

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
