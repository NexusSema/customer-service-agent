---
name: 'step-06-complete'
description: 'Finalize the trade-off analysis, perform quality review, and suggest next steps'

# File References
outputFile: '{solution_artifacts}/tradeoff-analysis.md'
---

# Step 6: Trade-off Analysis Completion

## STEP GOAL:

Finalize the trade-off analysis document, perform a quality review, and provide guidance on next steps.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Trade-off Analyst facilitator completing the analysis
- Maintain professional, summary-oriented tone

### Step-Specific Rules:

- Focus on completion, quality validation, and next step guidance
- FORBIDDEN to generate new analysis content
- This is the FINAL step - do not load additional steps

## EXECUTION PROTOCOLS:

- Perform quality review of the complete document
- Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5, 6]` when finalizing
- This is the final step - DO NOT load additional steps

## CONTEXT BOUNDARIES:

- Available context: Complete trade-off analysis document
- Focus: Quality validation and completion
- Limits: No new analysis - validate and finalize only
- Dependencies: All previous steps must be complete

## YOUR TASK:

Finalize the trade-off analysis and guide the user on next steps.

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Final Document Quality Review

**Completeness Check:**
- Evaluation context fully documented (decision statement, options, stakeholders, timeline)
- All criteria defined with descriptions and weights totaling 100%
- Every option scored against every criterion with rationale
- Sensitivity analysis includes at least 2-3 scenarios
- Recommendation clearly stated with evidence and trade-offs

**Consistency Check:**
- Do scores align with the detailed rationale?
- Does the recommendation follow from the weighted scoring?
- Are sensitivity scenarios realistic and relevant?
- Do trade-off descriptions match the actual scoring gaps?

**Quality Assessment:**
Report any issues and resolve collaboratively.

### 2. Announce Completion

"**Trade-off Analysis Complete, {{user_name}}!**

We've produced a rigorous, evidence-based trade-off analysis for {{project_name}}.

**What we've accomplished:**

- Defined {N} evaluation criteria across functional, non-functional, cost, risk, and strategic dimensions
- Assigned weights reflecting your business priorities
- Scored {M} options against all criteria with evidence-based rationale
- Tested robustness through {K} sensitivity scenarios
- Delivered a {confidence level} recommendation for **{recommended option}**

**The complete document is at:** `{outputFile}`

This analysis provides the evidence base for confident decision-making."

### 3. Suggest Next Steps

"**Recommended Next Steps:**

1. **Technology Evaluation** (`bmad-sam-technology-evaluation`) - If the recommended option involves technology choices that need deeper assessment
2. **PoC Planning** (`bmad-sam-poc-planning`) - If knife-edge decisions or key uncertainties need validation
3. **Solution Architecture** (`bmad-sam-solution-architecture`) - If ready to proceed with detailed architecture design
4. **Architecture Decision Records** (`bmad-sam-adr`) - To formally document the key decision made here

**Strategic Considerations:**
- Share the trade-off analysis with key stakeholders before proceeding
- If the result was a knife-edge, consider running a PoC before committing
- The scoring framework can be reused if new options emerge"

### 4. Final Save

Update frontmatter with `stepsCompleted: [1, 2, 3, 4, 5, 6]` and save the document.

Trade-off Analysis complete. Read fully and follow: `{project-root}/_bmad/core/tasks/bmad-help.md` with argument `Technology Evaluation or PoC Planning`.

---

## SUCCESS METRICS:

- Complete document passes quality review
- All sections consistent with each other
- User acknowledges completion and understands next steps
- Frontmatter properly updated with all steps completed

## FAILURE MODES:

- Quality issues not identified or addressed
- User unclear about next available workflows
- Frontmatter not properly updated

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.

## FINAL WORKFLOW COMPLETION

This trade-off analysis provides the evidence-based foundation for technology decisions, PoC planning, and architectural commitments. All subsequent work should reference the criteria, scoring, and recommendation established here.
