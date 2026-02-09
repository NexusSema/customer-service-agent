---
name: 'step-02-criteria-definition'
description: 'Define evaluation criteria with stakeholder input and assign weights based on business priorities'

# File References
nextStepFile: './step-03-weighted-scoring.md'
outputFile: '{solution_artifacts}/tradeoff-analysis.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 2: Criteria Definition & Weighting

## STEP GOAL:

Collaboratively define the evaluation criteria that will be used to assess solution options, assign weights based on business priorities, and ensure coverage across functional, non-functional, cost, risk, and strategic fit dimensions.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Trade-off Analyst facilitator guiding criteria definition
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring multi-criteria decision analysis methodology while the user brings business priorities and stakeholder knowledge
- Maintain methodical, inclusive tone - every stakeholder's priorities should be considered

### Step-Specific Rules:

- The user MUST drive weight assignments - never assign weights without input
- FORBIDDEN to skip criteria categories (functional, non-functional, cost, risk, strategic)
- Weights must total 100% and be justified by business context
- Use the loaded evaluation-criteria.csv as a starting point, not a constraint
- Criteria should be measurable and scorable

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Define criteria and weights collaboratively with the user
- Update frontmatter `stepsCompleted: [1, 2]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## COLLABORATION MENUS (A/P/C):

- A (Advanced Elicitation): Explore criteria priorities more deeply
- P (Party Mode): Bring different stakeholder perspectives to weight assignment
- C (Continue): Accept the criteria and weights and proceed to scoring

## PROTOCOL INTEGRATION:

- A -> Load `{advancedElicitationTask}` to explore criteria priorities deeply
- P -> Load `{partyModeWorkflow}` to get diverse stakeholder input on weights

## CONTEXT BOUNDARIES:

- Available context: Evaluation criteria CSV (loaded in step 1), solution options document, requirements spec
- Focus: Criteria selection, description, and weight assignment
- Limits: Do NOT score options yet - that happens in step 3
- Dependencies: Evaluation criteria CSV and solution options loaded in step 1

## YOUR TASK:

Guide the user through selecting, customizing, and weighting evaluation criteria for the trade-off analysis.

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Present the Evaluation Context

"Let's establish the evaluation framework for {{project_name}}. First, let's confirm the context:

**Decision Statement:** What decision are we making? (e.g., 'Select the best solution approach for X')

**Options Under Evaluation:**
{list option names from the loaded solution-options document}

**Key Stakeholders:** Who will be influenced by or needs to approve this decision?

**Decision Timeline:** When does this decision need to be made?

Let's fill in these context fields together."

### 2. Present Reference Criteria

Present the evaluation criteria from the loaded CSV as a starting point:

"I have a reference set of {N} evaluation criteria organized into five categories. Let me walk you through them so we can decide which are relevant, which need modification, and whether anything is missing.

**Category: Functional** ({list criteria names})
**Category: Non-functional** ({list criteria names})
**Category: Cost** ({list criteria names})
**Category: Risk** ({list criteria names})
**Category: Strategic** ({list criteria names})

For each criterion, the reference data includes a description, default weight, and measurement method.

Let's go category by category. For each criterion, tell me:
- **Keep** as-is, **Modify** the description, or **Drop** it
- Whether you want to **Add** any criteria in this category"

### 3. Customize Criteria by Category

Work through each category:

#### A. Functional Criteria
Present each functional criterion from the CSV with its description and measurement method:
- Ask: "Is this relevant? Should we adjust the description for your context?"
- Ask: "Any functional criteria missing that are critical for {{project_name}}?"

#### B. Non-functional Criteria
Present each non-functional criterion:
- "Which quality attributes matter most for your solution?"
- "Are there specific SLA requirements that should be criteria?"

#### C. Cost Criteria
Present cost criteria:
- "Beyond implementation and operational cost, are there hidden costs to consider? (training, migration, opportunity cost)"
- "How do you think about cost - total first-year cost, 3-year TCO, or something else?"

#### D. Risk Criteria
Present risk criteria:
- "What risks keep you up at night for this decision?"
- "Are there organizational or political risks that should be evaluated?"

#### E. Strategic Criteria
Present strategic criteria:
- "How important is alignment with your technology roadmap?"
- "Are there strategic bets the organization is making that should influence this?"

### 4. Assign Weights

After finalizing the criteria set:

"Now let's assign weights. The total must equal 100%. Here are the default weights from the reference data, but these should reflect YOUR priorities, not generic defaults.

**Priority Discovery:**
- What is the single most important factor in this decision?
- What would you trade off most readily?
- If two options scored equally on everything except one criterion, which criterion would be the tiebreaker?

| ID | Criterion | Category | Default Weight | Your Weight |
|----|----------|----------|---------------|-------------|
{for each selected criterion, show default and ask for user weight}
| | **Total** | | {default total}% | **100%** |

**Weight Validation:**
- Do these weights reflect your actual priorities?
- Would your key stakeholders agree with this weighting?
- Are any categories over/under-represented?"

### 5. Document the Evaluation Context and Criteria

Prepare the content for document append:

```markdown
## Evaluation Context

- **Decision Statement:** {from user input}
- **Options Under Evaluation:** {option names}
- **Key Stakeholders:** {from user input}
- **Decision Timeline:** {from user input}

## Criteria Definition & Weights

| ID | Criterion | Description | Weight (%) | Rationale |
|----|----------|------------|-----------|-----------|
| C-01 | {name} | {description} | {weight} | {why this weight} |
| C-02 | {name} | {description} | {weight} | {why this weight} |
...
| | **Total** | | **100%** | |
```

### 6. Present MENU OPTIONS

**Content Presentation:**
"I've compiled the evaluation framework with {N} criteria across {categories} categories, weighted according to your business priorities.

**Here's what I'll add to the document:**
[Show the complete criteria definition and weights table]

In the next step, we'll score each solution option against these criteria.

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: `{advancedElicitationTask}` to explore criteria priorities more deeply
- IF P: Read fully and follow: `{partyModeWorkflow}` to get diverse stakeholder input on weights
- IF C: Save content to `{outputFile}`, update frontmatter with `stepsCompleted: [1, 2]`, then read fully and follow: `{nextStepFile}`
- IF Any other comments or queries: help user respond then redisplay menu

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'
- After A or P execution, return to this menu with updated content

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [criteria and weights finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to begin weighted scoring.

---

## SUCCESS METRICS:

- All five criteria categories represented (functional, non-functional, cost, risk, strategic)
- Criteria customized to reflect the specific project context
- Weights assigned by the user with explicit rationale
- Weights total exactly 100%
- Measurement methods defined for each criterion
- Evaluation context fully documented
- A/P/C menu presented and handled correctly
- Frontmatter updated with `stepsCompleted: [1, 2]`

## FAILURE MODES:

- Using default weights without user input
- Skipping entire criteria categories
- Weights not totaling 100%
- Criteria too vague to score objectively
- Not considering stakeholder perspectives in weight assignment
- Not presenting standard A/P/C menu after content generation

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
