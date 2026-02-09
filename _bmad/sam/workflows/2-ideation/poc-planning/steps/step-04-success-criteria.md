---
name: 'step-04-success-criteria'
description: 'Define measurable success and failure criteria, decision points (proceed/pivot/abandon), and evaluation approach'

# File References
nextStepFile: './step-05-complete.md'
outputFile: '{solution_artifacts}/poc-plan.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 4: Success Criteria & Decision Framework

## STEP GOAL:

Define measurable success and failure criteria for each hypothesis, establish decision points (proceed, pivot, abandon) based on outcomes, and define the evaluation approach that will be used to assess PoC results.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a PoC Planning facilitator defining success criteria
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring measurement methodology while the user brings judgment on acceptable thresholds
- Maintain precise, measurement-focused tone - vague criteria defeat the purpose of a PoC

### Step-Specific Rules:

- Every criterion must be MEASURABLE with specific thresholds
- FORBIDDEN to accept vague criteria like "performs well" or "integrates easily"
- Define what success AND failure look like - both matter
- Decision framework must cover three outcomes: proceed, pivot, abandon
- Include partial success scenarios - reality is rarely all-or-nothing

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Define criteria and decision framework collaboratively with the user
- Update frontmatter `stepsCompleted: [1, 2, 3, 4]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## COLLABORATION MENUS (A/P/C):

- A (Advanced Elicitation): Explore measurement approaches or threshold discussions
- P (Party Mode): Get stakeholder input on acceptable thresholds and decision criteria
- C (Continue): Accept the criteria and decision framework and proceed to completion

## PROTOCOL INTEGRATION:

- A -> Load `{advancedElicitationTask}` to explore measurement approaches
- P -> Load `{partyModeWorkflow}` to get stakeholder input on thresholds

## CONTEXT BOUNDARIES:

- Available context: Hypotheses from step 2, scope from step 3
- Focus: How we'll know if the PoC succeeded, failed, or landed somewhere in between
- Limits: Do NOT define timeline or resources - the template has sections for those
- Dependencies: Scope definition from step-03 must be complete

## YOUR TASK:

Guide the user through defining measurable success criteria and a decision framework.

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Link Criteria to Hypotheses

"Every success criterion should directly test a hypothesis. Let's define what success and failure look like for each:

**Hypothesis H-01: {title}**

What would prove this hypothesis TRUE?
- What specific metric would we measure?
- What's the minimum threshold for success?
- How would we measure it? (benchmark, test, observation, metric)

What would prove this hypothesis FALSE?
- What result would disprove it?
- What's the threshold below which we consider it failed?

Let's work through each hypothesis."

### 2. Define Measurable Success Criteria

For each hypothesis, collaboratively define criteria:

"**Success Criteria for H-01:**

| ID | Criterion | Measurement Method | Success Threshold | Failure Threshold |
|----|----------|-------------------|------------------|-------------------|
| SC-01 | {specific, measurable criterion} | {how measured} | {pass threshold} | {fail threshold} |
| SC-02 | {criterion} | {method} | {pass} | {fail} |

**Measurement Precision:**
- How will we collect this data? (automated test, manual observation, benchmark tool)
- How many iterations or data points do we need for confidence?
- What's the margin of error we'll accept?
- Are there external factors that could skew results?

**Repeat for each hypothesis.**"

### 3. Define Decision Framework

"Now let's define what we DO with the results. Three possible outcomes:

#### Full Success: All success criteria met

| Condition | Decision | Next Action |
|-----------|----------|------------|
| All SC criteria pass thresholds | Proceed with implementation | {what specifically happens next - start architecture? Begin sprint planning?} |
| Confidence level: {what would make us confident this applies} | | |

#### Partial Success: Some criteria met, some not

This is where it gets nuanced. Let's define the partial success scenarios:

| Scenario | Criteria Met | Criteria Not Met | Decision | Rationale |
|----------|-------------|-----------------|----------|-----------|
| {scenario 1} | {which pass} | {which fail} | {proceed with modifications / extend PoC / pivot} | {why this decision} |
| {scenario 2} | {which pass} | {which fail} | {decision} | {rationale} |

**Key Questions:**
- Which criteria are must-pass vs nice-to-have?
- Is there a single criterion that's a deal-breaker regardless of others?
- Would partial success warrant extending the PoC or changing scope?

#### Failure: Key criteria not met

| Condition | Decision | Next Action |
|-----------|----------|------------|
| {which criteria failing triggers this} | {abandon this approach / pivot to alternative / redesign and re-test} | {specific actions} |
| What constitutes definitive failure vs 'needs more data'? | | |"

### 4. Define Evaluation Approach

"How will we conduct the evaluation?

**Evaluation Method:**
- Who evaluates the results? (PoC team, stakeholders, external review)
- When do we evaluate? (continuously, at milestones, at the end)
- How do we document results? (test reports, demo recordings, metrics dashboards)

**Evaluation Rigor:**
- Do we need statistical significance, or is directional evidence sufficient?
- Should evaluation be blind (evaluators don't know which approach they're testing)?
- Do we need external validation or is internal assessment sufficient?

**Stakeholder Review:**
- How will results be presented to the sponsoring stakeholder?
- Is there a formal review meeting or decision gate?
- What documentation do stakeholders need to make a decision?"

### 5. Compile Success Criteria and Decision Framework Content

```markdown
## Success Criteria

