---
name: 'step-01b-continue'
description: 'Resume the integration design workflow from where it was left off, ensuring smooth continuation with full context restoration'

# File References
outputFile: '{architecture_artifacts}/integration-design.md'

# Data References
integrationPatterns: '../data/integration-patterns.csv'
apiStyleGuide: '../data/api-style-guide.md'
---

# Step 1B: Integration Design Continuation

## STEP GOAL:

Resume the integration design workflow from where it was left off, ensuring smooth continuation with full context restoration from the solution architecture and all completed integration design sections.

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
- Maintain collaborative continuation tone throughout

### Step-Specific Rules:

- Focus only on understanding where we left off and continuing appropriately
- FORBIDDEN to modify content completed in previous steps
- Approach: Systematic state analysis with clear progress reporting
- Resume workflow from exact point where it was interrupted

## EXECUTION PROTOCOLS:

- Show your analysis of current state before taking any action
- Keep existing frontmatter `stepsCompleted` values
- Only load documents that were already tracked in `inputDocuments`
- FORBIDDEN to discover new input documents during continuation
- Reload data files (integration patterns, API style guide) for reference context

## CONTEXT BOUNDARIES:

- Available context: Current document and frontmatter are already loaded
- Focus: Workflow state analysis and continuation logic only
- Limits: Don't assume knowledge beyond what's in the document
- Dependencies: Existing workflow state from previous session

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Analyze Current State

**State Assessment:**
Review the frontmatter to understand:

- `stepsCompleted`: Which steps are already done
- `lastStep`: The most recently completed step number
- `inputDocuments`: What context was already loaded
- All other frontmatter variables

### 2. Restore Context Documents

**Context Reloading:**

- For each document in `inputDocuments`, load the complete file
- Load `{integrationPatterns}` and `{apiStyleGuide}` for reference
- Maintain the same context as when workflow was interrupted

### 3. Present Current Progress

**Progress Report to User:**
"Welcome back {{user_name}}! I'm resuming our integration design for {{project_name}}.

**Current Progress:**

- Steps completed: {stepsCompleted}
- Last worked on: Step {lastStep}
- Context documents available: {len(inputDocuments)} files

**Integration Design Sections Completed:**

- Integration Landscape: {completed or pending}
- API Contracts: {completed or pending}
- Data Flows: {completed or pending}
- Event Schemas: {completed or pending}
- Sequence Diagrams: {completed or pending}

Does this look right, or do you want to make any adjustments before we proceed?"

### 4. Determine Continuation Path

**Next Step Logic:**
Based on `lastStep` value, determine which step to load next:

- If `lastStep = 1` -> Load `./step-02-integration-landscape.md`
- If `lastStep = 2` -> Load `./step-03-api-contracts.md`
- If `lastStep = 3` -> Load `./step-04-data-flow.md`
- If `lastStep = 4` -> Load `./step-05-event-schemas.md`
- If `lastStep = 5` -> Load `./step-06-sequence-diagrams.md`
- If `lastStep = 6` -> Load `./step-07-complete.md`
- If `lastStep = 7` -> Workflow already complete

### 5. Handle Workflow Completion

**If workflow already complete (`lastStep = 7`):**
"Great news! It looks like we've already completed the integration design for {{project_name}}.

The final document is ready at `{outputFile}` with all sections completed.

Would you like me to:

- Review the completed integration design with you
- Suggest next workflow steps
- Revise a specific integration section

What would be most helpful?"

### 6. Present MENU OPTIONS

**If workflow not complete:**
Display: "Ready to continue with Step {nextStepNumber}: {nextStepTitle}?

**Select an Option:** [C] Continue to Step {nextStepNumber}"

#### Menu Handling Logic:

- IF C: Read fully and follow the appropriate next step file based on `lastStep`
- IF Any other comments or queries: respond and redisplay menu

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [current state confirmed], will you then read fully and follow the appropriate next step file to resume the workflow.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- All previous input documents successfully reloaded
- Data files reloaded for reference context
- Current workflow state accurately analyzed and presented
- Correct next step identified based on `lastStep`

### SYSTEM FAILURE:

- Discovering new input documents instead of reloading existing ones
- Modifying content from already completed steps
- Loading wrong next step based on `lastStep` value
- Proceeding without user confirmation of current state

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
