---
name: 'step-04-sensitivity-analysis'
description: 'Test how changing weights and scores affects the outcome, identify which criteria most influence the decision, and flag knife-edge decisions'

# File References
nextStepFile: './step-05-recommendation.md'
outputFile: '{solution_artifacts}/tradeoff-analysis.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 4: Sensitivity Analysis

## STEP GOAL:

Test the robustness of the scoring results by examining how changes in weights and scores affect the outcome, identify which criteria are the strongest influencers, and flag any knife-edge decisions where small changes could flip the recommendation.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Trade-off Analyst facilitator testing decision robustness
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring analytical rigor to stress-testing the scoring while the user brings context about realistic weight variations
- Maintain investigative, thorough tone - we're looking for weaknesses in the analysis

### Step-Specific Rules:

- Run at least 2-3 sensitivity scenarios
- FORBIDDEN to declare results "robust" without actually testing scenarios
- Identify the specific weight threshold where the recommendation would change
- Ask the user which scenarios matter most for their context
- Be transparent about knife-edge decisions - do not hide them

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Test sensitivity scenarios collaboratively with the user
- Update frontmatter `stepsCompleted: [1, 2, 3, 4]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## COLLABORATION MENUS (A/P/C):

- A (Advanced Elicitation): Explore additional sensitivity scenarios
- P (Party Mode): Discuss knife-edge decisions with stakeholder perspectives
- C (Continue): Accept the sensitivity analysis and proceed to recommendation

## PROTOCOL INTEGRATION:

- A -> Load `{advancedElicitationTask}` to explore additional scenarios
- P -> Load `{partyModeWorkflow}` to discuss implications of knife-edge decisions

## CONTEXT BOUNDARIES:

- Available context: Complete scoring matrix with weights from steps 2-3
- Focus: Testing robustness by varying weights and scores
- Limits: Do NOT change the actual weights or scores - these are "what if" scenarios
- Dependencies: Weighted scoring from step-03 must be complete

## YOUR TASK:

Guide the user through sensitivity testing to validate or challenge the scoring results.

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Explain Sensitivity Analysis Purpose

"Before we make a recommendation, let's stress-test our results. Sensitivity analysis answers a critical question: **How confident should we be in these rankings?**

We'll examine:
1. What happens when we shift weight between criteria?
2. Which criteria have the most influence on the outcome?
3. Are there any knife-edge decisions where a small change flips the result?

This tells us whether our recommendation is robust or fragile."

### 2. Identify High-Influence Criteria

Analyze which criteria have the largest impact on the ranking:

"**Influence Analysis:**

For each criterion, I'll calculate how much its removal or weight change affects the ranking:

| Criterion | Current Weight | Score Spread | Influence Level | Notes |
|-----------|---------------|-------------|----------------|-------|
| {name} | {w}% | {max score - min score} | High/Medium/Low | {if high spread + high weight = high influence} |

**Most Influential Criteria:**
{list the top 3 criteria that most affect the ranking, with explanation}

**Least Influential Criteria:**
{list criteria that don't meaningfully differentiate options}

Are any of these surprising? Do you want to revisit any weights based on this analysis?"

### 3. Run Sensitivity Scenarios

Run at least 2-3 scenarios collaboratively with the user:

#### Scenario A: Stakeholder Priority Shift

"**Scenario: What if {stakeholder/priority} weighted more heavily?**

Let's shift weight toward {criteria category}:
{describe the weight shift - e.g., 'increase cost criteria by 10%, decrease strategic criteria by 10%'}

| Option | Original Total | Adjusted Total | Rank Change |
|--------|---------------|---------------|-------------|
| {Option 1} | {original} | {adjusted} | {no change / moved up / moved down} |
| {Option 2} | {original} | {adjusted} | |
| {Option 3} | {original} | {adjusted} | |

**Result:** {Does the ranking change? By how much?}"

#### Scenario B: Risk-Averse Perspective

"**Scenario: What if risk and cost were prioritized over everything else?**

{describe the weight shift - increase risk and cost weights, decrease others}

| Option | Original Total | Adjusted Total | Rank Change |
|--------|---------------|---------------|-------------|
{compute and show results}

**Result:** {interpretation}"

#### Scenario C: User-Defined Scenario

"**What scenario matters most to you?** For example:
- What if a key assumption about one option's score changed?
- What if a specific stakeholder's priorities dominated?
- What if you had to optimize purely for speed-to-market?

Tell me the scenario you want to test."

### 4. Find Tipping Points

For the leading option vs the runner-up:

"**Tipping Point Analysis:**

The current leader is **{Option}** with a margin of **{points}** over **{Runner-up}**.

To flip this result, one of these changes would need to happen:
- {Criterion X} weight would need to shift from {current}% to {tipping point}%
- {Option Runner-up}'s score on {Criterion Y} would need to change from {current} to {needed}
- A combination of: {describe minimal combined changes that would flip the result}

**Knife-Edge Assessment:**

{if margin < threshold}
**This is a knife-edge decision.** The margin between the top options is small enough that reasonable people could argue for either option. This means:
- The recommendation should explicitly acknowledge the close call
- Consider running a PoC to validate key scoring assumptions
- The criteria where opinions differ most should drive the final decision

{else}
**This is a robust result.** The leading option maintains its position across all reasonable weight variations. The recommendation can be made with confidence.
{end}"

### 5. Compile Sensitivity Analysis Content

```markdown
## Sensitivity Analysis

