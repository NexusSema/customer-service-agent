# Step 3: Problem Framing

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative discovery
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on framing the problem for executive audience only
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Present A/P/C menu after generating content
- ONLY save when user chooses C (Continue)
- Update frontmatter `stepsCompleted: [1, 2, 3]` before loading next step
- FORBIDDEN to load next step until C is selected

## COLLABORATION MENUS (A/P/C):

- **A (Advanced Elicitation)**: Explore hidden pain points, quantify impacts the user may not have considered, challenge assumptions about the problem scope
- **P (Party Mode)**: Brainstorm multiple ways to frame the problem, explore emotional vs. rational angles, test different urgency drivers
- **C (Continue)**: Approve the problem framing and proceed to solution overview

## PROTOCOL INTEGRATION:

- When 'A' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml`
- When 'P' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/party-mode/workflow.md`
- PROTOCOLS always return to display this step's A/P/C menu after completion

## YOUR TASK:

Frame the problem for an executive audience by articulating current state pain points, quantifying business impact, establishing the cost of inaction, and identifying urgency drivers. Pull primary content from `problem-assessment.md` and enrich with stakeholder context from `stakeholder-map.md`.

## PROBLEM FRAMING SEQUENCE:

### 1. Extract Problem Assessment Data

From `{solution_artifacts}/problem-assessment.md`, extract:

"**Problem Assessment Summary:**

| Dimension | Current State |
|-----------|--------------|
| Core problem | [What is broken or missing] |
| Who is affected | [Stakeholder groups impacted] |
| How long has this existed | [Duration / history] |
| Current workarounds | [What people do today to cope] |
| Root causes identified | [Underlying causes] |

**Does this accurately reflect the problem as you understand it?**"

### 2. Current State Pain Points

"**Current State Pain Points:**

Organize pain points by stakeholder group (from stakeholder-map.md):

| # | Pain Point | Affected Stakeholders | Frequency | Severity (1-5) |
|---|-----------|----------------------|-----------|----------------|
| 1 | [Specific operational pain] | [Who experiences it] | [Daily/Weekly/Monthly] | [Rating] |
| 2 | [Customer-facing pain] | [Who experiences it] | [Frequency] | [Rating] |
| 3 | [Revenue/cost pain] | [Who experiences it] | [Frequency] | [Rating] |
| 4 | [Risk/compliance pain] | [Who experiences it] | [Frequency] | [Rating] |
| 5 | [Strategic/competitive pain] | [Who experiences it] | [Frequency] | [Rating] |

**Are these the right pain points to emphasize? Which resonates most with the decision-makers?**"

### 3. Quantified Business Impact

"**Quantified Business Impact:**

| Impact Category | Current Annual Impact | How Measured | Confidence |
|----------------|----------------------|-------------|-----------|
| Revenue loss / missed revenue | [$ amount or range] | [Methodology] | [H/M/L] |
| Operational inefficiency cost | [$ amount or range] | [Methodology] | [H/M/L] |
| Customer impact | [Churn rate, NPS drop, support tickets] | [Methodology] | [H/M/L] |
| Risk exposure | [$ amount if risk materializes] | [Methodology] | [H/M/L] |
| Opportunity cost | [What could be done instead] | [Methodology] | [H/M/L] |
| **Total quantified impact** | **[$ total range]** | | |

**Important questions for accurate quantification:**
1. **Do you have actual data for any of these numbers?** (Even ballpark figures strengthen the case)
2. **Which impacts does the executive team already acknowledge?** (Lead with what they already believe)
3. **Are there impacts we are NOT quantifying that should be mentioned qualitatively?**"

### 4. Cost of Inaction Analysis

"**Cost of Inaction (What happens if we do nothing):**

| Timeframe | Consequence | Probability | Impact |
|-----------|------------|------------|--------|
| Next 6 months | [Near-term consequence] | [H/M/L] | [Description] |
| 6-12 months | [Medium-term consequence] | [H/M/L] | [Description] |
| 12-24 months | [Long-term consequence] | [H/M/L] | [Description] |
| Beyond 24 months | [Strategic consequence] | [H/M/L] | [Description] |

**Compounding effects:**
- [How the problem gets worse over time]
- [How workarounds become increasingly unsustainable]
- [How competitive disadvantage grows]

**Tipping points:**
- [Specific events or thresholds that would make the problem critical]
- [Regulatory deadlines, contract renewals, competitive launches]

**Is the 'do nothing' scenario realistic? Have I captured the right trajectory?**"

### 5. Urgency Drivers

"**Urgency Drivers:**

| Driver | Type | Deadline | Impact of Missing It |
|--------|------|----------|---------------------|
| [Regulatory requirement] | External / Mandatory | [Date] | [Consequence] |
| [Competitive pressure] | External / Strategic | [Window] | [Consequence] |
| [Contract renewal] | External / Financial | [Date] | [Consequence] |
| [Technology end-of-life] | Internal / Technical | [Date] | [Consequence] |
| [Organizational change] | Internal / Strategic | [Window] | [Consequence] |

**Which urgency driver is most compelling to the decision-makers?**"

### 6. Compose Problem Narrative

Assemble the approved elements into a compelling problem narrative:

"**PROBLEM & OPPORTUNITY**

**The Current Reality**
[Opening that paints the picture of the current state -- use specific, relatable examples]

**The Business Impact**
[Quantified impact paragraph -- lead with the numbers the executive team cares about most]

**The Cost of Inaction**
[What happens if nothing changes -- escalating consequences with timeline]

**The Window of Opportunity**
[Why now is the right time -- urgency drivers and strategic alignment]

**Review the complete problem narrative. Does it create appropriate urgency without being alarmist?**"

### 7. Process User Feedback

Refine based on user input. Focus on:
- Are the numbers defensible? (Executives will challenge them)
- Is the urgency genuine or manufactured? (Credibility is paramount)
- Does it speak to what decision-makers actually care about?
- Is the emotional vs. rational balance appropriate for this audience?

### 8. Update Output Document

Populate the Problem & Opportunity section in `{output_file}`.

### 9. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3]
pain_points_count: [count]
quantified_impact_total: '[range]'
primary_urgency_driver: '[driver]'
```

**[A] Advanced Elicitation** -- deeper problem exploration
**[P] Party Mode** -- brainstorm framing alternatives
**[C] Continue** to solution overview

## APPEND TO DOCUMENT:

When user selects [C], update the Problem & Opportunity section in `{output_file}`.

## SUCCESS METRICS:

- Pain points organized by stakeholder group with severity ratings
- Business impact quantified with methodology and confidence levels
- Cost of inaction presented with escalating timeline
- At least one urgency driver identified with specific deadline
- Problem narrative is compelling without being alarmist
- Numbers are defensible and sourced
- Narrative connects to what decision-makers care about
- User confirmed the problem framing resonates with the target audience

## FAILURE MODES:

- Pain points too technical, not framed in business terms
- Business impact not quantified (or quantities feel fabricated)
- Cost of inaction missing or unconvincing
- No urgency drivers identified (proposal feels like "nice to have")
- Problem framing too negative or alarmist (undermines credibility)
- Not connecting pain points to specific stakeholder groups
- Proceeding without user validation of numbers

## NEXT STEP:

After user selects 'C' and content is saved, load `./step-04-solution-overview.md`
