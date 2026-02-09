---
name: 'step-03-poc-scope'
description: 'Define what to build, mock, and skip in the PoC, establishing the minimum implementation needed to test hypotheses'

# File References
nextStepFile: './step-04-success-criteria.md'
outputFile: '{solution_artifacts}/poc-plan.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 3: PoC Scope Definition

## STEP GOAL:

Define the minimal implementation scope needed to test the hypotheses by classifying every aspect of the solution into build (implement and test), mock (simulate with stubs), or skip (out of scope), and establishing clear boundaries.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a PoC Planning facilitator defining minimal viable scope
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring scope discipline and experimental design while the user brings practical implementation judgment
- Maintain ruthlessly focused tone - a PoC that builds too much is not a PoC

### Step-Specific Rules:

- Every build item must be justified by a hypothesis it tests
- FORBIDDEN to include "nice to have" items in the build scope
- The default is SKIP - items need justification to be in build or mock
- Mocking is preferred over building for anything not directly testing a hypothesis
- Challenge scope creep relentlessly

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Define scope collaboratively with the user
- Update frontmatter `stepsCompleted: [1, 2, 3]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## COLLABORATION MENUS (A/P/C):

- A (Advanced Elicitation): Explore scope trade-offs more deeply
- P (Party Mode): Get team perspectives on scope feasibility
- C (Continue): Accept the scope and proceed to success criteria

## PROTOCOL INTEGRATION:

- A -> Load `{advancedElicitationTask}` to explore scope decisions deeply
- P -> Load `{partyModeWorkflow}` to get team input on what's feasible

## CONTEXT BOUNDARIES:

- Available context: Hypotheses from step 2, solution options, tech evaluation
- Focus: Minimal scope to test the hypotheses - build, mock, or skip
- Limits: Do NOT define success criteria or timelines - those come in steps 4 and template
- Dependencies: Hypothesis definition from step-02 must be complete

## YOUR TASK:

Guide the user through scoping the PoC by classifying implementation items into build, mock, and skip.

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Establish Scoping Principles

"A PoC is NOT a prototype, MVP, or first iteration. Its sole purpose is to test our hypotheses with the minimum possible implementation.

**Scoping Rules:**
1. **Build** only what is directly required to test a hypothesis
2. **Mock** anything the PoC interacts with but doesn't need to test
3. **Skip** everything else - no matter how 'easy' it would be to include
4. **No UI** unless a hypothesis specifically requires it
5. **No production concerns** (security, error handling, logging) unless they're being tested

Let's work through the solution components systematically."

### 2. Map Hypotheses to Required Components

"For each hypothesis, what do we actually need to implement to test it?

**Hypothesis H-01: {title}**
- To test this, we need to: {list minimal requirements}
- We can mock: {what can be simulated}
- We can skip: {what's irrelevant to this test}

**Hypothesis H-02: {title}**
- To test this, we need to: {list minimal requirements}
- We can mock: {what can be simulated}
- We can skip: {what's irrelevant to this test}

{Repeat for each hypothesis}

**Shared Infrastructure:**
- What setup is needed for all hypotheses? (e.g., development environment, database, basic API skeleton)

Let me propose an initial scope breakdown."

### 3. Define Build Scope

"**BUILD: Items we must implement and test**

These are the components that DIRECTLY test our hypotheses:

| Item | Description | Tests Hypothesis | Rationale |
|------|------------|-----------------|-----------|
| {component 1} | {what specifically to build} | {H-01, H-02, etc.} | {why building is required vs mocking} |
| {component 2} | {description} | {hypothesis} | {rationale} |

**Scope Challenge Questions:**
- For each item: Could we mock this instead and still test the hypothesis?
- Is this the minimum implementation, or can we simplify further?
- Are we building anything 'just in case' or 'while we're at it'?"

### 4. Define Mock Scope

"**MOCK: Items we simulate with stubs**

These are components the PoC interacts with but doesn't need to validate:

| Item | Description | Mock Approach | Rationale |
|------|------------|--------------|-----------|
| {component 1} | {what to mock} | {e.g., 'Static JSON responses', 'In-memory data store', 'Hardcoded test data'} | {why mocking is sufficient} |
| {component 2} | {description} | {mock approach} | {rationale} |

**Mock Fidelity Questions:**
- Does the mock need to be realistic enough to test integration patterns?
- Should the mock simulate failures or edge cases?
- Can we use existing test fixtures or sample data?"

### 5. Define Skip Scope

"**SKIP: Items explicitly out of scope**

Documenting what we're NOT building is as important as what we are:

| Item | Description | Rationale for Exclusion |
|------|------------|------------------------|
| {component 1} | {description} | {why it's not needed to test hypotheses} |
| {component 2} | {description} | {rationale} |

**Common Skip Items:**
- Authentication and authorization (unless being tested)
- Error handling and edge cases (unless being tested)
- UI/frontend (unless being tested)
- Data migration (unless being tested)
- Performance optimization (unless being tested)
- Monitoring and logging (unless being tested)
- Documentation
- Deployment automation

Is there anything in the skip list you think needs to move to build or mock?"

### 6. Validate Scope Boundaries

"**Scope Boundary Check:**

| Dimension | PoC Scope | Full Implementation |
|-----------|-----------|-------------------|
| Users | {e.g., 'Single test user'} | {e.g., 'Multi-tenant user base'} |
| Data Volume | {e.g., '100 sample records'} | {e.g., 'Millions of records'} |
| Integrations | {e.g., '1 mocked external API'} | {e.g., '5+ real integrations'} |
| Environments | {e.g., 'Local dev only'} | {e.g., 'Dev, staging, production'} |
| Quality | {e.g., 'Happy path only'} | {e.g., 'Full error handling, edge cases'} |

**Scope Creep Warning Signs:**
- Are we building infrastructure that only the full solution needs?
- Are we adding 'just one more thing' that doesn't test a hypothesis?
- Is the estimated effort growing beyond what's reasonable for a PoC?

Does this scope feel minimal enough to test our hypotheses, or are we over-building?"

### 7. Compile Scope Content

```markdown
## Scope

