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

Perform a final review of the complete problem assessment, validate completeness and consistency, apply any final corrections, and suggest next workflows.

## COMPLETION SEQUENCE:

### 1. Document Completeness Check

Read the complete `{output_file}` and validate all sections are populated:

"Let me review the complete problem assessment for quality and completeness.

**Completeness Check:**

| Section | Status | Content Quality |
|---------|--------|----------------|
| Problem Statement (Who/What/Where/When/Why) | [Complete/Incomplete] | [Assessment] |
| Current State - Process | [Complete/Incomplete] | [Assessment] |
| Current State - Systems | [Complete/Incomplete] | [Assessment] |
| Current State - Quantified Impact | [Complete/Incomplete] | [Assessment] |
| Desired State - Target Outcomes | [Complete/Incomplete] | [Assessment] |
| Gap Analysis | [Complete/Incomplete] | [Assessment] |
| Root Cause Analysis - Contributing Factors | [Complete/Incomplete] | [Assessment] |
| Root Cause Analysis - Root Causes | [Complete/Incomplete] | [Assessment] |
| Opportunity Analysis | [Complete/Incomplete] | [Assessment] |
| Strategic Alignment | [Complete/Incomplete] | [Assessment] |
| Business Value Assessment | [Complete/Incomplete] | [Assessment] |
| Market Timing | [Complete/Incomplete] | [Assessment] |
| Scope Boundaries | [Complete/Incomplete] | [Assessment] |
| Impact Assessment | [Complete/Incomplete] | [Assessment] |
| Success Metrics & KPIs | [Complete/Incomplete] | [Assessment] |"

### 2. Consistency Validation

"**Cross-Reference Checks:**

- **Problem-to-root-cause traceability:** Every stated problem connects to an identified root cause -- [PASS/FAIL]
- **Root-cause-to-opportunity:** Addressing root causes maps to identified opportunities -- [PASS/FAIL]
- **Impact-to-metric alignment:** Every major impact area has a corresponding success metric -- [PASS/FAIL]
- **Stakeholder-to-impact:** Affected stakeholders (from stakeholder map if available) align with impact areas -- [PASS/FAIL]
- **Scope-to-gap consistency:** Scope boundaries align with gap analysis findings -- [PASS/FAIL]
- **Quantification consistency:** Impact estimates are internally consistent (not contradictory) -- [PASS/FAIL]

**Issues found:** [List any inconsistencies]"

### 3. Final Document Presentation

"**Problem Assessment for {{project_name}} -- Final Review:**

[Present the complete document in readable format, section by section]

**Document Statistics:**
- **Root causes identified:** [Count]
- **Opportunities identified:** [Count]
- **Impact areas quantified:** [Count]
- **Success metrics defined:** [Count]
- **Estimated annual impact:** [Total or range]
- **Strategic alignment strength:** [Assessment]

**Quality Assessment:** [Overall assessment of document completeness and quality]"

### 4. User Final Approval

"**Is this problem assessment ready to finalize?**

- Is the problem statement accurate and complete?
- Are the root causes correct? Are we solving the right problem?
- Are the impact estimates reasonable?
- Are the success metrics achievable and measurable?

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

"**Problem assessment is complete!** Your problem assessment has been saved to `{output_file}`.

**This document feeds into the following workflows:**

1. **[CL] Constraint & Landscape** - The problem assessment's current state and systems analysis provides the foundation for mapping the technology landscape. Root causes help identify constraint sources.

2. **[RE] Requirements Elicitation** - The problem statement, desired state, and success metrics directly feed into functional and non-functional requirements definition.

3. **[SO] Solution Options** (Phase 2) - The problem framing, scope boundaries, and strategic alignment guide which solution approaches are worth evaluating.

**Recommended next step:** If you haven't completed the constraint & landscape assessment, that's typically next. It maps the technology and organizational terrain that constrains solution design.

**Would you like to start another workflow, or are we done for now?**"

## SUCCESS METRICS:

✅ All document sections validated for completeness
✅ Cross-reference consistency checks performed and passed
✅ Complete document presented to user for final review
✅ User confirmed document is ready to finalize
✅ Final document saved with completion status in frontmatter
✅ Next workflow recommendations provided with context on connections

## FAILURE MODES:

❌ Marking document complete without user confirmation
❌ Not performing completeness or consistency checks
❌ Not presenting the document for final review
❌ Missing frontmatter completion update
❌ Not suggesting next workflows in the discovery sequence
❌ Saving incomplete sections without flagging them

## WORKFLOW COMPLETE:

This is the final step. The problem assessment workflow is complete upon user confirmation and document save.
