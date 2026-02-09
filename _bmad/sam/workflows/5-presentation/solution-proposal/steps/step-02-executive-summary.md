# Step 2: Executive Summary

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative discovery
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on crafting a compelling executive summary only
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Present A/P/C menu after generating content
- ONLY save when user chooses C (Continue)
- Update frontmatter `stepsCompleted: [1, 2]` before loading next step
- FORBIDDEN to load next step until C is selected

## COLLABORATION MENUS (A/P/C):

- **A (Advanced Elicitation)**: Deep-dive into executive stakeholder concerns, refine the value proposition language, explore alternative framings of the solution narrative
- **P (Party Mode)**: Brainstorm multiple angles for the executive summary, explore creative hooks and compelling opening statements
- **C (Continue)**: Approve the executive summary and proceed to problem framing

## PROTOCOL INTEGRATION:

- When 'A' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml`
- When 'P' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/party-mode/workflow.md`
- PROTOCOLS always return to display this step's A/P/C menu after completion

## YOUR TASK:

Craft a concise, compelling executive summary that communicates the problem, proposed solution, key benefits, required investment, and timeline in language appropriate for C-suite and senior decision-makers. The summary should be self-contained -- a busy executive reading only this section should understand the full proposition.

## EXECUTIVE SUMMARY SEQUENCE:

### 1. Extract Key Inputs

From the loaded solution artifacts, extract and present:

"**Key inputs for executive summary:**

| Input | Source | Content Summary |
|-------|--------|----------------|
| Problem statement | problem-assessment.md | [1-2 sentence summary of the core problem] |
| Business impact | problem-assessment.md | [Quantified impact if available] |
| Solution approach | solution-architecture.md | [1 sentence description] |
| Key benefits | tradeoff-analysis.md | [Top 3 benefits] |
| Cost estimate | [user input needed] | [Rough order of magnitude] |
| Timeline | [user input needed] | [High-level timeline] |
| Key risks | risk-register.md | [Top 2-3 risks] |

**Do these inputs accurately represent the core narrative? Any corrections?**"

### 2. Gather Missing Executive Context

"**To craft a compelling executive summary, I need to understand:**

1. **What is the investment range?** (Rough order of magnitude is fine -- $X00K, $XM, etc.)
2. **What is the expected timeline from approval to first value delivery?**
3. **Is there a specific business event or deadline driving urgency?** (Regulatory deadline, competitive pressure, contract renewal?)
4. **What metric does the executive team care about most?** (Revenue impact, cost savings, risk reduction, customer satisfaction, market share?)
5. **What is the one-line elevator pitch you'd use to describe this to the CEO?**"

### 3. Draft Problem Statement (One Paragraph)

"**Problem Statement Draft:**

[Organization/business unit] currently faces [core problem in business terms]. This results in [quantified business impact: revenue loss, operational cost, risk exposure, customer churn]. Without action, [consequence of inaction with timeline]. [Urgency driver if applicable].

**Does this accurately capture the problem from an executive perspective?**"

### 4. Draft Proposed Solution (One Paragraph)

"**Proposed Solution Draft:**

We recommend [solution name/approach] -- [one-sentence description of what it does]. This solution [key differentiator from alternatives]. It will be delivered in [N] phases over [timeline], with initial value realized by [first milestone date]. The approach was validated through [mention architecture review, POC, or similar validation].

**Does this framing resonate with how executives think about this solution?**"

### 5. Key Benefits Table

"**Key Benefits:**

| # | Benefit | Category | Estimated Impact | When Realized |
|---|---------|----------|-----------------|--------------|
| 1 | [Primary benefit in business language] | Revenue / Cost / Risk / Efficiency | [Quantified if possible] | [Phase/quarter] |
| 2 | [Secondary benefit] | [Category] | [Impact] | [Timeline] |
| 3 | [Tertiary benefit] | [Category] | [Impact] | [Timeline] |

**Strategic alignment:** [How the solution connects to organizational strategy]

**Are these the right benefits to lead with? Should we reorder or reframe any?**"

### 6. Investment and Timeline Summary

"**Investment Summary:**

| Category | Estimate | Confidence |
|----------|----------|-----------|
| Implementation cost | [Amount] | [High/Medium/Low] |
| Annual operating cost | [Amount] | [High/Medium/Low] |
| Total first-year investment | [Amount] | |
| Expected ROI | [Percentage or ratio] | [High/Medium/Low] |
| Payback period | [Duration] | [High/Medium/Low] |

**Timeline highlights:**
- **Decision needed by:** [Date, if applicable]
- **Implementation start:** [Target date]
- **First value delivery:** [Milestone date]
- **Full deployment:** [Target date]

**Are these estimates realistic? Any adjustments needed?**"

### 7. Assemble Executive Summary

Combine the approved elements into a cohesive executive summary (target: 300-500 words):

"**EXECUTIVE SUMMARY**

[Problem paragraph]

[Solution paragraph]

[Benefits paragraph -- weave the top benefits into narrative form]

[Investment and timeline paragraph]

[Call to action -- what decision is being asked for]

**Review this assembled summary. Does it tell a compelling, self-contained story?**"

### 8. Process User Feedback

Refine based on user input. Pay special attention to:
- Tone (too technical? too vague? right level?)
- Accuracy of numbers and claims
- Alignment with executive priorities identified in step 1
- Strength of the call to action

### 9. Update Output Document

Populate the Executive Summary section in `{output_file}`.

### 10. Update Frontmatter

```yaml
stepsCompleted: [1, 2]
executive_summary_word_count: [count]
primary_benefit: '[top benefit]'
investment_range: '[range]'
```

**[A] Advanced Elicitation** -- refine executive messaging
**[P] Party Mode** -- brainstorm alternative framings
**[C] Continue** to problem framing

## APPEND TO DOCUMENT:

When user selects [C], update the Executive Summary section in `{output_file}`.

## SUCCESS METRICS:

- Executive summary is self-contained and tells a complete story
- Problem stated in business terms with quantified impact
- Solution described without jargon, focused on outcomes
- Benefits are quantified and tied to business metrics
- Investment and timeline are clear with appropriate confidence levels
- Call to action is specific and actionable
- Summary is 300-500 words (concise enough for busy executives)
- User confirmed the summary resonates with the target audience

## FAILURE MODES:

- Using technical jargon in an executive-facing summary
- Benefits not quantified or too vague
- Missing the call to action
- Summary too long (executives will not read 2+ pages)
- Not addressing the primary expected objection identified in step 1
- Investment figures missing or unrealistic
- Not tailoring language to the specific audience identified in step 1

## NEXT STEP:

After user selects 'C' and content is saved, load `./step-03-problem-framing.md`
