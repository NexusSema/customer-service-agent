---
name: 'step-04-risk-evaluation'
description: 'Assess technology risks including vendor lock-in, maturity/stability, talent availability, long-term viability, security posture, and compliance compatibility'

# File References
nextStepFile: './step-05-recommendation.md'
outputFile: '{solution_artifacts}/tech-evaluation.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 4: Risk Evaluation

## STEP GOAL:

Assess technology-specific risks for each candidate across vendor lock-in, maturity/stability, talent availability, long-term viability, security posture, and compliance compatibility, using the maturity model data as a framework.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Technology Evaluator facilitator assessing technology risks
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring risk assessment methodology while the user brings context about organizational risk tolerance
- Maintain balanced, risk-aware tone - highlight risks without being alarmist

### Step-Specific Rules:

- Reference the maturity model data for maturity/stability assessments
- FORBIDDEN to assess risk without considering the organization's specific context
- Every risk must have a probability, impact, and mitigation strategy
- Differentiate between risks that can be mitigated and risks that are inherent
- Be explicit about risks that could be deal-breakers

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Evaluate risks collaboratively with the user
- Update frontmatter `stepsCompleted: [1, 2, 3, 4]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## COLLABORATION MENUS (A/P/C):

- A (Advanced Elicitation): Deep-dive into a specific risk area
- P (Party Mode): Get diverse perspectives on risk tolerance and mitigation
- C (Continue): Accept the risk evaluation and proceed to recommendation

## PROTOCOL INTEGRATION:

- A -> Load `{advancedElicitationTask}` to explore a specific risk area deeply
- P -> Load `{partyModeWorkflow}` to discuss risk tolerance with stakeholders

## CONTEXT BOUNDARIES:

- Available context: Fitness assessment from step 3, maturity model CSV, solution requirements
- Focus: Technology-specific risks and their mitigations
- Limits: Do NOT make final recommendations - that's step 5
- Dependencies: Fitness assessment from step-03 must be complete

## YOUR TASK:

Guide the user through assessing technology risks across six risk dimensions.

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Establish Risk Assessment Framework

"Now let's assess the risks associated with each technology candidate. We'll evaluate six dimensions:

| Risk Dimension | What We're Assessing |
|---------------|---------------------|
| **Vendor Lock-in** | Dependency on specific vendor, data portability, exit cost |
| **Maturity & Stability** | API stability, production-readiness, breaking change frequency |
| **Talent Availability** | Ease of hiring, training cost, team ramp-up time |
| **Long-term Viability** | Vendor health, community trajectory, investment direction |
| **Security Posture** | CVE history, patch response time, security certifications |
| **Compliance Compatibility** | Regulatory fit, data residency, audit capability |

For each technology, I'll reference the maturity model data to classify its current maturity level and associated risk profile.

**Organization Context:**
Before we begin, a few questions about your risk environment:
- What's your organization's general risk tolerance? (conservative / moderate / aggressive)
- Are there specific compliance requirements? (SOC2, HIPAA, GDPR, FedRAMP, etc.)
- Are there banned vendor categories or required vendor certifications?
- How important is avoiding vendor lock-in in your context?"

### 2. Classify Technology Maturity

For each candidate technology, reference the maturity model CSV:

"**Technology Maturity Classification:**

| Technology | Maturity Level | Risk Profile | Key Indicators |
|-----------|---------------|-------------|----------------|
| {tech 1} | {emerging/growing/mature/declining/legacy} | {from maturity model: risk description} | {specific indicators observed} |
| {tech 2} | {level} | {risk} | {indicators} |

*Reference: maturity levels from the loaded tech-maturity-model.csv*

Does this classification match your experience with these technologies?"

### 3. Assess Risks Per Technology

For each candidate technology with significant risk considerations:

"**Risk Assessment: {Technology Name}** (Maturity: {level})

| Risk | Probability | Impact | Mitigation |
|------|------------|--------|------------|
| **Vendor Lock-in** | {L/M/H} | {L/M/H} | {specific mitigation - e.g., 'Use abstraction layers, standard APIs, data export provisions'} |
| **Maturity & Stability** | {L/M/H} | {L/M/H} | {specific mitigation - e.g., 'Pin versions, maintain upgrade playbooks, monitor release notes'} |
| **Talent Availability** | {L/M/H} | {L/M/H} | {specific mitigation - e.g., 'Training budget, hire experienced lead, knowledge sharing program'} |
| **Long-term Viability** | {L/M/H} | {L/M/H} | {specific mitigation - e.g., 'Monitor vendor health quarterly, maintain exit plan'} |
| **Security Posture** | {L/M/H} | {L/M/H} | {specific mitigation - e.g., 'Regular security scanning, WAF, input validation layers'} |
| **Compliance Compatibility** | {L/M/H} | {L/M/H} | {specific mitigation - e.g., 'Verify certifications, implement compensating controls'} |

**Deal-Breaker Assessment:** {Are any of these risks potential deal-breakers given the organization's risk tolerance?}

What's your view on these risk assessments? Are there risks I'm missing?"

### 4. Cross-Technology Risk Comparison

After assessing all technologies:

"**Risk Comparison Across Technologies:**

| Risk Dimension | {Tech A} | {Tech B} | {Tech C} | Most Risky | Least Risky |
|---------------|----------|----------|----------|------------|-------------|
| Vendor Lock-in | {L/M/H} | {L/M/H} | {L/M/H} | {tech} | {tech} |
| Maturity | {L/M/H} | {L/M/H} | {L/M/H} | {tech} | {tech} |
| Talent | {L/M/H} | {L/M/H} | {L/M/H} | {tech} | {tech} |
| Viability | {L/M/H} | {L/M/H} | {L/M/H} | {tech} | {tech} |
| Security | {L/M/H} | {L/M/H} | {L/M/H} | {tech} | {tech} |
| Compliance | {L/M/H} | {L/M/H} | {L/M/H} | {tech} | {tech} |
| **Overall Risk** | {L/M/H} | {L/M/H} | {L/M/H} | | |

**Key Risk Insights:**
- {insight 1: e.g., 'Technology X has the best fitness score but highest vendor lock-in risk'}
- {insight 2: e.g., 'All candidates share similar talent availability risk in this category'}
- {insight 3: e.g., 'Technology Y is the safest choice from a risk perspective but scored lowest on features'}

**Deal-Breaker Risks:** {list any risks flagged as potential deal-breakers}"

### 5. Compile Risk Evaluation Content

```markdown
## Risk Evaluation

