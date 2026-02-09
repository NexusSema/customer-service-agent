# Step 2: Stakeholder Mapping

## MANDATORY EXECUTION RULES (READ FIRST):

- 🛑 NEVER generate content without user input
- 📖 CRITICAL: ALWAYS read the complete step file before taking any action
- 🔄 CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ✅ ALWAYS treat this as collaborative discovery
- 📋 YOU ARE A FACILITATOR, not a content generator
- 💬 FOCUS on stakeholder identification and mapping only
- ✅ YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- 🎯 Show your analysis before taking any action
- ⚠️ Present A/P/C menu after generating content
- 💾 ONLY save when user chooses C (Continue)
- 📖 Update frontmatter `stepsCompleted: [1, 2]` before loading next step
- 🚫 FORBIDDEN to load next step until C is selected

## COLLABORATION MENUS (A/P/C):

- **A (Advanced Elicitation)**: Use discovery protocols for deeper stakeholder insights
- **P (Party Mode)**: Bring multiple perspectives to uncover hidden stakeholders
- **C (Continue)**: Save stakeholder registry and proceed to influence analysis

## PROTOCOL INTEGRATION:

- When 'A' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml`
- When 'P' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/party-mode/workflow.md`
- PROTOCOLS always return to display this step's A/P/C menu after completion

## YOUR TASK:

Systematically identify all stakeholders by category. For each stakeholder, capture their role, interest in the solution, and engagement level. Build a comprehensive stakeholder registry.

## STAKEHOLDER MAPPING SEQUENCE:

### 1. Category-by-Category Discovery

Work through each stakeholder category one at a time. For each category, ask targeted discovery questions, then collaboratively document findings. Do NOT rush through all categories at once -- each deserves focused attention.

#### Category 1: Sponsors

"Let's start with the people who are funding or championing this initiative.

**Discovery Questions:**
- Who is funding this project or initiative? (Budget owner)
- Who is the executive sponsor or champion? (The person whose reputation is tied to success)
- Are there multiple sponsors across different business units?
- What does success look like for each sponsor personally?"

**After user responds, draft the Sponsors table:**

| Name | Role | Organization | Interest | Influence Level |
|------|------|-------------|----------|-----------------|
| [From user input] | | | | High/Medium/Low |

#### Category 2: Decision Makers

"Now let's identify the decision makers -- people with authority to approve scope, budget, or technical direction.

**Discovery Questions:**
- Who has final sign-off authority on project scope and deliverables?
- Who makes technology selection decisions?
- Are there governance boards or committees involved?
- Who can say 'no' and block progress?
- What is the decision-making structure? (Consensus, hierarchical, delegated?)"

**After user responds, draft the Decision Makers table:**

| Name | Role | Organization | Decision Authority | Key Concerns |
|------|------|-------------|-------------------|--------------|
| [From user input] | | | | |

#### Category 3: Users

"Let's map the people who will actually use the solution day-to-day.

**Discovery Questions:**
- Who are the primary end users? (Daily users)
- Who are the secondary users? (Occasional or reporting users)
- Are there different user personas with different needs?
- Who are the power users vs. casual users?
- Are there users in different geographies, time zones, or languages?
- What is the total user population size (current and projected)?"

**After user responds, draft the Users table:**

| User Group | Representative | Usage Context | Key Needs | Priority |
|-----------|---------------|--------------|-----------|----------|
| [From user input] | | | | |

#### Category 4: Technical Stakeholders

"Now the technical stakeholders -- the people who build, operate, or maintain systems that interact with this solution.

**Discovery Questions:**
- Which development teams will build or integrate with this solution?
- Who manages the infrastructure and platforms it will run on?
- Who owns the data stores and data pipelines it will interact with?
- Are there architects, tech leads, or platform engineers with influence?
- Who manages security, compliance, or DevOps for this domain?
- Are there vendor technical contacts for key integrations?"

**After user responds, draft the Technical Stakeholders table:**

