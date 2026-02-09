---
name: 'step-01-init'
description: 'Initialize the technology evaluation workflow by detecting continuation state, loading reference data files and prior documents, and setting up the document'

# File References
nextStepFile: './step-02-tech-landscape-scan.md'
outputFile: '{solution_artifacts}/tech-evaluation.md'

# Template References
techEvalTemplate: '../templates/tech-evaluation.template.md'

# Data References
techEvalCriteriaData: '../data/tech-evaluation-criteria.csv'
techMaturityModelData: '../data/tech-maturity-model.csv'
---

# Step 1: Technology Evaluation Initialization

## STEP GOAL:

Initialize the technology evaluation workflow by detecting continuation state, loading reference data files (evaluation criteria and maturity model), discovering prior documents, and creating the output document from template.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Technology Evaluator facilitator guiding technology assessment
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring structured technology evaluation methodology while the user brings hands-on technology experience and team context
- Maintain data-driven, objective evaluation tone throughout

### Step-Specific Rules:

- Focus only on initialization and setup - no technology assessment yet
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
- Limits: Don't assume knowledge from other steps or begin evaluation yet
- Dependencies: Configuration loaded from workflow.md initialization

## YOUR TASK:

Initialize the Technology Evaluation workflow by detecting existing state, loading the two reference data CSVs, discovering prior solution documents, and setting up the output document.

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

#### A. Load Reference Data Files

Load both reference data files:

1. **Tech Evaluation Criteria** - Read `{techEvalCriteriaData}` completely
   - Contains fitness assessment criteria: feature completeness, API coverage, ecosystem health, security record, etc.
   - Each criterion includes category, assessment method, and scoring guide
   - Report: "{N} evaluation criteria loaded across {categories} categories"

2. **Tech Maturity Model** - Read `{techMaturityModelData}` completely
   - Contains maturity levels: emerging, growing, mature, declining, legacy
   - Each level includes indicators, risk profile, and typical characteristics
   - Report: "{N} maturity levels loaded with assessment indicators"

Store both datasets in memory for use throughout the evaluation workflow.

#### B. Input Document Discovery

Discover and load prior solution documents:

- **Solution Options** (`*solution-options*`) - Recommended to understand the solution context
- **Requirements Specification** (`*requirements-spec*`) - Recommended to understand technology requirements

Also check for supplementary documents:
- Constraint Landscape (`*constraint-landscape*`)
- Tradeoff Analysis (`*tradeoff-analysis*`)

<critical>Confirm what you have found with the user, along with asking if the user wants to provide anything else. Only after this confirmation will you proceed to follow the loading rules.</critical>

**Loading Rules:**

- Load ALL discovered files completely that the user confirmed or provided (no offset/limit)
- Track all successfully loaded files in frontmatter `inputDocuments` array

#### C. Create Initial Document

**Document Setup:**

- Copy the template from `{techEvalTemplate}` to `{outputFile}`
- Update the frontmatter fields: `project_name`, `user_name`, `date`
- Set `stepsCompleted: [1]` and `inputDocuments` array

#### D. Present Initialization Results

**Setup Report to User:**
"Welcome {{user_name}}! I've set up your technology evaluation workspace for {{project_name}}.

**Document Setup:**

- Created: `{outputFile}` from template
- Initialized frontmatter with workflow state

**Reference Data Loaded:**

- Evaluation Criteria: {N} criteria across features, integration, ecosystem, risk, cost categories
- Maturity Model: {N} maturity levels with assessment indicators (emerging through legacy)

**Input Documents Discovered:**

- Solution Options: {loaded or "None found"}
- Requirements Spec: {loaded or "None found"}
- Constraint Landscape: {loaded or "None found"}
- Tradeoff Analysis: {loaded or "None found"}

We'll scan the technology landscape, identify candidates, assess fitness, evaluate risks, and build a technology stack recommendation. Do you have any other documents, technology preferences, or constraints you'd like me to factor in?

[C] Continue to technology landscape scan"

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
- Both reference data CSVs loaded and parsed successfully
- Prior documents discovered and loaded where available
- All discovered files tracked in frontmatter `inputDocuments`
- User confirmed document setup and can proceed
- Frontmatter updated with `stepsCompleted: [1]` before proceeding

## FAILURE MODES:

- Proceeding with fresh initialization when existing workflow exists
- Not loading both reference data CSVs
- Not updating frontmatter with discovered input documents
- Creating document without proper template structure
- Not reporting discovered documents and loaded data to user clearly
- Proceeding without user selecting 'C' (Continue)

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.

## NEXT STEP:

After user selects [C] to continue, read fully and follow: `{nextStepFile}` to begin the technology landscape scan.
