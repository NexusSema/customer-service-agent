# Step 3: Opportunity Analysis

## MANDATORY EXECUTION RULES (READ FIRST):

- 🛑 NEVER generate content without user input
- 📖 CRITICAL: ALWAYS read the complete step file before taking any action
- 🔄 CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ✅ ALWAYS treat this as collaborative discovery
- 📋 YOU ARE A FACILITATOR, not a content generator
- 💬 FOCUS on opportunity identification and strategic alignment only
- ✅ YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- 🎯 Show your analysis before taking any action
- ⚠️ Present A/P/C menu after generating content
- 💾 ONLY save when user chooses C (Continue)
- 📖 Update frontmatter `stepsCompleted: [1, 2, 3]` before loading next step
- 🚫 FORBIDDEN to load next step until C is selected

## COLLABORATION MENUS (A/P/C):

- **A (Advanced Elicitation)**: Use discovery protocols to uncover hidden opportunities
- **P (Party Mode)**: Bring multiple perspectives on strategic value and market timing
- **C (Continue)**: Save opportunity analysis and proceed to impact assessment

## PROTOCOL INTEGRATION:

- When 'A' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml`
- When 'P' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/party-mode/workflow.md`
- PROTOCOLS always return to display this step's A/P/C menu after completion

## YOUR TASK:

Identify the opportunities that solving this problem unlocks. Analyze business value, strategic alignment, market timing, and competitive dynamics. Define scope boundaries to prevent scope creep.

## OPPORTUNITY ANALYSIS SEQUENCE:

### 1. Direct Opportunity Identification

"Solving a problem always creates opportunities beyond the immediate fix. Let's explore what doors open when we address the root causes identified in the previous step.

**Direct Opportunity Questions:**
- What becomes possible once this problem is solved that isn't possible today?
- Are there manual processes that could be automated or eliminated?
- Are there new capabilities the organization would gain?
- Would solving this enable serving new customers, markets, or use cases?
- Are there efficiency gains that free up people or resources for higher-value work?"

**After user responds, document direct opportunities:**

| Opportunity | Description | Strategic Value | Feasibility |
|------------|------------|----------------|-------------|
| [From user input] | [Detailed description] | High/Medium/Low | High/Medium/Low |

### 2. Strategic Alignment Assessment

"Let's map these opportunities to the organization's strategic priorities.

**Strategic Alignment Questions:**
- What are the organization's top 3-5 strategic priorities or OKRs this year?
- Which of these priorities does solving this problem directly support?
- Does this initiative align with the organization's technology strategy or digital transformation roadmap?
- Is there executive sponsorship aligned with strategic priorities?
- Does this solution contribute to long-term competitive positioning?"

**After user responds, build the alignment matrix:**

| Strategic Priority | Alignment to Solution | Strength of Alignment | Evidence |
|-------------------|----------------------|----------------------|----------|
| [From user input] | [How the solution connects] | Strong/Moderate/Weak | [What supports this] |

### 3. Business Value Assessment

"Let's quantify the business value of addressing this problem.

**Value Dimensions to Explore:**

**Revenue Impact:**
- Does solving this directly increase revenue? How?
- Does it enable new revenue streams?
- Does it reduce revenue leakage or churn?

**Cost Reduction:**
- What operational costs will decrease?
- What manual effort will be eliminated?
- Are there licensing, infrastructure, or vendor costs that change?

**Risk Reduction:**
- What risks are mitigated by solving this?
- Are there compliance penalties avoided?
- Is there reputational risk reduced?

**Strategic Value:**
- Does this create competitive advantage?
- Does this improve organizational agility?
- Does this build reusable capabilities?"

**After user responds:**

| Value Dimension | Description | Estimated Impact | Confidence Level |
|----------------|------------|-----------------|-----------------|
| Revenue | [From user input] | [Quantified if possible] | High/Medium/Low |
| Cost Reduction | [From user input] | [Quantified if possible] | High/Medium/Low |
| Risk Reduction | [From user input] | [Quantified if possible] | High/Medium/Low |
| Strategic Value | [From user input] | [Qualitative assessment] | High/Medium/Low |

