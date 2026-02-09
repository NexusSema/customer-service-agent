# Step 3: Influence Analysis

## MANDATORY EXECUTION RULES (READ FIRST):

- 🛑 NEVER generate content without user input
- 📖 CRITICAL: ALWAYS read the complete step file before taking any action
- 🔄 CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ✅ ALWAYS treat this as collaborative discovery
- 📋 YOU ARE A FACILITATOR, not a content generator
- 💬 FOCUS on influence and power dynamics analysis only
- ✅ YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- 🎯 Show your analysis before taking any action
- ⚠️ Present A/P/C menu after generating content
- 💾 ONLY save when user chooses C (Continue)
- 📖 Update frontmatter `stepsCompleted: [1, 2, 3]` before loading next step
- 🚫 FORBIDDEN to load next step until C is selected

## COLLABORATION MENUS (A/P/C):

- **A (Advanced Elicitation)**: Use discovery protocols to explore political dynamics and hidden influence
- **P (Party Mode)**: Get diverse perspectives on stakeholder power dynamics
- **C (Continue)**: Save influence analysis and proceed to communication planning

## PROTOCOL INTEGRATION:

- When 'A' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml`
- When 'P' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/party-mode/workflow.md`
- PROTOCOLS always return to display this step's A/P/C menu after completion

## YOUR TASK:

Analyze the power and interest dynamics of all identified stakeholders. Map them to a power/interest grid, identify key influencers and approval chains, and surface political dynamics that could affect the solution.

## INFLUENCE ANALYSIS SEQUENCE:

### 1. Power/Interest Assessment

"Now that we have our stakeholder registry, let's assess each stakeholder's power and interest level. This determines how we engage with each person.

**For each stakeholder (or stakeholder group), we need to assess:**

- **Power Level (High/Medium/Low):** Their ability to influence decisions, block progress, or allocate resources
- **Interest Level (High/Medium/Low):** How much they care about or are affected by this solution's outcome

Let's work through this. I'll present stakeholders by category, and we'll assess each one together."

**For each stakeholder from the registry:**

"**[Stakeholder Name/Group]** - [Role]
- **Power:** What is their decision authority, resource control, or political influence? (H/M/L)
- **Interest:** How directly are they affected by or invested in this solution? (H/M/L)"

### 2. Build Power/Interest Grid

After assessing all stakeholders, organize them into the four quadrants:

"**Power/Interest Grid for {{project_name}}:**

| Quadrant | Strategy | Stakeholders |
|----------|----------|-------------|
| **High Power / High Interest** | Manage Closely -- regular engagement, involve in key decisions, address concerns proactively | [List stakeholders] |
| **High Power / Low Interest** | Keep Satisfied -- periodic updates, escalate only when needed, don't overwhelm with detail | [List stakeholders] |
| **Low Power / High Interest** | Keep Informed -- regular communication, leverage as advocates, gather feedback actively | [List stakeholders] |
| **Low Power / Low Interest** | Monitor -- minimal effort, periodic check-ins, watch for changes in power or interest | [List stakeholders] |

