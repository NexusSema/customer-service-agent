---
name: 'step-01-init'
description: 'Initialize the NFR specification workflow by loading data files, requirements spec for NFR seeds, and solution architecture'

# File References
nextStepFile: './step-02-performance.md'
outputFile: '{architecture_artifacts}/nfr-spec.md'

# Template References
nfrTemplate: '../templates/nfr-spec.template.md'

# Data References
nfrTaxonomy: '../data/nfr-taxonomy.csv'
qualityAttributeScenarios: '../data/quality-attribute-scenarios.md'
---

# Step 1: NFR Specification Initialization

## STEP GOAL:

Initialize the NFR specification workflow by detecting continuation state, loading the requirements specification (for existing NFR seeds), solution architecture document, and reference data files (NFR taxonomy and quality attribute scenarios), and setting up the NFR specification document from the template.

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
- You bring quality attribute expertise and structured NFR frameworks while the user brings operational expectations and business context
- Maintain collaborative NFR discovery tone throughout

### Step-Specific Rules:

- Focus only on initialization and prerequisite loading - no NFR definition yet
- FORBIDDEN to look ahead to future steps or assume knowledge from them
- Approach: Systematic setup with clear reporting to user
- Both requirements spec and solution architecture are recommended prerequisites

## EXECUTION PROTOCOLS:

- Show your analysis of current state before taking any action
- Initialize document structure and update frontmatter appropriately
- Set up frontmatter `stepsCompleted: [1]` before loading next step
- FORBIDDEN to load next step until initialization is complete and user confirms

## CONTEXT BOUNDARIES:

- Available context: Variables from workflow.md are available in memory
- Focus: Workflow initialization, prerequisite loading, and document setup only
- Limits: Don't assume knowledge from other steps or define NFRs yet
- Dependencies: Configuration loaded from workflow.md initialization

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Check for Existing Workflow State

**Workflow State Detection:**

- Look for file `{outputFile}`
- If exists, read the complete file including frontmatter
- If not exists, this is a fresh workflow

### 2. Handle Continuation (If Document Exists)

If the document exists and has frontmatter with `stepsCompleted`:

**Continuation Protocol:**

- **STOP immediately** and load `./step-01b-continue.md`
- Do not proceed with any initialization tasks
- This is an auto-proceed situation - no user choice needed

### 3. Fresh Workflow Setup (If No Document)

If no document exists or no `stepsCompleted` in frontmatter:

#### A. Prerequisite Loading

Search for prior deliverables:
- `{architecture_artifacts}/**`
- `{solution_artifacts}/**`
- `{output_folder}/**`

**STRONGLY RECOMMENDED:**
- Requirements Specification (`*requirements-spec*.md`) - Contains NFR seeds from elicitation
- Solution Architecture (`*solution-architecture*.md`) - Defines components to map NFRs to

**HELPFUL:**
- Constraint Landscape (`*constraint-landscape*.md`)
- Stakeholder Map (`*stakeholder-map*.md`)

<critical>If neither requirements spec nor solution architecture is found, warn the user that NFR specification is most effective when building on these documents. Allow the user to proceed but note the limitation.</critical>

<critical>Confirm what you have found with the user, along with asking if the user wants to provide anything else. Only after this confirmation will you proceed.</critical>

**Loading Rules:**

- Load ALL discovered files completely
- Track all successfully loaded files in frontmatter `inputDocuments` array

#### B. Load Data Files

Load the reference data files:
- Load `{nfrTaxonomy}` - Complete NFR category taxonomy with metrics and measurement approaches
- Load `{qualityAttributeScenarios}` - Quality attribute scenario format and examples

These files will guide the NFR specification process in subsequent steps.

#### C. Extract NFR Seeds

From the loaded documents, extract any existing NFR-related content:

**From requirements spec (if loaded):**
- Non-functional requirements mentioned in the requirements
- Performance expectations stated
- Security requirements identified
- Availability or reliability requirements mentioned
- Scalability expectations

**From solution architecture (if loaded):**
- Quality attributes listed in architecture overview
- Performance-relevant design decisions
- Security patterns chosen
- Infrastructure capabilities (scaling, redundancy)

**From constraint landscape (if loaded):**
- Technical constraints affecting quality attributes
- Compliance or regulatory requirements
- Budget constraints affecting infrastructure choices

Summarize these seeds for the user.

#### D. Create Initial Document

**Document Setup:**

- Copy the template from `{nfrTemplate}` to `{outputFile}`, and update the frontmatter fields
- Set `stepsCompleted: [1]`
- Record all loaded input documents in `inputDocuments`

#### E. Present Initialization Results

**Setup Report to User:**
"Welcome {{user_name}}! I've set up your NFR specification workspace for {{project_name}}.

**Document Setup:**

- Created: `{outputFile}` from template
- Initialized frontmatter with workflow state

**Prior Deliverables Loaded:**

- Requirements Spec: {loaded or "Not found - NFR seeds will need to be gathered from scratch"}
- Solution Architecture: {loaded or "Not found - will not be able to map NFRs to architecture components"}
- Constraint Landscape: {loaded or "Not found"}

**Reference Data Loaded:**

- NFR Taxonomy: {count} categories across performance, security, reliability, scalability, and more
- Quality Attribute Scenarios: Format guide and examples ready

**NFR Seeds Discovered:**
{Summarize any NFR-related content extracted from prior documents}

**Quality Attribute Priority Discussion:**
Before we dive into specific NFRs, let's establish the priority of quality attributes for {{project_name}}. Based on what I've seen:

{Suggest a priority ordering of quality attributes based on the loaded documents}

Do you agree with this prioritization, or would you adjust it? Also, are there any other documents or context you'd like to provide?"

### 4. Present MENU OPTIONS

Display: "**Ready to begin NFR specification...**"

#### Menu Handling Logic:

- After setup report is presented and user confirms, read fully and follow: {nextStepFile}

#### EXECUTION RULES:

- This is an initialization step with auto-proceed after setup completion and user confirmation

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [setup completion is achieved, data files loaded, and frontmatter properly updated], will you then read fully and follow: `{nextStepFile}` to begin performance requirements specification.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- Existing workflow detected and properly handed off to step-01b
- Requirements spec and solution architecture loaded if available
- Data files (NFR taxonomy, quality attribute scenarios) loaded
- NFR seeds extracted from prior documents
- Quality attribute priority discussion initiated with user
- All discovered files tracked in frontmatter `inputDocuments`
- Frontmatter updated with `stepsCompleted: [1]` before proceeding

### SYSTEM FAILURE:

- Not loading available prior deliverables
- Not loading data files for reference
- Not extracting NFR seeds from loaded documents
- Not initiating quality attribute priority discussion
- Proceeding without user confirmation

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
