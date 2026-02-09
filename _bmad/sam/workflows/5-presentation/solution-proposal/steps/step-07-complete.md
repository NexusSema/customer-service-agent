# Step 7: Workflow Completion

## MANDATORY EXECUTION RULES (READ FIRST):

- CRITICAL: ALWAYS read the complete step file before taking any action
- Present the final summary and next steps
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## YOUR TASK:

Finalize the solution proposal workflow, perform a final quality review of the complete proposal, cross-reference with architecture docs for accuracy, and recommend next steps.

## COMPLETION SEQUENCE:

### 1. Final Document Verification

Verify the output document is complete:
- Executive Summary populated with problem, solution, benefits, investment, call to action
- Problem & Opportunity section with quantified impact and urgency drivers
- Proposed Solution with capabilities, simplified diagram, and differentiation
- Architecture Overview with context-level diagram
- Cost-Benefit Analysis with three scenarios and payback period
- Implementation Roadmap with phases, milestones, and risk-adjusted timeline
- Risk Summary with top risks and mitigations
- All frontmatter fields updated

### 2. Cross-Reference Check

Verify consistency between the proposal and source architecture documents:

"**Cross-Reference Verification:**

| Check | Source Document | Proposal Section | Consistent? |
|-------|----------------|-----------------|------------|
| Architecture description matches | solution-architecture.md | Proposed Solution | [Yes/No -- note discrepancy] |
| Cost figures align with architecture sizing | nfr-spec.md / architecture | Cost-Benefit Analysis | [Yes/No] |
| Risk summary matches risk register | risk-register.md | Risk Summary | [Yes/No] |
| Timeline aligns with dependency analysis | implementation-handoff.md (if exists) | Roadmap | [Yes/No] |
| Benefits trace to problem assessment | problem-assessment.md | Problem & Opportunity | [Yes/No] |
| Capabilities trace to requirements | requirements-spec.md | Key Capabilities | [Yes/No] |

**[List any discrepancies found and recommend corrections]**"

### 3. Proposal Quality Checklist

"**Solution Proposal Quality Checklist:**

| Quality Criteria | Status |
|-----------------|--------|
| Executive summary is self-contained (tells the full story) | [Pass/Fail] |
| No technical jargon in executive-facing sections | [Pass/Fail] |
| All financial figures include ranges (not false precision) | [Pass/Fail] |
| Benefits are quantified with methodology | [Pass/Fail] |
| ROI includes conservative/expected/optimistic scenarios | [Pass/Fail] |
| Roadmap includes risk-adjusted timeline | [Pass/Fail] |
| Quick wins identified for early value demonstration | [Pass/Fail] |
| Call to action is specific and actionable | [Pass/Fail] |
| Architecture diagram simplified for non-technical audience | [Pass/Fail] |
| Differentiation from alternatives is fair and defensible | [Pass/Fail] |
| Strategic alignment is genuine with specific evidence | [Pass/Fail] |
| Target audience's expected objection proactively addressed | [Pass/Fail] |"

### 4. Completion Summary

"The solution proposal for **{{project_name}}** is complete!

**Proposal saved to:** `{output_file}`

**Proposal Summary:**
- **Target audience:** [Audience from step 1]
- **Decision being sought:** [Decision from step 1]
- **Key value proposition:** [Primary benefit]
- **Investment required:** [Range from cost-benefit]
- **Expected ROI:** [ROI from cost-benefit]
- **Payback period:** [Payback from cost-benefit]
- **Implementation timeline:** [Risk-adjusted from roadmap]
- **Quick wins:** [Count] identified for early value

**Recommended next steps:**
1. **Internal review:** Have a trusted colleague review the proposal for blind spots before presenting
2. **Financial validation:** Have the finance team validate cost and ROI assumptions
3. **Rehearse the narrative:** Practice presenting the executive summary as a 5-minute pitch
4. **Prepare for objections:** Review the expected objection from step 1 and ensure the proposal addresses it

**Recommended next workflows:**
- **Technical Deep-Dive** -- Create a detailed technical companion document for engineering audiences
- **Stakeholder Presentation** -- Design a presentation deck optimized for the target audience with visual narrative and Q&A preparation

Thank you for the thorough proposal preparation, {{user_name}}!"

### 5. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3, 4, 5, 6, 7]
workflow_status: 'complete'
completion_date: '{{date}}'
cross_reference_check: 'passed'
quality_checklist: 'passed'
```

## SUCCESS METRICS:

- Output document is complete with all sections populated
- Cross-reference check passes with no critical discrepancies
- Quality checklist passes all criteria
- Completion summary accurately reflects the proposal contents
- Actionable next steps provided
- Follow-on workflow recommendations provided
- Frontmatter updated with completion status

---

**WORKFLOW COMPLETE**

This concludes the Solution Proposal workflow. The output document at `{output_file}` contains a business-oriented solution proposal ready for executive review.

Suggested next workflows:
- **Technical Deep-Dive** (`{project-root}/_bmad/sam/workflows/5-presentation/technical-deepdive/workflow.md`)
- **Stakeholder Presentation** (`{project-root}/_bmad/sam/workflows/5-presentation/stakeholder-presentation/workflow.md`)
