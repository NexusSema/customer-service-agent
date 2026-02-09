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
- Constraint categories CSV is loaded in this step for use in subsequent steps

## YOUR TASK:

Initialize the constraint & landscape workflow by detecting continuation state, discovering prior inputs, loading the constraint categories data, and setting up the output document.

## INITIALIZATION SEQUENCE:

### 1. Check for Existing Workflow

First, check if the output document already exists:

- Look for file at `{output_file}` (resolved from `{solution_artifacts}/constraint-landscape.md`)
- If exists, read the complete file including frontmatter
- If not exists, this is a fresh workflow

### 2. Handle Continuation (If Document Exists)

If the document exists and has frontmatter with `stepsCompleted`:

- **STOP here** and load `./step-01b-continue.md` immediately
- Do not proceed with any initialization tasks
- Let step-01b handle the continuation logic

### 3. Fresh Workflow Setup (If No Document)

If no document exists or no `stepsCompleted` in frontmatter:

#### A. Load Constraint Categories Data

Load and parse `{data_path}` (constraint-categories.csv):

- Parse columns: `category`, `sub_categories`, `typical_signals`, `discovery_questions`
- Store parsed data in memory for use in step-02-constraint-discovery.md
- Categories: technical, organizational, regulatory, operational, financial

**Data Loading Report:**
"Loaded constraint categories taxonomy with [N] categories:
- **Technical:** [sub_categories summary]
- **Organizational:** [sub_categories summary]
- **Regulatory:** [sub_categories summary]
- **Operational:** [sub_categories summary]
- **Financial:** [sub_categories summary]"

#### B. Input Document Discovery

Search for and load any existing discovery documents that provide context:

- `{solution_artifacts}/stakeholder-map.md` - Stakeholder context, organizational structure, political dynamics
- `{solution_artifacts}/problem-assessment.md` - Problem context, current systems, desired capabilities
- `{output_folder}/` - Any other relevant documents
- `docs/` - Any project documentation referencing infrastructure, systems, or constraints

**Discovery Report:**
"I've scanned for existing context documents. Here's what I found:

**Documents Discovered:**
- [List each discovered document with a brief summary of relevant constraint/landscape context]
- [If stakeholder map exists: Organizational structure and key technical stakeholders]
- [If problem assessment exists: Current systems mentioned, gap areas identified]
- [Or: No prior discovery documents found - we'll build from scratch]"

#### C. Create Initial Document

Create the constraint landscape document from the template:

```bash
# Create directory if needed
mkdir -p "$(dirname "{output_file}")"

# Initialize from template
cp "{template_path}" "{output_file}"
```

#### D. Report to User

"Welcome {{user_name}}! Let's collaboratively map the constraint landscape for **{{project_name}}**.

**What we'll produce:** A comprehensive constraint registry (technical, organizational, regulatory, operational, financial), a current technology landscape map with an as-is context diagram, and a gap analysis identifying where current capabilities fall short.

**Data loaded:** Constraint categories taxonomy with structured discovery questions across 5 categories.
**Context loaded:** [Summary of discovered documents and relevant context]

**Before we begin systematic constraint discovery, a few setup questions:**

1. **What is the primary technology environment?** (Cloud provider, on-premises, hybrid? Major platforms or stacks?)
2. **Are there known hard constraints already?** (Regulatory mandates, immovable deadlines, budget caps, mandated technologies?)
3. **How would you describe the organization's technology maturity?** (Startup agility, enterprise governance, somewhere between?)"

#### E. Process User Responses

Wait for user responses, then:

"Based on your input, here's my initial understanding of the landscape:

**Technology Environment:** [Summarized environment]
**Known Hard Constraints:** [Listed constraints]
**Organizational Maturity:** [Assessment]
**Prior Discovery Context:** [Cross-references from stakeholder map and problem assessment]

**Does this capture the starting context? We'll systematically work through each constraint category in the next step.**"

#### F. Update Frontmatter and Document

Update the output document frontmatter:

```yaml
---
stepsCompleted: [1]
inputDocuments: ['[list of discovered documents]']
workflowType: 'constraint-landscape'
project_name: '{{project_name}}'
user_name: '{{user_name}}'
date: '{{date}}'
tech_environment: '[technology environment from user input]'
known_hard_constraints: ['[listed constraints]']
---
```

[C] Continue to constraint discovery

## SUCCESS METRICS:

✅ Existing workflow detected and continuation handled properly
✅ Constraint categories CSV loaded and parsed successfully
✅ Stakeholder map and problem assessment scanned for context
✅ Fresh workflow initialized with correct document structure from template
✅ User's technology environment and known constraints gathered
✅ Frontmatter properly updated with workflow state
✅ Output document created at correct location

## FAILURE MODES:

❌ Not checking for existing document before creating new one
❌ Failing to load constraint-categories.csv data file
❌ Missing continuation detection leading to duplicate work
❌ Not discovering prior discovery documents for cross-referencing
❌ Creating document without using the template
❌ Proceeding to step 2 without user confirmation
❌ Frontmatter not updated with session parameters

## NEXT STEP:

After user selects [C], load `./step-02-constraint-discovery.md`
