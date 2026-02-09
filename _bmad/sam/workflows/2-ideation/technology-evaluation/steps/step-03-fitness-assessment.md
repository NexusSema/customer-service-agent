---
name: 'step-03-fitness-assessment'
description: 'Evaluate each candidate technology against fitness criteria including feature completeness, integration capability, learning curve, team skills, licensing, and ecosystem'

# File References
nextStepFile: './step-04-risk-evaluation.md'
outputFile: '{solution_artifacts}/tech-evaluation.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 3: Fitness Assessment

## STEP GOAL:

Evaluate each candidate technology against fitness criteria including feature completeness, integration capability, learning curve, team skills alignment, licensing model, and community/ecosystem health, using the scoring guides from the loaded evaluation criteria data.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Technology Evaluator facilitator conducting structured fitness assessment
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring evaluation methodology while the user brings hands-on technology experience
- Maintain objective, evidence-based tone - present data, not opinions

### Step-Specific Rules:

- Use the scoring guides from tech-evaluation-criteria.csv for consistent scoring
- Work category-by-category, evaluating all candidates in a category together
- FORBIDDEN to score without referencing the scoring guide for each criterion
- The user's team experience is a critical input - always ask about familiarity
- Differentiate between what you know and what needs hands-on validation

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Assess fitness collaboratively with the user, category by category
- Update frontmatter `stepsCompleted: [1, 2, 3]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## COLLABORATION MENUS (A/P/C):

- A (Advanced Elicitation): Deep-dive into a specific technology's fitness
- P (Party Mode): Get team members' perspectives on technology fitness
- C (Continue): Accept the fitness assessment and proceed to risk evaluation

## PROTOCOL INTEGRATION:

- A -> Load `{advancedElicitationTask}` to deeply explore a technology's capabilities
- P -> Load `{partyModeWorkflow}` to get diverse team input on technology experience

## CONTEXT BOUNDARIES:

- Available context: Candidate technologies from step 2, evaluation criteria CSV with scoring guides
- Focus: Evaluating fitness of each candidate against defined criteria
- Limits: Do NOT assess risks (that's step 4) or make recommendations (that's step 5)
- Dependencies: Technology landscape scan from step-02 must be complete

## YOUR TASK:

Guide the user through evaluating each candidate technology against fitness criteria.

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Present the Fitness Assessment Framework

"Now let's evaluate how well each candidate fits our needs. I'll use the evaluation criteria we loaded earlier, which cover:

**Fitness Criteria (from reference data):**

| Criterion | Category | What We're Measuring |
|----------|----------|---------------------|
| Feature Completeness | features | Does it do what we need natively? |
| API & Extension Points | features | Can we extend and integrate with it? |
| Data Model Flexibility | features | Does it handle our data needs? |
| Native Integration Support | integration | Pre-built connectors for our ecosystem? |
| Standards Compliance | integration | Open standards vs proprietary? |
| Community & Ecosystem | ecosystem | How healthy is the community? |
| Documentation Quality | ecosystem | Can the team learn it effectively? |
| Licensing Cost Model | cost | Is it affordable at our scale? |
| Operational Overhead | cost | How much effort to run it? |

Each criterion has a 1-5 scoring guide. I'll show the guide as we score.

Let's work through one technology category at a time."

### 2. Assess Each Technology Category

For each category identified in step 2, evaluate all candidates together:

"**Category: {Category Name}**

Candidates: {list candidate technologies}

Let me assess each candidate against the fitness criteria. For each, I'll reference the scoring guide and suggest a score based on what I know. You adjust based on your experience.

**Team Skills Check First:**
Before we score, how would you rate your team's familiarity with each candidate?
- {Candidate 1}: {ask user}
- {Candidate 2}: {ask user}
- {Candidate 3}: {ask user}

Now let's score:"

For each criterion in the evaluation criteria:

"**{Criterion Name}** ({category})
*Scoring Guide:* {show the scoring guide from the CSV}

| Technology | Score (1-5) | Evidence |
|-----------|-------------|---------|
| {Candidate 1} | {score} | {specific evidence - feature list, API docs, community metrics} |
| {Candidate 2} | {score} | {specific evidence} |
| {Candidate 3} | {score} | {specific evidence} |

Do these scores align with your experience?"

### 3. Build the Fitness Assessment Matrix

After scoring all categories, compile the per-category matrices:

For each technology category:

```markdown
### Fitness Assessment: {Category Name}

| Criterion | Weight | {Tech A} | {Tech B} | {Tech C} |
|-----------|--------|----------|----------|----------|
| Feature Completeness | {w} | {score} | {score} | {score} |
| API & Extension Points | {w} | {score} | {score} | {score} |
| Data Model Flexibility | {w} | {score} | {score} | {score} |
| Native Integration Support | {w} | {score} | {score} | {score} |
| Standards Compliance | {w} | {score} | {score} | {score} |
| Community & Ecosystem | {w} | {score} | {score} | {score} |
| Documentation Quality | {w} | {score} | {score} | {score} |
| Licensing Cost Model | {w} | {score} | {score} | {score} |
| Operational Overhead | {w} | {score} | {score} | {score} |
| **Weighted Total** | | **{total}** | **{total}** | **{total}** |

**Category Leader:** {technology} with {score}
**Key Differentiator:** {what sets the leader apart}
**Notable Gaps:** {any technologies with critical low scores}
```

### 4. Cross-Category Summary

"**Fitness Assessment Summary Across All Categories:**

| Category | Leader | Score | Runner-Up | Score | Key Insight |
|----------|--------|-------|-----------|-------|-------------|
| {Cat 1} | {tech} | {score} | {tech} | {score} | {insight} |
| {Cat 2} | {tech} | {score} | {tech} | {score} | {insight} |

**Areas of Confidence:** {categories where a clear winner emerged}
**Areas of Uncertainty:** {categories where scores are close or evidence is thin}
**Team Skills Impact:** {where team familiarity significantly influenced scoring}"

### 5. Compile Fitness Assessment Content

Prepare the complete fitness assessment section for the document, replacing the template placeholder.

### 6. Present MENU OPTIONS

**Content Presentation:**
"I've completed the fitness assessment across {N} categories with {M} total technology candidates.

**Here's what I'll add to the document:**
[Show the complete fitness assessment content]

In the next step, we'll evaluate risks including vendor lock-in, maturity, talent availability, and security posture.

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: `{advancedElicitationTask}` to deep-dive into a specific technology
- IF P: Read fully and follow: `{partyModeWorkflow}` to get team perspectives on technology experience
- IF C: Save content to `{outputFile}`, update frontmatter with `stepsCompleted: [1, 2, 3]`, then read fully and follow: `{nextStepFile}`
- IF Any other comments or queries: help user respond then redisplay menu

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'
- After A or P execution, return to this menu with updated scores

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [fitness assessment finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to begin risk evaluation.

---

## SUCCESS METRICS:

- Every candidate scored against every fitness criterion
- Scoring guides from CSV referenced for consistency
- Team skills/familiarity factored into assessment
- Scores supported by specific evidence
- Per-category leaders identified
- Cross-category summary provided
- Areas of uncertainty flagged
- A/P/C menu presented and handled correctly
- Frontmatter updated with `stepsCompleted: [1, 2, 3]`

## FAILURE MODES:

- Scoring without referencing the scoring guides
- Not asking about team familiarity and skills
- Scores without evidence or rationale
- Skipping criteria for some technologies
- Making recommendations during fitness assessment (too early)
- Not flagging areas where evidence is thin

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
