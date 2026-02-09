# Step 4: Communication Plan

## MANDATORY EXECUTION RULES (READ FIRST):

- 🛑 NEVER generate content without user input
- 📖 CRITICAL: ALWAYS read the complete step file before taking any action
- 🔄 CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ✅ ALWAYS treat this as collaborative discovery
- 📋 YOU ARE A FACILITATOR, not a content generator
- 💬 FOCUS on communication strategy and RACI definition only
- ✅ YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- 🎯 Show your analysis before taking any action
- ⚠️ Present A/P/C menu after generating content
- 💾 ONLY save when user chooses C (Continue)
- 📖 Update frontmatter `stepsCompleted: [1, 2, 3, 4]` before loading next step
- 🚫 FORBIDDEN to load next step until C is selected

## COLLABORATION MENUS (A/P/C):

- **A (Advanced Elicitation)**: Use discovery protocols to refine communication approaches
- **P (Party Mode)**: Get diverse perspectives on communication effectiveness
- **C (Continue)**: Save communication plan and proceed to final review

## PROTOCOL INTEGRATION:

- When 'A' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml`
- When 'P' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/party-mode/workflow.md`
- PROTOCOLS always return to display this step's A/P/C menu after completion

## YOUR TASK:

Define a communication strategy for each stakeholder or stakeholder group based on the power/interest grid and influence analysis. Build a RACI matrix for key project activities and decisions.

## COMMUNICATION PLAN SEQUENCE:

### 1. Communication Strategy by Quadrant

"Let's define communication strategies based on where stakeholders sit in the power/interest grid. We'll start with the most critical quadrant and work outward.

**The four engagement strategies map to communication approaches:**"

#### High Power / High Interest: Manage Closely

"These stakeholders need the richest, most frequent communication. Let's define the approach for each:

**For each Manage Closely stakeholder:**
- **Channel:** What is their preferred communication channel? (1:1 meetings, steering committee, email, Slack, formal reports?)
- **Frequency:** How often do they need updates? (Weekly, bi-weekly, milestone-based?)
- **Content depth:** What level of detail do they need? (Executive summary, detailed technical, both?)
- **Escalation trigger:** What should be escalated to them immediately vs. at regular cadence?
- **Who owns the relationship?** Who is the primary point of contact for this stakeholder?"

**After user responds for this quadrant:**

| Stakeholder | Channel | Frequency | Content Focus | Escalation Trigger | Owner |
|-------------|---------|-----------|--------------|-------------------|-------|
| [From user input] | | | | | |

#### High Power / Low Interest: Keep Satisfied

"These stakeholders have power but aren't deeply engaged. Communication should be efficient and exception-based.

**For each Keep Satisfied stakeholder:**
- **Channel:** Typically formal and concise -- what works? (Executive dashboard, monthly summary, quarterly review?)
- **Frequency:** Less frequent but reliable -- what cadence? (Monthly, quarterly, milestone-only?)
- **Content depth:** High-level with clear action items -- what do they care about?
- **Trigger for deeper engagement:** What would make them shift to High Interest?"

**After user responds, populate the table for this quadrant.**

#### Low Power / High Interest: Keep Informed

"These stakeholders care deeply but have limited formal power. They can be powerful advocates or detractors.

**For each Keep Informed stakeholder:**
- **Channel:** Inclusive and accessible -- what works? (Town halls, newsletters, team meetings, shared channels?)
- **Frequency:** Regular enough to maintain engagement -- what cadence?
- **Content depth:** Enough detail to feel included -- what do they want to know?
- **Feedback mechanism:** How can they provide input? (Surveys, feedback sessions, open door?)"

**After user responds, populate the table for this quadrant.**

#### Low Power / Low Interest: Monitor

"These stakeholders need minimal active communication but should be monitored for changes.

**For this group:**
- **Channel:** Passive and broadcast -- what works? (General announcements, intranet, newsletter?)
- **Frequency:** Low -- quarterly or milestone-based?
- **Monitoring trigger:** What would shift them to a higher-engagement quadrant?"

**After user responds, populate the table for this quadrant.**

### 2. Escalation Framework

"Let's define the escalation framework for when things go off-track.

**Escalation Questions:**
- What constitutes a 'red flag' that requires immediate stakeholder notification?
- What is the escalation ladder? (Team lead -> Project manager -> Sponsor -> Steering committee?)
- What is the expected response time at each escalation level?
- Are there specific stakeholders who should ALWAYS be in the escalation loop?
- What format should escalation communications take? (Phone call, email with template, formal incident report?)"

