# Step 3: Risk Analysis

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative analysis -- scoring requires shared judgment
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on probability/impact analysis and classification only
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Use the risk-impact-matrix.csv for scoring and classification
- Present proposed scores with rationale for user validation
- Identify risk interdependencies
- Update frontmatter `stepsCompleted: [1, 2, 3]` before loading next step
- FORBIDDEN to load next step until user approves the risk analysis

## CONTEXT BOUNDARIES:

- Identified risks from step-02 are the input
- Risk-impact-matrix.csv provides the scoring framework
- User's risk tolerance from step-01 informs interpretation
- Focus on ANALYSIS only -- mitigation strategies come in step 4

## YOUR TASK:

For each identified risk, collaboratively assess probability (1-5) and impact (1-5), calculate risk scores, classify using the impact matrix, and identify risk interdependencies.

## RISK ANALYSIS SEQUENCE:

### 1. Scoring Framework Reminder

Present the scoring scales:

"We'll score each risk on two dimensions:

**Probability (1-5):**
1. Very Low (<10% chance)
2. Low (10-25%)
3. Medium (25-50%)
4. High (50-75%)
5. Very High (>75%)

**Impact (1-5):**
1. Very Low -- Negligible effect
2. Low -- Minor delays or cost (<5%)
3. Medium -- Moderate impact requiring plan adjustment (5-15%)
4. High -- Significant impact threatening objectives (15-30%)
5. Very High -- Severe impact potentially derailing project (>30%)

**Risk Score:** Probability x Impact (1-25)
**Classifications:** Negligible (1-1), Low (2-3), Moderate (4-6), High (8-12), Critical (15-25)"

### 2. Risk-by-Risk Analysis

For each identified risk, present a proposed analysis:

"**Risk [R-XXX]: [Risk Title]**

**My assessment:**
- **Probability: [score]** -- [Rationale: why this probability level, citing evidence from artifacts or context]
- **Impact: [score]** -- [Rationale: what would happen if this materializes, how it affects project objectives]
- **Risk Score: [probability x impact]**
- **Classification: [from impact matrix]**
- **Response urgency: [from impact matrix]**

**Do you agree with this scoring, or would you adjust the probability or impact?**"

Process user adjustments before moving to the next risk.

### 3. Risk Interdependency Analysis

After individual analysis, identify interdependencies:

"**Risk Interdependencies:**

Some risks are connected -- if one materializes, it affects the probability or impact of others:

| Primary Risk | Dependent Risk | Relationship |
|-------------|---------------|-------------|
| [R-XXX] | [R-YYY] | [If R-XXX occurs, R-YYY probability increases from X to Y] |

**Cascade scenarios:**
- **Scenario 1:** If [R-XXX] triggers, it could cascade to [R-YYY] and [R-ZZZ], creating a combined impact of...
- **Scenario 2:** ...

**Do these interdependencies make sense? Are there connections I've missed?**"

### 4. Generate Risk Heat Map

Build the risk heat map by placing risk IDs in the probability-impact grid:

"|  | Very Low Impact | Low Impact | Medium Impact | High Impact | Very High Impact |
|---|---|---|---|---|---|
| Very High Prob | | | | | |
| High Prob | | | | | |
| Medium Prob | | | | | |
| Low Prob | | | | | |
| Very Low Prob | | | | | |"

### 5. Present Analysis Summary

"**Risk Analysis Summary for {{project_name}}:**

**Risk Distribution:**
- Critical risks: [count] -- [list risk IDs]
- High risks: [count] -- [list risk IDs]
- Moderate risks: [count] -- [list risk IDs]
- Low risks: [count] -- [list risk IDs]
- Negligible risks: [count] -- [list risk IDs]

**Top 5 Risks by Score:**
1. [R-XXX]: [Title] -- Score: [score] ([classification])
2. ...

**Key Interdependencies:** [summary]

**Overall risk profile:** [Assessment relative to stated risk tolerance]

**Do you agree with this overall analysis? Should we adjust any scores before developing mitigation strategies?**"

### 6. Update Output Document

Update the risk register with scores and classifications:
- Populate probability, impact, and score columns in the Risk Register Table
- Populate the Risk Heat Map section
- Add risk interdependency notes

### 7. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3]
critical_risks_count: [count]
high_risks_count: [count]
overall_risk_level: '[Low / Medium / High / Critical]'
```

**[A] Amend** risk scores based on new information
**[P] Pause** and save progress
**[C] Continue** to mitigation strategies

## SUCCESS METRICS:

- Every identified risk scored for probability and impact
- Scoring rationale provided with evidence for each risk
- User validated or adjusted each score
- Risk scores calculated and classified using the impact matrix
- Risk interdependencies identified and documented
- Risk heat map populated
- Overall risk profile assessed against stated risk tolerance
- Output document updated with analysis results

## FAILURE MODES:

- Scoring risks without providing rationale
- Not giving user opportunity to adjust scores
- Using scoring scales inconsistently across risks
- Missing risk interdependencies
- Not generating the risk heat map
- Proceeding to step 4 without user approval of analysis

## NEXT STEP:

After user selects [C], load `./step-04-mitigation-strategies.md`
