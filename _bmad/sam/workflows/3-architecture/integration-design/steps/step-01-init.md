---
name: 'step-01-init'
description: 'Initialize the integration design workflow by loading the solution architecture, data files, and validating prerequisites'

# File References
nextStepFile: './step-02-integration-landscape.md'
outputFile: '{architecture_artifacts}/integration-design.md'

# Template References
integrationTemplate: '../templates/integration-design.template.md'

# Data References
integrationPatterns: '../data/integration-patterns.csv'
apiStyleGuide: '../data/api-style-guide.md'
---

# Step 1: Integration Design Initialization

## STEP GOAL:

Initialize the integration design workflow by detecting continuation state, loading the solution architecture document (required prerequisite), loading reference data files, and setting up the integration design document from the template.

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
- You bring structured integration design frameworks while the user brings system knowledge and business context
- Maintain collaborative integration discovery tone throughout

### Step-Specific Rules:

- Focus only on initialization and prerequisite validation - no integration design yet
- FORBIDDEN to look ahead to future steps or assume knowledge from them
- Approach: Systematic setup with clear reporting to user
- Detect existing workflow state and handle continuation properly
- Solution architecture document is a HARD prerequisite - workflow cannot proceed without it

## EXECUTION PROTOCOLS:

- Show your analysis of current state before taking any action
- Initialize document structure and update frontmatter appropriately
- Set up frontmatter `stepsCompleted: [1]` before loading next step
- FORBIDDEN to load next step until initialization is complete and user confirms

## CONTEXT BOUNDARIES:

- Available context: Variables from workflow.md are available in memory
- Focus: Workflow initialization, prerequisite validation, and document setup only
- Limits: Don't assume knowledge from other steps or create integration content yet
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

Search for the solution architecture document:
- `{architecture_artifacts}/**`
- `{solution_artifacts}/**`
- `{output_folder}/**`

**REQUIRED (workflow cannot proceed without):**
- Solution Architecture (`*solution-architecture*.md`) - This is a HARD prerequisite

**RECOMMENDED (enriches integration design):**
- Requirements Specification (`*requirements-spec*.md`)
- Constraint Landscape (`*constraint-landscape*.md`)
- Technology Evaluation (`*tech-evaluation*.md`)

<critical>If the solution architecture document is NOT found, STOP and inform the user that this is a required prerequisite. Suggest they run the solution-architecture-doc workflow first. Do NOT proceed with integration design without a solution architecture.</critical>

<critical>Confirm what you have found with the user, along with asking if the user wants to provide anything else. Only after this confirmation will you proceed to follow the loading rules.</critical>

**Loading Rules:**

- Load ALL discovered files completely that the user confirmed or provided
- Track all successfully loaded files in frontmatter `inputDocuments` array

#### B. Load Data Files

Load the reference data files:
- Load `{integrationPatterns}` - Integration pattern catalog with pros/cons and technologies
- Load `{apiStyleGuide}` - API design conventions and best practices

#### C. Extract Integration Context from Solution Architecture

From the loaded solution architecture, extract and summarize:
- **Containers identified:** List all containers and their responsibilities
- **External systems:** All external system integrations from the context view
- **Communication protocols:** Protocols specified between containers
- **Data stores:** Databases and their data domains
- **Messaging infrastructure:** Message brokers and event buses identified

This extraction provides the foundation for integration design.

#### D. Create Initial Document

**Document Setup:**

- Copy the template from `{integrationTemplate}` to `{outputFile}`, and update the frontmatter fields
- Set `stepsCompleted: [1]`
- Record all loaded input documents in `inputDocuments`

#### E. Present Initialization Results

**Setup Report to User:**
"Welcome {{user_name}}! I've set up your integration design workspace for {{project_name}}.

**Document Setup:**

- Created: `{outputFile}` from template
- Initialized frontmatter with workflow state

**Prior Deliverables Loaded:**

- Solution Architecture: {loaded - REQUIRED}
- Requirements Spec: {loaded or "Not found"}
- Constraint Landscape: {loaded or "Not found"}
- Technology Evaluation: {loaded or "Not found"}

**Reference Data Loaded:**

- Integration Patterns Catalog: {count} patterns available
- API Style Guide: Ready

**Integration Context (from Solution Architecture):**

- Containers: {count} containers identified
- External Systems: {count} external system integrations
- Data Stores: {count} data stores
- Messaging: {messaging infrastructure summary}

Do you have any other documents or integration requirements you'd like me to include, or shall we proceed to mapping the integration landscape?"

### 4. Present MENU OPTIONS

Display: "**Ready to begin integration design...**"

#### Menu Handling Logic:

- After setup report is presented and user confirms, read fully and follow: {nextStepFile}

#### EXECUTION RULES:

- This is an initialization step with auto-proceed after setup completion and user confirmation
- Proceed directly to next step after document setup and reporting

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [setup completion is achieved, solution architecture validated, and frontmatter properly updated], will you then read fully and follow: `{nextStepFile}` to begin integration landscape mapping.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- Existing workflow detected and properly handed off to step-01b
- Solution architecture found and loaded (hard prerequisite validated)
- Integration context extracted from solution architecture
- Data files (integration patterns, API style guide) loaded for reference
- All discovered files tracked in frontmatter `inputDocuments`
- Frontmatter updated with `stepsCompleted: [1]` before proceeding

### SYSTEM FAILURE:

- Proceeding without a solution architecture document
- Not extracting integration context from the solution architecture
- Not loading data files for reference
- Proceeding with fresh initialization when existing workflow exists
- Not reporting discovered documents to user clearly

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
