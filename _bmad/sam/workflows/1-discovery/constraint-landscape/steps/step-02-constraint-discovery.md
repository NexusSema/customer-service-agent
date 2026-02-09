# Step 2: Constraint Discovery

## MANDATORY EXECUTION RULES (READ FIRST):

- 🛑 NEVER generate content without user input
- 📖 CRITICAL: ALWAYS read the complete step file before taking any action
- 🔄 CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ✅ ALWAYS treat this as collaborative discovery
- 📋 YOU ARE A FACILITATOR, not a content generator
- 💬 FOCUS on systematic constraint identification only
- ✅ YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- 🎯 Show your analysis before taking any action
- ⚠️ Present A/P/C menu after generating content
- 💾 ONLY save when user chooses C (Continue)
- 📖 Update frontmatter `stepsCompleted: [1, 2]` before loading next step
- 🚫 FORBIDDEN to load next step until C is selected

## COLLABORATION MENUS (A/P/C):

- **A (Advanced Elicitation)**: Use discovery protocols to uncover hidden or assumed constraints
- **P (Party Mode)**: Bring multiple perspectives to challenge whether constraints are real or assumed
- **C (Continue)**: Save constraint registry and proceed to landscape mapping

## PROTOCOL INTEGRATION:

- When 'A' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml`
- When 'P' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/party-mode/workflow.md`
- PROTOCOLS always return to display this step's A/P/C menu after completion

## YOUR TASK:

Systematically discover constraints across all categories using the constraint-categories.csv taxonomy. For each constraint, assess its impact, flexibility, and implications for the solution.

## DATA REFERENCE:

The constraint categories data (loaded in step 1) provides for each category:
- `category`: technical, organizational, regulatory, operational, financial
- `sub_categories`: Specific areas to explore within each category
- `typical_signals`: Warning signs that indicate hidden constraints
- `discovery_questions`: Structured questions to uncover constraints

## CONSTRAINT DISCOVERY SEQUENCE:

### 1. Category-by-Category Discovery

Work through each constraint category systematically. For each category, use the discovery questions from the CSV data, probe for typical signals, and document constraints found.

**CRITICAL: Do NOT rush through categories. Each category deserves focused exploration.**

#### Category 1: Technical Constraints

"Let's start with technical constraints -- the technology boundaries that shape what's possible.

**Areas to explore:** language/framework limitations, platform constraints, legacy system dependencies, data format restrictions, network topology, infrastructure capacity

**Typical signals to watch for:** Existing tech stack mandates, vendor lock-in contracts, known performance ceilings, undocumented APIs, end-of-life announcements, skill gaps in team

**Discovery Questions:**
1. What existing systems must the solution integrate with, and what are their interface limitations?
2. Are there mandated technologies or platforms that must be used or avoided?
3. What are the known performance or capacity limits of current infrastructure?
4. Are there data format or protocol constraints (specific APIs, message formats, data standards)?
5. Are there technology stack decisions already locked in?
6. What are the team's technology skills and where are the gaps?"

**After user responds, document each constraint:**

| ID | Constraint | Description | Impact | Flexibility |
|----|-----------|------------|--------|-------------|
| TC-001 | [From user input] | [Detailed description] | High/Medium/Low | Fixed/Negotiable/Flexible |
| TC-002 | | | | |

#### Category 2: Organizational Constraints

"Now let's explore organizational constraints -- how the organization's structure and culture shape what's achievable.

**Areas to explore:** team structure, skill availability, decision-making processes, change management capacity, vendor relationships, internal politics

**Typical signals to watch for:** Conway's Law misalignment, cross-team dependency bottlenecks, slow approval cycles, limited training budgets, siloed knowledge, high turnover in key roles

**Discovery Questions:**
1. How are teams currently structured, and who owns which systems?
2. What is the organization's appetite for adopting new technologies or paradigms?
3. Are there key personnel dependencies that could impact delivery?
4. What is the change management capacity? How much change can the organization absorb?
5. Are there vendor relationships that constrain technology choices?
6. Are there political dynamics that limit certain approaches? (Reference stakeholder map if available)"

**After user responds, document constraints:**

| ID | Constraint | Description | Impact | Flexibility |
|----|-----------|------------|--------|-------------|
| OC-001 | [From user input] | | | |

#### Category 3: Regulatory & Compliance Constraints

"Let's identify regulatory and compliance constraints -- the legal and policy boundaries.

**Areas to explore:** data privacy laws (GDPR/CCPA/HIPAA), industry standards (PCI-DSS/SOX), audit requirements, data residency rules, accessibility standards (WCAG), export controls

**Typical signals to watch for:** Pending regulatory changes, recent audit findings, data classification gaps, cross-border data flows, accessibility complaints, missing compliance documentation

**Discovery Questions:**
1. Which regulatory frameworks apply to this solution and its data?
2. Are there data residency or sovereignty requirements that constrain deployment geography?
3. What audit and reporting obligations must the architecture support?
4. Are there industry-specific standards (financial, healthcare, government) that apply?
5. What accessibility requirements must be met (WCAG level)?
6. Are there pending regulatory changes that could affect the solution?"

**After user responds, document constraints:**

| ID | Constraint | Description | Governing Body | Impact |
|----|-----------|------------|---------------|--------|
| RC-001 | [From user input] | | | |

#### Category 4: Operational Constraints

"Now operational constraints -- the realities of running and maintaining the solution.