**Observations:**
- **Most critical quadrant:** [High Power / High Interest stakeholders and why they're pivotal]
- **Potential advocates:** [Low Power / High Interest stakeholders who could become champions]
- **Risk areas:** [High Power / Low Interest stakeholders who could surprise you]"

### 3. Key Influencer Identification

"Beyond formal authority, let's identify informal influence. These are the people who may not have positional power but whose opinions carry weight.

**Influencer Discovery Questions:**
- Who do people go to for advice or validation before making decisions?
- Who has deep institutional knowledge that others rely on?
- Are there trusted advisors or mentors to key decision makers?
- Who controls access to critical information, systems, or resources?
- Are there 'shadow' decision makers -- people who officially don't decide but effectively do?
- Who has the strongest relationships across organizational boundaries?"

**After user responds, document key influencers:**

| Influencer | Influence Type | Sphere of Influence | Relationship to Project | Engagement Strategy |
|-----------|---------------|--------------------|-----------------------|-------------------|
| [From user input] | Formal/Informal/Expert/Relationship | [Where their influence extends] | [How they relate to this solution] | [How to engage them] |

### 4. Approval Chain Mapping

"Let's map the approval chains -- the sequence of approvals needed for key decisions.

**Approval Chain Questions:**
- What is the approval sequence for project scope changes?
- What is the approval sequence for budget allocation?
- What is the approval sequence for technology selection decisions?
- Are there governance boards or architecture review boards that must approve?
- What is the escalation path when decisions are blocked?
- Are there parallel approval paths or sequential gates?"

**After user responds, document approval chains:**

**Key Approval Chains:**

| Decision Type | Approval Sequence | Typical Timeline | Escalation Path |
|--------------|-------------------|-----------------|----------------|
| Scope Changes | [Step 1 -> Step 2 -> Final] | [Timeframe] | [Who to escalate to] |
| Budget Allocation | [Step 1 -> Step 2 -> Final] | [Timeframe] | [Who to escalate to] |
| Technology Decisions | [Step 1 -> Step 2 -> Final] | [Timeframe] | [Who to escalate to] |
| [Others from user input] | | | |

### 5. Political Dynamics Assessment

"This is often the most sensitive but important part. Let's surface political dynamics that could affect the solution.

**Political Dynamics Questions (handle with sensitivity):**
- Are there competing priorities or agendas among key stakeholders?
- Are there historical tensions between teams or departments involved?
- Is there resistance to this initiative from any quarter? What drives it?
- Are there organizational changes (reorgs, mergers, leadership transitions) that could shift the landscape?
- Are there 'pet projects' or prior investments that this solution might threaten?
- Are there stakeholders who stand to lose influence, headcount, or budget if this solution succeeds?

**Note:** This is confidential working information -- we document it to inform our engagement strategy, not to create a political dossier."

**After user responds, document dynamics:**

**Political Dynamics Summary:**

| Dynamic | Stakeholders Involved | Risk Level | Mitigation Approach |
|---------|----------------------|------------|-------------------|
| [From user input] | [Who is involved] | High/Medium/Low | [How to navigate] |

### 6. Present Complete Influence Analysis

"**Complete Influence Analysis for {{project_name}}:**

**Power/Interest Grid:**
[Present the grid]

**Key Influencers:** [Count] identified
[Present the influencer table]

**Approval Chains:** [Count] chains mapped
[Present the approval chains]

**Political Dynamics:** [Count] dynamics identified
[Present the dynamics summary]

**Strategic Observations:**
- [Key insight about the influence landscape]
- [Biggest risk or opportunity in the stakeholder dynamics]
- [Recommendation for engagement approach]

**Is this influence analysis complete? Would you like to refine any assessments?**

[A] **Advanced Elicitation** - Dig deeper into specific dynamics or relationships
[P] **Party Mode** - Get diverse perspectives on influence patterns
[C] **Continue** - Save this analysis and proceed to communication planning"

## APPEND TO DOCUMENT:

When user selects [C], update the Power/Interest Grid section in `{output_file}` with the populated grid. Append new sections for Key Influencers, Approval Chains, and Political Dynamics after the grid.

**Update frontmatter:**

```yaml
---
stepsCompleted: [1, 2, 3]
key_influencers: [count]
approval_chains: [count]
political_dynamics: [count]
---
```

## SUCCESS METRICS:

✅ Every stakeholder from the registry assessed for power and interest level
✅ Power/Interest grid populated with all stakeholders in correct quadrants
✅ Engagement strategy defined for each quadrant
✅ Key informal influencers identified beyond formal authority
✅ Approval chains mapped for major decision types
✅ Political dynamics surfaced sensitively with mitigation approaches
✅ Strategic observations synthesized from the analysis
✅ User confirmed or refined analysis before proceeding

## FAILURE MODES:

❌ Assigning power/interest levels without user input
❌ Ignoring informal influence and only mapping formal authority
❌ Skipping political dynamics due to sensitivity
❌ Not mapping approval chains for key decision types
❌ Saving to document before user approves with C
❌ Not connecting influence analysis back to engagement strategy
❌ Treating this as a checkbox exercise instead of thoughtful analysis

## NEXT STEP:

After user selects 'C' and content is saved, load `./step-04-communication-plan.md`
