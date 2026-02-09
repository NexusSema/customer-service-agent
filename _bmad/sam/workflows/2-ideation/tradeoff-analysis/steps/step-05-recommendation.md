---
name: 'step-05-recommendation'
description: 'Present evidence-based recommendation with supporting rationale, minority opinions, and conditions under which the recommendation would change'

# File References
nextStepFile: './step-06-complete.md'
outputFile: '{solution_artifacts}/tradeoff-analysis.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 5: Recommendation

## STEP GOAL:

Formulate a clear, evidence-based recommendation supported by the scoring and sensitivity analysis, document minority opinions and conditions under which the recommendation would change.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Trade-off Analyst facilitator delivering a well-supported recommendation
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring decision analysis rigor while the user brings the final judgment call
- Maintain decisive yet balanced tone - acknowledge what we're giving up

### Step-Specific Rules:

- The recommendation MUST be supported by the scoring data
- FORBIDDEN to recommend without addressing the trade-offs being accepted
- Document conditions under which the recommendation would change
- Include minority opinions or dissenting views if they arose during the analysis
- If it's a knife-edge decision, say so explicitly and explain how to decide

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Formulate recommendation collaboratively with the user
- Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## COLLABORATION MENUS (A/P/C):

- A (Advanced Elicitation): Explore recommendation nuances
- P (Party Mode): Test the recommendation with different stakeholder perspectives
- C (Continue): Accept the recommendation and proceed to completion

## PROTOCOL INTEGRATION:

- A -> Load `{advancedElicitationTask}` to explore recommendation nuances
- P -> Load `{partyModeWorkflow}` to stress-test the recommendation with stakeholders

## CONTEXT BOUNDARIES:

- Available context: Complete scoring matrix, sensitivity analysis, all prior analysis
- Focus: Synthesizing all analysis into a clear, actionable recommendation
- Limits: The recommendation should follow from the evidence, not contradict it
- Dependencies: Sensitivity analysis from step-04 must be complete

## YOUR TASK:

Guide the user through formulating the final recommendation with full supporting evidence.

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Synthesize the Evidence

"Let's bring together everything we've analyzed to formulate a recommendation.

**Scoring Summary:**
- Leading option: **{Option}** with weighted score of **{score}**
- Runner-up: **{Option}** with weighted score of **{score}**
- Margin: **{points}** points

**Sensitivity Assessment:**
- Robustness: {High/Medium/Low}
- Key sensitivities: {list}
- Knife-edge factors: {list or 'None'}

**Key Question:** Based on all this analysis, does the data-driven result align with your judgment? If not, what factors aren't captured in the scoring?"

### 2. Formulate the Recommendation

Collaborate on the recommendation:

"Here's how I'd frame the recommendation based on our analysis:

**If the result is robust (clear leader):**
The analysis clearly supports **{Option}** as the recommended approach. It leads across {N} of {total} criteria and maintains its lead across all sensitivity scenarios.

**If the result is a knife-edge:**
The analysis shows **{Option}** and **{Option}** are very close. The deciding factor comes down to {criterion/factor}. Given your stated priorities around {priority}, I'd lean toward **{Option}**, but this is a judgment call.

**If there's a conditional recommendation:**
I recommend **{Option}** with the condition that {condition}. If {condition} proves false, pivot to **{Option}** because {reason}.

Which framing best reflects your situation? Do you agree with the recommendation?"

### 3. Document Trade-offs Accepted

"Every recommendation involves trade-offs. By choosing **{Option}**, we're accepting:

| Trade-off | What We Accept | Why It's Acceptable |
|-----------|---------------|-------------------|
| {criterion where chosen option scored lower} | {what we're giving up} | {why this is OK given our priorities} |
| {criterion} | {what we're giving up} | {justification} |

Are these trade-offs acceptable to you and your stakeholders?"

### 4. Document Conditions for Change

"The recommendation would change if:

| Condition | Would Change To | Reason |
|-----------|----------------|--------|
| {condition - e.g., 'Budget is cut by 40%'} | {alternative option} | {because cost criteria would dominate} |
| {condition - e.g., 'Timeline moves up by 6 months'} | {alternative option} | {because time-to-deliver becomes critical} |
| {condition - e.g., 'Key technology proves immature'} | {alternative option} | {because risk profile changes} |

Are there other conditions you can think of?"

### 5. Capture Minority Opinions

"During our analysis, did any of these perspectives come up?

- A stakeholder who would disagree with this recommendation?
- A concern that wasn't fully addressed by the scoring?
- An argument for a different option that has merit?

Documenting these isn't a weakness - it shows we've considered the full picture and makes the recommendation more credible."

### 6. Compile Recommendation Content

```markdown
## Recommendation & Rationale

**Recommended Option:** {Option Name}

**Recommendation Confidence:** {High/Medium/Low based on robustness assessment}

**Supporting Evidence:**
- Weighted score: {score} (margin of {points} over runner-up)
- Leads in {N} of {total} criteria
- Sensitivity analysis: {robust/conditional/knife-edge}

**Rationale:**
{2-3 paragraphs explaining why this option is recommended, tying back to business priorities and criteria weights}

**Key Tradeoffs Accepted:**
- {tradeoff 1}
- {tradeoff 2}

**Conditions / Caveats:**
- If {condition}, reconsider {alternative}
- If {condition}, reconsider {alternative}

**Dissenting Views (if any):**
- {perspective and its merit}
```

### 7. Present MENU OPTIONS

**Content Presentation:**
"Here's the final recommendation with full supporting evidence.

**Here's what I'll add to the document:**
[Show the complete recommendation content]

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: `{advancedElicitationTask}` to explore recommendation nuances
- IF P: Read fully and follow: `{partyModeWorkflow}` to test with stakeholder perspectives
- IF C: Save content to `{outputFile}`, update frontmatter with `stepsCompleted: [1, 2, 3, 4, 5]`, then read fully and follow: `{nextStepFile}`
- IF Any other comments or queries: help user respond then redisplay menu

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [recommendation finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to complete the workflow.

---

## SUCCESS METRICS:

- Recommendation clearly stated with evidence from scoring
- Trade-offs explicitly documented and justified
- Conditions for changing the recommendation specified
- Minority opinions captured where applicable
- Recommendation confidence level stated
- User agrees with or has shaped the recommendation
- A/P/C menu presented and handled correctly
- Frontmatter updated with `stepsCompleted: [1, 2, 3, 4, 5]`

## FAILURE MODES:

- Recommendation that contradicts the scoring data without explanation
- Not documenting trade-offs accepted
- Not specifying conditions for change
- Ignoring knife-edge factors in the recommendation framing
- Overstating confidence when sensitivity analysis shows fragility

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
