# Step 4: Mitigation Strategies

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative planning -- mitigation requires organizational context
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on mitigation strategies for high and critical risks
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Focus mitigation planning on high and critical risks first
- Use the four mitigation strategies: avoid, mitigate, transfer, accept
- Assign owners and define trigger conditions
- Update frontmatter `stepsCompleted: [1, 2, 3, 4]` before loading next step
- FORBIDDEN to load next step until user approves mitigation strategies

## CONTEXT BOUNDARIES:

- Risk analysis from step-03 determines which risks need mitigation
- User's risk tolerance from step-01 influences strategy selection
- Organizational context from user is critical for realistic mitigation
- Focus on HIGH and CRITICAL risks primarily; moderate risks secondarily

## YOUR TASK:

For each high and critical risk, collaboratively develop mitigation strategies choosing from avoid, mitigate, transfer, or accept. Assign owners, define trigger conditions, and plan contingency responses.

## MITIGATION PLANNING SEQUENCE:

### 1. Mitigation Strategy Framework

Present the four strategies:

"For each high and critical risk, we'll select the most appropriate strategy:

- **Avoid:** Eliminate the risk by changing the approach or removing the source
- **Mitigate:** Reduce probability or impact through specific preventive actions
- **Transfer:** Shift the risk to a third party (vendor SLA, insurance, outsourcing)
- **Accept:** Acknowledge the risk, prepare contingency if it materializes

We'll start with the highest-scored risks and work down."

### 2. Critical Risk Mitigation

For each CRITICAL risk (score 15-25):

"**Risk [R-XXX]: [Title]** (Score: [score] -- CRITICAL)

**Analysis reminder:** [Brief risk description and why it scored critical]

**Recommended strategy: [Avoid/Mitigate/Transfer/Accept]**
- **Rationale:** [Why this strategy is most appropriate]
- **Specific actions:**
  1. [Concrete action with timeline]
  2. [Concrete action with timeline]
  3. [Concrete action with timeline]
- **Proposed owner:** [Role or individual]
- **Timeline:** [When actions must be completed]
- **Residual risk after mitigation:** [Expected reduction in probability/impact]

**Trigger condition:** [What would indicate this risk is materializing]
**Contingency plan:** [What to do if the risk materializes despite mitigation]
  1. [Immediate response action]
  2. [Escalation path]
  3. [Recovery approach]
- **Decision maker for contingency:** [Who decides to activate contingency]

**Do you agree with this strategy? Who should own this risk? Are the actions realistic?**"

### 3. High Risk Mitigation

For each HIGH risk (score 8-12):

Apply the same structured approach but with proportionally less detail:

"**Risk [R-XXX]: [Title]** (Score: [score] -- HIGH)

**Recommended strategy: [Strategy]**
- **Key actions:**
  1. [Action]
  2. [Action]
- **Proposed owner:** [Role]
- **Trigger condition:** [Signal]
- **Contingency:** [Brief contingency plan]

**Do you agree? Any adjustments?**"

### 4. Moderate Risk Summary

For MODERATE risks (score 4-6), provide a summary approach:

"**Moderate risks -- recommended default strategies:**

| Risk ID | Risk Title | Recommended Strategy | Key Action |
|---------|-----------|---------------------|-----------|
| [R-XXX] | [Title] | [Strategy] | [One key action] |

These moderate risks will be monitored during regular reviews. **Do any of these warrant more detailed mitigation planning?**"

### 5. Low/Negligible Risk Acknowledgment

"**Low and negligible risks** ([count] risks) will be documented in the register and monitored during regular reviews. No specific mitigation actions are planned.

**Is this acceptable, or should any be elevated?**"

### 6. Mitigation Dependency Check

"**Mitigation dependencies to be aware of:**
- [Mitigation A for R-XXX depends on completing mitigation B for R-YYY first]
- [Multiple risks share the same owner -- capacity check needed]
- [Mitigation timeline conflicts with implementation schedule]

**Any concerns about mitigation capacity or dependencies?**"

### 7. Update Output Document

Update the risk register with mitigation information:
- Populate mitigation strategy and owner columns in the Risk Register Table
- Add detailed Mitigation Plans section for high/critical risks
- Add Contingency Plans section with trigger conditions

### 8. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3, 4]
risks_with_mitigation: [count]
mitigation_owners_assigned: [count]
contingency_plans_defined: [count]
```

**[A] Amend** mitigation strategies
**[P] Pause** and save progress
**[C] Continue** to risk register compilation

## SUCCESS METRICS:

- All critical risks have detailed mitigation plans with owners and timelines
- All high risks have mitigation strategies with key actions
- Moderate risks have summary strategies documented
- Trigger conditions defined for high and critical risks
- Contingency plans defined with escalation paths
- Mitigation dependencies identified
- User validated all strategies and owner assignments
- Output document updated with mitigation sections

## FAILURE MODES:

- Developing mitigation without user input on feasibility
- Not assigning risk owners
- Missing trigger conditions for high/critical risks
- No contingency planning for critical risks
- Mitigation actions that are too vague to be actionable
- Not considering mitigation dependencies and sequencing
- Proceeding to step 5 without user approval

## NEXT STEP:

After user selects [C], load `./step-05-risk-register.md`
