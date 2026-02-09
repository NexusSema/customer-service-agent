# Step 5: Risk Register Compilation

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative finalization
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on compiling the complete risk register
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Compile all risk data from steps 2-4 into the final register
- Generate the final risk heat map
- Present the complete register for user approval
- Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5]` before loading next step
- FORBIDDEN to load next step until user approves the final register

## CONTEXT BOUNDARIES:

- All risk identification, analysis, and mitigation data from steps 2-4
- Risk tolerance and organizational context from step 1

## YOUR TASK:

Compile the complete risk register with all fields populated, generate the final risk heat map, and present the overall risk assessment summary.

## REGISTER COMPILATION SEQUENCE:

### 1. Complete Risk Register Table

Compile the full register:

"**Complete Risk Register for {{project_name}}:**

| ID | Description | Category | Prob (1-5) | Impact (1-5) | Score | Classification | Mitigation | Owner | Status |
|----|------------|----------|-----------|-------------|-------|---------------|-----------|-------|--------|
| R-001 | [Full description] | [Category] | [P] | [I] | [S] | [Class] | [Strategy summary] | [Owner] | Open |
| ... |

**Register Statistics:**
- Total risks: [count]
- Critical: [count] | High: [count] | Moderate: [count] | Low: [count] | Negligible: [count]
- Risks with mitigation plans: [count]
- Risks with assigned owners: [count]"

### 2. Final Risk Heat Map

Generate the definitive heat map with all risk IDs placed:

"|  | **Very Low Impact** | **Low Impact** | **Medium Impact** | **High Impact** | **Very High Impact** |
|---|---|---|---|---|---|
| **Very High Prob** | [IDs] | [IDs] | [IDs] | [IDs] | [IDs] |
| **High Prob** | [IDs] | [IDs] | [IDs] | [IDs] | [IDs] |
| **Medium Prob** | [IDs] | [IDs] | [IDs] | [IDs] | [IDs] |
| **Low Prob** | [IDs] | [IDs] | [IDs] | [IDs] | [IDs] |
| **Very Low Prob** | [IDs] | [IDs] | [IDs] | [IDs] | [IDs] |"

### 3. Risk Summary Dashboard

"**Risk Assessment Summary:**

- **Assessment Date:** {{date}}
- **Total Risks:** [count]
- **Overall Risk Level:** [Low / Medium / High / Critical]

**Risk distribution by category:**
| Category | Count | Highest Severity | Key Concern |
|----------|-------|-----------------|-------------|
| Technical | [N] | [Classification] | [Top risk summary] |
| Integration | [N] | [Classification] | [Top risk summary] |
| Organizational | [N] | [Classification] | [Top risk summary] |
| Operational | [N] | [Classification] | [Top risk summary] |
| Security | [N] | [Classification] | [Top risk summary] |
| Regulatory | [N] | [Classification] | [Top risk summary] |

**Top 3 risks requiring immediate attention:**
1. **[R-XXX]:** [Title] -- Score: [score], Owner: [owner], Action: [key action]
2. **[R-XXX]:** [Title] -- Score: [score], Owner: [owner], Action: [key action]
3. **[R-XXX]:** [Title] -- Score: [score], Owner: [owner], Action: [key action]

**Risk monitoring schedule:**
- Critical risks: Weekly review
- High risks: Bi-weekly review
- Moderate risks: Monthly review
- Low/Negligible: Quarterly review

**Is this register complete and accurate? Any final adjustments before we finalize?**"

### 4. Process Final Feedback

- Make any final adjustments requested
- Confirm the overall risk level assessment
- Verify all owners are assigned and aware

### 5. Update Output Document

Finalize the output document:
- Ensure Risk Summary section is complete
- Risk Heat Map is populated
- Risk Register Table has all fields filled
- Mitigation Plans section has details for high/critical risks
- Contingency Plans section is complete

### 6. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3, 4, 5]
total_risks: [count]
overall_risk_level: '[level]'
critical_risks: [count]
high_risks: [count]
```

**[A] Amend** the register
**[P] Pause** and save progress
**[C] Continue** to completion

## SUCCESS METRICS:

- Complete risk register with all fields populated for every risk
- Final risk heat map with all risk IDs correctly placed
- Summary dashboard with category distribution and top risks
- Risk monitoring schedule defined
- User approved the final register
- Output document fully populated

## FAILURE MODES:

- Missing data fields in the register table
- Heat map not matching the register scores
- Not presenting the complete register for final approval
- Missing monitoring schedule
- Proceeding without user confirmation

## NEXT STEP:

After user selects [C], load `./step-06-complete.md`
