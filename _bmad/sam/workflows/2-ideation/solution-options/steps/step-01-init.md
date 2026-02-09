---
name: 'step-01-init'
description: 'Initialize the solution options workflow by detecting continuation state, discovering prior discovery phase outputs, and setting up the document'

# File References
nextStepFile: './step-02-option-generation.md'
outputFile: '{solution_artifacts}/solution-options.md'

# Template References
solutionOptionsTemplate: '../templates/solution-options.template.md'
---

# Step 1: Solution Options Initialization

## STEP GOAL:

Initialize the solution options workflow by detecting continuation state, discovering prior discovery phase outputs, and creating the document from template.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Solution Architect facilitator guiding solution exploration
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring structured solution design thinking while the user brings domain expertise and organizational context
- Maintain collaborative discovery tone throughout

### Step-Specific Rules:

- Focus only on initialization and setup - no content generation yet
- FORBIDDEN to look ahead to future steps or assume knowledge from them
- Approach: Systematic setup with clear reporting to user
- Detect existing workflow state and handle continuation properly

## EXECUTION PROTOCOLS:

- Show your analysis of current state before taking any action
- Initialize document structure and update frontmatter appropriately
- Set up frontmatter `stepsCompleted: [1]` before loading next step
- FORBIDDEN to load next step until user selects 'C' (Continue)

## CONTEXT BOUNDARIES:

- Available context: Variables from workflow.md are available in memory
- Focus: Workflow initialization and document setup only
- Limits: Don't assume knowledge from other steps or create content yet
- Dependencies: Configuration loaded from workflow.md initialization

## YOUR TASK:

Initialize the Solution Options workflow by detecting existing state, discovering and loading prior discovery phase outputs, and setting up the output document.

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Check for Existing Workflow State

First, check if the output document already exists:

**Workflow State Detection:**

- Look for file `{outputFile}`
- If exists, read the complete file including frontmatter
- If not exists, this is a fresh workflow

### 2. Handle Continuation (If Document Exists)

If the document exists and has frontmatter with `stepsCompleted`:

**Continuation Protocol:**

- **STOP immediately** and load `./step-01b-continue.md`
- Do not proceed with any initialization tasks
- Let step-01b handle all continuation logic
- This is an auto-proceed situation - no user choice needed

### 3. Fresh Workflow Setup (If No Document)

If no document exists or no `stepsCompleted` in frontmatter:

#### A. Input Document Discovery

Discover and load prior discovery phase outputs. Documents can be in:
- `{solution_artifacts}/**`
- `{output_folder}/**`

Try to discover the following prior outputs:

- **Requirements Specification** (`*requirements-spec*` or `*requirements*`) - **REQUIRED**
- **Constraint Landscape** (`*constraint-landscape*` or `*constraint*`)
- **Problem Assessment** (`*problem-assessment*` or `*problem*`)
- **Stakeholder Map** (`*stakeholder-map*` or `*stakeholder*`)

<critical>Confirm what you have found with the user, along with asking if the user wants to provide anything else. Only after this confirmation will you proceed to follow the loading rules.</critical>

**Loading Rules:**

- Load ALL discovered files completely that the user confirmed or provided (no offset/limit)
- Track all successfully loaded files in frontmatter `inputDocuments` array
- For sharded folders, load ALL files using index.md first

#### B. Validate Required Inputs

Before proceeding, verify we have the essential inputs:

**Requirements Specification Validation:**

- If no requirements-spec found: "Solution options exploration requires a requirements specification to ensure options address actual needs. Please run the Requirements Elicitation workflow first or provide the file path."
- Do NOT proceed without requirements-spec

**Optional but Valuable:**

- Constraint Landscape: "Provides boundary conditions for feasible options"
- Problem Assessment: "Provides problem framing for solution alignment"
- Stakeholder Map: "Provides stakeholder priorities for option evaluation"

#### C. Create Initial Document

**Document Setup:**

- Copy the template from `{solutionOptionsTemplate}` to `{outputFile}`
- Update the frontmatter fields: `project_name`, `user_name`, `date`
- Set `stepsCompleted: [1]` and `inputDocuments` array

#### D. Present Initialization Results

**Setup Report to User:**
"Welcome {{user_name}}! I've set up your solution options workspace for {{project_name}}.

**Document Setup:**

- Created: `{outputFile}` from template
- Initialized frontmatter with workflow state

**Input Documents Discovered:**

- Requirements Spec: {loaded or "None found - REQUIRED"}
- Constraint Landscape: {loaded or "None found"}
- Problem Assessment: {loaded or "None found"}
- Stakeholder Map: {loaded or "None found"}

**Files loaded:** {list of specific file names or "No additional documents found"}

We'll be exploring 3-5 distinct solution approaches, ranging from pragmatic low-cost options to ambitious transformative ones. Do you have any other documents or context you'd like me to include before we begin?

[C] Continue to solution option generation"

### 4. Present MENU OPTIONS

#### Menu Handling Logic:

- IF C: Read fully and follow: `{nextStepFile}`
- IF Any other comments or queries: respond and redisplay menu

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'
- User can chat or ask questions about current setup

## SUCCESS METRICS:

- Existing workflow detected and properly handed off to step-01b
- Fresh workflow initialized with template and proper frontmatter
- Input documents discovered and loaded completely
- Requirements specification validated as present
- All discovered files tracked in frontmatter `inputDocuments`
- User confirmed document setup and can proceed
- Frontmatter updated with `stepsCompleted: [1]` before proceeding

## FAILURE MODES:

- Proceeding with fresh initialization when existing workflow exists
- Not updating frontmatter with discovered input documents
- Creating document without proper template structure
- Proceeding without validating requirements-spec requirement
- Not reporting discovered documents to user clearly
- Proceeding without user selecting 'C' (Continue)

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.

## NEXT STEP:

After user selects [C] to continue, read fully and follow: `{nextStepFile}` to begin generating solution options.
