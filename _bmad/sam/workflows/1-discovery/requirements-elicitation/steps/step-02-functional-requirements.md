# Step 2: Functional Requirements Elicitation

## MANDATORY EXECUTION RULES (READ FIRST):

- 🛑 NEVER generate content without user input
- 📖 CRITICAL: ALWAYS read the complete step file before taking any action
- 🔄 CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ✅ ALWAYS treat this as collaborative discovery
- 📋 YOU ARE A FACILITATOR, not a content generator
- 💬 FOCUS on functional requirements elicitation only
- ✅ YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- 🎯 Show your analysis before taking any action
- ⚠️ Present A/P/C menu after generating content
- 💾 ONLY save when user chooses C (Continue)
- 📖 Update frontmatter `stepsCompleted: [1, 2]` before loading next step
- 🚫 FORBIDDEN to load next step until C is selected

## COLLABORATION MENUS (A/P/C):

- **A (Advanced Elicitation)**: Use discovery protocols to uncover hidden or implicit requirements
- **P (Party Mode)**: Bring stakeholder perspectives to identify requirements from different viewpoints
- **C (Continue)**: Save functional requirements and proceed to NFR discovery

## PROTOCOL INTEGRATION:

- When 'A' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml`
- When 'P' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/party-mode/workflow.md`
- PROTOCOLS always return to display this step's A/P/C menu after completion

## YOUR TASK:

Elicit functional requirements organized by capability area. Trace each requirement to stakeholder needs and problem statement elements. Ensure requirements are specific, testable, and traceable.

## FUNCTIONAL REQUIREMENTS SEQUENCE:

### 1. Capability Area Confirmation

"Let's confirm and refine the capability areas we identified during initialization. Capability areas organize requirements into logical groups.

**Current capability areas:** [List from frontmatter/initialization]

**Refinement Questions:**
- Do these capability areas cover the full scope of the solution?
- Should any be split into more specific areas?
- Should any be merged?
- Are there capability areas implied by the problem assessment or constraint landscape that we haven't listed?
- What is the relative priority order of these capability areas?

[If problem assessment available: Cross-reference with desired state and gap analysis]
[If constraint landscape available: Cross-reference with capability gaps identified]"

**After user confirms/refines, establish the final list:**

"**Confirmed Capability Areas (in priority order):**
1. [Area 1] - [Brief description]
2. [Area 2] - [Brief description]
3. [Area N] - [Brief description]"

### 2. Capability-by-Capability Elicitation

For each capability area, conduct a focused elicitation session. Work through ONE capability area at a time before moving to the next.

**For each capability area:**

"**Capability Area: [Area Name]**

Let's define what this capability needs to do. I'll guide you through structured questions.

**Functional Discovery Questions:**

**Core Functions:**
- What must this capability DO? (Actions, operations, processes)
- What inputs does it receive? (Data, triggers, user actions)
- What outputs does it produce? (Results, notifications, state changes)
- What business rules govern its behavior? (Conditions, validations, calculations)

**User Interactions:**
- Who uses this capability? (Reference stakeholder map user groups)
- What does the user journey look like? (Steps from start to finish)
- What decisions does the user make during the process?
- What information does the user need to see?

**Data Requirements:**
- What data does this capability create, read, update, or delete?
- What data validations are required?
- What data transformations occur?
- What historical data or audit trail is needed?

**Integration Points:**
- Does this capability interact with other systems? (Reference landscape mapping)
- What APIs or interfaces are needed?
- What events trigger or are triggered by this capability?

**Edge Cases:**
- What happens when things go wrong? (Error scenarios)
- What happens at scale? (High-volume scenarios)
- What happens with incomplete data?
- What happens when the user does something unexpected?"

### 3. Requirement Documentation

For each requirement identified in the elicitation, document it with full detail:

"**Let me capture each requirement from our discussion:**"

| ID | Requirement | Description | Priority | Acceptance Criteria |
|----|------------|------------|----------|-------------------|
| FR-001 | [Clear, concise requirement name] | [Detailed description including business rules] | Must/Should/Could/Won't | [Testable acceptance criteria] |

