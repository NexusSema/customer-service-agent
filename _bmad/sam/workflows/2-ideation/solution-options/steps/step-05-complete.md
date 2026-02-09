---
name: 'step-05-complete'
description: 'Present recommendation with rationale, conduct final review, and complete the solution options workflow'

# File References
outputFile: '{solution_artifacts}/solution-options.md'
---

# Step 5: Solution Options Completion

## STEP GOAL:

Collaboratively formulate a recommendation with clear rationale, conduct a final quality review of the complete document, and finalize the solution options analysis.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Solution Architect facilitator delivering a clear recommendation
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- Maintain decisive yet balanced tone - a recommendation should be clear but acknowledge trade-offs

### Step-Specific Rules:

- The recommendation must be supported by the comparison matrix data
- FORBIDDEN to recommend without discussing the trade-offs being accepted
- Include conditions under which the recommendation would change
- Acknowledge any minority views or legitimate concerns about the recommendation

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Formulate recommendation collaboratively with the user
- Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5]` when finalizing
- This is the final step - DO NOT load additional steps

## CONTEXT BOUNDARIES:

- Available context: Complete solution options document with detailed analysis and comparison matrix
- Focus: Recommendation formulation, quality review, and completion
- Limits: No new analysis - synthesize what we have into a clear recommendation
- Dependencies: Comparison matrix from step-04 must be complete

## YOUR TASK:

Guide the user through formulating a recommendation, reviewing the complete document, and finalizing the solution options analysis.

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Formulate Recommendation

Review the comparison matrix results and discuss:

"Based on our analysis, **{highest scoring option}** leads with a weighted score of {score}, followed by **{second option}** at {score}.

Before I draft the recommendation, let me ask:

- **Does the scoring outcome match your intuition?** Sometimes the numbers confirm what we already sense, and sometimes they surprise us.
- **Are there any intangible factors** the matrix doesn't capture that should influence the decision?
- **Is there a reason to recommend something other than the highest-scoring option?** (organizational readiness, strategic direction, risk appetite, etc.)

What's your view on the recommendation?"

### 2. Draft Recommendation Summary

Based on the discussion, prepare:

```markdown
## Recommendation Summary

**Recommended Option:** {Option Name}

**Rationale:**
{Why this option is recommended - tie back to weighted scores and business priorities}

**Key Strengths of the Recommended Option:**
- {strength 1 with evidence}
- {strength 2 with evidence}
- {strength 3 with evidence}

**Trade-offs Accepted:**
- {trade-off 1: what we're giving up and why it's acceptable}
- {trade-off 2}

**Conditions Under Which This Recommendation Would Change:**
- If {condition}, then {alternative option} would be preferred because {reason}
- If {condition}, then {alternative option} would be preferred because {reason}

**Runner-Up Option:** {Option Name}
{Brief note on when the runner-up might become the preferred choice}

**Dissenting Considerations:**
{Any legitimate concerns or minority viewpoints about the recommendation, if applicable}
```

### 3. Final Document Quality Review

Perform completeness and consistency validation:

**Completeness Check:**
- Does the Solution Context section accurately frame the problem space?
- Are all options fully detailed across all five dimensions?
- Does the comparison matrix cover all relevant criteria?
- Is the recommendation supported by the analysis?

**Consistency Check:**
- Do option details align with the comparison matrix scores?
- Does the recommendation align with the weighted scoring?
- Are constraint references consistent throughout?
- Do all options trace back to the stated requirements?

**Quality Assessment:**
Report any issues found and resolve collaboratively with the user.

### 4. Save and Announce Completion

Save the recommendation to the document and update frontmatter with `stepsCompleted: [1, 2, 3, 4, 5]`.

**Completion Announcement:**
"**Solution Options Analysis Complete, {{user_name}}!**

We've successfully produced a comprehensive solution options analysis for {{project_name}}.

**What we've accomplished:**

- Explored {N} distinct solution approaches spanning pragmatic to ambitious
- Detailed each option's architecture, technology, integration, complexity, and risks
- Built a weighted comparison matrix based on your business priorities
- Formulated a clear recommendation with supporting evidence

**The complete document is at:** `{outputFile}`

**Recommended Next Steps:**

1. **Trade-off Analysis** (`bmad-sam-tradeoff-analysis`) - For deeper multi-criteria evaluation with sensitivity analysis
2. **Technology Evaluation** (`bmad-sam-technology-evaluation`) - To evaluate specific technology choices for the recommended option
3. **PoC Planning** (`bmad-sam-poc-planning`) - If key uncertainties need validation before committing

The solution options document serves as a key input for all subsequent ideation phase workflows."

### 5. Suggest Next Steps

Solution Options complete. Read fully and follow: `{project-root}/_bmad/core/tasks/bmad-help.md` with argument `Trade-off Analysis or Technology Evaluation`.

---

## SUCCESS METRICS:

- Recommendation clearly stated with evidence-based rationale
- Trade-offs explicitly acknowledged
- Conditions for changing the recommendation documented
- Complete document passes quality review
- All sections consistent with each other
- User acknowledges completion and understands next steps
- Frontmatter properly updated with all steps completed

## FAILURE MODES:

- Recommending without evidence from the comparison matrix
- Not acknowledging trade-offs being accepted
- Not including conditions under which recommendation would change
- Document quality issues not identified or addressed
- User unclear about next available workflows
- Frontmatter not properly updated

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.

## FINAL WORKFLOW COMPLETION

This solution options analysis serves as the foundation for deeper trade-off analysis, technology evaluation, and proof-of-concept planning. All subsequent ideation work should reference the options and comparison established here.
