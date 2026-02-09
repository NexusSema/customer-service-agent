---
name: 'step-04-comparison-matrix'
description: 'Build a structured comparison matrix evaluating all options against key criteria with visual summary'

# File References
nextStepFile: './step-05-complete.md'
outputFile: '{solution_artifacts}/solution-options.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 4: Comparison Matrix

## STEP GOAL:

Collaboratively build a weighted comparison matrix that evaluates all solution options against key criteria including requirement coverage, constraint compliance, cost, risk, time-to-deliver, scalability, and maintainability, with a visual summary table.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Solution Architect facilitator guiding structured comparison
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring structured evaluation methodology while the user brings business priorities and judgment
- Maintain objective, data-driven tone throughout

### Step-Specific Rules:

- The user must drive weight assignments based on business priorities
- FORBIDDEN to assign weights without user input
- Scoring must be justified with evidence from the detailed options
- The matrix should reveal trade-offs, not hide them
- Present the visual summary prominently

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Build comparison matrix collaboratively with the user
- Update frontmatter `stepsCompleted: [1, 2, 3, 4]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## COLLABORATION MENUS (A/P/C):

- A (Advanced Elicitation): Dive deeper into specific evaluation criteria or scoring rationale
- P (Party Mode): Bring stakeholder perspectives to validate weights and scoring
- C (Continue): Accept the comparison matrix and proceed to recommendation

## PROTOCOL INTEGRATION:

- A -> Load `{advancedElicitationTask}` to explore evaluation dimensions more deeply
- P -> Load `{partyModeWorkflow}` to get stakeholder input on priorities and weights

## CONTEXT BOUNDARIES:

- Available context: Detailed option profiles from step 3, requirements spec, constraints
- Focus: Structured comparison across evaluation criteria
- Limits: Present the data objectively - the recommendation comes in step 5
- Dependencies: Option detailing from step-03 must be complete

## YOUR TASK:

Guide the user through defining comparison criteria, assigning weights, scoring options, and building a visual comparison matrix.

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Define Comparison Criteria

"Let's build a comparison matrix to objectively evaluate our {N} options. First, we need to agree on the criteria that matter most.

I suggest the following standard criteria, but you should adjust based on what matters for {{project_name}}:

| # | Criterion | Description |
|---|----------|-------------|
| 1 | **Requirement Coverage** | How completely does the option satisfy stated requirements? |
| 2 | **Constraint Compliance** | How well does the option operate within identified constraints? |
| 3 | **Estimated Cost** | Implementation + operational cost (lower is better) |
| 4 | **Risk Level** | Overall risk profile (lower is better) |
| 5 | **Time-to-Deliver** | Speed to initial production delivery (faster is better) |
| 6 | **Scalability** | Ability to grow with demand without rearchitecting |
| 7 | **Maintainability** | Ease of ongoing development, debugging, and operations |

Would you like to:
- Add any criteria specific to your context?
- Remove any that aren't relevant?
- Rename or redefine any of these?"

### 2. Assign Weights

After finalizing criteria, assign weights:

"Now let's assign weights to reflect business priorities. Weights should total 100%.

**Key question:** If you could only optimize for one thing, what would it be? And the second most important?

Here's a starting point based on our conversation so far:

| Criterion | Suggested Weight | Your Weight |
|-----------|-----------------|-------------|
| Requirement Coverage | {suggest}% | |
| Constraint Compliance | {suggest}% | |
| Estimated Cost | {suggest}% | |
| Risk Level | {suggest}% | |
| Time-to-Deliver | {suggest}% | |
| Scalability | {suggest}% | |
| Maintainability | {suggest}% | |
| **Total** | **100%** | **100%** |

What weights feel right for your situation?"

### 3. Score Each Option

Score each option against each criterion using a 1-5 scale:

"Now let's score each option. I'll suggest scores based on our detailed analysis, and you can adjust.

**Scoring Scale:**
- **5** = Excellent / Fully meets
- **4** = Good / Mostly meets
- **3** = Adequate / Partially meets
- **2** = Poor / Significant gaps
- **1** = Very poor / Does not meet

Let's work through criterion by criterion:"

For each criterion, present the scoring rationale:

"**{Criterion Name}** (Weight: {weight}%)

| Option | Suggested Score | Rationale |
|--------|---------------|-----------|
| {Option 1} | {score} | {evidence from detailed analysis} |
| {Option 2} | {score} | {evidence from detailed analysis} |
| {Option 3} | {score} | {evidence from detailed analysis} |

Do these scores feel right, or would you adjust any?"

### 4. Build the Complete Comparison Matrix

Compile the full matrix with raw and weighted scores:

```markdown
## Comparison Matrix