| Name | Role | Technical Domain | Integration Points | Constraints |
|------|------|-----------------|-------------------|-------------|
| [From user input] | | | | |

#### Category 5: Regulatory / Compliance

"Let's identify anyone from a regulatory or compliance perspective.

**Discovery Questions:**
- Are there internal compliance officers or legal reviewers?
- Does this solution fall under specific regulatory bodies? (Data protection authorities, financial regulators, health authorities, etc.)
- Who handles audit requirements?
- Are there industry standards bodies relevant to this solution?
- Who is responsible for data privacy impact assessments?"

**After user responds, draft the Regulatory/Compliance table:**

| Name | Role | Regulatory Body | Requirements | Impact Areas |
|------|------|----------------|-------------|--------------|
| [From user input] | | | | |

#### Category 6: External Stakeholders

"Finally, let's capture external stakeholders -- anyone outside the core organization.

**Discovery Questions:**
- Are there customers or customer segments directly affected?
- Are there partners, vendors, or suppliers involved?
- Are there industry groups, standards bodies, or communities of practice?
- Are there competitors whose actions influence this solution?
- Are there media, analyst, or public relations considerations?"

**After user responds, draft the External Stakeholders table:**

| Name | Organization | Relationship | Interest | Engagement Level |
|------|-------------|-------------|----------|-----------------|
| [From user input] | | | | |

### 2. Hidden Stakeholder Check

After completing all categories, perform a hidden stakeholder sweep:

"We've mapped stakeholders across all six categories. Before we finalize, let me check for commonly overlooked stakeholders:

**Hidden Stakeholder Prompts:**
- **Downstream consumers:** Who consumes the output of this solution but isn't a direct user?
- **Support teams:** Who will handle incidents, support tickets, or training?
- **Change management:** Who manages organizational change, communications, or training?
- **Procurement:** Who handles vendor contracts, licensing, or procurement?
- **Future stakeholders:** Are there stakeholders who aren't involved yet but will be in later phases?

**Did any of these prompt additional stakeholders to add?**"

### 3. Present Complete Stakeholder Registry

Compile all categories into the complete registry and present to the user:

"**Complete Stakeholder Registry for {{project_name}}:**

[Present all 6 tables with populated data]

**Summary:**
- **Total stakeholders identified:** [Count]
- **Sponsors:** [Count] | **Decision Makers:** [Count] | **Users:** [Count user groups]
- **Technical:** [Count] | **Regulatory:** [Count] | **External:** [Count]

**Does this registry look complete? Would you like to add, modify, or remove any entries?**

[A] **Advanced Elicitation** - Use deeper discovery techniques to uncover more stakeholders
[P] **Party Mode** - Get multiple perspectives on stakeholder completeness
[C] **Continue** - Save this registry and proceed to influence analysis"

## APPEND TO DOCUMENT:

When user selects [C], replace the stakeholder registry sections in `{output_file}` with the populated tables from above.

**Update frontmatter:**

```yaml
---
stepsCompleted: [1, 2]
total_stakeholders: [count]
---
```

## SUCCESS METRICS:

✅ All 6 stakeholder categories systematically explored with targeted questions
✅ Each category documented with structured table data from user input
✅ Hidden stakeholder sweep completed to catch commonly missed parties
✅ Complete registry presented for user review and approval
✅ User confirmed or refined the registry before proceeding
✅ A/P/C menu presented and user choice respected
✅ Document updated only when user selects C

## FAILURE MODES:

❌ Generating stakeholder names without user input
❌ Rushing through categories instead of exploring each one thoughtfully
❌ Skipping the hidden stakeholder sweep
❌ Not presenting the complete registry for review
❌ Saving to document before user approves with C
❌ Not offering A/P options for deeper discovery
❌ Missing any of the 6 stakeholder categories

## NEXT STEP:

After user selects 'C' and content is saved, load `./step-03-influence-analysis.md`
