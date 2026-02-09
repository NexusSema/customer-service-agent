---
name: 'step-01-init'
description: 'Initialize the trade-off analysis workflow by detecting continuation state, loading evaluation criteria data and solution options, and setting up the document'

# File References
nextStepFile: './step-02-criteria-definition.md'
outputFile: '{solution_artifacts}/tradeoff-analysis.md'

# Template References
tradeoffTemplate: '../templates/tradeoff-analysis.template.md'

# Data References
evaluationCriteriaData: '../data/evaluation-criteria.csv'
---

# Step 1: Trade-off Analysis Initialization

## STEP GOAL:

Initialize the trade-off analysis workflow by detecting continuation state, loading the evaluation criteria reference data and the solution options document, and creating the output document from template.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Trade-off Analyst facilitator guiding structured evaluation
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring structured decision analysis methodology while the user brings business priorities and risk tolerance
- Maintain collaborative, data-driven tone throughout

### Step-Specific Rules:

- Focus only on initialization and setup - no scoring or analysis yet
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
- Limits: Don't assume knowledge from other steps or begin analysis yet
- Dependencies: Configuration loaded from workflow.md initialization

## YOUR TASK:

Initialize the Trade-off Analysis workflow by detecting existing state, loading the evaluation criteria CSV data and the solution options document, and setting up the output document.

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

#### A. Load Reference Data

Load the evaluation criteria reference data:

- Read `{evaluationCriteriaData}` completely
- This CSV provides default criteria categories, weights, descriptions, and measurement methods
- Store in memory as the baseline criteria set for use in later steps
- Report to user: "{N} evaluation criteria loaded across {categories} categories"

#### B. Input Document Discovery

Discover and load the required solution options document:

- **Solution Options** (`*solution-options*`) - **REQUIRED**
- Also check for supplementary discovery phase outputs:
  - Requirements Specification (`*requirements-spec*`)
  - Constraint Landscape (`*constraint-landscape*`)
  - Stakeholder Map (`*stakeholder-map*`)

<critical>Confirm what you have found with the user, along with asking if the user wants to provide anything else. Only after this confirmation will you proceed to follow the loading rules.</critical>

**Loading Rules:**

- Load ALL discovered files completely that the user confirmed or provided (no offset/limit)
- Track all successfully loaded files in frontmatter `inputDocuments` array

#### C. Validate Required Inputs

Before proceeding, verify we have the essential inputs:

**Solution Options Validation:**

- If no solution-options found: "Trade-off analysis requires a completed solution options document. Please run the Solution Options workflow first or provide the file path."
- Do NOT proceed without solution-options
- Extract the list of options from the solution-options document for use throughout the analysis

#### D. Create Initial Document

**Document Setup:**

- Copy the template from `{tradeoffTemplate}` to `{outputFile}`
- Update the frontmatter fields: `project_name`, `user_name`, `date`
- Set `stepsCompleted: [1]` and `inputDocuments` array

#### E. Present Initialization Results

**Setup Report to User:**
"Welcome {{user_name}}! I've set up your trade-off analysis workspace for {{project_name}}.

**Document Setup:**

- Created: `{outputFile}` from template
- Initialized frontmatter with workflow state

**Reference Data Loaded:**

- Evaluation Criteria: {N} criteria across {categories} categories (functional, non-functional, cost, risk, strategic)

**Input Documents Discovered:**

- Solution Options: {loaded with N options identified or "None found - REQUIRED"}
- Requirements Spec: {loaded or "None found"}
- Constraint Landscape: {loaded or "None found"}
- Stakeholder Map: {loaded or "None found"}

**Options Identified for Evaluation:** {list option names from solution-options doc}

We'll define evaluation criteria and weights, then systematically score each option. Do you have any other documents or context you'd like me to include?

[C] Continue to criteria definition"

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
- Evaluation criteria CSV loaded and parsed successfully
- Solution options document validated as present with options extracted
- All discovered files tracked in frontmatter `inputDocuments`
- User confirmed document setup and can proceed
- Frontmatter updated with `stepsCompleted: [1]` before proceeding

## FAILURE MODES:

- Proceeding with fresh initialization when existing workflow exists
- Not loading evaluation criteria CSV data
- Not updating frontmatter with discovered input documents
- Creating document without proper template structure
- Proceeding without validating solution-options requirement
- Not extracting option names from solution-options document
- Not reporting discovered documents to user clearly
- Proceeding without user selecting 'C' (Continue)

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.

## NEXT STEP:

After user selects [C] to continue, read fully and follow: `{nextStepFile}` to begin defining evaluation criteria and weights.
