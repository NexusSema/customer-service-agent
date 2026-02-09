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
- Presentation structure guide is loaded in this step

## YOUR TASK:

Initialize the solution proposal workflow by detecting continuation state, loading all solution artifacts and the presentation structure guide, and setting up the output document.

## INITIALIZATION SEQUENCE:

### 1. Check for Existing Workflow

First, check if the output document already exists:

- Look for file at `{output_file}` (resolved from `{presentation_artifacts}/solution-proposal.md`)
- If exists, read the complete file including frontmatter
- If not exists, this is a fresh workflow

### 2. Handle Continuation (If Document Exists)

If the document exists and has frontmatter with `stepsCompleted`:

- **STOP here** and load `./step-01b-continue.md` immediately
- Do not proceed with any initialization tasks
- Let step-01b handle the continuation logic

### 3. Fresh Workflow Setup (If No Document)

If no document exists or no `stepsCompleted` in frontmatter:

#### A. Load Presentation Structure Guide

Load `{data_path}` (presentation-structure-guide.md):

- Absorb the narrative arc structure (problem, discovery, options, solution, risk, next steps)
- Understand visual hierarchy principles
- Note audience depth guidance for different stakeholder types
- Store in memory for guiding proposal construction

#### B. Discover ALL Solution Artifacts

Search for and load all artifacts that will inform the proposal:

- `{solution_artifacts}/problem-assessment.md` - Problem framing and business impact
- `{solution_artifacts}/stakeholder-map.md` - Who cares about what
- `{solution_artifacts}/constraint-landscape.md` - Constraints and current landscape
- `{solution_artifacts}/requirements-spec.md` - What was asked for
- `{solution_artifacts}/solution-options.md` - Options that were evaluated
- `{solution_artifacts}/tradeoff-analysis.md` - How the recommendation was reached
- `{solution_artifacts}/tech-evaluation.md` - Technology choices and rationale
- `{solution_artifacts}/solution-architecture.md` - The recommended architecture
- `{solution_artifacts}/integration-design.md` - Integration approach
- `{solution_artifacts}/nfr-spec.md` - Quality attributes
- `{solution_artifacts}/risk-register.md` - Key risks and mitigations
- `{solution_artifacts}/architecture-review-report.md` - Review verdict

**Discovery Report:**
"I've loaded all solution artifacts to inform the proposal:
- [List found artifacts with key content summaries]
- [List missing artifacts with impact on proposal quality]"

#### C. Create Initial Document

```bash
mkdir -p "$(dirname "{output_file}")"
cp "{template_path}" "{output_file}"
```

#### D. Report to User

"Welcome {{user_name}}! Let's craft a compelling solution proposal for **{{project_name}}**.

**What we'll produce:** A business-oriented solution proposal with executive summary, problem-solution narrative, simplified architecture overview, cost-benefit analysis, and implementation roadmap.

**Presentation guide loaded:** Narrative arc structure with audience-specific depth guidance
**Artifacts loaded:** [N] solution artifacts for content extraction

**Before we start crafting the proposal:**

1. **Who is the primary audience for this proposal?** (C-suite, VP, technical leadership, board?)
2. **What decision are you asking them to make?** (Approve budget, greenlight implementation, choose between options?)
3. **What is the budget context?** (Are there cost constraints or expectations we should be mindful of?)
4. **What is the biggest concern or objection you expect?** (Cost, risk, timeline, disruption?)"

#### E. Process User Responses

Wait for user responses, then confirm understanding.

#### F. Update Frontmatter and Document

```yaml
---
stepsCompleted: [1]
inputDocuments: ['[list of discovered artifacts]']
workflowType: 'solution-proposal'
project_name: '{{project_name}}'
user_name: '{{user_name}}'
date: '{{date}}'
target_audience: '[audience from user input]'
decision_asked: '[what decision is being sought]'
budget_context: '[budget context]'
expected_objection: '[primary concern to address]'
---
```

[C] Continue to executive summary

## SUCCESS METRICS:

- Existing workflow detected and continuation handled properly
- Presentation structure guide loaded and internalized
- ALL solution artifacts discovered and loaded
- Target audience and decision context gathered
- Expected objections identified for proactive addressing
- Fresh workflow initialized with correct document structure
- Frontmatter properly updated with workflow state

## FAILURE MODES:

- Not loading the presentation structure guide
- Not discovering ALL solution artifacts
- Missing continuation detection
- Not understanding the target audience and decision context
- Not identifying expected objections
- Proceeding to step 2 without user confirmation

## NEXT STEP:

After user selects [C], load `./step-02-executive-summary.md`