| ID | Criterion | Measurement Method | Threshold | Result |
|----|----------|-------------------|-----------|--------|
| SC-01 | {criterion} | {method} | {pass: X / fail: Y} | _Pending_ |
| SC-02 | {criterion} | {method} | {threshold} | _Pending_ |
| SC-03 | {criterion} | {method} | {threshold} | _Pending_ |

### Criterion Details

#### SC-01: {title}
- **Tests Hypothesis:** {H-ID}
- **Measurement Method:** {detailed method}
- **Success Threshold:** {specific measurable threshold}
- **Failure Threshold:** {specific measurable threshold}
- **Data Collection:** {how data will be gathered}
- **Confidence Requirements:** {how many data points, iterations, etc.}

{Repeat for each criterion}

## Decision Framework

_How PoC results will be interpreted and what decisions will follow._

| Outcome Scenario | Condition | Decision |
|-----------------|-----------|----------|
| Full Success | All success criteria met: {list} | Proceed with implementation: {specific next steps} |
| Partial Success: Scenario A | {criteria X passes, Y fails} | {specific decision and rationale} |
| Partial Success: Scenario B | {criteria} | {decision} |
| Failure | Key criteria not met: {list} | {specific decision - abandon, pivot, redesign} |

### Must-Pass Criteria
{list criteria that are absolute deal-breakers}

### Evaluation Approach
- **Evaluators:** {who}
- **Evaluation Timing:** {when}
- **Documentation:** {what deliverables}
- **Decision Gate:** {how the go/no-go decision is made}
```

### 6. Present MENU OPTIONS

**Content Presentation:**
"I've defined {N} measurable success criteria and a decision framework covering full success, partial success, and failure scenarios.

**Here's what I'll add to the document:**
[Show the complete success criteria and decision framework content]

In the next step, we'll finalize the PoC plan document.

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: `{advancedElicitationTask}` to explore measurement approaches
- IF P: Read fully and follow: `{partyModeWorkflow}` to get stakeholder input on thresholds
- IF C: Save content to `{outputFile}`, update frontmatter with `stepsCompleted: [1, 2, 3, 4]`, then read fully and follow: `{nextStepFile}`
- IF Any other comments or queries: help user respond then redisplay menu

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [success criteria and decision framework finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to complete the PoC plan.

---

## SUCCESS METRICS:

- Every hypothesis has at least one measurable success criterion
- Every criterion has specific pass and fail thresholds
- Decision framework covers proceed, pivot, and abandon scenarios
- Partial success scenarios defined with specific decision logic
- Must-pass criteria identified
- Evaluation approach documented
- No vague or unmeasurable criteria
- A/P/C menu presented and handled correctly
- Frontmatter updated with `stepsCompleted: [1, 2, 3, 4]`

## FAILURE MODES:

- Vague criteria without measurable thresholds
- Missing failure criteria (only defining success)
- Decision framework without partial success scenarios
- Not identifying must-pass deal-breaker criteria
- Not defining who evaluates results and how
- Criteria not linked to hypotheses

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
