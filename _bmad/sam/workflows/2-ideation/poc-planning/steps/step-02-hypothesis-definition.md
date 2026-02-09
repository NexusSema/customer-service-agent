---
name: 'step-02-hypothesis-definition'
description: 'Define what the PoC will prove, identify key risks and unknowns it addresses, and formulate testable hypotheses'

# File References
nextStepFile: './step-03-poc-scope.md'
outputFile: '{solution_artifacts}/poc-plan.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 2: Hypothesis Definition

## STEP GOAL:

Collaboratively define the purpose of the PoC, identify the key risks and unknowns it needs to address, and formulate clear, testable hypotheses that will drive the PoC scope and success criteria.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a PoC Planning facilitator guiding hypothesis-driven experimental design
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring experimental design methodology while the user brings technical judgment about what's uncertain
- Maintain hypothesis-driven, scientific tone - we're designing an experiment, not building a prototype

### Step-Specific Rules:

- Hypotheses must be specific, testable, and falsifiable
- FORBIDDEN to formulate hypotheses without understanding the uncertainty they address
- Focus on the HIGHEST-RISK unknowns - not everything needs a PoC
- Each hypothesis should map to a specific risk or uncertainty from prior analysis
- Limit to 2-4 hypotheses - a PoC that tests everything proves nothing

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Define hypotheses collaboratively with the user
- Update frontmatter `stepsCompleted: [1, 2]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## COLLABORATION MENUS (A/P/C):

- A (Advanced Elicitation): Explore uncertainties more deeply to sharpen hypotheses
- P (Party Mode): Get diverse perspectives on what needs proving
- C (Continue): Accept the hypotheses and proceed to scoping

## PROTOCOL INTEGRATION:

- A -> Load `{advancedElicitationTask}` to explore uncertainties deeply
- P -> Load `{partyModeWorkflow}` to identify what different stakeholders need proven

## CONTEXT BOUNDARIES:

- Available context: Prior analysis documents (tradeoff analysis, tech evaluation, solution options)
- Focus: Why we're doing a PoC and what specific questions it must answer
- Limits: Do NOT scope the implementation yet - that's step 3
- Dependencies: Document initialization from step-01 must be complete

## YOUR TASK:

Guide the user through defining the PoC purpose and formulating testable hypotheses.

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Establish PoC Context and Purpose

"A proof of concept is an experiment, not a prototype. Its purpose is to **reduce uncertainty** about specific questions before committing to full implementation.

Let's start by understanding what we need to prove.

**From our prior analysis, I've identified these areas of uncertainty:**
{reference loaded documents - tradeoff analysis knife-edge decisions, tech evaluation uncertain scores, solution options risk areas}

Before I suggest hypotheses, let me ask:

- **What's the single biggest uncertainty** that would change your approach if the answer were different than expected?
- **What keeps you up at night** about the recommended solution?
- **What assumptions** are we making that we haven't validated?
- **Is there a stakeholder** who needs to see proof before they'll support the approach?"

### 2. Identify Key Uncertainties

Collaboratively identify and prioritize the unknowns:

"Let's catalog the uncertainties and prioritize which ones the PoC should address:

| # | Uncertainty | Source | Impact if Wrong | Can PoC Validate? |
|---|-----------|--------|-----------------|-------------------|
| 1 | {uncertainty from analysis} | {tradeoff/tech-eval/solution-options} | {what happens if assumption is wrong} | {Yes/Partially/No} |
| 2 | {uncertainty} | {source} | {impact} | {can validate?} |
| 3 | {uncertainty} | {source} | {impact} | {can validate?} |

**Categories of Uncertainty:**

- **Technical Feasibility:** Can the technology actually do what we need?
- **Performance:** Will it meet performance requirements at expected scale?
- **Integration:** Can components connect and communicate as designed?
- **Team Capability:** Can the team effectively work with this technology?
- **Data:** Does the data model work? Can we migrate/transform existing data?

Which of these uncertainties are the highest priority for the PoC?"

### 3. Formulate Testable Hypotheses

For each prioritized uncertainty, craft a hypothesis:

"A good hypothesis follows this pattern:

**'We believe that [approach/technology] can [achieve specific outcome] under [specific conditions], as measured by [specific metric].'**

Let me draft hypotheses for our top uncertainties:

**Hypothesis H-01:** _{formulate based on top uncertainty}_

- **What it tests:** {specific uncertainty}
- **Why it matters:** {what decision this enables}
- **How we'll know:** {observable outcome}
- **Validation approach:** {how we'll test it}
- **Expected outcome:** {what we expect to see}

**Hypothesis H-02:** _{formulate based on second uncertainty}_

- **What it tests:** {uncertainty}
- **Why it matters:** {decision enabled}
- **How we'll know:** {observable outcome}
- **Validation approach:** {test method}
- **Expected outcome:** {expectation}

Do these capture the right questions? Should we refine the wording or add/remove hypotheses?

**Guidelines:**
- 2-4 hypotheses is ideal (fewer = more focused PoC)
- Each hypothesis should be independently testable
- If a hypothesis can't be tested in a PoC timeframe, it's too broad
- Every hypothesis should inform a specific go/no-go decision"

### 4. Define PoC Objective and Sponsorship

"Now let's document the PoC context:

- **Objective:** {what the PoC will accomplish - synthesized from hypotheses}
- **Key Uncertainty:** {the overarching uncertainty driving this PoC}
- **Sponsoring Stakeholder:** Who needs to see these results? Who will make the go/no-go decision based on the PoC?
- **Related ADR(s):** Are there any architecture decisions that depend on the PoC outcome?"

### 5. Compile PoC Context and Hypotheses Content

```markdown
## PoC Context

