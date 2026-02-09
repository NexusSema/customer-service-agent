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

## YOUR TASK:

Initialize the technical deep-dive workflow by detecting continuation state, loading the primary input artifacts (solution-architecture, integration-design, nfr-spec, ADRs), and setting up the output document.

## INITIALIZATION SEQUENCE:

### 1. Check for Existing Workflow

First, check if the output document already exists:

- Look for file at `{output_file}` (resolved from `{presentation_artifacts}/technical-deepdive.md`)
- If exists, read the complete file including frontmatter
- If not exists, this is a fresh workflow

### 2. Handle Continuation (If Document Exists)

If the document exists and has frontmatter with `stepsCompleted`:

- **STOP here** and load `./step-01b-continue.md` immediately
- Do not proceed with any initialization tasks
- Let step-01b handle the continuation logic

### 3. Fresh Workflow Setup (If No Document)

If no document exists or no `stepsCompleted` in frontmatter:

#### A. Load Primary Input Artifacts

These three artifacts are the core inputs for the technical deep-dive:

- `{solution_artifacts}/solution-architecture.md` - Architecture views, design patterns, tech stack
- `{solution_artifacts}/integration-design.md` - API design, event architecture, data flows
- `{solution_artifacts}/nfr-spec.md` - Quality attributes and how they're achieved

**Also load supporting artifacts:**
- `{architecture_artifacts}/` - All ADR files (decision rationale)
- `{solution_artifacts}/tech-evaluation.md` - Technology evaluation details
- `{solution_artifacts}/tradeoff-analysis.md` - Trade-off decisions
- `{solution_artifacts}/constraint-landscape.md` - Technical constraints
- `{solution_artifacts}/risk-register.md` - Technical risks

**Discovery Report:**
"I've loaded the primary technical artifacts:
- **Solution Architecture:** [Found/Not found] -- [Coverage summary: C4 levels present, tech stack, patterns]
- **Integration Design:** [Found/Not found] -- [Coverage summary: APIs, events, external integrations]
- **NFR Specification:** [Found/Not found] -- [Coverage summary: performance, security, reliability targets]

**Supporting artifacts:**
- **ADRs:** [Count found] decision records
- **Tech Evaluation:** [Found/Not found]
- **Trade-off Analysis:** [Found/Not found]
- **Constraint Landscape:** [Found/Not found]
- **Risk Register:** [Found/Not found]

[If any primary artifact is missing: WARNING - this will limit the deep-dive in [affected area]. Consider completing the missing artifact first.]"

#### B. Create Initial Document

```bash
mkdir -p "$(dirname "{output_file}")"
cp "{template_path}" "{output_file}"
```

#### C. Report to User

"Welcome {{user_name}}! Let's create a technical deep-dive presentation for **{{project_name}}**.

**What we'll produce:** A detailed technical presentation covering architecture walkthrough with annotated C4 views, key architectural decisions with rationale and trade-offs, implementation details including technology stack and integration patterns, and a technical demonstration plan.

**Artifacts loaded:** [Summary of loaded artifacts with coverage assessment]

**Before we begin:**

1. **Who is the technical audience?** (Engineering leads, platform team, DevOps, external architects, review board, potential hires?)
2. **What is the primary goal of this deep-dive?** (Knowledge transfer, architecture approval, implementation guidance, peer review, vendor evaluation?)
3. **Are there specific architectural areas they want to focus on?** (Particular components, integration points, performance strategy, security model?)
4. **What is their familiarity with the problem domain?** (Deep domain experts, general engineers, cross-functional team?)
5. **How much time is allocated for this presentation?** (This calibrates depth -- 30 min vs. 2 hours changes everything)"

#### D. Process User Responses

Wait for user responses, then confirm understanding.

#### E. Update Frontmatter and Document

```yaml
---
stepsCompleted: [1]
inputDocuments: ['[list of discovered artifacts]']
workflowType: 'technical-deepdive'
project_name: '{{project_name}}'
user_name: '{{user_name}}'
date: '{{date}}'
technical_audience: '[audience from user input]'
presentation_goal: '[goal]'
focus_areas: ['[specific areas]']
domain_familiarity: '[level]'
time_allocated: '[duration]'
---
```

[C] Continue to architecture walkthrough

## SUCCESS METRICS:

- Existing workflow detected and continuation handled properly
- All three primary artifacts loaded (or missing ones flagged with impact)
- Supporting artifacts discovered and loaded
- Technical audience, presentation goal, and focus areas understood
- Domain familiarity level assessed for depth calibration
- Time allocated known for scope management
- Fresh workflow initialized with correct document structure
- Frontmatter properly updated with workflow state

## FAILURE MODES:

- Not loading all three primary artifacts
- Missing continuation detection
- Not understanding the audience and goal
- Not asking about focus areas (leads to unfocused presentation)
- Not assessing domain familiarity (wrong depth calibration)
- Not knowing time allocation (too much or too little content)
- Proceeding to step 2 without user confirmation

## NEXT STEP:

After user selects [C], load `./step-02-technical-context.md`
