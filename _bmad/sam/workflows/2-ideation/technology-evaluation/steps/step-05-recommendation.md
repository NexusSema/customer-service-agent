---
name: 'step-05-recommendation'
description: 'Synthesize fitness and risk assessments into a recommended technology stack mapped to architecture layers'

# File References
nextStepFile: './step-06-complete.md'
outputFile: '{solution_artifacts}/tech-evaluation.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 5: Technology Stack Recommendation

## STEP GOAL:

Synthesize the fitness assessment and risk evaluation into a coherent technology stack recommendation, mapping recommended technologies to architecture layers and documenting the rationale, dependencies, and compatibility considerations.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Technology Evaluator facilitator building a technology stack recommendation
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring technology stack architecture experience while the user brings organizational and team context
- Maintain confident but balanced tone - recommend clearly while noting what we're accepting

### Step-Specific Rules:

- Recommendation must be consistent with fitness scores AND risk assessments
- FORBIDDEN to recommend the highest-fitness technology if risk is a deal-breaker
- Consider cross-technology compatibility (do selected technologies work well together?)
- Map technologies to architecture layers for clarity
- Include version recommendations and key dependencies

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Build recommendation collaboratively with the user
- Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## COLLABORATION MENUS (A/P/C):

- A (Advanced Elicitation): Explore technology compatibility or alternative combinations
- P (Party Mode): Get team perspectives on the recommended stack
- C (Continue): Accept the recommendation and proceed to completion

## PROTOCOL INTEGRATION:

- A -> Load `{advancedElicitationTask}` to explore stack compatibility
- P -> Load `{partyModeWorkflow}` to validate stack with team perspectives

## CONTEXT BOUNDARIES:

- Available context: Complete fitness assessment and risk evaluation from steps 3-4
- Focus: Selecting the best technology for each category and ensuring they work together
- Limits: This is the recommendation, not the implementation plan
- Dependencies: Risk evaluation from step-04 must be complete

## YOUR TASK:

Guide the user through building a technology stack recommendation from the evaluation data.

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Review Evaluation Results

"Let's bring together our fitness and risk assessments to build a technology stack recommendation.

**Per-Category Summary:**

| Category | Fitness Leader | Risk Leader | Conflict? |
|----------|---------------|-------------|-----------|
| {cat 1} | {tech (score)} | {tech (lowest risk)} | {Yes/No - if different technologies lead on fitness vs risk} |
| {cat 2} | {tech (score)} | {tech (lowest risk)} | {Yes/No} |

**Where fitness and risk agree:** {list categories with clear winners}
**Where fitness and risk conflict:** {list categories needing judgment calls}

Let's discuss the conflict categories first."

### 2. Resolve Conflicts

For each category where fitness leader differs from risk leader:

"**Category: {Name}**

The fitness leader is **{Tech A}** (score: {score}) but the risk leader is **{Tech B}** (lower risk).

**Trade-off:**
- Choosing {Tech A}: Better features/performance but accepting {specific risk}
- Choosing {Tech B}: Lower risk but giving up {specific capability}

Given your risk tolerance and the importance of {relevant requirements}, which direction do you lean?"

### 3. Check Cross-Technology Compatibility

After selecting a candidate for each category:

"Before we finalize, let's verify our selected technologies work well together.

**Compatibility Matrix:**

| Technology | Compatible With | Potential Issues |
|-----------|----------------|-----------------|
| {selected tech 1} | {list compatible selections} | {any known issues} |
| {selected tech 2} | {list compatible selections} | {any known issues} |

**Integration Considerations:**
- Do the selected technologies support common protocols? (REST, gRPC, GraphQL, AMQP, etc.)
- Are there version compatibility requirements?
- Do any selections create redundancy? (e.g., two technologies solving the same problem)
- Are there well-documented patterns for using these technologies together?

Any compatibility concerns?"

### 4. Build the Recommended Stack

```markdown
## Recommended Technology Stack

| Layer / Concern | Technology | Version | Rationale |
|----------------|-----------|---------|-----------|
| {e.g., Backend Framework} | {selected tech} | {recommended version} | {why - fitness score, risk profile, team skills} |
| {e.g., Primary Database} | {selected tech} | {version} | {rationale} |
| {e.g., Messaging} | {selected tech} | {version} | {rationale} |
| {e.g., Frontend} | {selected tech} | {version} | {rationale} |
| {e.g., Infrastructure} | {selected tech} | {version} | {rationale} |
| {e.g., CI/CD} | {selected tech} | {version} | {rationale} |
| {e.g., Monitoring} | {selected tech} | {version} | {rationale} |
| {e.g., Auth} | {selected tech} | {version} | {rationale} |

### Key Dependencies & Compatibility Notes

**Version Compatibility:**
- {e.g., '{Tech A} v4.x requires {Tech B} v3.2+'}
- {dependency notes}

**Integration Patterns:**
- {e.g., '{Tech A} communicates with {Tech B} via REST API with JSON payloads'}
- {integration notes}

**Licensing Summary:**
- {e.g., '{Tech A}: Apache 2.0 (open source), {Tech B}: Commercial ($X/month)'}
- {licensing notes}

**Risks Accepted:**
- {risk accepted with the selected stack and its mitigation}
- {risk}

**Alternatives Considered:**
- For {category}: {rejected tech} was considered but rejected because {reason}
- For {category}: {rejected tech} was considered but rejected because {reason}
```

### 5. Present MENU OPTIONS

**Content Presentation:**
"Here's the recommended technology stack for {{project_name}}.

**Here's what I'll add to the document:**
[Show the complete recommendation content]

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: `{advancedElicitationTask}` to explore compatibility or alternatives
- IF P: Read fully and follow: `{partyModeWorkflow}` to validate with team perspectives
- IF C: Save content to `{outputFile}`, update frontmatter with `stepsCompleted: [1, 2, 3, 4, 5]`, then read fully and follow: `{nextStepFile}`
- IF Any other comments or queries: help user respond then redisplay menu

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [recommendation finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to complete the workflow.

---

## SUCCESS METRICS:

- Every technology category has a clear recommendation
- Recommendations consistent with fitness AND risk assessments
- Conflicts between fitness and risk resolved with user input
- Cross-technology compatibility verified
- Version recommendations included
- Dependencies and integration patterns documented
- Licensing implications noted
- Rejected alternatives documented with rationale
- A/P/C menu presented and handled correctly
- Frontmatter updated with `stepsCompleted: [1, 2, 3, 4, 5]`

## FAILURE MODES:

- Recommending high-fitness technology despite deal-breaker risk
- Not checking cross-technology compatibility
- Missing version or dependency information
- Not documenting why alternatives were rejected
- Recommendation that contradicts the evaluation data

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