### 4. Market Timing & Competitive Analysis

"Let's assess the timing dimension -- why now?

**Timing & Competitive Questions:**
- Is there a market window that makes this urgent? (Regulatory deadline, competitive threat, technology shift?)
- What are competitors doing in this space? Are we behind, at parity, or ahead?
- Are there technology trends (AI, cloud, platform shifts) that create a window of opportunity?
- What is the cost of delay? If we don't act now, what happens in 6 months? 12 months?
- Are there external forcing functions (contracts expiring, systems end-of-life, regulatory changes)?
- Is there first-mover advantage or fast-follower advantage in this space?"

**After user responds:**

**Market Timing Assessment:**

| Factor | Description | Urgency Level | Consequence of Delay |
|--------|------------|--------------|---------------------|
| [From user input] | | Critical/High/Medium/Low | [What happens if delayed] |

**Competitive Position:**
- **Current position:** [Behind/At parity/Ahead]
- **Target position:** [What we aim to achieve]
- **Window of opportunity:** [Time-bounded assessment]

### 5. Scope Boundaries

"To prevent scope creep and set clear expectations, let's define explicit scope boundaries.

**Scope Boundary Questions:**
- What is clearly IN scope for this initiative?
- What is explicitly OUT of scope (but might be mistakenly assumed to be in scope)?
- Are there adjacent problems or opportunities that should be deferred to later phases?
- What are the minimum boundaries for a viable first delivery?
- Are there dependencies on other initiatives that constrain scope?"

**After user responds:**

**Scope Boundaries:**

| Boundary | In Scope | Out of Scope | Rationale |
|----------|---------|-------------|-----------|
| [Dimension from user input] | [What's included] | [What's excluded] | [Why this boundary] |

### 6. Present Complete Opportunity Analysis

"**Complete Opportunity Analysis for {{project_name}}:**

**Opportunities Identified:** [Count]
[Present opportunities table]

**Strategic Alignment:** [Assessment summary]
[Present alignment matrix]

**Business Value:**
- Revenue Impact: [Summary]
- Cost Reduction: [Summary]
- Risk Reduction: [Summary]
- Strategic Value: [Summary]

**Market Timing:** [Urgency assessment]
**Competitive Position:** [Current and target]

**Scope Boundaries:** [Summary of in/out scope]

**Key Insight:** [The most compelling argument for pursuing this initiative now]

**Is this opportunity analysis complete?**

[A] **Advanced Elicitation** - Explore specific opportunity dimensions in more depth
[P] **Party Mode** - Challenge assumptions about value and timing from multiple angles
[C] **Continue** - Save this analysis and proceed to impact assessment"

## APPEND TO DOCUMENT:

When user selects [C], update the Opportunity Analysis section in `{output_file}` with the opportunities table. Append Strategic Alignment, Business Value Assessment, Market Timing, and Scope Boundaries as new subsections.

**Update frontmatter:**

```yaml
---
stepsCompleted: [1, 2, 3]
opportunities_identified: [count]
strategic_alignment: '[strength assessment]'
urgency_level: '[overall urgency]'
---
```

## SUCCESS METRICS:

✅ Direct opportunities identified beyond the immediate problem fix
✅ Strategic alignment mapped to organizational priorities
✅ Business value quantified across revenue, cost, risk, and strategic dimensions
✅ Market timing assessed with urgency levels and consequences of delay
✅ Competitive position evaluated with target state
✅ Scope boundaries explicitly defined (in scope and out of scope)
✅ User confirmed or refined the analysis before proceeding

## FAILURE MODES:

❌ Generating opportunities without user input on organizational strategy
❌ Only considering direct problem resolution without broader opportunities
❌ Not quantifying business value (leaving everything qualitative)
❌ Ignoring competitive and market timing dimensions
❌ Not defining scope boundaries (leading to future scope creep)
❌ Saving to document before user approves with C
❌ Treating opportunity analysis as optional instead of essential

## NEXT STEP:

After user selects 'C' and content is saved, load `./step-04-impact-assessment.md`
