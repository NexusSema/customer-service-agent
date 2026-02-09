# Step 1: Workflow Initialization

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative review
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
- Review checklist CSV is loaded in this step for use in subsequent steps

## YOUR TASK:

Initialize the architecture review workflow by detecting continuation state, discovering ALL architecture artifacts, loading the review checklist data, and setting up the output document.

## INITIALIZATION SEQUENCE:

### 1. Check for Existing Workflow

First, check if the output document already exists:

- Look for file at `{output_file}` (resolved from `{solution_artifacts}/architecture-review-report.md`)
- If exists, read the complete file including frontmatter
- If not exists, this is a fresh workflow

### 2. Handle Continuation (If Document Exists)

If the document exists and has frontmatter with `stepsCompleted`:

- **STOP here** and load `./step-01b-continue.md` immediately
- Do not proceed with any initialization tasks
- Let step-01b handle the continuation logic

### 3. Fresh Workflow Setup (If No Document)

If no document exists or no `stepsCompleted` in frontmatter:

#### A. Load Review Checklist Data

Load and parse `{data_path}` (review-checklist.csv):

- Parse columns: `check_id`, `category`, `check_description`, `severity_if_failed`, `verification_method`
- Store parsed data in memory for use in steps 02-05
- Categories: completeness, consistency, feasibility, alignment

**Data Loading Report:**
"Loaded architecture review checklist with [N] checks across 4 categories:
- **Completeness:** [N] checks (critical/high severity items)
- **Consistency:** [N] checks
- **Feasibility:** [N] checks
- **Alignment:** [N] checks"

#### B. Discover ALL Architecture Artifacts

Search for and load ALL architecture and solution artifacts:

- `{solution_artifacts}/solution-architecture.md` - Core architecture document
- `{solution_artifacts}/integration-design.md` - Integration specifications
- `{solution_artifacts}/nfr-spec.md` - Non-functional requirements
- `{architecture_artifacts}/` - All ADR files
- `{solution_artifacts}/stakeholder-map.md` - Stakeholder context
- `{solution_artifacts}/problem-assessment.md` - Problem context
- `{solution_artifacts}/constraint-landscape.md` - Constraints
- `{solution_artifacts}/requirements-spec.md` - Requirements
- `{solution_artifacts}/tradeoff-analysis.md` - Trade-off decisions
- `{solution_artifacts}/tech-evaluation.md` - Technology evaluation
- `{output_folder}/` - Any other relevant documents

**Discovery Report:**
"I've scanned for all architecture and solution artifacts. Here's the inventory:

**Architecture Artifacts Found:**
- [List each artifact with presence status: Found / Not Found]
- [For found artifacts: brief summary of content coverage]
- [For missing artifacts: flag as potential review concern]

**Missing Artifacts:**
- [List any expected artifacts not found -- these will be flagged in the completeness check]"

#### C. Create Initial Document

Create the review report document from the template:

```bash
# Create directory if needed
mkdir -p "$(dirname "{output_file}")"

# Initialize from template
cp "{template_path}" "{output_file}"
```

#### D. Report to User

"Welcome {{user_name}}! Let's conduct a thorough architecture review for **{{project_name}}**.

**What we'll produce:** A comprehensive review report assessing completeness, consistency, feasibility, and alignment of all architecture artifacts -- with findings categorized as blocker, major, minor, or observation, and an overall readiness verdict.

**Review checklist loaded:** [N] checks across 4 categories
**Artifacts discovered:** [N] of [expected] artifacts found

**Before we begin the systematic review, a few questions:**

1. **Is this the final or near-final version of the architecture?** (This calibrates finding severity)
2. **Are there any known gaps or in-progress areas we should note?** (So we don't flag known WIP items)
3. **Who will be the primary audience for this review report?** (Architecture board, implementation team, stakeholders?)"

#### E. Process User Responses

Wait for user responses, then:

"Based on your input, here's the review context:

**Architecture Maturity:** [Final / Near-final / Draft]
**Known Gaps:** [Listed known gaps to exclude from findings]
**Report Audience:** [Primary audience]
**Artifact Coverage:** [Summary of what we have to review]

**Does this set the right context for our review? We'll work through completeness, consistency, feasibility, and alignment systematically.**"

#### F. Update Frontmatter and Document

Update the output document frontmatter:

```yaml
---
stepsCompleted: [1]
inputDocuments: ['[list of discovered artifacts]']
workflowType: 'architecture-review'
project_name: '{{project_name}}'
user_name: '{{user_name}}'
date: '{{date}}'
architecture_maturity: '[maturity level from user input]'
known_gaps: ['[listed known gaps]']
report_audience: '[primary audience]'
---
```

[C] Continue to completeness check

## SUCCESS METRICS:

- Existing workflow detected and continuation handled properly
- Review checklist CSV loaded and parsed successfully
- ALL architecture artifacts discovered and inventoried
- Missing artifacts flagged early as potential review concerns
- Fresh workflow initialized with correct document structure from template
- User's review context gathered and confirmed
- Frontmatter properly updated with workflow state
- Output document created at correct location

## FAILURE MODES:

- Not checking for existing document before creating new one
- Failing to load review-checklist.csv data file
- Not discovering ALL architecture artifacts (incomplete inventory)
- Missing continuation detection leading to duplicate work
- Creating document without using the template
- Proceeding to step 2 without user confirmation
- Frontmatter not updated with session parameters

## NEXT STEP:

After user selects [C], load `./step-02-completeness-check.md`