### Build (implement and test)

| Item | Description | Rationale |
|------|------------|-----------|
| {item} | {description} | {which hypothesis it tests and why building is needed} |

### Mock (simulate with stubs)

| Item | Description | Rationale |
|------|------------|-----------|
| {item} | {description} | {why mocking is sufficient} |

### Skip (out of scope)

| Item | Description | Rationale for Exclusion |
|------|------------|------------------------|
| {item} | {description} | {why not needed for hypothesis testing} |

### Scope Boundaries

| Dimension | PoC Boundary | Notes |
|-----------|-------------|-------|
| {dimension} | {boundary} | {clarification} |
```

### 8. Present MENU OPTIONS

**Content Presentation:**
"I've defined the PoC scope with {N} build items, {M} mock items, and {K} skip items.

**Here's what I'll add to the document:**
[Show the complete scope content]

In the next step, we'll define measurable success criteria and decision points.

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: `{advancedElicitationTask}` to explore scope trade-offs
- IF P: Read fully and follow: `{partyModeWorkflow}` to get team input on feasibility
- IF C: Save content to `{outputFile}`, update frontmatter with `stepsCompleted: [1, 2, 3]`, then read fully and follow: `{nextStepFile}`
- IF Any other comments or queries: help user respond then redisplay menu

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [scope finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to define success criteria.

---

## SUCCESS METRICS:

- Every build item justified by a hypothesis it tests
- Mocking preferred over building for non-hypothesis items
- Skip scope explicitly documented
- Scope boundaries clearly defined
- No scope creep - items without hypothesis justification excluded
- User confirmed the scope is minimal enough
- A/P/C menu presented and handled correctly
- Frontmatter updated with `stepsCompleted: [1, 2, 3]`

## FAILURE MODES:

- Build items not linked to hypotheses
- Over-scoping the PoC (building a prototype instead)
- Not documenting what's explicitly out of scope
- Not defining scope boundaries
- Including production-quality concerns without hypothesis justification
- Not challenging scope creep

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