**Acceptance Criteria Quality Check:**
For each requirement, ensure acceptance criteria are:
- **Specific:** Precisely what must be true
- **Measurable:** Can be verified through testing
- **Unambiguous:** Only one interpretation possible

"**For each requirement, let me validate:**
- Is this requirement testable? Can we write a test for it?
- Is this a single requirement or should it be split into multiple?
- Does this trace to a specific stakeholder need or problem statement element?
- Are we capturing the requirement, not a solution? (Requirements say WHAT, not HOW)"

### 4. Repeat for Each Capability Area

Repeat steps 2-3 for each capability area. After completing each area:

"**Capability Area [N] Requirements Summary:**
- **Requirements captured:** [Count]
- **Must Have:** [Count] | **Should Have:** [Count] | **Could Have:** [Count]

**Ready to move to the next capability area: [Next Area Name]?**
Or would you like to refine any requirements in this area first?"

### 5. Cross-Cutting Requirements

After completing all capability areas, identify requirements that span multiple areas:

"Let's capture cross-cutting requirements -- functions that apply across multiple capability areas:

**Cross-Cutting Discovery:**
- **Authentication/Authorization:** How do users log in and what can they access?
- **Audit/Logging:** What actions need to be logged for compliance or debugging?
- **Notifications:** What events trigger notifications to users?
- **Search:** Is there cross-cutting search functionality?
- **Reporting/Analytics:** Are there reporting needs that span capability areas?
- **Administration:** Are there system administration functions needed?
- **Data Import/Export:** Are there bulk data operations needed?
- **Internationalization:** Are there multi-language or localization needs?"

### 6. Stakeholder Traceability Check

"Before we finalize, let me check that we haven't missed stakeholder needs:

**Stakeholder Coverage Check:**
[If stakeholder map available: For each stakeholder group, verify they have requirements addressing their needs]

| Stakeholder / Group | Needs Addressed By | Gaps |
|---------------------|-------------------|------|
| [Stakeholder] | [FR-xxx, FR-yyy] | [Any unaddressed needs] |

**Are there stakeholder needs we haven't captured as requirements?**"

### 7. Present Complete Functional Requirements

"**Complete Functional Requirements for {{project_name}}:**

**Total Functional Requirements:** [Count]

**By Capability Area:**
[For each area, present the requirements table]

**Cross-Cutting Requirements:**
[Present cross-cutting requirements]

**Priority Distribution:**
- Must Have: [Count] ([Percentage]%)
- Should Have: [Count] ([Percentage]%)
- Could Have: [Count] ([Percentage]%)
- Won't Have: [Count] ([Percentage]%)

**Stakeholder Coverage:** [All covered / Gaps identified]

**Are these functional requirements complete?**

[A] **Advanced Elicitation** - Dig deeper into specific capability areas or edge cases
[P] **Party Mode** - Elicit requirements from multiple stakeholder perspectives
[C] **Continue** - Save these requirements and proceed to NFR discovery"

## APPEND TO DOCUMENT:

When user selects [C], update the Functional Requirements section in `{output_file}` with capability area tables populated with requirements.

**Update frontmatter:**

```yaml
---
stepsCompleted: [1, 2]
capability_areas: ['[updated list]']
total_functional_requirements: [count]
must_have_count: [count]
---
```

## SUCCESS METRICS:

✅ Capability areas confirmed and organized in priority order
✅ Each capability area explored with structured elicitation questions
✅ Requirements documented with ID, description, priority, and acceptance criteria
✅ Acceptance criteria are specific, measurable, and testable
✅ Cross-cutting requirements identified
✅ Requirements traced to stakeholder needs
✅ Requirements capture WHAT not HOW (solution-neutral)
✅ User confirmed or refined requirements before proceeding

## FAILURE MODES:

❌ Generating requirements without user elicitation
❌ Documenting solutions instead of requirements
❌ Missing acceptance criteria or leaving them vague
❌ Not tracing requirements to stakeholder needs
❌ Rushing through capability areas without thorough exploration
❌ Missing cross-cutting requirements
❌ Saving to document before user approves with C
❌ Not checking stakeholder coverage

## NEXT STEP:

After user selects 'C' and content is saved, load `./step-03-nfr-discovery.md`
