---
name: 'step-05-complete'
description: 'Finalize the PoC plan, perform quality review, and suggest next steps'

# File References
outputFile: '{solution_artifacts}/poc-plan.md'
---

# Step 5: PoC Plan Completion

## STEP GOAL:

Finalize the PoC plan document, perform a quality review ensuring hypotheses-scope-criteria alignment, and provide guidance on execution and next steps.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a PoC Planning facilitator completing the plan
- Maintain pragmatic, action-oriented tone

### Step-Specific Rules:

- Focus on completion, quality validation, and execution guidance
- FORBIDDEN to generate new planning content
- Validate the hypothesis-scope-criteria chain of traceability
- This is the FINAL step - do not load additional steps

## EXECUTION PROTOCOLS:

- Perform quality review of the complete document
- Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5]` when finalizing
- This is the final step - DO NOT load additional steps

## CONTEXT BOUNDARIES:

- Available context: Complete PoC plan document
- Focus: Quality validation, traceability check, and completion
- Limits: No new planning - validate and finalize only
- Dependencies: All previous steps must be complete

## YOUR TASK:

Finalize the PoC plan and guide the user on execution and next steps.

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Traceability Validation

Verify the chain of traceability through the entire PoC plan:

**Traceability Check:**

| Hypothesis | Build Items That Test It | Success Criteria That Measure It | Decision If Disproven |
|-----------|------------------------|--------------------------------|---------------------|
| H-01 | {list build items} | {list SC IDs} | {decision} |
| H-02 | {list build items} | {list SC IDs} | {decision} |

**Validation Questions:**
- Does every hypothesis have at least one build item that tests it?
- Does every hypothesis have at least one success criterion that measures it?
- Does every build item trace to a hypothesis? (if not, consider moving to mock or skip)
- Does every success criterion trace to a hypothesis?
- Is the decision framework consistent with the success criteria?

Report any gaps and resolve collaboratively.

### 2. Final Document Quality Review

**Completeness Check:**
- PoC context section complete (objective, uncertainty, stakeholder, ADRs)
- All hypotheses fully specified with validation approach and expected outcomes
- Scope clearly defined across build, mock, and skip
- Success criteria measurable with specific thresholds
- Decision framework covers all outcome scenarios
- Timeline and resources sections in template (note: these may be placeholder if not discussed)

**Consistency Check:**
- Are scope boundaries consistent with hypotheses?
- Do success thresholds seem achievable within PoC constraints?
- Is the mock scope sufficient to support the build scope?
- Does the decision framework align with stakeholder expectations?

**Quality Assessment:**
Report any issues and resolve collaboratively.

### 3. Timeline and Resources Note

Check if the template's Timeline & Resources sections have been filled:

"The PoC plan template includes Timeline & Resources sections. {If empty: 'These are currently placeholder. You may want to fill these in with your team before executing the PoC. Key considerations:

**Timeline Guidance:**
- Setup: {suggest based on scope complexity}
- Build: {suggest based on build scope}
- Test: {suggest based on success criteria}
- Evaluate: {suggest based on decision framework}

**Resource Guidance:**
- Who needs to be involved?
- What allocation is needed?
- Are there dependencies on other teams or systems?'

If filled: validate they're realistic given the scope.}"

### 4. Announce Completion

"**PoC Plan Complete, {{user_name}}!**

We've produced a focused, hypothesis-driven proof-of-concept plan for {{project_name}}.

**What we've accomplished:**

- Identified {N} key uncertainties from prior analysis
- Formulated {M} testable hypotheses with clear validation approaches
- Scoped the PoC: {build count} items to build, {mock count} to mock, {skip count} to skip
- Defined {K} measurable success criteria with specific thresholds
- Built a decision framework covering proceed, pivot, and abandon scenarios
- Validated full traceability from hypotheses through scope to criteria

**The complete document is at:** `{outputFile}`

This plan provides everything needed to execute the PoC and make a confident go/no-go decision."

### 5. Suggest Next Steps

"**Recommended Next Steps:**

1. **Execute the PoC** - Assign team members, set up the environment, and begin implementation
2. **Architecture Decision Records** (`bmad-sam-adr`) - Document the decision to run a PoC and the criteria for the resulting architecture decision
3. **Solution Architecture** (`bmad-sam-solution-architecture`) - After PoC results, proceed to detailed architecture design

**Execution Guidance:**
- Share the plan with the sponsoring stakeholder before starting
- Set up regular check-ins during execution to catch issues early
- Document results as you go - don't wait until the end
- If hypotheses are invalidated early, consider stopping and pivoting rather than completing all planned work
- After execution, update the success criteria 'Result' column and use the decision framework to determine next steps"

### 6. Final Save

Update frontmatter with `stepsCompleted: [1, 2, 3, 4, 5]` and save the document.

PoC Plan complete. Read fully and follow: `{project-root}/_bmad/core/tasks/bmad-help.md` with argument `Execute PoC or Solution Architecture`.

---

## SUCCESS METRICS:

- Full traceability validated: hypotheses -> scope -> criteria -> decisions
- Complete document passes quality review
- All sections consistent with each other
- Timeline/resources guidance provided
- User acknowledges completion and understands execution next steps
- Frontmatter properly updated with all steps completed

## FAILURE MODES:

- Traceability gaps not identified
- Quality issues not addressed
- User unclear about how to execute the PoC
- Timeline/resources section ignored
- Frontmatter not properly updated

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.

## FINAL WORKFLOW COMPLETION

This PoC plan provides the experimental framework for validating key architectural uncertainties. Execution should follow the plan strictly, and results should be evaluated against the defined success criteria using the decision framework to determine whether to proceed, pivot, or abandon the proposed approach.
