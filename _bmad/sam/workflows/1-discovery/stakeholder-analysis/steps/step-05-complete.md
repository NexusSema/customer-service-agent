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

Perform a final review of the complete stakeholder map, validate completeness and consistency, apply any final corrections, and suggest next workflows.

## COMPLETION SEQUENCE:

### 1. Document Completeness Check

Read the complete `{output_file}` and validate all sections are populated:

"Let me review the complete stakeholder map for quality and completeness.

**Completeness Check:**

| Section | Status | Content Quality |
|---------|--------|----------------|
| Stakeholder Registry - Sponsors | [Complete/Incomplete] | [Assessment] |
| Stakeholder Registry - Decision Makers | [Complete/Incomplete] | [Assessment] |
| Stakeholder Registry - Users | [Complete/Incomplete] | [Assessment] |
| Stakeholder Registry - Technical | [Complete/Incomplete] | [Assessment] |
| Stakeholder Registry - Regulatory | [Complete/Incomplete] | [Assessment] |
| Stakeholder Registry - External | [Complete/Incomplete] | [Assessment] |
| Power/Interest Grid | [Complete/Incomplete] | [Assessment] |
| Key Influencers | [Complete/Incomplete] | [Assessment] |
| Approval Chains | [Complete/Incomplete] | [Assessment] |
| Political Dynamics | [Complete/Incomplete] | [Assessment] |
| Communication Plan | [Complete/Incomplete] | [Assessment] |
| Escalation Framework | [Complete/Incomplete] | [Assessment] |
| RACI Matrix | [Complete/Incomplete] | [Assessment] |"

### 2. Consistency Validation

"**Cross-Reference Checks:**

- **All stakeholders in grid:** Every stakeholder in the registry appears in the power/interest grid -- [PASS/FAIL]
- **Communication coverage:** Every high-power stakeholder has a defined communication approach -- [PASS/FAIL]
- **RACI coverage:** Key stakeholders appear in the RACI matrix -- [PASS/FAIL]
- **No orphaned entries:** No stakeholders mentioned in analysis but missing from registry -- [PASS/FAIL]
- **Influence consistency:** Key influencers are appropriately positioned in the power/interest grid -- [PASS/FAIL]

**Issues found:** [List any inconsistencies]"

### 3. Final Document Presentation

"**Stakeholder Map for {{project_name}} -- Final Review:**

[Present the complete document in readable format, section by section]

**Document Statistics:**
- **Total stakeholders/groups:** [Count]
- **High Power / High Interest (Manage Closely):** [Count]
- **Key influencers identified:** [Count]
- **Approval chains mapped:** [Count]
- **RACI activities defined:** [Count]
- **Communication channels established:** [Count]

**Quality Assessment:** [Overall assessment of document completeness and quality]"

### 4. User Final Approval

"**Is this stakeholder map ready to finalize?**

- Are there any stakeholders we missed or need to add?
- Are there any assessments you'd like to revise?
- Are there any sections that need more detail?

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

"**Stakeholder analysis is complete!** Your stakeholder map has been saved to `{output_file}`.

**This document feeds into the following workflows:**

1. **[PA] Problem Assessment** - The stakeholder map helps identify who is affected by the problem and whose perspective matters for problem framing. Stakeholder interests inform the 'desired state.'

2. **[CL] Constraint & Landscape** - Organizational constraints are directly informed by stakeholder dynamics. Technical stakeholders identify system landscape context.

3. **[RE] Requirements Elicitation** - Stakeholder needs drive requirements. The RACI matrix defines who is consulted for each requirement area.

**Recommended next step:** If you haven't already completed a problem assessment, that's typically the next workflow in the discovery phase.

**Would you like to start another workflow, or are we done for now?**"

## SUCCESS METRICS:

✅ All document sections validated for completeness
✅ Cross-reference consistency checks performed and passed
✅ Complete document presented to user for final review
✅ User confirmed document is ready to finalize
✅ Final document saved with completion status in frontmatter
✅ Next workflow recommendations provided with context on how they connect

## FAILURE MODES:

❌ Marking document complete without user confirmation
❌ Not performing completeness or consistency checks
❌ Not presenting the document for final review
❌ Missing frontmatter completion update
❌ Not suggesting next workflows in the discovery sequence
❌ Saving incomplete sections without flagging them

## WORKFLOW COMPLETE:

This is the final step. The stakeholder analysis workflow is complete upon user confirmation and document save.
