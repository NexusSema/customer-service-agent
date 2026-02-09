# Step 1: Workflow Initialization

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative creation
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on initialization and setup only
- DETECT existing workflow state and handle continuation properly
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Initialize document and update frontmatter
- Set up frontmatter `stepsCompleted: [1]` before loading next step
- FORBIDDEN to load next step until setup is complete

## CONTEXT BOUNDARIES:

- Variables from workflow.md are available in memory
- Previous context = what's in output document + frontmatter
- Don't assume knowledge from other steps
- Audience persona types CSV is loaded in this step

## YOUR TASK:

Initialize the stakeholder presentation workflow by detecting continuation state, loading audience persona types, stakeholder map, and all solution artifacts, and setting up the output document.

## INITIALIZATION SEQUENCE:

### 1. Check for Existing Workflow

First, check if the output document already exists:

- Look for file at `{output_file}` (resolved from `{presentation_artifacts}/stakeholder-presentation.md`)
- If exists, read the complete file including frontmatter
- If not exists, this is a fresh workflow

### 2. Handle Continuation (If Document Exists)

If the document exists and has frontmatter with `stepsCompleted`:

- **STOP here** and load `./step-01b-continue.md` immediately
- Do not proceed with any initialization tasks
- Let step-01b handle the continuation logic

### 3. Fresh Workflow Setup (If No Document)

If no document exists or no `stepsCompleted` in frontmatter:

#### A. Load Audience Persona Types

Load and parse `{data_path}` (audience-persona-types.csv):

- Parse columns: `persona_type`, `description`, `primary_concerns`, `knowledge_level`, `preferred_depth`, `communication_style`, `decision_criteria`
- Store parsed data in memory for audience analysis in step 2

**Data Loading Report:**
"Loaded audience persona types with [N] personas:
- [List each persona type with a brief description]"

#### B. Load Stakeholder Map

Load the stakeholder map as the primary audience source:

- `{solution_artifacts}/stakeholder-map.md` - Stakeholder registry, power/interest grid, communication plan

#### C. Discover ALL Solution Artifacts

Load all solution artifacts that will inform the presentation:

- All discovery, ideation, architecture, and validation artifacts
- Any existing presentation artifacts (solution proposal, technical deep-dive)

**Discovery Report:**
"I've loaded the audience persona types and scanned for all solution artifacts:
- **Stakeholder Map:** [Found/Not found]
- **Solution artifacts:** [N] found
- **Existing presentations:** [List any existing presentation artifacts]"

#### D. Create Initial Document

```bash
mkdir -p "$(dirname "{output_file}")"
cp "{template_path}" "{output_file}"
```

#### E. Report to User

"Welcome {{user_name}}! Let's design a stakeholder presentation for **{{project_name}}**.

**What we'll produce:** A stakeholder presentation document with audience analysis, tailored messaging per audience type, visual strategy with appropriate diagram simplification, and a complete narrative arc with opening hook, evidence, and call to action.

**Data loaded:** [N] audience persona types for analysis framework
**Stakeholder map:** [Status -- found or needs to be built]
**Solution artifacts:** [N] artifacts for content extraction

**Before we begin designing the presentation:**

1. **What is the specific presentation occasion?** (Architecture review board, project kickoff, budget approval, quarterly update?)
2. **Who will be in the room?** (Specific names/roles, or describe the audience mix)
3. **How much time do you have?** (15 min, 30 min, 60 min?)
4. **What is the single most important outcome?** (Decision, approval, awareness, alignment?)"

#### F. Process User Responses

Wait for user responses, then confirm understanding.

#### G. Update Frontmatter and Document

```yaml
---
stepsCompleted: [1]
inputDocuments: ['[list of discovered artifacts]']
workflowType: 'stakeholder-presentation'
project_name: '{{project_name}}'
user_name: '{{user_name}}'
date: '{{date}}'
presentation_occasion: '[occasion]'
audience_description: '[who will attend]'
time_allocated: '[duration]'
desired_outcome: '[primary outcome]'
---
```

[C] Continue to audience analysis

## SUCCESS METRICS:

- Existing workflow detected and continuation handled properly
- Audience persona types CSV loaded and parsed
- Stakeholder map loaded for audience cross-referencing
- ALL solution artifacts discovered and loaded
- Presentation occasion and audience context gathered
- Desired outcome clearly understood
- Fresh workflow initialized with correct document structure

## FAILURE MODES:

- Not loading audience-persona-types.csv
- Not loading stakeholder map for audience analysis
- Not understanding the specific presentation occasion
- Missing continuation detection
- Not identifying the desired outcome
- Proceeding to step 2 without user confirmation

## NEXT STEP:

After user selects [C], load `./step-02-audience-analysis.md`
