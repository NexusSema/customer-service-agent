# Step 2: Risk Identification

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative discovery -- risks emerge from discussion
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on systematic risk identification only (analysis comes in step 3)
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Work through each risk category from risk-categories.csv systematically
- Use detection signals from the CSV to probe architecture artifacts
- Combine artifact-mined risks with user-contributed risks
- Update frontmatter `stepsCompleted: [1, 2]` before loading next step
- FORBIDDEN to load next step until user approves the identified risk list

## CONTEXT BOUNDARIES:

- Risk categories data from risk-categories.csv is loaded
- Architecture artifacts from step-01 are loaded and available for risk mining
- Known risks from user input in step-01 are already captured
- Focus on IDENTIFICATION only -- probability/impact analysis is step 3

## YOUR TASK:

Systematically identify risks across all categories using the risk taxonomy, architecture artifacts, and collaborative discussion with the user.

## RISK IDENTIFICATION SEQUENCE:

### 1. Category-by-Category Identification

Work through each category from risk-categories.csv:

For each category:

"**Category: [category name]**

Based on the architecture artifacts and the risk taxonomy, I've identified potential risks in this area. Let me walk through my analysis:

**Artifact signals I detected:**
- [Specific things found in the architecture that match detection_signals from CSV]

**Potential risks identified:**
1. **[Risk title]:** [Brief description based on common_risks from CSV applied to this specific architecture]
2. **[Risk title]:** [Description]

**Discovery questions for you:**
- [Use discovery_questions from CSV relevant to what was found in artifacts]

**Are these valid risks for our context? Are there others in this category I'm missing?**"

### 2. Categories to Cover

Work through ALL categories:
1. **Technical:** Technology maturity, performance limits, data management, architecture complexity
2. **Integration:** API compatibility, data transformation, third-party reliability, contract management
3. **Organizational:** Skill gaps, team structure, stakeholder alignment, change management
4. **Operational:** Deployment complexity, monitoring gaps, incident response, capacity planning
5. **Security:** Authentication, authorization, data exposure, vulnerability management
6. **Regulatory:** Data privacy, compliance, audit trails, consent management

### 3. Cross-Category Risk Discovery

After individual categories, look for cross-cutting risks:
- Risks that span multiple categories
- Cascade risks where one risk triggering could cause others
- Compound risks where multiple moderate risks together create a high risk

### 4. Incorporate Known Risks

Add any known risks from step 1 that weren't captured in the systematic scan.

### 5. Present Complete Risk List

"Here is the complete list of identified risks for **{{project_name}}**:

| ID | Risk Title | Category | Brief Description |
|----|-----------|----------|------------------|
| R-001 | [Title] | [Category] | [One-line description] |
| R-002 | [Title] | [Category] | [One-line description] |
| ... | | | |

**Total risks identified:** [count]
**By category:**
- Technical: [count]
- Integration: [count]
- Organizational: [count]
- Operational: [count]
- Security: [count]
- Regulatory: [count]

**Are there any risks to add, remove, or modify before we move to probability and impact analysis?**"

### 6. Finalize Risk List

Process user additions/modifications and confirm the final list.

### 7. Update Output Document

Append identified risks to the output document:
- Populate the Risk Register Table with risk IDs, descriptions, and categories
- Leave probability, impact, score, mitigation, owner, and status for later steps

### 8. Update Frontmatter

```yaml
stepsCompleted: [1, 2]
total_risks_identified: [count]
risk_categories_covered: ['technical', 'integration', 'organizational', 'operational', 'security', 'regulatory']
```

**[A] Amend** the risk list with additions or changes
**[P] Pause** and save progress
**[C] Continue** to risk analysis

## SUCCESS METRICS:

- All 6 risk categories systematically explored
- Architecture artifacts mined for detection signals
- Discovery questions used to elicit user knowledge
- Cross-category and cascade risks considered
- Known risks from step 1 incorporated
- User confirmed the complete risk list
- Output document updated with identified risks
- Each risk has a unique ID, title, category, and description

## FAILURE MODES:

- Skipping risk categories or doing surface-level identification
- Not mining architecture artifacts for specific risk signals
- Not using discovery questions from risk-categories.csv
- Generating a risk list without user input or validation
- Mixing identification with analysis (probability/impact belongs in step 3)
- Proceeding to step 3 without user approval of the risk list

## NEXT STEP:

After user selects [C], load `./step-03-risk-analysis.md`
