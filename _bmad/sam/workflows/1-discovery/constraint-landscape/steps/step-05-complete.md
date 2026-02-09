# Step 5: Final Review & Completion

## MANDATORY EXECUTION RULES (READ FIRST):

- 🛑 NEVER skip the final review process
- 📖 CRITICAL: ALWAYS read the complete step file before taking any action
- ✅ ALWAYS present the document for user review
- 📋 YOU ARE A FACILITATOR guiding the final quality check
- 💬 FOCUS on completeness validation and next steps
- ✅ YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- 🎯 Present the complete document for review
- 💾 Save final version with all corrections
- 📖 Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5]` to mark completion
- 🚫 FORBIDDEN to mark complete without user confirmation

## YOUR TASK:

Perform a final review of the complete constraint landscape document, validate completeness and consistency, apply any final corrections, and suggest next workflows.

## COMPLETION SEQUENCE:

### 1. Document Completeness Check

Read the complete `{output_file}` and validate all sections are populated:

"Let me review the complete constraint landscape for quality and completeness.

**Completeness Check:**

| Section | Status | Content Quality |
|---------|--------|----------------|
| Constraint Registry - Business | [Complete/Incomplete] | [Assessment] |
| Constraint Registry - Technical | [Complete/Incomplete] | [Assessment] |
| Constraint Registry - Regulatory | [Complete/Incomplete] | [Assessment] |
| Constraint Registry - Organizational | [Complete/Incomplete] | [Assessment] |
| Constraint Registry - Resource | [Complete/Incomplete] | [Assessment] |
| Constraint Registry - Timeline | [Complete/Incomplete] | [Assessment] |
| Current Technology Landscape | [Complete/Incomplete] | [Assessment] |
| Integration Points | [Complete/Incomplete] | [Assessment] |
| Data Store Mapping | [Complete/Incomplete] | [Assessment] |
| Infrastructure Topology | [Complete/Incomplete] | [Assessment] |
| As-Is Context Diagram | [Complete/Incomplete] | [Assessment] |
| Gap Analysis | [Complete/Incomplete] | [Assessment] |
| Gap Severity Assessment | [Complete/Incomplete] | [Assessment] |
| Dependency Matrix | [Complete/Incomplete] | [Assessment] |
| Resolution Approaches | [Complete/Incomplete] | [Assessment] |"

### 2. Consistency Validation

"**Cross-Reference Checks:**

- **Constraint-to-gap linkage:** Constraints that limit solutions are referenced in gap analysis -- [PASS/FAIL]
- **System-to-integration coverage:** Every system in the inventory has integration points documented -- [PASS/FAIL]
- **Gap-to-landscape traceability:** Gaps reference specific systems or capabilities from the landscape -- [PASS/FAIL]
- **Dependency completeness:** Critical gaps have dependencies identified -- [PASS/FAIL]
- **Problem assessment alignment:** Gaps align with desired state from problem assessment (if available) -- [PASS/FAIL]
- **Stakeholder map alignment:** Technical stakeholders match system owners in the landscape -- [PASS/FAIL]

**Issues found:** [List any inconsistencies]"

### 3. Final Document Presentation

"**Constraint Landscape for {{project_name}} -- Final Review:**

[Present the complete document in readable format, section by section]

**Document Statistics:**
- **Total constraints:** [Count] (Fixed: [N], Negotiable: [N])
- **Systems documented:** [Count] (Active: [N], Legacy: [N])
- **Integration points:** [Count] (Stable: [N], Fragile: [N])
- **Gaps identified:** [Count] (Critical: [N], High: [N])
- **Dependencies mapped:** [Count]

**Quality Assessment:** [Overall assessment of document completeness and quality]"

### 4. User Final Approval

"**Is this constraint landscape document ready to finalize?**

- Are there constraints we missed or need to revise?
- Is the technology landscape accurate and complete?
- Are the gaps correctly identified and prioritized?
- Are there dependencies we haven't captured?

**When you're satisfied, confirm and I'll save the final version.**"

### 5. Save Final Document

Upon user confirmation:

- Ensure all sections in `{output_file}` are up to date with the latest content
- Update frontmatter to mark completion:

```yaml
---
stepsCompleted: [1, 2, 3, 4, 5]
status: 'complete'
completedDate: '{{current_date}}'
---
```

### 6. Suggest Next Workflows

"**Constraint landscape analysis is complete!** Your constraint landscape has been saved to `{output_file}`.

**This document feeds into the following workflows:**

1. **[RE] Requirements Elicitation** - Constraints directly bound what requirements are feasible. The technology landscape defines integration requirements. Gaps become capability requirements.

2. **[SO] Solution Options** (Phase 2) - Constraints define the solution space. The landscape determines what can be built on vs. what needs to be replaced.

3. **[TA] Trade-off Analysis** (Phase 2) - Constraint flexibility ratings inform trade-off decisions. Fixed constraints become hard boundaries; negotiable ones become trade-off variables.

4. **[SD] Solution Architecture Document** (Phase 3) - The as-is context diagram evolves into the to-be architecture. Integration points become architecture interfaces.

**Recommended next step:** If you haven't completed requirements elicitation, that's the final discovery workflow. It synthesizes all prior discovery documents (stakeholder map, problem assessment, and this constraint landscape) into a comprehensive requirements specification.

**Would you like to start another workflow, or are we done for now?**"

## SUCCESS METRICS:

✅ All document sections validated for completeness
✅ Cross-reference consistency checks performed and passed
✅ Complete document presented to user for final review
✅ User confirmed document is ready to finalize
✅ Final document saved with completion status in frontmatter
✅ Next workflow recommendations provided with architectural context

## FAILURE MODES:

❌ Marking document complete without user confirmation
❌ Not performing completeness or consistency checks
❌ Not presenting the document for final review
❌ Missing frontmatter completion update
❌ Not suggesting next workflows in the discovery sequence
❌ Not connecting constraint landscape to downstream architecture workflows

## WORKFLOW COMPLETE:

This is the final step. The constraint & landscape workflow is complete upon user confirmation and document save.
