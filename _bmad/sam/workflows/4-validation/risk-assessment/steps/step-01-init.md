# Step 1: Workflow Initialization

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative discovery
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
- Risk categories and impact matrix CSVs are loaded in this step for use in subsequent steps

## YOUR TASK:

Initialize the risk assessment workflow by detecting continuation state, loading all architecture artifacts, loading risk data files, and setting up the output document.

## INITIALIZATION SEQUENCE:

### 1. Check for Existing Workflow

First, check if the output document already exists:

- Look for file at `{output_file}` (resolved from `{solution_artifacts}/risk-register.md`)
- If exists, read the complete file including frontmatter
- If not exists, this is a fresh workflow

### 2. Handle Continuation (If Document Exists)

If the document exists and has frontmatter with `stepsCompleted`:

- **STOP here** and load `./step-01b-continue.md` immediately
- Do not proceed with any initialization tasks
- Let step-01b handle the continuation logic

### 3. Fresh Workflow Setup (If No Document)

If no document exists or no `stepsCompleted` in frontmatter:

#### A. Load Risk Data Files

Load and parse both data files:

**risk-categories.csv** (`{data_risk_categories}`):
- Parse columns: `category`, `sub_categories`, `common_risks`, `detection_signals`
- Categories: technical, integration, organizational, operational, security, regulatory

**risk-impact-matrix.csv** (`{data_impact_matrix}`):
- Parse the probability-impact matrix with risk scores and classifications
- Understand scoring: probability (1-5) x impact (1-5) = risk score (1-25)
- Classifications: negligible, low, moderate, high, critical

**Data Loading Report:**
"Loaded risk assessment data:
- **Risk Categories:** [N] categories with sub-categories, common risks, and detection signals
- **Impact Matrix:** 5x5 probability-impact matrix with classifications from negligible to critical
- **Scoring model:** Probability (1-5) x Impact (1-5) = Score (1-25)"

#### B. Discover ALL Architecture Artifacts

Search for and load ALL solution and architecture artifacts:

- `{solution_artifacts}/solution-architecture.md` - Core architecture
- `{solution_artifacts}/integration-design.md` - Integration specifications
- `{solution_artifacts}/nfr-spec.md` - NFR targets
- `{solution_artifacts}/constraint-landscape.md` - Constraints
- `{solution_artifacts}/tech-evaluation.md` - Technology evaluation
- `{solution_artifacts}/tradeoff-analysis.md` - Trade-off decisions
- `{solution_artifacts}/architecture-review-report.md` - Review findings (if exists)
- `{architecture_artifacts}/` - All ADR files
- `{output_folder}/` - Any other relevant documents

**Discovery Report:**
"I've scanned for all architecture and solution artifacts. Here's the inventory:

**Artifacts Found:**
- [List each artifact with presence status]
- [For found artifacts: key areas relevant to risk identification]

**Architecture Review Report:** [Found / Not found -- if found, note any blockers or major findings that should feed into risk assessment]"

#### C. Create Initial Document

Create the risk register document from the template:

```bash
mkdir -p "$(dirname "{output_file}")"
cp "{template_path}" "{output_file}"
```

#### D. Report to User

"Welcome {{user_name}}! Let's systematically assess risks for the **{{project_name}}** solution architecture.

**What we'll produce:** A comprehensive risk register with identified risks across [N] categories, probability-impact analysis, risk heat map, mitigation strategies for high/critical risks, and contingency plans with trigger conditions.

**Data loaded:** Risk taxonomy with [N] categories and 5x5 impact matrix
**Artifacts loaded:** [N] solution/architecture artifacts for risk mining

**Before we begin systematic risk identification, a few questions:**

1. **What is the organization's general risk tolerance?** (Conservative / Moderate / Aggressive)
2. **Are there any risks you already know about that should be captured?** (Known concerns from stakeholders or past experience)
3. **Has a risk assessment been done for similar projects before?** (Lessons learned to incorporate)"

#### E. Process User Responses

Wait for user responses, then:

"Based on your input:

**Risk Tolerance:** [Assessment]
**Known Risks:** [Listed pre-identified risks]
**Historical Context:** [Lessons learned summary]

**Does this capture the starting context? We'll work through each risk category systematically in the next step, using both the artifact analysis and the risk taxonomy.**"

#### F. Update Frontmatter and Document

Update the output document frontmatter:

```yaml
---
stepsCompleted: [1]
inputDocuments: ['[list of discovered artifacts]']
workflowType: 'risk-assessment'
project_name: '{{project_name}}'
user_name: '{{user_name}}'
date: '{{date}}'
risk_tolerance: '[risk tolerance from user input]'
known_risks: ['[pre-identified risks]']
---
```

[C] Continue to risk identification

## SUCCESS METRICS:

- Existing workflow detected and continuation handled properly
- Both risk data CSVs loaded and parsed successfully
- ALL architecture artifacts discovered and loaded for risk mining
- Architecture review findings (if any) incorporated as risk inputs
- Fresh workflow initialized with correct document structure from template
- User's risk tolerance and known risks gathered
- Frontmatter properly updated with workflow state
- Output document created at correct location

## FAILURE MODES:

- Not checking for existing document before creating new one
- Failing to load risk-categories.csv or risk-impact-matrix.csv
- Not discovering ALL architecture artifacts
- Missing continuation detection leading to duplicate work
- Not asking about known risks and risk tolerance
- Creating document without using the template
- Proceeding to step 2 without user confirmation
- Frontmatter not updated with session parameters

## NEXT STEP:

After user selects [C], load `./step-02-risk-identification.md`
