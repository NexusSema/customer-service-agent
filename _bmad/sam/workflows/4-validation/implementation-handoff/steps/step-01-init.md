# Step 1: Workflow Initialization

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative assembly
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

## YOUR TASK:

Initialize the implementation handoff workflow by detecting continuation state, gathering ALL solution artifacts, verifying the architecture review is complete, and setting up the output document.

## INITIALIZATION SEQUENCE:

### 1. Check for Existing Workflow

First, check if the output document already exists:

- Look for file at `{output_file}` (resolved from `{solution_artifacts}/implementation-handoff.md`)
- If exists, read the complete file including frontmatter
- If not exists, this is a fresh workflow

### 2. Handle Continuation (If Document Exists)

If the document exists and has frontmatter with `stepsCompleted`:

- **STOP here** and load `./step-01b-continue.md` immediately
- Do not proceed with any initialization tasks
- Let step-01b handle the continuation logic

### 3. Fresh Workflow Setup (If No Document)

If no document exists or no `stepsCompleted` in frontmatter:

#### A. Gather ALL Solution Artifacts

Search for and inventory ALL deliverables:

**Core Architecture Artifacts:**
- `{solution_artifacts}/solution-architecture.md`
- `{solution_artifacts}/integration-design.md`
- `{solution_artifacts}/nfr-spec.md`
- `{architecture_artifacts}/` - All ADR files

**Discovery Artifacts:**
- `{solution_artifacts}/stakeholder-map.md`
- `{solution_artifacts}/problem-assessment.md`
- `{solution_artifacts}/constraint-landscape.md`
- `{solution_artifacts}/requirements-spec.md`

**Ideation Artifacts:**
- `{solution_artifacts}/solution-options.md`
- `{solution_artifacts}/tradeoff-analysis.md`
- `{solution_artifacts}/tech-evaluation.md`
- `{solution_artifacts}/poc-plan.md`

**Validation Artifacts:**
- `{solution_artifacts}/architecture-review-report.md`
- `{solution_artifacts}/risk-register.md`

**Presentation Artifacts:**
- `{presentation_artifacts}/` - Any presentation documents

For each artifact, capture: file path, existence status, last modified date, document version if available.

#### B. Verify Architecture Review Status

Check the architecture review report:
- If it exists, read the readiness verdict
- If verdict is "Not Ready," warn the user
- If verdict is "Conditionally Ready," note the conditions
- If no review exists, advise the user to complete it first

**Review Status Report:**
"**Architecture Review Status:**
- Review report: [Found / Not found]
- Verdict: [Not Ready / Conditionally Ready / Ready / No review conducted]
- [If conditions exist: list conditions]
- [If not ready: warn that handoff may be premature]"

#### C. Create Initial Document

```bash
mkdir -p "$(dirname "{output_file}")"
cp "{template_path}" "{output_file}"
```

#### D. Report to User

"Welcome {{user_name}}! Let's compile the implementation handoff package for **{{project_name}}**.

**What we'll produce:** A comprehensive handoff package with a deliverable index, reading guide, key decisions summary, dependency map, implementation guidance with build order, critical path, known gotchas, and rollout strategy.

**Artifact inventory:**
- [N] artifacts found across discovery, ideation, architecture, and validation phases
- [List missing artifacts]

**Architecture review status:** [Status summary]

**Before we compile the handoff package:**

1. **Who is the implementation team?** (In-house team, vendor, mixed? Their experience level?)
2. **What is the target start date for implementation?**
3. **Are there any artifacts or decisions not captured in documents that should be included?**"

#### E. Process User Responses

Wait for user responses, then confirm understanding.

#### F. Update Frontmatter and Document

```yaml
---
stepsCompleted: [1]
inputDocuments: ['[list of all discovered artifacts]']
workflowType: 'implementation-handoff'
project_name: '{{project_name}}'
user_name: '{{user_name}}'
date: '{{date}}'
review_verdict: '[architecture review verdict]'
implementation_team: '[team description]'
target_start_date: '[date]'
---
```

[C] Continue to handoff package assembly

## SUCCESS METRICS:

- Existing workflow detected and continuation handled properly
- ALL solution artifacts inventoried with status
- Architecture review verdict checked and noted
- Missing artifacts flagged with appropriate warnings
- Implementation team context gathered
- Fresh workflow initialized with correct document structure
- Frontmatter properly updated with workflow state

## FAILURE MODES:

- Not inventorying ALL artifacts across all phases
- Not checking architecture review status
- Not warning about missing review or "Not Ready" verdict
- Missing continuation detection leading to duplicate work
- Creating document without using the template
- Proceeding to step 2 without user confirmation

## NEXT STEP:

After user selects [C], load `./step-02-handoff-package.md`
