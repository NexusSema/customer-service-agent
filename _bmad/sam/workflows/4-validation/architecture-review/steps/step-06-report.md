# Step 6: Review Report Generation

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- ALWAYS treat this as collaborative review -- present the report for final approval
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on consolidating findings into a coherent review report
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Consolidate ALL findings from steps 2-5 into the final report
- Categorize all findings consistently: blocker, major, minor, observation
- Present the readiness verdict for user approval
- Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5, 6]` when complete
- FORBIDDEN to finalize without user approval of the verdict

## CONTEXT BOUNDARIES:

- All findings from completeness, consistency, feasibility, and alignment checks
- User feedback and adjustments from each step
- Known gaps and intentional deferrals acknowledged in step 1

## YOUR TASK:

Generate the final review report consolidating all findings, categorize them by severity, and deliver an overall readiness verdict.

## REPORT GENERATION SEQUENCE:

### 1. Consolidate All Findings

Gather all findings from steps 2-5 and assign consistent categories:

- **Blocker:** Issues that must be resolved before proceeding to implementation
- **Major:** Significant issues that should be resolved but won't block progress
- **Minor:** Issues that should be addressed but have limited impact
- **Observation:** Suggestions for improvement, not issues per se

### 2. Generate Findings Tables

**Blockers:**

| ID | Finding | Source Check | Impact | Recommendation |
|----|---------|-------------|--------|---------------|
| [For each blocker finding] |

**Major Findings:**

| ID | Finding | Source Check | Impact | Recommendation |
|----|---------|-------------|--------|---------------|
| [For each major finding] |

**Minor Findings:**

| ID | Finding | Source Check | Impact | Recommendation |
|----|---------|-------------|--------|---------------|
| [For each minor finding] |

**Observations:**

| ID | Observation | Suggestion |
|----|------------|-----------|
| [For each observation] |

### 3. Determine Readiness Verdict

Apply verdict logic:
- **Not Ready:** Any blocker findings exist that cannot be conditionally accepted
- **Conditionally Ready:** No blockers, but major findings exist with clear resolution paths
- **Ready:** No blockers, no major findings; only minor findings and observations

### 4. Present Report Summary

"Here is the architecture review report summary for **{{project_name}}**:

**Review Statistics:**
- Total findings: [count]
- Blockers: [count]
- Major: [count]
- Minor: [count]
- Observations: [count]

**Assessment Scores:**
- Completeness: [rating]
- Consistency: [rating]
- Feasibility: [rating]
- Alignment: [rating]

**Overall Readiness Verdict: [Not Ready / Conditionally Ready / Ready]**

**Verdict Rationale:** [Clear explanation of why this verdict was reached]

**Conditions (if Conditionally Ready):**
- [List specific conditions that must be met]

**Required Actions Before Proceeding:**
- [List prioritized actions with suggested owners]

**Do you agree with this verdict? Should any findings be reclassified before we finalize?**"

### 5. Process Final Feedback

- Allow user to reclassify findings
- Adjust verdict if reclassifications change the outcome
- Confirm final report

### 6. Finalize Output Document

Update the output document with the complete report:
- Populate all findings tables
- Set the overall readiness verdict
- Add conditions and required actions
- Ensure the review summary section is complete

### 7. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3, 4, 5, 6]
readiness_verdict: '[verdict]'
total_findings: [count]
blockers_count: [count]
major_count: [count]
minor_count: [count]
observations_count: [count]
```

### 8. Workflow Completion

"The architecture review report has been finalized and saved to `{output_file}`.

**Summary:**
- Verdict: **[verdict]**
- [Count] findings documented across [count] categories
- [If conditionally ready: N conditions must be met before implementation]

**Recommended next steps:**
- [If Not Ready: Address blockers and re-run the architecture review]
- [If Conditionally Ready: Address conditions, then proceed to risk assessment]
- [If Ready: Proceed to risk assessment workflow]

Thank you for the thorough review collaboration, {{user_name}}!"

## SUCCESS METRICS:

- All findings from steps 2-5 consolidated into a single report
- Findings consistently categorized as blocker/major/minor/observation
- Readiness verdict determined based on clear criteria
- User approved the final verdict and finding classifications
- Output document fully populated with all review sections
- Report is actionable with clear recommendations and owners
- Frontmatter updated with final workflow state

## FAILURE MODES:

- Missing findings from earlier steps in the final report
- Inconsistent severity classification across findings
- Delivering a verdict without clear rationale
- Not giving user the chance to reclassify findings before finalizing
- Failing to populate the output document completely
- Not providing actionable next steps based on the verdict
