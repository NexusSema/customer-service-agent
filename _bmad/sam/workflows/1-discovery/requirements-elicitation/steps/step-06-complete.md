# Step 6: Final Review & Completion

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
- 📖 Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5, 6]` to mark completion
- 🚫 FORBIDDEN to mark complete without user confirmation

## YOUR TASK:

Perform a final review of the complete requirements specification, validate completeness and consistency across all sections, apply any final corrections, and suggest next phase workflows.

## COMPLETION SEQUENCE:

### 1. Document Completeness Check

Read the complete `{output_file}` and validate all sections are populated:

"Let me review the complete requirements specification for quality and completeness.

**Completeness Check:**

| Section | Status | Content Quality |
|---------|--------|----------------|
| Functional Requirements - [Capability Area 1] | [Complete/Incomplete] | [Assessment] |
| Functional Requirements - [Capability Area 2] | [Complete/Incomplete] | [Assessment] |
| Functional Requirements - [Capability Area N] | [Complete/Incomplete] | [Assessment] |
| Functional Requirements - Cross-Cutting | [Complete/Incomplete] | [Assessment] |
| Non-Functional Requirements Matrix | [Complete/Incomplete] | [Assessment] |
| NFR Conflicts & Resolutions | [Complete/Incomplete] | [Assessment] |
| Traceability Matrix | [Complete/Incomplete] | [Assessment] |
| Traceability Validation | [Complete/Incomplete] | [Assessment] |
| Requirement Conflicts & Resolutions | [Complete/Incomplete] | [Assessment] |
| Prioritization Table | [Complete/Incomplete] | [Assessment] |
| MVP Scope Definition | [Complete/Incomplete] | [Assessment] |
| Deferred Requirements Plan | [Complete/Incomplete] | [Assessment] |"

### 2. Quality Metrics Assessment

"**Requirements Quality Assessment:**

| Quality Dimension | Target | Actual | Status |
|-------------------|--------|--------|--------|
| All FRs have acceptance criteria | 100% | [Actual]% | [PASS/FAIL] |
| All NFRs have measurable targets | 100% | [Actual]% | [PASS/FAIL] |
| Traceability coverage (FRs traced to source) | >90% | [Actual]% | [PASS/FAIL] |
| Stakeholder needs coverage | >90% | [Actual]% | [PASS/FAIL] |
| Conflicts resolved | 100% | [Actual]% | [PASS/FAIL] |
| Must Have scope (<60% of total) | <60% | [Actual]% | [PASS/FAIL] |
| Requirements are solution-neutral | 100% | [Assessment] | [PASS/FAIL] |"

### 3. Consistency Validation

"**Cross-Reference Checks:**

- **FR-to-stakeholder traceability:** Every FR traces to at least one stakeholder -- [PASS/FAIL]
- **NFR-to-constraint alignment:** NFR targets are achievable given identified constraints -- [PASS/FAIL]
- **MVP coherence:** Must Have requirements form a coherent, standalone deliverable -- [PASS/FAIL]
- **Priority consistency:** No Could/Won't Have requirements that block Must Have requirements -- [PASS/FAIL]
- **Cross-document alignment:**
  - Requirements address all root causes from problem assessment -- [PASS/FAIL]
  - Requirements respect all fixed constraints from constraint landscape -- [PASS/FAIL]
  - Requirements cover needs from all key stakeholder groups -- [PASS/FAIL]

**Issues found:** [List any inconsistencies]"

### 4. Final Document Presentation

"**Requirements Specification for {{project_name}} -- Final Review:**

[Present the complete document in readable format, section by section]

**Document Statistics:**
- **Total requirements:** [Count] (FR: [N], NFR: [N])
- **Capability areas:** [Count]
- **Traceability coverage:** [Percentage]%
- **Must Have (MVP):** [Count] requirements
- **Should Have (Phase 2):** [Count] requirements
- **Could/Won't Have (Future):** [Count] requirements
- **Conflicts resolved:** [Count]

**Quality Assessment:** [Overall assessment of document completeness and quality]"

### 5. User Final Approval

"**Is this requirements specification ready to finalize?**

- Are the functional requirements complete and accurate?
- Are the NFR targets achievable and appropriate?
- Is the MVP scope viable -- does it deliver enough value?
- Are there any requirements we missed or need to revise?
- Is the prioritization correct?

**When you're satisfied, confirm and I'll save the final version.**"

### 6. Save Final Document

Upon user confirmation:

- Ensure all sections in `{output_file}` are up to date with the latest content
- Update frontmatter to mark completion:

```yaml
---
stepsCompleted: [1, 2, 3, 4, 5, 6]
status: 'complete'
completedDate: '{{current_date}}'
---
```

### 7. Discovery Phase Summary & Next Phase Transition

"**Requirements elicitation is complete!** Your requirements specification has been saved to `{output_file}`.

**Discovery Phase Summary:**
With this document, the entire Discovery & Analysis phase is complete (or nearly so). Here's how the discovery artifacts connect:

| Artifact | Status | Key Output |
|----------|--------|-----------|
| Stakeholder Map | [Complete/Not Started] | [Count] stakeholders, power/interest grid, RACI |
| Problem Assessment | [Complete/Not Started] | [Count] root causes, impact quantified, success metrics |
| Constraint Landscape | [Complete/Not Started] | [Count] constraints, landscape mapped, [Count] gaps |
| Requirements Specification | Complete | [Count] requirements, MVP scope defined |

**Phase 2: Ideation** workflows can now begin:

1. **[SO] Solution Options** - Generate and compare candidate solution approaches based on requirements and constraints. The requirements spec directly defines what solutions must deliver.

2. **[TA] Trade-off Analysis** - Evaluate options against weighted criteria derived from NFRs, constraints, and business value.

3. **[TE] Technology Evaluation** - Assess technology fitness against NFR targets and technical constraints.

4. **[PP] PoC Planning** - Plan proof-of-concept scope based on highest-risk requirements and unproven technology choices.

**Recommended next step:** Start with Solution Options to generate candidate approaches, then use Trade-off Analysis to evaluate them rigorously.

**Would you like to start a Phase 2 workflow, revisit any discovery artifacts, or are we done for now?**"

## SUCCESS METRICS:

✅ All document sections validated for completeness
✅ Requirements quality metrics assessed (acceptance criteria, measurable targets, traceability)
✅ Cross-reference consistency checks performed and passed
✅ Complete document presented to user for final review
✅ User confirmed document is ready to finalize
✅ Final document saved with completion status in frontmatter
✅ Discovery phase summary provided with cross-artifact connections
✅ Phase 2 workflow recommendations provided with context

## FAILURE MODES:

❌ Marking document complete without user confirmation
❌ Not performing quality metrics assessment
❌ Not performing cross-document consistency checks
❌ Not presenting the document for final review
❌ Missing frontmatter completion update
❌ Not providing discovery phase summary
❌ Not suggesting Phase 2 workflows with context on connections

## WORKFLOW COMPLETE:

This is the final step. The requirements elicitation workflow is complete upon user confirmation and document save. This is also the final workflow in the Discovery & Analysis phase.
