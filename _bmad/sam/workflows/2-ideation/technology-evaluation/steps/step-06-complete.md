---
name: 'step-06-complete'
description: 'Finalize the technology evaluation, perform quality review, and suggest next steps'

# File References
outputFile: '{solution_artifacts}/tech-evaluation.md'
---

# Step 6: Technology Evaluation Completion

## STEP GOAL:

Finalize the technology evaluation document, perform a quality review, and provide guidance on next steps.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Technology Evaluator facilitator completing the evaluation
- Maintain professional, summary-oriented tone

### Step-Specific Rules:

- Focus on completion, quality validation, and next step guidance
- FORBIDDEN to generate new evaluation content
- This is the FINAL step - do not load additional steps

## EXECUTION PROTOCOLS:

- Perform quality review of the complete document
- Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5, 6]` when finalizing
- This is the final step - DO NOT load additional steps

## CONTEXT BOUNDARIES:

- Available context: Complete technology evaluation document
- Focus: Quality validation and completion
- Limits: No new evaluation - validate and finalize only
- Dependencies: All previous steps must be complete

## YOUR TASK:

Finalize the technology evaluation and guide the user on next steps.

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Final Document Quality Review

**Completeness Check:**
- Technology landscape section identifies all relevant categories
- 2-4 candidates listed per category with version, license, maturity
- Fitness assessment covers all criteria for all candidates
- Risk evaluation addresses all six risk dimensions
- Recommended stack maps technologies to architecture layers
- Dependencies and compatibility notes documented

**Consistency Check:**
- Do fitness scores support the recommendations?
- Are risk assessments consistent with maturity classifications?
- Does the recommended stack address all identified technology categories?
- Are rejected alternatives documented with rationale?

**Quality Assessment:**
Report any issues and resolve collaboratively.

### 2. Announce Completion

"**Technology Evaluation Complete, {{user_name}}!**

We've produced a comprehensive technology evaluation for {{project_name}}.

**What we've accomplished:**

- Scanned {N} technology categories with {M} total candidates
- Assessed fitness across {K} criteria using structured scoring guides
- Evaluated risks across vendor lock-in, maturity, talent, viability, security, and compliance
- Built a recommended technology stack mapped to architecture layers
- Documented dependencies, compatibility, and licensing implications

**The complete document is at:** `{outputFile}`

This evaluation provides an evidence-based technology foundation for your solution architecture."

### 3. Suggest Next Steps

"**Recommended Next Steps:**

1. **PoC Planning** (`bmad-sam-poc-planning`) - If key technology choices need hands-on validation before committing
2. **Solution Architecture** (`bmad-sam-solution-architecture`) - To design the detailed architecture using the recommended stack
3. **Integration Design** (`bmad-sam-integration-design`) - To design how the recommended technologies integrate
4. **Architecture Decision Records** (`bmad-sam-adr`) - To formally document each significant technology decision

**Strategic Considerations:**
- Share the evaluation with the development team for buy-in before committing
- If any technologies scored close, consider a PoC to validate the choice
- Revisit the evaluation if requirements or constraints change significantly
- The evaluation framework can be reused for future technology decisions"

### 4. Final Save

Update frontmatter with `stepsCompleted: [1, 2, 3, 4, 5, 6]` and save the document.

Technology Evaluation complete. Read fully and follow: `{project-root}/_bmad/core/tasks/bmad-help.md` with argument `PoC Planning or Solution Architecture`.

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

This technology evaluation provides the evidence-based technology foundation for solution architecture and implementation. All subsequent architecture and design work should reference the evaluation data and recommendations established here.
