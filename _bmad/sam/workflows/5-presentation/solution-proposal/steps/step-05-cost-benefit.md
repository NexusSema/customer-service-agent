# Step 5: Cost-Benefit Analysis

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative discovery
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on building a defensible cost-benefit analysis only
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Present A/P/C menu after generating content
- ONLY save when user chooses C (Continue)
- Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5]` before loading next step
- FORBIDDEN to load next step until C is selected

## COLLABORATION MENUS (A/P/C):

- **A (Advanced Elicitation)**: Challenge cost assumptions, explore hidden costs, refine benefit quantification methodology, stress-test ROI projections
- **P (Party Mode)**: Brainstorm additional benefit categories, explore creative ways to present financial data, generate multiple ROI scenarios
- **C (Continue)**: Approve the cost-benefit analysis and proceed to implementation roadmap

## PROTOCOL INTEGRATION:

- When 'A' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml`
- When 'P' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/party-mode/workflow.md`
- PROTOCOLS always return to display this step's A/P/C menu after completion

## YOUR TASK:

Build a credible, defensible cost-benefit analysis covering implementation costs (people, licensing, infrastructure), operational costs, quantified benefits (tangible and intangible), ROI projection, and payback period. Use ranges rather than point estimates to signal intellectual honesty. Pull cost context from architecture artifacts and benefit context from problem-assessment.md.

## COST-BENEFIT SEQUENCE:

### 1. Gather Cost Inputs

"**Before building the cost model, I need to understand your cost structure:**

1. **Team composition:** How many developers, what seniority mix? (Or will this be outsourced/contracted?)
2. **Loaded cost per developer:** What is the fully-loaded annual cost per developer in your organization? (Salary + benefits + overhead)
3. **Existing infrastructure:** Is there existing cloud/infrastructure spend we can leverage, or is this greenfield?
4. **Licensing known costs:** Are there specific vendor licenses already identified with known pricing?
5. **Implementation duration:** What is the expected implementation timeline? (We defined this in the executive summary -- confirming)
6. **Contingency expectation:** Does your organization typically apply a contingency factor? (10%, 20%, 30%?)

**These inputs are critical for a credible cost model. Even rough estimates are better than guesses.**"

### 2. Implementation Cost Breakdown

"**Implementation Costs (One-Time):**

| Category | Item | Low Estimate | High Estimate | Assumptions | Confidence |
|----------|------|-------------|--------------|------------|-----------|
| **People** | Development team | $[amount] | $[amount] | [N developers x M months x loaded rate] | [H/M/L] |
| | Architecture / Tech Lead | $[amount] | $[amount] | [Assumptions] | [H/M/L] |
| | Project management | $[amount] | $[amount] | [Assumptions] | [H/M/L] |
| | QA / Testing | $[amount] | $[amount] | [Assumptions] | [H/M/L] |
| **Infrastructure** | Cloud setup / provisioning | $[amount] | $[amount] | [Assumptions] | [H/M/L] |
| | Development environments | $[amount] | $[amount] | [Assumptions] | [H/M/L] |
| | CI/CD pipeline setup | $[amount] | $[amount] | [Assumptions] | [H/M/L] |
| **Licensing** | Software licenses (one-time) | $[amount] | $[amount] | [Specific products] | [H/M/L] |
| **Other** | Training | $[amount] | $[amount] | [Assumptions] | [H/M/L] |
| | Data migration | $[amount] | $[amount] | [Assumptions] | [H/M/L] |
| | Change management | $[amount] | $[amount] | [Assumptions] | [H/M/L] |
| **Contingency** | [X%] of subtotal | $[amount] | $[amount] | [Standard practice] | |
| **TOTAL IMPLEMENTATION** | | **$[total]** | **$[total]** | | |

**Are these cost categories complete? Any items I am missing or should adjust?**"

### 3. Operational Cost Breakdown

"**Annual Operational Costs (Recurring):**

| Category | Item | Low Estimate | High Estimate | Assumptions | Confidence |
|----------|------|-------------|--------------|------------|-----------|
| **Infrastructure** | Cloud hosting / compute | $[amount] | $[amount] | [Based on architecture sizing] | [H/M/L] |
| | Data storage | $[amount] | $[amount] | [Growth assumptions] | [H/M/L] |
| | Network / CDN | $[amount] | $[amount] | [Traffic assumptions] | [H/M/L] |
| **Licensing** | Annual software licenses | $[amount] | $[amount] | [Specific products] | [H/M/L] |
| | SaaS subscriptions | $[amount] | $[amount] | [Specific services] | [H/M/L] |
| **People** | Operations / SRE support | $[amount] | $[amount] | [N FTEs or % allocation] | [H/M/L] |
| | Ongoing development / enhancement | $[amount] | $[amount] | [Assumptions] | [H/M/L] |
| **Other** | Monitoring / observability tooling | $[amount] | $[amount] | [Assumptions] | [H/M/L] |
| | Security / compliance | $[amount] | $[amount] | [Assumptions] | [H/M/L] |
| **TOTAL ANNUAL OPERATIONS** | | **$[total]** | **$[total]** | | |

**Cost trajectory notes:**
- Year 1: [Higher due to stabilization]
- Year 2: [Steady state expected]
- Year 3+: [Growth projections if applicable]

**Do these operational costs align with your organizational norms?**"

### 4. Benefits Quantification

"**Quantified Benefits:**

| # | Benefit | Category | Annual Value (Low) | Annual Value (High) | Quantification Method | Confidence |
|---|---------|----------|-------------------|--------------------|-----------------------|-----------|
| 1 | [Revenue increase / new revenue] | Tangible | $[amount] | $[amount] | [How calculated] | [H/M/L] |
| 2 | [Cost savings / efficiency] | Tangible | $[amount] | $[amount] | [How calculated] | [H/M/L] |
| 3 | [Risk reduction value] | Tangible | $[amount] | $[amount] | [Expected loss x probability reduction] | [H/M/L] |
| 4 | [Productivity improvement] | Tangible | $[amount] | $[amount] | [FTEs x % time saved x loaded cost] | [H/M/L] |
| **TOTAL TANGIBLE BENEFITS** | | | **$[total]** | **$[total]** | | |

**Intangible Benefits (Not Quantified but Significant):**

| # | Benefit | Strategic Value | Evidence |
|---|---------|----------------|---------|
| 1 | [Customer satisfaction improvement] | [Why it matters strategically] | [Supporting data] |
| 2 | [Employee experience improvement] | [Why it matters strategically] | [Supporting data] |
| 3 | [Competitive positioning] | [Why it matters strategically] | [Supporting data] |
| 4 | [Future optionality / platform value] | [Why it matters strategically] | [Supporting data] |

**Are these benefit estimates defensible? Which ones will executives challenge?**"

### 5. ROI Projection

"**ROI Summary (3-Year Projection):**

| Metric | Conservative | Expected | Optimistic |
|--------|-------------|---------|-----------|
| Total implementation cost | $[high estimate] | $[midpoint] | $[low estimate] |
| Annual operational cost | $[high estimate] | $[midpoint] | $[low estimate] |
| Annual tangible benefits | $[low estimate] | $[midpoint] | $[high estimate] |
| **3-Year Total Cost** | **$[total]** | **$[total]** | **$[total]** |
| **3-Year Total Benefit** | **$[total]** | **$[total]** | **$[total]** |
| **3-Year Net Value** | **$[total]** | **$[total]** | **$[total]** |
| **ROI** | **[%]** | **[%]** | **[%]** |
| **Payback Period** | **[months]** | **[months]** | **[months]** |

**Break-even analysis:**
- The investment breaks even after [N] months in the expected scenario
- Even in the conservative scenario, payback occurs within [N] months
- [If applicable: The solution begins generating net value in Year [N]]

**Sensitivity: which assumptions, if wrong, would most affect the ROI?**
1. [Most sensitive assumption]
2. [Second most sensitive]
3. [Third most sensitive]

**Is this projection methodology credible for your organization's financial review?**"

### 6. Cost-Benefit Visualization

"**Recommended visual for the proposal:**

```
Year 0          Year 1          Year 2          Year 3
[-$Implementation-]
                [-$Operations--][-$Operations--][-$Operations--]
                [+$Benefits++++][+$Benefits++++][+$Benefits++++]
                      ^
                Payback point
