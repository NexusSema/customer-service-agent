# Step 6: Workflow Completion

## MANDATORY EXECUTION RULES (READ FIRST):

- CRITICAL: ALWAYS read the complete step file before taking any action
- Present the final summary and next steps
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## YOUR TASK:

Finalize the risk assessment workflow, present the completion summary, and recommend next steps.

## COMPLETION SEQUENCE:

### 1. Final Document Verification

Verify the output document is complete:
- Risk Summary section populated
- Risk Heat Map populated
- Risk Register Table complete with all fields
- Mitigation Plans detailed for high/critical risks
- Contingency Plans defined with triggers
- All frontmatter fields updated

### 2. Completion Summary

"The risk assessment for **{{project_name}}** is complete!

**Risk Register saved to:** `{output_file}`

**Assessment Summary:**
- **Total risks identified:** [count]
- **Overall risk level:** [level]
- **Critical risks:** [count] -- all with mitigation plans and owners
- **High risks:** [count] -- all with mitigation strategies
- **Moderate risks:** [count] -- monitored with summary strategies
- **Low/Negligible:** [count] -- documented and accepted

**Key actions required:**
1. [Most urgent mitigation action and owner]
2. [Second priority action and owner]
3. [Third priority action and owner]

**Recommended next steps:**
- Share the risk register with the identified risk owners
- Schedule the first risk review meeting based on the monitoring schedule
- Proceed to the **Implementation Handoff** workflow to package all deliverables
- If the architecture review identified blockers, address those before handoff

Thank you for the thorough risk assessment collaboration, {{user_name}}!"

### 3. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3, 4, 5, 6]
workflow_status: 'complete'
completion_date: '{{date}}'
```

## SUCCESS METRICS:

- Output document is complete and well-structured
- Completion summary accurately reflects the assessment
- Actionable next steps provided
- Frontmatter updated with completion status