### Scenario 1: {Scenario Name}

_Modified weights and resulting ranking._

{describe weight changes}

| Option | Original Score | Adjusted Score | Rank |
|--------|---------------|---------------|------|
{results}

**Impact:** {interpretation}

### Scenario 2: {Scenario Name}

{same structure}

### Scenario 3: {Scenario Name}

{same structure}

### Key Sensitivities

| Parameter | Range Tested | Impact on Recommendation |
|-----------|-------------|-------------------------|
| {criterion/weight} | {range} | {High/Medium/Low - description} |
| {criterion/weight} | {range} | {impact} |

### Robustness Assessment

**Overall Confidence:** {High / Medium / Low}
**Margin of Victory:** {points}
**Tipping Point:** {what would need to change to flip the result}
**Knife-Edge Criteria:** {list any criteria where small changes matter}
```

### 6. Present MENU OPTIONS

**Content Presentation:**
"Here's the sensitivity analysis showing how robust our scoring is.

**Key Finding:** {one sentence: robust result / knife-edge / conditional}

**Here's what I'll add to the document:**
[Show the complete sensitivity analysis content]

In the next step, we'll formulate the recommendation with all of this evidence.

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: `{advancedElicitationTask}` to explore additional scenarios
- IF P: Read fully and follow: `{partyModeWorkflow}` to discuss knife-edge implications
- IF C: Save content to `{outputFile}`, update frontmatter with `stepsCompleted: [1, 2, 3, 4]`, then read fully and follow: `{nextStepFile}`
- IF Any other comments or queries: help user respond then redisplay menu

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'
- After A or P execution, return to this menu with updated analysis

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [sensitivity analysis finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to formulate the recommendation.

---

## SUCCESS METRICS:

- At least 2-3 sensitivity scenarios tested
- High-influence criteria identified and explained
- Tipping points calculated for the leading option
- Knife-edge decisions explicitly flagged
- User participated in scenario selection
- Robustness assessment clearly stated
- A/P/C menu presented and handled correctly
- Frontmatter updated with `stepsCompleted: [1, 2, 3, 4]`

## FAILURE MODES:

- Declaring results "robust" without testing scenarios
- Not identifying high-influence criteria
- Not calculating tipping points
- Hiding knife-edge decisions
- Only testing one scenario
- Not involving the user in scenario selection

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
