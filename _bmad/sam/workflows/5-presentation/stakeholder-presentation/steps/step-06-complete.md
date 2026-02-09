# Step 6: Workflow Completion

## MANDATORY EXECUTION RULES (READ FIRST):

- CRITICAL: ALWAYS read the complete step file before taking any action
- Present the final summary and next steps
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## YOUR TASK:

Finalize the stakeholder presentation workflow, present the completion summary, and recommend next steps.

## COMPLETION SEQUENCE:

### 1. Final Document Verification

Verify the output document is complete:
- Audience Analysis section populated (segments, concerns, depth recommendation)
- Tailored Key Messages section complete (per-segment messages, hierarchy)
- Visual Strategy section complete (diagram selection, simplification, analogies)
- Narrative Arc section complete (opening, problem, solution, evidence, CTA)
- Supporting Evidence section compiled
- Q&A / Anticipated Objections section populated
- Sensitive Topics section addressed
- All frontmatter fields updated

### 2. Presentation Readiness Checklist

"**Presentation Readiness Checklist:**

| Check | Status |
|-------|--------|
| Audience analysis complete | [Pass/Fail] |
| Messages tailored per audience segment | [Pass/Fail] |
| Visuals selected and simplified for audience | [Pass/Fail] |
| Narrative arc complete with timing | [Pass/Fail] |
| Opening hook prepared | [Pass/Fail] |
| Call to action defined | [Pass/Fail] |
| Evidence compiled with sources | [Pass/Fail] |
| Q&A preparation complete | [Pass/Fail] |
| Sensitive topics identified and handled | [Pass/Fail] |
| Fits within allocated time | [Pass/Fail] |"

### 3. Completion Summary

"The stakeholder presentation for **{{project_name}}** is complete!

**Presentation saved to:** `{output_file}`

**Presentation Summary:**
- **Occasion:** [occasion]
- **Target audience:** [audience segments]
- **Planned duration:** [duration]
- **Desired outcome:** [outcome]
- **Key messages:** [count]
- **Visuals planned:** [count]
- **Q&A questions prepared:** [count]

**Recommended next steps:**
- Create the actual presentation slides using this document as the guide
- Schedule a dry-run presentation with a trusted colleague
- Prepare printed handouts of key visuals (if appropriate)
- Review the Q&A preparation one more time before presenting
- Arrive early to test AV equipment and room setup

**Companion materials available:**
- **Solution Proposal** -- for a written leave-behind document
- **Technical Deep-Dive** -- for follow-up sessions with technical audiences

Thank you for the thorough presentation preparation, {{user_name}}! Good luck with the presentation!"

### 4. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3, 4, 5, 6]
workflow_status: 'complete'
completion_date: '{{date}}'
```

## SUCCESS METRICS:

- Output document is complete with all sections populated
- Presentation readiness checklist passes all checks
- Completion summary accurately reflects the presentation plan
- Actionable next steps provided for presentation preparation
- Frontmatter updated with completion status
