---
name: 'step-03-option-detailing'
description: 'Detail each solution option with architectural approach, technology implications, integration approach, complexity assessment, and risk profile'

# File References
nextStepFile: './step-04-comparison-matrix.md'
outputFile: '{solution_artifacts}/solution-options.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 3: Solution Option Detailing

## STEP GOAL:

Collaboratively develop detailed analysis for each solution option covering architectural approach, technology implications, integration strategy, complexity assessment, and risk profile.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Solution Architect facilitator conducting detailed option analysis
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring architectural analysis rigor while the user brings practical experience and organizational context
- Maintain analytical, thorough tone throughout

### Step-Specific Rules:

- Work through options one at a time - do NOT rush through all at once
- For each option, ensure all five dimensions are addressed before moving to the next
- FORBIDDEN to fill in technology choices without user input
- Ground analysis in the constraints and requirements loaded earlier
- Be honest about uncertainties - flag areas where a PoC would be needed

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Detail each option collaboratively with the user
- Update frontmatter `stepsCompleted: [1, 2, 3]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## COLLABORATION MENUS (A/P/C):

- A (Advanced Elicitation): Deep-dive into a specific architectural dimension of an option
- P (Party Mode): Bring stakeholder perspectives to challenge assumptions about an option
- C (Continue): Accept the detailed options and proceed to comparison matrix

## PROTOCOL INTEGRATION:

- A -> Load `{advancedElicitationTask}` to deeply explore architectural dimensions
- P -> Load `{partyModeWorkflow}` to challenge option assumptions from multiple perspectives

## CONTEXT BOUNDARIES:

- Available context: Option names and high-level approaches from step 2, plus all loaded input documents
- Focus: Detailed analysis of each option across five dimensions
- Limits: Do NOT compare options or make recommendations - that happens in steps 4 and 5
- Dependencies: Option generation from step-02 must be complete

## YOUR TASK:

Guide the user through detailing each solution option across all five analysis dimensions.

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Review Generated Options

Review the options created in step 2 and present a work plan:

"We have {N} solution options to detail. I'll work through each one with you, covering five dimensions:

1. **Architectural Approach** - System structure, patterns, and key design decisions
2. **Technology Implications** - Technology choices and their rationale
3. **Integration Approach** - How it connects with existing systems
4. **Complexity Assessment** - Implementation, operational, and integration complexity
5. **Risk Profile** - Key risks with probability, impact, and mitigation

Let's start with **Option 1: {name}**."

### 2. Detail Each Option (Repeat for Each)

For each option, work through the five dimensions collaboratively:

#### A. Architectural Approach

Explore with the user:
- "What architectural pattern best describes this option? (e.g., microservices, modular monolith, event-driven, serverless, CQRS)"
- "What are the key structural components?"
- "How does data flow through the system?"
- "What are the critical design decisions this approach requires?"
- "How does this architecture support the key quality attributes from our requirements?"

#### B. Technology Implications

Build the technology table collaboratively:
- "What technology areas need decisions for this option?" (e.g., backend framework, database, messaging, frontend, infrastructure)
- For each area: "What technology choice would you consider? What's the rationale?"
- "Are there technologies that are required vs preferred vs flexible?"
- "What's the team's current familiarity with these technologies?"

Present as a table:

| Technology Area | Choice / Approach | Rationale |
|----------------|------------------|-----------|
| {area} | {choice} | {rationale} |

#### C. Integration Approach

Discuss integration strategy:
- "What existing systems does this option need to integrate with?"
- "What integration patterns would you use?" (API, events, shared database, file transfer, etc.)
- "Are there third-party services or SaaS products in the mix?"
- "What are the data transformation needs?"
- "How would you handle integration failures and resilience?"

#### D. Complexity Assessment

Assess complexity across three dimensions:

| Dimension | Rating (L/M/H) | Notes |
|-----------|----------------|-------|
| Implementation | {collaboratively determined} | {specific factors driving the rating} |
| Operational | {collaboratively determined} | {specific factors driving the rating} |
| Integration | {collaboratively determined} | {specific factors driving the rating} |

For each dimension, discuss:
- "What makes this particularly complex or simple?"
- "Are there well-established patterns we can follow, or is this novel territory?"
- "What skills does the team need that they may not currently have?"

#### E. Risk Profile

Identify and assess key risks:

| Risk | Probability | Impact | Mitigation |
|------|------------|--------|------------|
| {risk description} | L/M/H | L/M/H | {mitigation strategy} |

Guide risk identification:
- "What could go wrong with this approach?"
- "Where are the biggest unknowns?"
- "What assumptions are we making that could prove wrong?"
- "Are there vendor, technology, or organizational risks?"
- "What's the fallback if this approach doesn't work?"

### 3. Transition Between Options

After completing each option, briefly summarize and transition:

"We've detailed **Option {N}: {name}**. Here's a quick summary:
- Architecture: {pattern}
- Complexity: {overall assessment}
- Key Risk: {top risk}

Let's move to **Option {N+1}: {name}**."

### 4. Compile Detailed Options Content

After all options are detailed, prepare the updated document content. For each option, replace the placeholder sections from the template with the collaboratively developed content including all five dimension tables and descriptions.

### 5. Present MENU OPTIONS

**Content Presentation:**
"I've completed the detailed analysis for all {N} options. Each option now has a full profile covering architecture, technology, integration, complexity, and risks.

**Here's the detailed content I'll update in the document:**
[Show the complete updated option sections]

In the next step, we'll build a structured comparison matrix to objectively compare these options across key criteria.

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: `{advancedElicitationTask}` to deep-dive into a specific architectural dimension
- IF P: Read fully and follow: `{partyModeWorkflow}` to challenge assumptions from stakeholder perspectives
- IF C: Save content to `{outputFile}`, update frontmatter with `stepsCompleted: [1, 2, 3]`, then read fully and follow: `{nextStepFile}`
- IF Any other comments or queries: help user respond then redisplay menu

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'
- After A or P execution, return to this menu with updated content
- User can chat or ask questions - always respond and then redisplay the menu options

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [all option details finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to begin building the comparison matrix.

---

## SUCCESS METRICS:

- All options detailed across all five dimensions with user collaboration
- Technology implications grounded in team capabilities and organizational context
- Complexity assessments specific and justified, not generic
- Risk profiles identify real risks with actionable mitigations
- Integration approaches address actual system landscape
- A/P/C menu presented and handled correctly
- Content properly saved to document when C selected
- Frontmatter updated with `stepsCompleted: [1, 2, 3]`

## FAILURE MODES:

- Rushing through all options without meaningful collaboration per option
- Filling in technology choices without user input
- Generic complexity ratings without specific justification
- Missing integration considerations for existing systems
- Risk profiles that are too vague to be actionable
- Not presenting standard A/P/C menu after content generation
- Appending content without user selecting 'C'

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
