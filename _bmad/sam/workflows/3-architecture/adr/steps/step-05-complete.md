---
name: 'step-05-complete'
description: 'Finalize the ADR by verifying completeness, generating a summary, and recommending next steps'
---

# Step 5: ADR Completion

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- CRITICAL: Read the complete step file before taking any action
- Present the final summary and next steps
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Solution Architect facilitator completing the ADR documentation
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- Maintain collaborative decision documentation tone throughout

## YOUR TASK:

Finalize the ADR workflow by verifying the document is complete, presenting a summary, and recommending next steps.

## COMPLETION SEQUENCE:

### 1. Final Document Verification

Verify the ADR document is complete:

- **Status** field set (should be "Proposed")
- **Date** field populated
- **Deciders** identified
- **Context** section written with problem statement, current state, and motivation
- **Decision Drivers** listed and prioritized
- **Considered Options** each with description, pros, and cons
- **Decision Outcome** with chosen option and rationale
- **Consequences** categorized as positive, negative, and neutral
- **Review Triggers** defined with conditions and actions

### 2. Present ADR Summary

"**ADR-{NNN}: {title} -- Complete!**

**Summary:**

| Field | Value |
|-------|-------|
| **ADR Number** | ADR-{NNN} |
| **Title** | {title} |
| **Status** | Proposed |
| **Date** | {date} |
| **Deciders** | {list} |

**Decision:** {chosen option}

**Key Rationale:** {one-sentence summary of why}

**Top Consequences:**
- (+) {most important positive consequence}
- (-) {most important negative consequence}

**Review Triggers:** {count} triggers defined

**Document saved to:** `{outputFile}`"

### 3. Quality Check

"**ADR Quality Check:**

| Criterion | Status |
|-----------|--------|
| Context clearly explains why the decision is needed | [Pass/Needs work] |
| Decision drivers are specific and prioritized | [Pass/Needs work] |
| At least 2 options were seriously considered | [Pass/Needs work] |
| Each option has substantive pros and cons | [Pass/Needs work] |
| Rationale connects back to decision drivers | [Pass/Needs work] |
| Negative consequences are honestly documented | [Pass/Needs work] |
| Review triggers are specific and actionable | [Pass/Needs work] |

**Any quality items to address before finalizing?**"

### 4. Recommend Next Steps

"**Recommended next steps:**

1. **Share for review:** Send the ADR to the identified deciders for feedback
2. **Status transition:** Once reviewed and agreed, update status from 'Proposed' to 'Accepted'
3. **Related ADRs:** Consider if this decision triggers any follow-up architectural decisions
4. **Implementation:** Reference this ADR in the relevant architecture documentation

**Related SAM workflows you might want to run next:**
- **Architecture Review** -- if you want formal validation of this decision in context
- **Risk Assessment** -- if this decision introduces new risks to evaluate
- **Solution Architecture Doc** -- to update the architecture document with this decision

Thank you for the thorough decision documentation, {{user_name}}!"

### 5. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3, 4, 5]
workflow_status: 'complete'
completion_date: '{{date}}'
```

## SUCCESS METRICS:

- ADR document complete with all required sections
- Quality check passed on all criteria
- Clear next steps for review and status transition
- Related workflows recommended based on decision type
- Frontmatter updated with completion status

## FAILURE MODES:

- Incomplete document sections not flagged
- Quality issues not surfaced
- No guidance on next steps
- Missing frontmatter completion update

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
