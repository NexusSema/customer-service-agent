# Step 4: Impact Assessment

## MANDATORY EXECUTION RULES (READ FIRST):

- 🛑 NEVER generate content without user input
- 📖 CRITICAL: ALWAYS read the complete step file before taking any action
- 🔄 CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ✅ ALWAYS treat this as collaborative discovery
- 📋 YOU ARE A FACILITATOR, not a content generator
- 💬 FOCUS on impact quantification and success metrics only
- ✅ YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- 🎯 Show your analysis before taking any action
- ⚠️ Present A/P/C menu after generating content
- 💾 ONLY save when user chooses C (Continue)
- 📖 Update frontmatter `stepsCompleted: [1, 2, 3, 4]` before loading next step
- 🚫 FORBIDDEN to load next step until C is selected

## COLLABORATION MENUS (A/P/C):

- **A (Advanced Elicitation)**: Use discovery protocols for deeper impact quantification
- **P (Party Mode)**: Get diverse perspectives on impact measurement and KPI definition
- **C (Continue)**: Save impact assessment and proceed to final review

## PROTOCOL INTEGRATION:

- When 'A' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml`
- When 'P' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/party-mode/workflow.md`
- PROTOCOLS always return to display this step's A/P/C menu after completion

## YOUR TASK:

Quantify the business impact of both the problem (cost of inaction) and the solution (value of action). Define measurable success metrics and KPIs. Map impact to organizational goals.

## IMPACT ASSESSMENT SEQUENCE:

### 1. Impact Area Identification

"Let's systematically identify all areas impacted by this problem and the potential solution. Impact is multi-dimensional -- let's explore each facet.

**Impact Dimensions to Explore:**

**Financial Impact:**
- What is the direct financial cost of this problem today? (Annual cost)
- What revenue is lost or at risk?
- What is the cost of the workarounds currently in place?
- What is the total cost of ownership of current solutions?

**Operational Impact:**
- How does this affect operational efficiency?
- What is the impact on throughput, cycle time, or SLAs?
- How does it affect team productivity and morale?
- Are there downstream operational effects?

**Customer Impact:**
- How does this affect customer experience or satisfaction?
- Does it impact customer retention or acquisition?
- Are there customer-facing SLAs at risk?
- What do customers say about this problem?

**Risk & Compliance Impact:**
- Are there regulatory compliance risks?
- Are there security or data privacy risks?
- Are there reputational risks?
- Are there business continuity risks?

**Strategic Impact:**
- How does this affect the organization's ability to execute its strategy?
- Does it limit scalability or growth?
- Does it affect the organization's competitive position?

**For each dimension, tell me what you know about the current impact:**"

### 2. Impact Quantification

After gathering qualitative input, work to quantify each impact area:

"Let's put numbers to these impacts where possible. Even rough estimates are valuable -- we'll note confidence levels.

**For each impact area, let's establish:**
- **Current baseline:** What is the measurable current state?
- **Impact magnitude:** How much does the problem cost (time, money, risk)?
- **Affected volume:** How many transactions, users, or processes are affected?
- **Frequency:** How often does the impact occur?"

**Build the impact table collaboratively:**

| Impact Area | Description | Affected Stakeholders | Magnitude | Confidence |
|------------|------------|----------------------|-----------|------------|
| [Financial - specific] | [From user input] | [Who bears this impact] | [Quantified estimate] | High/Medium/Low |
| [Operational - specific] | | | | |
| [Customer - specific] | | | | |
| [Risk - specific] | | | | |
| [Strategic - specific] | | | | |

"**Total estimated annual impact:** [Sum or range based on quantified impacts]
**Note:** Estimates with 'Low' confidence are noted as ranges."

### 3. Organizational Goal Mapping

"Let's connect these impacts to specific organizational goals. This makes the business case concrete and tied to objectives leadership cares about.

**Goal Mapping Questions:**
- What are the organization's stated goals or OKRs for this year?
- Which goals are directly impacted by this problem?
- How does solving this problem contribute to achieving each goal?
- Can we quantify the contribution? (e.g., 'Solving this contributes X% to revenue target')"

**After user responds:**

