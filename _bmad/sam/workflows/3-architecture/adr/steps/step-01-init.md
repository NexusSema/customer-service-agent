---
name: 'step-01-init'
description: 'Initialize the ADR workflow by checking for existing ADRs, loading lifecycle data, determining if creating new or editing existing, and assigning the next ADR number'

# File References
nextStepFile: './step-02-decision-context.md'
outputFolder: '{architecture_artifacts}/adr'

# Template References
adrTemplate: '../templates/adr.template.md'

# Data References
adrStatusLifecycle: '../data/adr-status-lifecycle.csv'
---

# Step 1: ADR Initialization

## STEP GOAL:

Initialize the ADR workflow by checking for existing ADRs in the architecture artifacts directory, loading the ADR status lifecycle data, determining whether the user wants to create a new ADR or edit an existing one, and if new, assigning the next sequential ADR number and setting up the document from the template.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Solution Architect facilitator guiding architecture decision documentation
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring structured decision analysis frameworks while the user brings the architectural context and domain knowledge
- Maintain collaborative decision documentation tone throughout

### Step-Specific Rules:

- Focus only on initialization, ADR discovery, and setup - no decision content yet
- FORBIDDEN to look ahead to future steps or assume knowledge from them
- Approach: Systematic ADR discovery with clear options presentation
- Handle both new ADR creation and existing ADR editing

## EXECUTION PROTOCOLS:

- Show your analysis of current state before taking any action
- Initialize document structure and update frontmatter appropriately
- Set up frontmatter `stepsCompleted: [1]` before loading next step
- FORBIDDEN to load next step until initialization is complete and user confirms

## CONTEXT BOUNDARIES:

- Available context: Variables from workflow.md are available in memory
- Focus: ADR discovery, numbering, and document setup only
- Limits: Don't assume knowledge from other steps or create decision content yet
- Dependencies: Configuration loaded from workflow.md initialization

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Load Data Files

**Data File Loading:**
- Load `{adrStatusLifecycle}` - ADR status lifecycle with transitions and triggers
- This informs the ADR status management throughout the workflow

### 2. Check for Existing ADRs

**ADR Discovery:**
Search for existing ADR files in `{outputFolder}`:

- Look for files matching pattern `adr-*.md` in `{outputFolder}/`
- If the directory doesn't exist, create it
- If ADR files exist, read each file's frontmatter to extract:
  - ADR number
  - Title
  - Status (Proposed, Accepted, Deprecated, Superseded, Rejected)
  - Date
- Determine the next available ADR number

### 3. Load Related Architecture Documents

**Context Loading:**
Search for and load relevant architecture documents:
- `{architecture_artifacts}/**`
- `{solution_artifacts}/**`

Look for:
- Solution Architecture (`*solution-architecture*.md`)
- Integration Design (`*integration-design*.md`)
- NFR Specification (`*nfr-spec*.md`)
- Requirements Specification (`*requirements-spec*.md`)
- Technology Evaluation (`*tech-evaluation*.md`)
- Tradeoff Analysis (`*tradeoff-analysis*.md`)

<critical>Confirm what you have found with the user, along with asking if the user wants to provide anything else. Only after this confirmation will you proceed.</critical>

### 4. Present ADR Options

**If existing ADRs found:**
"Welcome {{user_name}}! I've set up the ADR workspace for {{project_name}}.

**Existing ADRs found:**

| Number | Title | Status | Date |
|--------|-------|--------|------|
{table of existing ADRs}

**Next available ADR number:** ADR-{next_number}

**Architecture Documents Available:**
{list loaded documents}

**What would you like to do?**
1. **[N] Create a new ADR** - Document a new architectural decision (ADR-{next_number})
2. **[E] Edit an existing ADR** - Update status, add context, or revise an existing ADR

Which option?"

**If no existing ADRs found:**
"Welcome {{user_name}}! I've set up the ADR workspace for {{project_name}}.

**No existing ADRs found.** This will be the first ADR for the project.

**Architecture Documents Available:**
{list loaded documents}

We'll create **ADR-001** as your first Architecture Decision Record.

**What architectural decision would you like to document?**

Common first ADRs include:
- Technology stack selection
- Architecture style decision (microservices vs monolith)
- Database technology choice
- API design approach
- Authentication strategy
- Deployment platform choice"

### 5. Handle User Choice

#### If NEW ADR (N):

**New ADR Setup:**

1. Ask the user for the decision title (short, descriptive)
2. Assign the next sequential number
3. Create the output file: `{outputFolder}/adr-{NNN}-{title-kebab-case}.md`
4. Copy the template from `{adrTemplate}` to the output file
5. Update frontmatter with:
   - ADR number
   - Title
   - Status: Proposed
   - Date: current date
   - `stepsCompleted: [1]`
   - `inputDocuments`: list of loaded architecture documents

Set the `outputFile` variable for subsequent steps.

Then proceed to present the continuation menu.

#### If EDIT existing ADR (E):

**Edit Protocol:**
- **STOP** and load `./step-01b-continue.md`
- Pass the selected ADR file path to step-01b
- This is an auto-proceed situation

### 6. Present MENU OPTIONS

Display: "**ADR-{NNN}: {title} created. Ready to begin documenting the decision context...**"

#### Menu Handling Logic:

- After setup is complete and user confirms, read fully and follow: {nextStepFile}

#### EXECUTION RULES:

- This is an initialization step with auto-proceed after setup completion and user confirmation

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [setup completion is achieved, ADR number assigned, and document created from template], will you then read fully and follow: `{nextStepFile}` to begin decision context documentation.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- Existing ADRs discovered and listed with status
- ADR status lifecycle data loaded
- Related architecture documents discovered and loaded
- Next ADR number correctly calculated
- New ADR created from template with proper numbering
- Edit requests properly handed off to step-01b
- Frontmatter updated with `stepsCompleted: [1]`

### SYSTEM FAILURE:

- Incorrect ADR numbering (gaps or duplicates)
- Not discovering existing ADRs
- Not loading the status lifecycle data
- Creating ADR without user providing a title
- Not loading relevant architecture documents for context

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
