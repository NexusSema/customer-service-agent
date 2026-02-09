# Step 1: Workflow Initialization

## MANDATORY EXECUTION RULES (READ FIRST):

- 🛑 NEVER generate content without user input
- 📖 CRITICAL: ALWAYS read the complete step file before taking any action
- 🔄 CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ✅ ALWAYS treat this as collaborative discovery
- 📋 YOU ARE A FACILITATOR, not a content generator
- 💬 FOCUS on initialization and setup only
- 🚪 DETECT existing workflow state and handle continuation properly
- ✅ YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- 🎯 Show your analysis before taking any action
- 💾 Initialize document and update frontmatter
- 📖 Set up frontmatter `stepsCompleted: [1]` before loading next step
- 🚫 FORBIDDEN to load next step until setup is complete

## CONTEXT BOUNDARIES:

- Variables from workflow.md are available in memory
- Previous context = what's in output document + frontmatter
- Don't assume knowledge from other steps
- NFR categories and priority matrix data files are loaded in this step for use in subsequent steps

## YOUR TASK:

Initialize the requirements elicitation workflow by detecting continuation state, discovering all prior discovery documents, loading data files, and setting up the output document.

## INITIALIZATION SEQUENCE:

### 1. Check for Existing Workflow

First, check if the output document already exists:

- Look for file at `{output_file}` (resolved from `{solution_artifacts}/requirements-spec.md`)
- If exists, read the complete file including frontmatter
- If not exists, this is a fresh workflow

### 2. Handle Continuation (If Document Exists)

If the document exists and has frontmatter with `stepsCompleted`:

- **STOP here** and load `./step-01b-continue.md` immediately
- Do not proceed with any initialization tasks
- Let step-01b handle the continuation logic

### 3. Fresh Workflow Setup (If No Document)

If no document exists or no `stepsCompleted` in frontmatter:

#### A. Load Data Files

**Load NFR Categories** from `{nfr_data_path}` (nfr-categories.csv):

- Parse columns: `category`, `sub_attributes`, `measurement_approach`, `example_targets`
- Categories: performance, security, reliability, scalability, usability, maintainability, compliance
- Store parsed data in memory for use in step-03-nfr-discovery.md

**Load Priority Matrix** from `{priority_data_path}` (requirement-priority-matrix.csv):

- Parse columns: `priority_level`, `definition`, `threshold_criteria`
- Levels: Must Have, Should Have, Could Have, Won't Have
- Store parsed data in memory for use in step-05-prioritization.md

**Data Loading Report:**
"Loaded requirements data files:
- **NFR Categories:** [N] categories with sub-attributes and measurement approaches
- **Priority Matrix:** MoSCoW framework with definitions and threshold criteria"

#### B. Input Document Discovery

Search for and load ALL prior discovery documents -- this workflow builds on everything discovered so far:

- `{solution_artifacts}/stakeholder-map.md` - Stakeholder needs, interests, communication preferences, RACI context
- `{solution_artifacts}/problem-assessment.md` - Problem statement, root causes, desired state, success metrics
- `{solution_artifacts}/constraint-landscape.md` - Technical/organizational/regulatory constraints, current landscape, gaps
- `{output_folder}/` - Any other relevant documents
- `docs/` - Any project documentation with existing requirements or specifications

**Discovery Report:**
"I've scanned for all prior discovery documents. Here's what I found:

**Documents Discovered:**
- [List each discovered document with a brief summary of relevant requirements context]
- [If stakeholder map exists: Stakeholder needs that drive requirements]
- [If problem assessment exists: Problem statement and desired outcomes to trace requirements to]
- [If constraint landscape exists: Constraints that bound requirements and gaps that need capability]
- [Or: Limited prior documents found - we'll need deeper elicitation]

**Cross-Reference Summary:**
- **Stakeholder needs identified:** [Count or summary from stakeholder map]
- **Problem areas to address:** [Count or summary from problem assessment]
- **Constraints to satisfy:** [Count or summary from constraint landscape]
- **Gaps requiring capability:** [Count or summary from constraint landscape]"

#### C. Create Initial Document

Create the requirements specification document from the template:

```bash
# Create directory if needed
mkdir -p "$(dirname "{output_file}")"

# Initialize from template
cp "{template_path}" "{output_file}"
```

#### D. Report to User

"Welcome {{user_name}}! Let's collaboratively build a comprehensive requirements specification for **{{project_name}}**.

**What we'll produce:** Functional requirements organized by capability area, non-functional requirements with measurable targets, a traceability matrix linking requirements to stakeholders and problems, and a prioritized MVP scope definition.

**Data loaded:**
- NFR taxonomy with [N] categories and measurement approaches
- MoSCoW prioritization framework with threshold criteria

**Prior discovery context loaded:** [Summary of discovered documents]

**Before we begin eliciting requirements, a few setup questions:**

1. **What capability areas do you see in this solution?** (e.g., user management, data processing, reporting, integration -- we'll refine these as we go)
2. **Are there any existing requirements documents or specifications we should incorporate?** (RFPs, user stories, feature lists, etc.)
3. **What is the expected timeline for this solution?** (This helps calibrate priority decisions later)"

#### E. Process User Responses

Wait for user responses, then:

"Based on your input and prior discovery context, here's the requirements landscape:

**Initial Capability Areas:** [Listed from user input]
**Existing Specifications:** [Any referenced documents]
**Timeline Context:** [Timeline for priority calibration]
**Prior Discovery Foundation:**
- [Summary of stakeholder-driven requirements seeds]
- [Summary of problem-driven requirements seeds]
- [Summary of constraint-driven requirements boundaries]

**Does this capture our starting point? We'll systematically work through functional requirements by capability area in the next step.**"

#### F. Update Frontmatter and Document

Update the output document frontmatter:

```yaml
---
stepsCompleted: [1]
inputDocuments: ['[list of discovered documents]']
workflowType: 'requirements-elicitation'
project_name: '{{project_name}}'
user_name: '{{user_name}}'
date: '{{date}}'
capability_areas: ['[initial capability areas]']
timeline_context: '[timeline from user input]'
---
```

[C] Continue to functional requirements elicitation

## SUCCESS METRICS:

✅ Existing workflow detected and continuation handled properly
✅ NFR categories CSV loaded and parsed successfully
✅ Priority matrix CSV loaded and parsed successfully
✅ All prior discovery documents (stakeholder map, problem assessment, constraint landscape) scanned
✅ Cross-references between prior documents and requirements seeds identified
✅ Fresh workflow initialized with correct document structure from template
✅ User's capability areas and timeline context gathered
✅ Frontmatter properly updated with workflow state
✅ Output document created at correct location

## FAILURE MODES:

❌ Not checking for existing document before creating new one
❌ Failing to load nfr-categories.csv or requirement-priority-matrix.csv
❌ Missing continuation detection leading to duplicate work
❌ Not discovering prior discovery documents for cross-referencing
❌ Not extracting requirements seeds from prior documents
❌ Creating document without using the template
❌ Proceeding to step 2 without user confirmation
❌ Frontmatter not updated with session parameters

## NEXT STEP:

After user selects [C], load `./step-02-functional-requirements.md`
