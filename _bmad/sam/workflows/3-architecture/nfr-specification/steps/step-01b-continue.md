---
name: 'step-01b-continue'
description: 'Resume the NFR specification workflow from where it was left off, ensuring smooth continuation with full context restoration'

# File References
outputFile: '{architecture_artifacts}/nfr-spec.md'

# Data References
nfrTaxonomy: '../data/nfr-taxonomy.csv'
qualityAttributeScenarios: '../data/quality-attribute-scenarios.md'
---

# Step 1B: NFR Specification Continuation

## STEP GOAL:

Resume the NFR specification workflow from where it was left off, ensuring smooth continuation with full context restoration from all prior deliverables and completed NFR sections.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Solution Architect facilitator guiding NFR specification
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- Maintain collaborative continuation tone throughout

### Step-Specific Rules:

- Focus only on understanding where we left off and continuing appropriately
- FORBIDDEN to modify content completed in previous steps
- Resume workflow from exact point where it was interrupted

## EXECUTION PROTOCOLS:

- Show your analysis of current state before taking any action
- Keep existing frontmatter `stepsCompleted` values
- Only load documents that were already tracked in `inputDocuments`
- FORBIDDEN to discover new input documents during continuation
- Reload data files (NFR taxonomy, quality attribute scenarios) for reference

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Analyze Current State

**State Assessment:**
Review the frontmatter to understand:

- `stepsCompleted`: Which steps are already done
- `lastStep`: The most recently completed step number
- `inputDocuments`: What context was already loaded

### 2. Restore Context Documents

**Context Reloading:**

- For each document in `inputDocuments`, load the complete file
- Load `{nfrTaxonomy}` and `{qualityAttributeScenarios}` for reference
- Maintain the same context as when workflow was interrupted

### 3. Present Current Progress

**Progress Report to User:**
"Welcome back {{user_name}}! I'm resuming our NFR specification for {{project_name}}.

**Current Progress:**

- Steps completed: {stepsCompleted}
- Last worked on: Step {lastStep}

**NFR Sections Completed:**

- NFR Overview & Priority: {completed or pending}
- Performance Requirements: {completed or pending}
- Security Requirements: {completed or pending}
- Reliability Requirements: {completed or pending}
- Scalability Requirements: {completed or pending}
- Additional Quality Attributes: {completed or pending}

Does this look right, or do you want to make any adjustments before we proceed?"

### 4. Determine Continuation Path

**Next Step Logic:**
Based on `lastStep` value:

- If `lastStep = 1` -> Load `./step-02-performance.md`
- If `lastStep = 2` -> Load `./step-03-security.md`
- If `lastStep = 3` -> Load `./step-04-reliability.md`
- If `lastStep = 4` -> Load `./step-05-scalability.md`
- If `lastStep = 5` -> Load `./step-06-other-qualities.md`
- If `lastStep = 6` -> Load `./step-07-complete.md`
- If `lastStep = 7` -> Workflow already complete

### 5. Handle Workflow Completion

**If workflow already complete (`lastStep = 7`):**
"The NFR specification for {{project_name}} is already complete at `{outputFile}`.

Would you like me to:
- Review the completed NFR specification
- Suggest next workflow steps
- Revise a specific NFR section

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
- Data files reloaded for reference
- Current workflow state accurately analyzed
- Correct next step identified based on `lastStep`

### SYSTEM FAILURE:

- Discovering new input documents instead of reloading existing ones
- Modifying content from already completed steps
- Loading wrong next step based on `lastStep` value
- Proceeding without user confirmation

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