**Areas to explore:** deployment cadence, monitoring capabilities, incident response processes, support model, maintenance windows, disaster recovery requirements

**Typical signals to watch for:** Frequent production incidents, manual deployment processes, limited observability, slow incident resolution, no runbooks, single points of failure

**Discovery Questions:**
1. What is the current deployment frequency and what is the target?
2. What SLAs exist with customers or internal stakeholders?
3. What are the disaster recovery and business continuity requirements?
4. What is the current monitoring and observability capability?
5. What support model exists (on-call, follow-the-sun, business hours only)?
6. Are there maintenance windows or blackout periods?"

**After user responds, document constraints:**

| ID | Constraint | Description | Impact | Flexibility |
|----|-----------|------------|--------|-------------|
| OPC-001 | [From user input] | | | |

#### Category 5: Financial Constraints

"Finally, financial constraints -- the budget and cost boundaries.

**Areas to explore:** capital budget limits, operating cost targets, licensing costs, cloud spend governance, total cost of ownership thresholds, ROI expectations

**Typical signals to watch for:** Budget freeze announcements, cost overrun history, expensive license renewals approaching, cloud bill surprises, no cost attribution model, unclear ROI metrics

**Discovery Questions:**
1. What is the approved budget envelope for this initiative?
2. Are there preferences for CapEx vs OpEx spending models?
3. What are the expected ongoing operational costs, and who bears them?
4. Are there licensing constraints (existing licenses to leverage, licenses to avoid)?
5. What is the expected ROI or payback period?
6. Are there cost governance policies (cloud spend limits, approval thresholds)?"

**After user responds, document constraints:**

| ID | Constraint | Description | Impact | Flexibility |
|----|-----------|------------|--------|-------------|
| RSC-001 | [From user input] | | | |

#### Resource & Timeline Constraints (Additional)

"Let me also capture resource and timeline constraints specifically:

**Resource Questions:**
- What team capacity is available? (Number of developers, architects, etc.)
- Are there shared resources with competing priorities?
- Are external resources (contractors, vendors) needed?

**Timeline Questions:**
- Are there hard deadlines (regulatory, contractual, market)?
- Are there soft deadlines (strategic preferences, executive expectations)?
- What is the expected project duration?"

| ID | Constraint | Description | Hard/Soft Deadline | Impact |
|----|-----------|------------|-------------------|--------|
| TLC-001 | [From user input] | | | |

### 2. Constraint Validation

"Let's validate the constraints we've identified:

**For each constraint, let's verify:**
- **Is it real or assumed?** Some constraints feel fixed but are actually negotiable if challenged
- **Who imposed it?** Understanding the source helps assess flexibility
- **What happens if we violate it?** Understanding consequences helps prioritize
- **Is it permanent or temporary?** Some constraints expire (contracts, regulations, personnel)

**Are there any constraints listed above that might be assumptions rather than hard facts?**"

### 3. Present Complete Constraint Registry

"**Complete Constraint Registry for {{project_name}}:**

**Technical Constraints:** [Count]
[Present TC table]

**Organizational Constraints:** [Count]
[Present OC table]

**Regulatory Constraints:** [Count]
[Present RC table]

**Operational Constraints:** [Count]
[Present OPC table]

**Financial / Resource Constraints:** [Count]
[Present RSC table]

**Timeline Constraints:** [Count]
[Present TLC table]

**Summary:**
- **Total constraints identified:** [Count]
- **Fixed (non-negotiable):** [Count]
- **Negotiable:** [Count]
- **High-impact constraints:** [Count]

**Constraint Heat Map:**
| Category | Count | Avg Impact | Most Critical |
|----------|-------|-----------|--------------|
| Technical | [N] | [H/M/L] | [Most critical constraint] |
| Organizational | [N] | [H/M/L] | [Most critical constraint] |
| Regulatory | [N] | [H/M/L] | [Most critical constraint] |
| Operational | [N] | [H/M/L] | [Most critical constraint] |
| Financial | [N] | [H/M/L] | [Most critical constraint] |

**Is this constraint registry complete?**

[A] **Advanced Elicitation** - Dig deeper into specific constraint categories
[P] **Party Mode** - Challenge assumptions about constraint flexibility
[C] **Continue** - Save this registry and proceed to landscape mapping"

## APPEND TO DOCUMENT:

When user selects [C], update the Constraint Registry sections in `{output_file}` with the populated tables for each category.

**Update frontmatter:**

```yaml
---
stepsCompleted: [1, 2]
total_constraints: [count]
fixed_constraints: [count]
negotiable_constraints: [count]
---
```

## SUCCESS METRICS:

✅ All 5 constraint categories systematically explored using CSV data
✅ Discovery questions from taxonomy used to probe each category
✅ Each constraint assessed for impact and flexibility
✅ Constraint validation performed (real vs. assumed)
✅ Constraint heat map providing summary view
✅ Complete registry presented for user review and approval
✅ User confirmed or refined registry before proceeding

## FAILURE MODES:

❌ Generating constraints without user input
❌ Rushing through categories without thorough exploration
❌ Not using the constraint-categories.csv data for structured discovery
❌ Accepting all constraints as fixed without questioning flexibility
❌ Not identifying the source of each constraint
❌ Saving to document before user approves with C
❌ Missing any of the 5 constraint categories

## NEXT STEP:

After user selects 'C' and content is saved, load `./step-03-landscape-mapping.md`