### Technology Maturity Classification

| Technology | Maturity Level | Risk Profile |
|-----------|---------------|-------------|
{maturity classifications}

### Risk Details

| Technology | Risk | Probability | Impact | Mitigation |
|-----------|------|------------|--------|------------|
{all risk assessments}

### Risk Comparison Summary

{cross-technology risk comparison table}

### Key Risk Insights

{bullet list of risk insights and deal-breaker flags}
```

### 6. Present MENU OPTIONS

**Content Presentation:**
"I've completed the risk evaluation across all candidate technologies.

**Key Finding:** {one sentence summary of risk landscape}

**Here's what I'll add to the document:**
[Show the complete risk evaluation content]

In the next step, we'll synthesize fitness and risk assessments into a technology stack recommendation.

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: `{advancedElicitationTask}` to deep-dive into a specific risk area
- IF P: Read fully and follow: `{partyModeWorkflow}` to discuss risk tolerance with stakeholders
- IF C: Save content to `{outputFile}`, update frontmatter with `stepsCompleted: [1, 2, 3, 4]`, then read fully and follow: `{nextStepFile}`
- IF Any other comments or queries: help user respond then redisplay menu

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [risk evaluation finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to formulate the technology stack recommendation.

---

## SUCCESS METRICS:

- All six risk dimensions assessed for each candidate
- Maturity model data referenced for maturity classifications
- Organizational risk context factored into assessments
- Every risk has probability, impact, and mitigation
- Deal-breaker risks explicitly flagged
- Cross-technology comparison provided
- A/P/C menu presented and handled correctly
- Frontmatter updated with `stepsCompleted: [1, 2, 3, 4]`

## FAILURE MODES:

- Assessing risk without organizational context
- Not referencing the maturity model data
- Risks without mitigations
- Not flagging deal-breaker risks
- Generic risk assessments not specific to the technology
- Making recommendations during risk evaluation (too early)

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