```

**Cumulative cash flow (simplified):**
- End of Year 0: -$[implementation cost]
- End of Year 1: -$[remaining negative]
- End of Year 2: +$[positive territory]
- End of Year 3: +$[cumulative value]

**Would a visual like this work for your audience, or do they prefer pure tables?**"

### 7. Process User Feedback

Refine based on user input. Critical areas:
- Are cost estimates defensible? (Finance will challenge them)
- Are benefits realistic? (Better to under-promise)
- Is the ROI methodology acceptable to the finance team?
- Are the scenarios (conservative/expected/optimistic) realistic?

### 8. Update Output Document

Populate the Cost-Benefit Analysis section in `{output_file}`.

### 9. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3, 4, 5]
total_implementation_cost_range: '[low-high]'
annual_operational_cost_range: '[low-high]'
annual_benefit_range: '[low-high]'
expected_roi: '[percentage]'
payback_period: '[months]'
```

**[A] Advanced Elicitation** -- stress-test financial assumptions
**[P] Party Mode** -- explore alternative financial framings
**[C] Continue** to implementation roadmap

## APPEND TO DOCUMENT:

When user selects [C], update the Cost-Benefit Analysis section in `{output_file}`.

## SUCCESS METRICS:

- All cost categories identified with ranges (not point estimates)
- Assumptions explicitly stated for every line item
- Confidence levels assigned to each estimate
- Benefits quantified with clear methodology
- Intangible benefits acknowledged separately
- ROI presented in three scenarios (conservative/expected/optimistic)
- Payback period calculated
- Sensitivity analysis identifies key assumptions
- User validated estimates are defensible

## FAILURE MODES:

- Point estimates without ranges (signals false precision)
- Hidden assumptions not documented
- Benefits inflated without methodology
- Missing operational costs (only showing implementation)
- No sensitivity analysis (what if we are wrong?)
- ROI methodology not suitable for the organization's financial review process
- Not separating tangible from intangible benefits
- Contingency not included in cost estimates

## NEXT STEP:

After user selects 'C' and content is saved, load `./step-06-roadmap.md`