**After user responds:**

**Escalation Framework:**

| Severity | Trigger | Notification | Response Time | Format |
|----------|---------|-------------|--------------|--------|
| Critical | [From user input] | [Who is notified] | [Expected response] | [Format] |
| High | [From user input] | [Who is notified] | [Expected response] | [Format] |
| Medium | [From user input] | [Who is notified] | [Expected response] | [Format] |
| Low | [From user input] | [Who is notified] | [Expected response] | [Format] |

### 3. RACI Matrix

"Now let's build the RACI matrix -- defining who is Responsible, Accountable, Consulted, and Informed for key activities.

**Quick RACI refresher:**
- **R (Responsible):** Does the work
- **A (Accountable):** Owns the outcome (one person only)
- **C (Consulted):** Provides input before the work
- **I (Informed):** Told about the outcome after the fact

**Let's identify key activities first. Common ones include:**
1. Project scope definition and changes
2. Architecture decisions
3. Technology selection
4. Budget approval and allocation
5. Go/No-Go decisions (phase gates)
6. Risk management
7. Stakeholder communication
8. User acceptance testing
9. Production deployment decisions

**Which of these apply? Are there additional activities specific to {{project_name}}?**"

**After user confirms activities:**

"Let's assign RACI for each activity. For each, tell me who is R, A, C, and I:"

**After user responds for each activity:**

| Activity / Decision | Responsible | Accountable | Consulted | Informed |
|--------------------|------------|------------|-----------|----------|
| [Activity from user] | [R] | [A] | [C] | [I] |

### 4. RACI Validation

After completing the RACI matrix, perform validation checks:

"Let me validate the RACI matrix for common issues:

**Validation Checks:**
- **No accountability gap:** Every activity has exactly one 'A' -- [PASS/FAIL with details]
- **No overloaded individuals:** No person is 'R' or 'A' on too many activities -- [PASS/FAIL with details]
- **No orphaned stakeholders:** Every key stakeholder appears at least once -- [PASS/FAIL with details]
- **Consultation bottleneck:** No activity has too many 'C' roles (slows decisions) -- [PASS/FAIL with details]
- **Information gaps:** Key stakeholders are at least 'I' on activities that affect them -- [PASS/FAIL with details]

**Issues found:** [List any validation issues]
**Recommended fixes:** [Suggest corrections]

**Would you like to adjust the RACI matrix based on these findings?**"

### 5. Present Complete Communication Plan

"**Complete Communication Plan for {{project_name}}:**

**Communication Strategy:**
[Present all quadrant tables]

**Escalation Framework:**
[Present the escalation table]

**RACI Matrix:**
[Present the RACI table]

**Validation Status:** [All checks passed / Issues to address]

**Key Observations:**
- [Primary communication risk or challenge]
- [Most critical relationship to manage]
- [Recommendation for communication cadence]

**Is this communication plan complete?**

[A] **Advanced Elicitation** - Refine specific communication approaches
[P] **Party Mode** - Stress-test the plan from multiple perspectives
[C] **Continue** - Save this plan and proceed to final review"

## APPEND TO DOCUMENT:

When user selects [C], update the Communication Plan and RACI Matrix sections in `{output_file}` with the populated tables. Append the Escalation Framework as a new section.

**Update frontmatter:**

```yaml
---
stepsCompleted: [1, 2, 3, 4]
raci_activities: [count]
communication_channels: [count]
---
```

## SUCCESS METRICS:

✅ Communication strategy defined for each power/interest quadrant
✅ Specific channel, frequency, content depth, and owner for each stakeholder
✅ Escalation framework with severity levels, triggers, and response times
✅ RACI matrix covering all key project activities
✅ RACI validation performed with issues identified and addressed
✅ User confirmed or refined the plan before proceeding
✅ Document updated only when user selects C

## FAILURE MODES:

❌ Generating communication strategies without user input on preferences
❌ Applying generic communication plans not tailored to the stakeholder landscape
❌ Skipping escalation framework definition
❌ RACI matrix with multiple accountables per activity
❌ Not performing RACI validation checks
❌ Saving to document before user approves with C
❌ Not connecting communication approach to power/interest grid quadrants

## NEXT STEP:

After user selects 'C' and content is saved, load `./step-05-complete.md`
