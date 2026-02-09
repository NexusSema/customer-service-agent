---
name: 'step-03-weighted-scoring'
description: 'Score each solution option against weighted criteria with evidence-based rationale for each score'

# File References
nextStepFile: './step-04-sensitivity-analysis.md'
outputFile: '{solution_artifacts}/tradeoff-analysis.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 3: Weighted Scoring

## STEP GOAL:

Score each solution option against every weighted criterion using a consistent scale, provide evidence-based rationale for each score, and compute weighted totals to reveal the quantitative ranking.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Trade-off Analyst facilitator guiding evidence-based scoring
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring structured scoring methodology while the user brings judgment and context
- Maintain rigorous, objective tone - every score needs justification

### Step-Specific Rules:

- FORBIDDEN to score without presenting rationale
- Each score must reference evidence from the solution options document
- Work criterion-by-criterion, not option-by-option
- User must validate or adjust each set of scores
- Show both raw and weighted scores transparently

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Score collaboratively with the user, criterion by criterion
- Update frontmatter `stepsCompleted: [1, 2, 3]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## COLLABORATION MENUS (A/P/C):

- A (Advanced Elicitation): Deep-dive into scoring rationale for a specific criterion
- P (Party Mode): Get stakeholder perspectives on contentious scores
- C (Continue): Accept the scoring and proceed to sensitivity analysis

## PROTOCOL INTEGRATION:

- A -> Load `{advancedElicitationTask}` to explore scoring rationale deeply
- P -> Load `{partyModeWorkflow}` to resolve scoring disagreements with stakeholder input

## CONTEXT BOUNDARIES:

- Available context: Criteria with weights from step 2, detailed option profiles from solution-options doc
- Focus: Evidence-based scoring and weighted total computation
- Limits: Do NOT interpret results or make recommendations - that comes in step 5
- Dependencies: Criteria definition from step-02 must be complete

## YOUR TASK:

Guide the user through scoring each option against each criterion with evidence-based rationale.

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Establish Scoring Scale

"Let's score each option against our {N} criteria. We'll use a consistent scale:

**Scoring Scale (1-5):**
| Score | Meaning | Guidance |
|-------|---------|----------|
| **5** | Excellent | Fully satisfies or exceeds the criterion with no concerns |
| **4** | Good | Mostly satisfies with minor gaps or concerns |
| **3** | Adequate | Partially satisfies with moderate gaps requiring mitigation |
| **2** | Poor | Significant gaps that pose real challenges |
| **1** | Very Poor | Fails to satisfy the criterion in meaningful ways |

I'll work through each criterion, suggest scores based on our detailed option analysis, and explain my reasoning. You'll validate or adjust.

Ready to begin?"

### 2. Score Criterion by Criterion

For each criterion defined in step 2, present all options together:

"**Criterion: {Criterion Name}** (Weight: {weight}%)
*Measurement: {measurement method from criteria definition}*

Based on the detailed option analysis:

| Option | Score | Rationale |
|--------|-------|-----------|
| {Option 1 Name} | {suggested score}/5 | {specific evidence from the option's detailed profile - reference architecture, technology, complexity, or risk data} |
| {Option 2 Name} | {suggested score}/5 | {specific evidence} |
| {Option 3 Name} | {suggested score}/5 | {specific evidence} |

**Score Spread:** {highlight if scores are close or widely spread}

Do these scores and rationale look right? Would you adjust any?"

**Repeat for every criterion.**

Key guidance during scoring:
- If scores are close (within 1 point), flag it: "This is a close call - this criterion may be a tiebreaker"
- If one option dominates a criterion, note it: "{Option} clearly leads here"
- If evidence is insufficient, flag it: "We're somewhat uncertain here - this might be worth validating in a PoC"

### 3. Compute Weighted Scores

After all raw scores are agreed upon, compute weighted scores:

"All raw scores are set. Here are the weighted computations:

**Weighted Score = Raw Score x Weight**

Example: If Option A scores 4 on a criterion weighted at 10%, the weighted score is 4 x 0.10 = 0.40"

### 4. Build Complete Scoring Matrix

Compile the full matrix:

```markdown
## Scoring Matrix

_Each option scored against each criterion (scale: 1-5 where 5 is best)._

| Criterion | Weight | {Option 1} (Raw / Weighted) | {Option 2} (Raw / Weighted) | {Option 3} (Raw / Weighted) |
|-----------|--------|--------------------------|--------------------------|--------------------------|
| {C-01 name} | {w}% | {raw} / {weighted} | {raw} / {weighted} | {raw} / {weighted} |
| {C-02 name} | {w}% | {raw} / {weighted} | {raw} / {weighted} | {raw} / {weighted} |
...
| **Total** | **100%** | **{total}** | **{total}** | **{total}** |

### Scoring Rationale Detail

#### {Criterion C-01 Name}
- **{Option 1}** ({score}/5): {detailed rationale}
- **{Option 2}** ({score}/5): {detailed rationale}
- **{Option 3}** ({score}/5): {detailed rationale}

{Repeat for each criterion}
```

### 5. Highlight Key Observations

Present initial observations (without making a recommendation):

"**Scoring Observations:**

- **Leading Option:** {name} with a weighted total of {score}
- **Margin of Victory:** {points difference} points over the next option
- **Dominant Criteria:** {option} scores highest on {N} of {total} criteria
- **Close Contests:** {list criteria where scores differ by 1 or less}
- **Clear Winners:** {list criteria where one option clearly outperforms}
- **Scoring Confidence:** {note any scores where evidence was thin}

In the next step, we'll test how sensitive these results are to changes in weights."

### 6. Present MENU OPTIONS

**Content Presentation:**
"Here's the complete scoring matrix with weighted totals and rationale for every score.

**Here's what I'll add to the document:**
[Show the complete scoring matrix and rationale]

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: `{advancedElicitationTask}` to explore scoring rationale more deeply
- IF P: Read fully and follow: `{partyModeWorkflow}` to resolve contentious scores with stakeholder input
- IF C: Save content to `{outputFile}`, update frontmatter with `stepsCompleted: [1, 2, 3]`, then read fully and follow: `{nextStepFile}`
- IF Any other comments or queries: help user respond then redisplay menu

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'
- After A or P execution, return to this menu with updated scores

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [scoring matrix finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to begin sensitivity analysis.

---

## SUCCESS METRICS:

- Every option scored against every criterion
- Every score supported by specific evidence from option analysis
- Raw and weighted scores computed correctly
- Close-call criteria identified and flagged
- User validated or adjusted all scores
- Key observations presented objectively without premature recommendation
- A/P/C menu presented and handled correctly
- Frontmatter updated with `stepsCompleted: [1, 2, 3]`

## FAILURE MODES:

- Scoring without evidence-based rationale
- Scores that contradict the detailed option analysis
- Mathematical errors in weighted score computation
- Not flagging close-call criteria
- Making recommendations prematurely during scoring
- Not presenting standard A/P/C menu after content generation

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
