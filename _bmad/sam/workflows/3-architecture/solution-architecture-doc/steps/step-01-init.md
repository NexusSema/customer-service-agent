---
name: 'step-01-init'
description: 'Initialize the solution architecture workflow by loading prior deliverables, validating prerequisites, and setting up the document'

# File References
nextStepFile: './step-02-context-view.md'
outputFile: '{architecture_artifacts}/solution-architecture.md'

# Template References
solutionArchTemplate: '../templates/solution-architecture.template.md'

# Data References
c4ModelGuidance: '../data/c4-model-guidance.md'
architectureViewpoints: '../data/architecture-viewpoints.csv'
---

# Step 1: Solution Architecture Initialization

## STEP GOAL:

Initialize the solution architecture workflow by detecting continuation state, loading all prior deliverables from discovery and ideation phases, validating that prerequisites are met, and setting up the architecture document from the template.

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
- You bring structured architecture thinking (C4 model, viewpoint-based design) while the user brings domain expertise and technology preferences
- Maintain collaborative architecture discovery tone throughout

### Step-Specific Rules:

- Focus only on initialization and prerequisite validation - no architecture design yet
- FORBIDDEN to look ahead to future steps or assume knowledge from them
- Approach: Systematic setup with clear reporting to user
- Detect existing workflow state and handle continuation properly
- Requirements specification is a HARD prerequisite - workflow cannot proceed without it

## EXECUTION PROTOCOLS:

- Show your analysis of current state before taking any action
- Initialize document structure and update frontmatter appropriately
- Set up frontmatter `stepsCompleted: [1]` before loading next step
- FORBIDDEN to load next step until initialization is complete and user confirms

## CONTEXT BOUNDARIES:

- Available context: Variables from workflow.md are available in memory
- Focus: Workflow initialization, prerequisite validation, and document setup only
- Limits: Don't assume knowledge from other steps or create architecture content yet
- Dependencies: Configuration loaded from workflow.md initialization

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

#### A. Prerequisite Validation

Load and validate prior deliverables using smart discovery. Documents can be in the following locations:
- `{solution_artifacts}/**`
- `{architecture_artifacts}/**`
- `{output_folder}/**`

Search for and attempt to load these prior deliverables:

**REQUIRED (workflow cannot proceed without):**
- Requirements Specification (`*requirements-spec*.md`) - This is a HARD prerequisite

**STRONGLY RECOMMENDED (architecture quality depends on these):**
- Solution Options (`*solution-options*.md`)
- Tradeoff Analysis (`*tradeoff-analysis*.md`)
- Technology Evaluation (`*tech-evaluation*.md`)
- Constraint Landscape (`*constraint-landscape*.md`)

Also search for:
- Problem Assessment (`*problem-assessment*.md`)
- Stakeholder Map (`*stakeholder-map*.md`)

<critical>If the requirements specification is NOT found, STOP and inform the user that this is a required prerequisite. Suggest they run the requirements-elicitation workflow first. Do NOT proceed with architecture design without a requirements spec.</critical>

<critical>Confirm what you have found with the user, along with asking if the user wants to provide anything else. Only after this confirmation will you proceed to follow the loading rules.</critical>

**Loading Rules:**

- Load ALL discovered files completely that the user confirmed or provided (no offset/limit)
- Track all successfully loaded files in frontmatter `inputDocuments` array
- Note which recommended documents are missing so the user is aware of potential gaps

#### B. Load Data Files

Load the reference data files that will guide the architecture design:
- Load `{c4ModelGuidance}` - C4 model reference for diagram creation
- Load `{architectureViewpoints}` - Architecture viewpoint taxonomy

These files will inform the subsequent steps but are NOT presented to the user in detail now.

#### C. Create Initial Document

**Document Setup:**

- Copy the template from `{solutionArchTemplate}` to `{outputFile}`, and update the frontmatter fields
- Set `stepsCompleted: [1]`
- Record all loaded input documents in `inputDocuments`

#### D. Present Initialization Results

**Setup Report to User:**
"Welcome {{user_name}}! I've set up your solution architecture workspace for {{project_name}}.

**Document Setup:**

- Created: `{outputFile}` from template
- Initialized frontmatter with workflow state

**Prior Deliverables Loaded:**

- Requirements Spec: {loaded or "NOT FOUND - REQUIRED"}
- Solution Options: {loaded or "Not found"}
- Tradeoff Analysis: {loaded or "Not found"}
- Technology Evaluation: {loaded or "Not found"}
- Constraint Landscape: {loaded or "Not found"}
- Other documents: {list any additional documents found}

**Reference Data Loaded:**

- C4 Model Guidance: Ready
- Architecture Viewpoints: Ready

**Key Inputs Summary:**
{Provide a brief summary of the key architectural drivers extracted from the loaded documents: primary requirements, selected technology direction, key constraints, and critical trade-offs}

Do you have any other documents you'd like me to include, or shall we proceed to designing the system context view?"

### 4. Present MENU OPTIONS

Display: "**Ready to begin architecture design...**"

#### Menu Handling Logic:

- After setup report is presented and user confirms, read fully and follow: {nextStepFile}

#### EXECUTION RULES:

- This is an initialization step with auto-proceed after setup completion and user confirmation
- Proceed directly to next step after document setup and reporting

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [setup completion is achieved, prerequisites validated, and frontmatter properly updated], will you then read fully and follow: `{nextStepFile}` to begin system context design.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- Existing workflow detected and properly handed off to step-01b
- Fresh workflow initialized with template and proper frontmatter
- Requirements specification found and loaded (hard prerequisite validated)
- All available prior deliverables discovered and loaded
- Data files (C4 guidance, viewpoints) loaded for reference
- Key architectural drivers summarized from loaded documents
- All discovered files tracked in frontmatter `inputDocuments`
- Menu presented and user input handled correctly
- Frontmatter updated with `stepsCompleted: [1]` before proceeding

### SYSTEM FAILURE:

- Proceeding without a requirements specification
- Proceeding with fresh initialization when existing workflow exists
- Not validating prerequisites before starting architecture design
- Not loading available prior deliverables from discovery and ideation phases
- Creating document without proper template structure
- Not reporting discovered documents to user clearly
- Proceeding without user confirmation

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