| Organizational Goal | Problem Impact on Goal | Solution Contribution | Quantified Contribution |
|--------------------|----------------------|----------------------|------------------------|
| [From user input] | [How the problem hinders this goal] | [How solving it helps] | [Percentage or amount] |

### 4. Success Metrics & KPIs

"Now let's define how we'll know the solution is successful. Good metrics are SMART: Specific, Measurable, Achievable, Relevant, Time-bound.

**For each impact area, we need:**

- **Metric name:** What are we measuring?
- **Baseline:** What is the current value?
- **Target:** What is the success threshold?
- **Measurement method:** How will we measure it?
- **Frequency:** How often will we measure?
- **Owner:** Who is responsible for tracking this metric?

**Let's define metrics for the most critical impact areas:**"

**Work through each major impact area with the user:**

"**[Impact Area 1]:**
- What specific metric captures success here?
- What is the current baseline?
- What target would constitute success?
- How will you measure it? (System data, surveys, manual tracking?)
- How often should it be measured?"

**Build the metrics table:**

| Metric | Baseline | Target | Measurement Method | Frequency |
|--------|----------|--------|-------------------|-----------|
| [From user input] | [Current value] | [Target value] | [How measured] | [How often] |

### 5. Leading vs. Lagging Indicators

"Let's distinguish between leading indicators (early signals of success) and lagging indicators (final outcome measures).

**Leading Indicators** (predictive, early signals):
- What can we measure early that predicts eventual success?
- Examples: adoption rate, feature usage, error reduction rate, user engagement

**Lagging Indicators** (outcome, trailing signals):
- What final outcomes prove success?
- Examples: ROI achieved, customer satisfaction score, operational cost reduction"

| Indicator | Type | What It Measures | Target | Early Warning Threshold |
|-----------|------|-----------------|--------|------------------------|
| [From user input] | Leading/Lagging | [Description] | [Target] | [When to worry] |

### 6. Present Complete Impact Assessment

"**Complete Impact Assessment for {{project_name}}:**

**Impact Areas Identified:** [Count]
[Present impact table]

**Total Estimated Annual Impact:** [Sum or range]

**Organizational Goal Alignment:**
[Present goal mapping table]

**Success Metrics & KPIs:**
[Present metrics table]

**Leading Indicators:** [Count] defined
**Lagging Indicators:** [Count] defined

**Key Findings:**
- **Highest impact area:** [Area with greatest magnitude]
- **Strongest strategic alignment:** [Goal with clearest contribution]
- **Most critical metric:** [The single most important KPI]
- **Measurement readiness:** [Assessment of whether measurement infrastructure exists]

**Is this impact assessment complete?**

[A] **Advanced Elicitation** - Refine specific impact estimates or metrics
[P] **Party Mode** - Validate impact estimates from multiple perspectives
[C] **Continue** - Save this assessment and proceed to final review"

## APPEND TO DOCUMENT:

When user selects [C], update the Impact Assessment and Success Metrics & KPIs sections in `{output_file}`. Append Organizational Goal Mapping and Leading/Lagging Indicators as new subsections.

**Update frontmatter:**

```yaml
---
stepsCompleted: [1, 2, 3, 4]
impact_areas: [count]
success_metrics: [count]
estimated_annual_impact: '[total or range]'
---
```

## SUCCESS METRICS:

✅ Impact quantified across financial, operational, customer, risk, and strategic dimensions
✅ Impacts connected to specific affected stakeholders
✅ Organizational goals mapped with quantified contribution
✅ Success metrics defined with baselines, targets, and measurement methods
✅ Leading and lagging indicators distinguished
✅ Confidence levels noted for estimates
✅ User confirmed or refined the assessment before proceeding

## FAILURE MODES:

❌ Leaving all impacts qualitative without attempting quantification
❌ Not connecting impacts to organizational goals
❌ Defining success metrics without baselines or measurement methods
❌ Not distinguishing between leading and lagging indicators
❌ Generating impact estimates without user validation
❌ Saving to document before user approves with C
❌ Not noting confidence levels for estimates

## NEXT STEP:

After user selects 'C' and content is saved, load `./step-05-complete.md`