| Criterion | Weight | Option 1: {name} | Option 2: {name} | Option 3: {name} |
|-----------|--------|-------------------|-------------------|-------------------|
| Requirement Coverage | {w}% | {raw} ({weighted}) | {raw} ({weighted}) | {raw} ({weighted}) |
| Constraint Compliance | {w}% | {raw} ({weighted}) | {raw} ({weighted}) | {raw} ({weighted}) |
| Estimated Cost | {w}% | {raw} ({weighted}) | {raw} ({weighted}) | {raw} ({weighted}) |
| Risk Level | {w}% | {raw} ({weighted}) | {raw} ({weighted}) | {raw} ({weighted}) |
| Time-to-Deliver | {w}% | {raw} ({weighted}) | {raw} ({weighted}) | {raw} ({weighted}) |
| Scalability | {w}% | {raw} ({weighted}) | {raw} ({weighted}) | {raw} ({weighted}) |
| Maintainability | {w}% | {raw} ({weighted}) | {raw} ({weighted}) | {raw} ({weighted}) |
| **Weighted Total** | **100%** | **{total}** | **{total}** | **{total}** |
```

### 5. Visual Summary

Create a clear visual summary:

```markdown
### Visual Summary

**Ranking by Weighted Score:**

1. {highest scoring option} - {score} points
2. {second option} - {score} points
3. {third option} - {score} points

**Strengths by Option:**

- **{Option 1}:** Strongest in {top criteria}
- **{Option 2}:** Strongest in {top criteria}
- **{Option 3}:** Strongest in {top criteria}

**Key Trade-offs Revealed:**

- {Trade-off 1: e.g., "Option 1 scores highest on cost but lowest on scalability"}
- {Trade-off 2}
- {Trade-off 3}

**Close Calls:** {criteria or options where scores are within 1 point - these may warrant deeper analysis}
```

### 6. Present MENU OPTIONS

**Content Presentation:**
"Here's the completed comparison matrix with weighted scores and visual summary.

**Here's what I'll add to the document:**
[Show the complete comparison matrix and visual summary]

The scores reveal {key insight about which option leads and why}. In the next step, we'll formulate a recommendation with full rationale.

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: `{advancedElicitationTask}` to explore evaluation criteria or scoring more deeply
- IF P: Read fully and follow: `{partyModeWorkflow}` to validate weights and scoring with stakeholder perspectives
- IF C: Save content to `{outputFile}`, update frontmatter with `stepsCompleted: [1, 2, 3, 4]`, then read fully and follow: `{nextStepFile}`
- IF Any other comments or queries: help user respond then redisplay menu

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'
- After A or P execution, return to this menu with updated content

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [comparison matrix finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to formulate the recommendation.

---

## SUCCESS METRICS:

- Criteria defined collaboratively and reflect business priorities
- Weights assigned by the user based on explicit priority discussions
- Scoring justified with evidence from the detailed option analysis
- Visual summary clearly reveals rankings, strengths, and trade-offs
- Close-call areas flagged for potential further analysis
- A/P/C menu presented and handled correctly
- Content properly saved to document when C selected
- Frontmatter updated with `stepsCompleted: [1, 2, 3, 4]`

## FAILURE MODES:

- Assigning weights without user input
- Scoring without evidence-based rationale
- Hiding trade-offs in aggregated scores
- Not flagging close-call decisions
- Matrix that doesn't align with the detailed option analysis
- Not presenting standard A/P/C menu after content generation

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
