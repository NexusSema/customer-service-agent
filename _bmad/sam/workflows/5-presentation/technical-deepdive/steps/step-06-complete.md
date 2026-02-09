# Step 6: Workflow Completion

## MANDATORY EXECUTION RULES (READ FIRST):

- CRITICAL: ALWAYS read the complete step file before taking any action
- Present the final summary and next steps
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## YOUR TASK:

Finalize the technical deep-dive workflow, present the completion summary, and recommend next steps.

## COMPLETION SEQUENCE:

### 1. Final Document Verification

Verify the output document is complete:
- Technical Context section populated (drivers, constraints, design philosophy)
- Architecture Walkthrough section complete (C4 views, patterns, tech stack)
- Integration Architecture section complete (patterns, API, events, flows)
- NFR Strategy & Evidence section complete (performance, security, scalability, reliability)
- Technology Stack Rationale complete
- Open Questions section captured
- All frontmatter fields updated

### 2. Presentation Readiness Check

"**Technical Deep-Dive Readiness:**

| Section | Status | Depth Level | Notes |
|---------|--------|------------|-------|
| Technical Context | [Complete/Partial] | [Appropriate/Too deep/Too shallow] | |
| Architecture Walkthrough | [Complete/Partial] | [Appropriate/Too deep/Too shallow] | |
| Integration Details | [Complete/Partial] | [Appropriate/Too deep/Too shallow] | |
| NFR Evidence | [Complete/Partial] | [Appropriate/Too deep/Too shallow] | |

**Estimated presentation time:** [Duration based on content volume]
**Allocated time:** [From step 1]
**Adjustment needed:** [If content exceeds time, what to move to appendix]"

### 3. Completion Summary

"The technical deep-dive for **{{project_name}}** is complete!

**Document saved to:** `{output_file}`

**Deep-Dive Summary:**
- **Target audience:** [audience]
- **Presentation goal:** [goal]
- **Focus areas covered:** [areas]
- **C4 views included:** [Level 1, 2, 3 as applicable]
- **Integration flows diagrammed:** [count]
- **NFRs with evidence:** [count]

**Recommended next steps:**
- Review the document with the presenting team
- Prepare for anticipated technical questions
- Consider creating companion materials:
  - **Solution Proposal** for business stakeholders
  - **Stakeholder Presentation** for mixed audiences
- Schedule a dry-run presentation with a friendly technical reviewer

**Open questions to resolve before presentation:**
- [List any open questions captured during the workflow]

Thank you for the thorough technical deep-dive collaboration, {{user_name}}!"

### 4. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3, 4, 5, 6]
workflow_status: 'complete'
completion_date: '{{date}}'
```

## SUCCESS METRICS:

- Output document is complete with all sections populated
- Content depth appropriate for target audience
- Presentation timing estimated and adjusted
- Actionable next steps provided
- Open questions captured for resolution
- Frontmatter updated with completion status