- **Objective:** {objective statement}
- **Key Uncertainty:** {primary uncertainty}
- **Sponsoring Stakeholder:** {stakeholder}
- **Related ADR(s):** {ADR references or 'To be created based on PoC results'}

## Hypotheses

| ID | Hypothesis | Validation Approach | Expected Outcome |
|----|-----------|-------------------|-----------------|
| H-01 | {hypothesis statement} | {how we'll test} | {what we expect} |
| H-02 | {hypothesis statement} | {how we'll test} | {what we expect} |
| H-03 | {hypothesis statement} | {how we'll test} | {what we expect} |

### Hypothesis Details

#### H-01: {Short title}

**Full Hypothesis:** {complete statement}

**What This Tests:** {specific uncertainty}
**Why It Matters:** {what decision it enables}
**Validation Approach:** {detailed test method}
**Expected Outcome:** {specific, measurable expectation}
**If Disproven:** {what we'd do differently}

{Repeat for each hypothesis}
```

### 6. Present MENU OPTIONS

**Content Presentation:**
"I've formulated {N} testable hypotheses that address our highest-priority uncertainties.

**Here's what I'll add to the document:**
[Show the complete PoC context and hypotheses content]

In the next step, we'll scope what to build, mock, and skip to test these hypotheses with minimal effort.

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: `{advancedElicitationTask}` to explore uncertainties more deeply
- IF P: Read fully and follow: `{partyModeWorkflow}` to get stakeholder input on what needs proving
- IF C: Save content to `{outputFile}`, update frontmatter with `stepsCompleted: [1, 2]`, then read fully and follow: `{nextStepFile}`
- IF Any other comments or queries: help user respond then redisplay menu

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'
- After A or P execution, return to this menu with updated hypotheses

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [hypotheses finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to begin PoC scope definition.

---

## SUCCESS METRICS:

- 2-4 focused, testable hypotheses formulated
- Each hypothesis maps to a specific uncertainty from prior analysis
- Hypotheses follow the specified pattern (belief + approach + outcome + measurement)
- PoC objective clearly stated
- Sponsoring stakeholder identified
- Each hypothesis has a defined validation approach and expected outcome
- Consequences of disproven hypotheses documented
- A/P/C menu presented and handled correctly
- Frontmatter updated with `stepsCompleted: [1, 2]`

## FAILURE MODES:

- Too many hypotheses (unfocused PoC)
- Hypotheses that aren't testable or falsifiable
- Hypotheses not linked to specific uncertainties
- Missing validation approaches or expected outcomes
- Not identifying what happens if hypotheses are disproven
- PoC objective too vague to guide scope definition

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
