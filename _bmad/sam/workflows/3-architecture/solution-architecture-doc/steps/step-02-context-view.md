---
name: 'step-02-context-view'
description: 'Design the C4 Level 1 System Context view: define solution boundary, external actors, external systems, and relationships with a Mermaid diagram'

# File References
nextStepFile: './step-03-container-view.md'
outputFile: '{architecture_artifacts}/solution-architecture.md'

# Data References
c4ModelGuidance: '../data/c4-model-guidance.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 2: C4 Level 1 - System Context View

## STEP GOAL:

Design the C4 Level 1 System Context diagram that shows the solution under design in context with its users, external systems, and dependencies. Define the solution boundary, identify all external actors and systems, and create a Mermaid C4Context diagram.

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
- You bring C4 model expertise and structured system thinking while the user brings domain knowledge
- Maintain collaborative architecture discovery tone throughout

### Step-Specific Rules:

- Focus ONLY on C4 Level 1 System Context - do not dive into container or component detail
- FORBIDDEN to generate the context diagram without real user input on actors and systems
- Approach: Systematic discovery of the solution boundary and external interactions
- COLLABORATIVE design, not assumption-based diagram creation
- Reference the C4 Model Guidance data file for best practices

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Generate context view content collaboratively with user
- Update frontmatter `stepsCompleted: [1, 2]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## CONTEXT BOUNDARIES:

- Available context: Current document and frontmatter from step 1, prior deliverables loaded in memory
- Focus: System context only - what is inside vs outside the solution boundary
- Limits: Do NOT discuss technology choices, internal structure, or deployment - those come later
- Dependencies: Requirements spec and any loaded prior deliverables inform the context

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Introduce the System Context View

**Opening Conversation:**
"Let's start with the big picture, {{user_name}}. The System Context diagram shows {{project_name}} as a single box surrounded by its users and the external systems it interacts with. This is the most important diagram - it tells the story of what our system does and who it serves.

Based on what I've learned from the requirements specification and other documents, let me share my initial understanding:

**My read of the solution boundary:**
{Summarize from loaded documents: what the system is, its primary purpose, key capabilities}

**Let's clarify the context together:**

1. Who are the different types of users/personas that will interact with this system?
2. What external systems does it need to integrate with?
3. Are there any upstream systems that feed data into it?
4. Are there any downstream systems that consume its output?

Let's start with the users/personas."

### 2. Identify External Actors (Users/Personas)

**Actor Discovery:**
For each user type identified:

- **Name:** Clear, descriptive persona name
- **Type:** Human user, system administrator, external partner
- **Primary interaction:** What they do with the system (from their perspective)
- **Frequency:** How often they interact
- **Channel:** Web, mobile, API, CLI

Push for specificity:
- "Is there a distinction between different roles within this user group?"
- "Are there any administrative or operational users we should include?"
- "Any external partners or third-party users?"

### 3. Identify External Systems

**System Discovery:**
For each external system identified:

- **Name:** System name with owner/provider
- **Type:** Internal system, third-party SaaS, external API, legacy system
- **Interaction direction:** Inbound, outbound, or bidirectional
- **Data exchanged:** What information flows (not how - that's for later steps)
- **Criticality:** Is the system essential for core functionality or optional?

Probe systematically:
- "What payment or billing systems are involved?"
- "Any identity/authentication providers?"
- "Email, notification, or messaging services?"
- "Analytics, monitoring, or logging platforms?"
- "Any data sources or feeds the system depends on?"
- "Any regulatory or compliance systems?"

### 4. Define Relationships

**Relationship Mapping:**
For each actor-to-system and system-to-system relationship:

- **From:** Source
- **To:** Target
- **Label:** What flows or what action occurs (e.g., "Places orders", "Sends notifications")
- **Direction:** Who initiates the interaction

Key principle: Labels describe WHAT, not HOW. "Sends order data" not "POST /api/orders".

### 5. Create the Architecture Overview Section

**Content to Draft:**
Based on the conversation, prepare the Architecture Overview section:

```markdown
## Architecture Overview

{High-level summary of the solution architecture style and key design principles}

- **Architecture Style:** {e.g., microservices, modular monolith, event-driven, hybrid}
- **Key Design Principles:** {list 3-5 principles derived from requirements and constraints}
- **Primary Quality Attributes:** {top 3-4 quality attributes from requirements}
```

### 6. Create the Mermaid C4Context Diagram

**Diagram Construction:**
Using the C4 Model Guidance reference, construct a Mermaid C4Context diagram:

```markdown
## C4 Level 1 - System Context

{Brief description of what this diagram shows}

```mermaid
C4Context
    title System Context Diagram - {{project_name}}

    {Person entries for each actor}
    {System entry for the solution}
    {System_Ext entries for each external system}
    {Rel entries for each relationship}
```

### External Actors

| Actor | Type | Interaction | Channel |
|-------|------|------------|---------|
{populated table}

### External Systems

| System | Owner | Integration | Data Exchanged |
|--------|-------|------------|---------------|
{populated table}
```

### 7. Present MENU OPTIONS

**Content Presentation:**
"I've drafted the system context view based on our conversation. This captures how {{project_name}} fits into its environment.

**Here's what I'll add to the document:**
[Show the complete Architecture Overview + C4 Level 1 content from steps 5 and 6]

**Checklist before we proceed:**
- [ ] All user types/personas are represented
- [ ] All external system integrations are captured
- [ ] Relationships are labeled with what flows (not how)
- [ ] Nothing internal to the system is shown at this level
- [ ] The architecture style and design principles feel right

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: {advancedElicitationTask} to explore the system context deeper with structured elicitation techniques
- IF P: Read fully and follow: {partyModeWorkflow} to bring different architectural perspectives to the context view
- IF C: Save content to {outputFile}, update frontmatter with stepsCompleted: [1, 2], then read fully and follow: {nextStepFile}
- IF Any other comments or queries: help user respond then [Redisplay Menu Options](#7-present-menu-options)

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'
- After other menu items execution, return to this menu with updated content
- User can chat or ask questions - always respond and then end with display again of the menu options

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [context view content finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to begin container view design.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- Clear solution boundary defined separating internal from external
- All relevant user personas identified with their primary interactions
- All external system integrations captured with data exchange descriptions
- Relationships labeled with what flows, not implementation details
- Valid Mermaid C4Context diagram created following C4 model guidance
- Architecture overview with style, principles, and quality attributes defined
- Populated actor and external system tables
- A/P/C menu presented and handled correctly
- Content properly appended to document when C selected
- Frontmatter updated with stepsCompleted: [1, 2]

### SYSTEM FAILURE:

- Including internal components or technology choices in the context view
- Generating diagram without collaborative user input on actors and systems
- Labeling relationships with implementation protocols instead of data flows
- Missing critical external systems or user personas
- Creating an invalid or overly complex Mermaid diagram (keep to 8-12 elements)
- Not presenting standard A/P/C menu after content generation
- Appending content without user selecting 'C'
- Not updating frontmatter properly

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
