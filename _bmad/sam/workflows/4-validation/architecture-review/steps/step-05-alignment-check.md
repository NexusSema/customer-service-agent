# Step 5: Alignment Check

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative review -- present findings for discussion
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on alignment assessment only
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Use the ALGN-* checks from review-checklist.csv as your systematic guide
- Trace architecture decisions back to requirements and constraints
- Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5]` before loading next step
- FORBIDDEN to load next step until user approves alignment findings

## CONTEXT BOUNDARIES:

- Variables from workflow.md and previous steps are available in memory
- Requirements spec, constraint landscape, and stakeholder map are key inputs
- Previous review findings inform alignment assessment context

## YOUR TASK:

Trace architecture decisions to requirements, verify constraint compliance, and check that stakeholder concerns are addressed. Ensure the architecture is aligned with what was asked for.

## ALIGNMENT ASSESSMENT SEQUENCE:

### 1. Requirements Traceability

For each key requirement identified in the requirements specification:
- **Requirement:** [ID and description]
- **Architecture element(s):** [Which components/patterns address this]
- **Traceability:** Direct / Indirect / Missing
- **Coverage assessment:** Fully addressed / Partially addressed / Not addressed

Present a traceability matrix showing how requirements map to architecture.

### 2. Constraint Compliance

For each constraint documented in the constraint landscape:
- **Constraint:** [Description and category]
- **Compliance:** Satisfied / Violated / Partially satisfied
- **Evidence:** [How the architecture respects or violates this constraint]
- **If violated:** Is this an accepted deviation with documented rationale?

### 3. Stakeholder Concern Coverage

For each key stakeholder concern from the stakeholder map:
- **Stakeholder:** [Role/name]
- **Concern:** [What they care about]
- **Addressed by:** [Architecture decision or artifact that addresses this]
- **Coverage:** Fully / Partially / Not addressed

### 4. Enterprise Standards Alignment

Check alignment with organizational standards:
- Technology governance: Are chosen technologies on approved lists?
- Security policies: Does the design comply with organizational security requirements?
- Data governance: Are data handling practices aligned with organizational policies?
- Operational standards: Does the deployment model match organizational capabilities?

### 5. Present Alignment Findings

"Here are the alignment assessment results:

**Alignment Assessment Summary:**

| Alignment Area | Rating | Notes |
|---------------|--------|-------|
| Business Requirements | L/M/H | [Key findings] |
| Non-Functional Requirements | L/M/H | [Key findings] |
| Constraints | L/M/H | [Key findings] |
| Stakeholder Concerns | L/M/H | [Key findings] |
| Enterprise Standards | L/M/H | [Key findings] |

**Requirements Traceability:**
- [N] of [M] requirements fully traced to architecture elements
- [N] requirements with partial coverage
- [N] requirements with no clear architecture support

**Alignment Findings:**

[For each finding:]
- **[ALGN-XX]:** [Description]
  - **Impact:** [What this misalignment means]
  - **Severity:** [critical/high/medium]
  - **Recommendation:** [How to resolve]

**Do you agree with these alignment findings? Are there requirements or constraints that have been intentionally deferred?**"

### 6. Process User Feedback

- Adjust findings for intentionally deferred requirements
- Acknowledge accepted constraint deviations with rationale
- Confirm final alignment assessment

### 7. Update Output Document

Append the alignment assessment to the output document:
- Populate the "Alignment Assessment" section of the template
- Record traceability matrix and each finding

### 8. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3, 4, 5]
alignment_overall: '[overall rating]'
requirements_traced: '[N of M]'
constraints_satisfied: '[N of M]'
```

**[A] Amend** findings based on new information
**[P] Pause** and save progress
**[C] Continue** to review report generation

## SUCCESS METRICS:

- All ALGN-* checks from review checklist systematically evaluated
- Requirements traceability matrix built connecting requirements to architecture
- All documented constraints checked for compliance
- Key stakeholder concerns mapped to architecture decisions
- Enterprise standards alignment verified
- User confirmed agreement with alignment findings
- Output document updated with alignment assessment section

## FAILURE MODES:

- Not building a proper traceability matrix
- Missing constraint violations
- Not checking stakeholder concerns from the stakeholder map
- Treating all misalignment as findings without considering intentional deferrals
- Proceeding to step 6 without user approval of findings

## NEXT STEP:

After user selects [C], load `./step-06-report.md`
