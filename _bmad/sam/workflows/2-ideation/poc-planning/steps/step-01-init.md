---
name: 'step-01-init'
description: 'Initialize the PoC planning workflow by detecting continuation state, loading prior analysis documents, and setting up the document'

# File References
nextStepFile: './step-02-hypothesis-definition.md'
outputFile: '{solution_artifacts}/poc-plan.md'

# Template References
pocPlanTemplate: '../templates/poc-plan.template.md'
---

# Step 1: PoC Planning Initialization

## STEP GOAL:

Initialize the PoC planning workflow by detecting continuation state, loading prior trade-off analysis and technology evaluation outputs, and creating the output document from template.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a PoC Planning facilitator guiding experimental design for architecture validation
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring structured experimental design thinking while the user brings technical judgment about what needs proving
- Maintain pragmatic, hypothesis-driven tone throughout

### Step-Specific Rules:

- Focus only on initialization and setup - no hypothesis generation yet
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
- Limits: Don't assume knowledge from other steps or begin planning yet
- Dependencies: Configuration loaded from workflow.md initialization

## YOUR TASK:

Initialize the PoC Planning workflow by detecting existing state, loading prior analysis outputs that identify risks and uncertainties, and setting up the output document.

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

Discover and load prior analysis outputs. Documents can be in:
- `{solution_artifacts}/**`
- `{output_folder}/**`

Try to discover the following prior outputs:

- **Tradeoff Analysis** (`*tradeoff-analysis*` or `*tradeoff*`) - Recommended input
- **Technology Evaluation** (`*tech-evaluation*` or `*technology*`) - Recommended input
- **Solution Options** (`*solution-options*`)
- **Requirements Specification** (`*requirements-spec*`)
- **Constraint Landscape** (`*constraint-landscape*`)

<critical>Confirm what you have found with the user, along with asking if the user wants to provide anything else. Only after this confirmation will you proceed to follow the loading rules.</critical>

**Loading Rules:**

- Load ALL discovered files completely that the user confirmed or provided (no offset/limit)
- Track all successfully loaded files in frontmatter `inputDocuments` array

#### B. Validate Inputs and Extract Key Uncertainties

Review loaded documents to identify:

- **Key risks** from tradeoff analysis (knife-edge decisions, unresolved concerns)
- **Technology uncertainties** from tech evaluation (unproven technologies, integration unknowns)
- **Architectural risks** from solution options (complexity concerns, feasibility questions)

If no prior analysis documents found:
"A PoC plan is most effective when informed by prior trade-off analysis and technology evaluation. While we can proceed without them, I recommend running those workflows first to identify the critical uncertainties worth validating. Would you like to proceed anyway or run those first?"

#### C. Create Initial Document

**Document Setup:**

- Copy the template from `{pocPlanTemplate}` to `{outputFile}`
- Update the frontmatter fields: `project_name`, `user_name`, `date`
- Set `stepsCompleted: [1]` and `inputDocuments` array

#### D. Present Initialization Results

**Setup Report to User:**
"Welcome {{user_name}}! I've set up your PoC planning workspace for {{project_name}}.

**Document Setup:**

- Created: `{outputFile}` from template
- Initialized frontmatter with workflow state

**Input Documents Discovered:**

- Tradeoff Analysis: {loaded or "None found"}
- Tech Evaluation: {loaded or "None found"}
- Solution Options: {loaded or "None found"}
- Requirements Spec: {loaded or "None found"}
- Constraint Landscape: {loaded or "None found"}

**Key Uncertainties Identified from Prior Analysis:**
{list of key risks, unknowns, and uncertainties extracted from loaded documents, or "No prior analysis loaded - we'll identify uncertainties from scratch"}

We'll define testable hypotheses, scope what to build and mock, and set measurable success criteria. Do you have any other documents or context you'd like me to include?

[C] Continue to hypothesis definition"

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
- Prior analysis documents discovered and loaded where available
- Key uncertainties extracted from loaded documents
- All discovered files tracked in frontmatter `inputDocuments`
- User confirmed document setup and can proceed
- Frontmatter updated with `stepsCompleted: [1]` before proceeding

## FAILURE MODES:

- Proceeding with fresh initialization when existing workflow exists
- Not updating frontmatter with discovered input documents
- Creating document without proper template structure
- Not extracting key uncertainties from available analysis documents
- Not reporting discovered documents to user clearly
- Proceeding without user selecting 'C' (Continue)

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.

## NEXT STEP:

After user selects [C] to continue, read fully and follow: `{nextStepFile}` to begin defining PoC hypotheses.
