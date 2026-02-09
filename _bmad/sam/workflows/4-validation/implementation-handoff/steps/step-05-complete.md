# Step 5: Workflow Completion

## MANDATORY EXECUTION RULES (READ FIRST):

- CRITICAL: ALWAYS read the complete step file before taking any action
- Present the final summary and next steps
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## YOUR TASK:

Finalize the implementation handoff workflow, present the completion summary, and recommend next steps.

## COMPLETION SEQUENCE:

### 1. Final Document Verification

Verify the output document is complete:
- Deliverable Index populated with all artifacts
- Reading Guide structured for the implementation team
- Key Decisions Summary compiled
- Dependency Map complete with setup order, integration sequence, prerequisites
- Implementation Guidance with build order, critical path, gotchas
- Monitoring & Rollout Strategy defined
- All frontmatter fields updated

### 2. Handoff Readiness Check

"**Handoff Readiness Checklist:**

| Check | Status |
|-------|--------|
| All deliverables indexed and accessible | [Pass/Fail] |
| Reading guide tailored to implementation team | [Pass/Fail] |
| Key decisions documented with rationale | [Pass/Fail] |
| Dependencies mapped with owners and timelines | [Pass/Fail] |
| Build order defined with milestones | [Pass/Fail] |
| Critical path identified | [Pass/Fail] |
| Known gotchas documented | [Pass/Fail] |
| Performance testing strategy defined | [Pass/Fail] |
| Rollout approach defined with rollback criteria | [Pass/Fail] |
| Monitoring requirements specified | [Pass/Fail] |"

### 3. Completion Summary

"The implementation handoff package for **{{project_name}}** is complete!

**Handoff package saved to:** `{output_file}`

**Package Summary:**
- **Deliverables indexed:** [count] artifacts across all phases
- **Key decisions documented:** [count]
- **Dependencies mapped:** [count] total ([count] external)
- **Implementation phases:** [count] with defined milestones
- **Critical path items:** [count]
- **Known gotchas documented:** [count]

**Recommended next steps for the implementation team:**
1. Review the Reading Guide and consume documents in the recommended order
2. Validate the dependency map against current infrastructure status
3. Assign owners to critical path items and schedule kickoff
4. Set up monitoring infrastructure (day-1 essentials)
5. Begin Phase 1 implementation

**Recommended next steps for architecture team:**
- Schedule a handoff meeting to walk through the package with the implementation team
- Establish a cadence for architecture questions during implementation
- Plan architecture review checkpoints at each phase milestone

**This completes the Solution Architecture Module (SAM) validation phase. You may also want to create presentation artifacts using the Phase 5 workflows: Solution Proposal, Technical Deep-Dive, or Stakeholder Presentation.**

Thank you for the thorough handoff preparation, {{user_name}}!"

### 4. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3, 4, 5]
workflow_status: 'complete'
completion_date: '{{date}}'
```

## SUCCESS METRICS:

- Output document is complete with all sections populated
- Handoff readiness checklist passes all checks
- Completion summary accurately reflects the package contents
- Actionable next steps provided for both implementation and architecture teams
- Frontmatter updated with completion status
