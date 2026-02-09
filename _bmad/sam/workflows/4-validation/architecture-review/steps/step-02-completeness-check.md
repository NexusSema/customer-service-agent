# Step 2: Completeness Check

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative review -- present findings for discussion
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on completeness assessment only
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Use the COMP-* checks from review-checklist.csv as your systematic guide
- Present findings for each check with evidence, not just pass/fail
- Update frontmatter `stepsCompleted: [1, 2]` before loading next step
- FORBIDDEN to load next step until user approves completeness findings

## CONTEXT BOUNDARIES:

- Variables from workflow.md and step-01 are available in memory
- Architecture artifacts discovered in step-01 are loaded
- Review checklist COMP-* items guide the assessment
- Known gaps from user input should be noted but not flagged as new findings

## YOUR TASK:

Systematically verify that all required architecture sections and artifacts exist and are sufficiently detailed. Flag what is missing, incomplete, or insufficiently detailed.

## COMPLETENESS ASSESSMENT SEQUENCE:

### 1. Systematic Artifact Review

Work through each COMP-* check from the review checklist:

For each check:
- **Check ID:** [COMP-XX]
- **What we're checking:** [check_description]
- **Severity if missing:** [severity_if_failed]
- **Verification:** [Apply verification_method to actual artifacts]
- **Finding:** Present / Absent / Partial
- **Evidence:** [Specific reference to what was found or not found]
- **Notes:** [Any qualitative assessment of completeness]

### 2. Section-by-Section Assessment

Verify these specific sections exist and are detailed:

1. **System Context (C4 Level 1):** Does a context diagram exist? Does it show all external actors and systems?
2. **Container Architecture (C4 Level 2):** Are all containers identified with technology choices and communication protocols?
3. **Component Views (C4 Level 3):** Are architecturally significant containers decomposed?
4. **Deployment Architecture:** Are environments defined? Is infrastructure specified?
5. **Cross-Cutting Concerns:** Are security, logging, monitoring, error handling addressed?
6. **NFR Specification:** Do all NFRs have measurable targets?
7. **Integration Design:** Are all integration points specified with contracts?
8. **ADRs:** Are significant decisions documented with context and rationale?

### 3. Present Completeness Findings

"Here are the completeness assessment results:

**Completeness Assessment Summary:**

| Artifact | Present | Complete | Quality | Notes |
|----------|---------|----------|---------|-------|
| [For each artifact reviewed] |

**Findings:**

**Critical gaps (blockers):**
- [List any COMP checks with severity 'critical' that failed]

**High-severity gaps:**
- [List any COMP checks with severity 'high' that failed]

**Medium-severity gaps:**
- [List any COMP checks with severity 'medium' that failed]

**Known gaps (acknowledged):**
- [List items the user flagged as known WIP in step 1]

**Do you agree with these completeness findings? Are there any I should reclassify or any context that changes a finding?**"

### 4. Process User Feedback

- Adjust findings based on user input
- Reclassify severity if user provides justification
- Add any findings the user identifies that were missed
- Confirm final completeness assessment

### 5. Update Output Document

Append the completeness assessment to the output document:
- Populate the "Completeness Assessment" section of the template
- Record each finding with ID, description, severity, and evidence

### 6. Update Frontmatter

```yaml
stepsCompleted: [1, 2]
completeness_findings_count: [total findings count]
completeness_blockers: [count of blocker-level findings]
```

**[A] Amend** findings based on new information
**[P] Pause** and save progress
**[C] Continue** to consistency check

## SUCCESS METRICS:

- All COMP-* checks from review checklist systematically evaluated
- Each artifact assessed for presence, completeness, and quality
- Findings categorized by severity with specific evidence
- Known gaps from step 1 properly acknowledged
- User confirmed agreement with completeness findings
- Output document updated with completeness assessment section
- Frontmatter updated with step completion and finding counts

## FAILURE MODES:

- Skipping COMP-* checks or only doing a surface-level review
- Not providing specific evidence for each finding
- Flagging known WIP items as new findings
- Not asking user to confirm findings before proceeding
- Failing to update the output document with findings
- Proceeding to step 3 without user approval

## NEXT STEP:

After user selects [C], load `./step-03-consistency-check.md`
