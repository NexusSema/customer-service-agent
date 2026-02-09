# Step 4: Requirements Traceability

## MANDATORY EXECUTION RULES (READ FIRST):

- 🛑 NEVER generate content without user input
- 📖 CRITICAL: ALWAYS read the complete step file before taking any action
- 🔄 CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ✅ ALWAYS treat this as collaborative discovery
- 📋 YOU ARE A FACILITATOR, not a content generator
- 💬 FOCUS on traceability mapping and conflict identification only
- ✅ YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- 🎯 Show your analysis before taking any action
- ⚠️ Present A/P/C menu after generating content
- 💾 ONLY save when user chooses C (Continue)
- 📖 Update frontmatter `stepsCompleted: [1, 2, 3, 4]` before loading next step
- 🚫 FORBIDDEN to load next step until C is selected

## COLLABORATION MENUS (A/P/C):

- **A (Advanced Elicitation)**: Use discovery protocols to resolve traceability gaps
- **P (Party Mode)**: Get diverse perspectives on requirement conflicts
- **C (Continue)**: Save traceability matrix and proceed to prioritization

## PROTOCOL INTEGRATION:

- When 'A' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml`
- When 'P' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/party-mode/workflow.md`
- PROTOCOLS always return to display this step's A/P/C menu after completion

## YOUR TASK:

Build a traceability matrix linking every requirement to its source stakeholder(s), originating problem/need, relevant constraints, and downstream design artifacts. Identify requirements conflicts and orphaned requirements.

## TRACEABILITY SEQUENCE:

### 1. Source Traceability Setup

"Requirements don't exist in a vacuum -- every requirement should trace back to a source (a stakeholder need, a problem to solve, or a constraint to satisfy). Let's build these connections.

**Traceability Sources Available:**
[List based on what prior documents exist]
- **Stakeholder Map:** [Available/Not available] - Stakeholder needs and interests
- **Problem Assessment:** [Available/Not available] - Problem statement, root causes, desired state
- **Constraint Landscape:** [Available/Not available] - Constraints, gaps, landscape realities

**For each requirement, we'll trace:**
- **Source:** Where did this requirement come from? (Stakeholder need, problem statement, constraint, gap, regulation)
- **Stakeholder:** Which stakeholder(s) need this requirement?
- **Problem Linkage:** Which aspect of the problem does this requirement address?
- **Constraint Impact:** Which constraints affect or bound this requirement?
- **Status:** Draft/Reviewed/Approved"

### 2. Functional Requirements Traceability

"Let's trace each functional requirement. I'll go through them by capability area:

**Capability Area: [Area 1]**"

For each FR in the capability area:

"**[FR-xxx]: [Requirement name]**
- Who needs this? Which stakeholder(s)?
- What problem or desired outcome does this address?
- Are there constraints that limit how this can be implemented?
- Is this requirement derived from another requirement?"

**Build the traceability table:**

| Requirement ID | Source | Stakeholder | Problem Linkage | Constraint | Status |
|---------------|--------|------------|----------------|------------|--------|
| FR-001 | [Origin] | [Who needs it] | [Problem/gap it addresses] | [Limiting constraint] | Draft |

### 3. NFR Traceability

"Now let's trace non-functional requirements:

**For each NFR:**
- Who drives this quality attribute? (Stakeholder, regulation, business policy?)
- What happens if this NFR is not met? Which stakeholders are affected?
- Which functional requirements are most sensitive to this NFR?"

| Requirement ID | Source | Stakeholder | Problem Linkage | Constraint | Status |
|---------------|--------|------------|----------------|------------|--------|
| NFR-P001 | [Origin] | [Who needs it] | [Problem it addresses] | [Limiting constraint] | Draft |

### 4. Traceability Validation

"Let me validate the traceability for completeness and gaps:

**Orphan Check - Requirements without Sources:**"

"Are there requirements that don't trace to any stakeholder need, problem, or constraint?

| Requirement ID | Requirement | Source? | Action Needed |
|---------------|------------|--------|--------------|
| [Any orphaned FRs] | [Name] | None identified | Validate or remove |

**If orphaned requirements exist:** These requirements need justification. They might be:
- Implied by other requirements (document the derivation)
- Technical necessities (document the technical rationale)
- Speculative (consider removing or deferring)

**Reverse Orphan Check - Needs without Requirements:**

Are there stakeholder needs, problem dimensions, or capability gaps that have NO requirements addressing them?"

| Source | Need / Gap | Requirements Addressing It | Gap? |
|--------|-----------|---------------------------|------|
| [Stakeholder] | [Their need from stakeholder map] | [FR-xxx, FR-yyy or NONE] | [Y/N] |
| [Problem Statement] | [Desired outcome] | [FR-xxx or NONE] | [Y/N] |
| [Constraint Landscape] | [Capability gap] | [FR-xxx or NONE] | [Y/N] |

"**Are there needs or gaps that we should create requirements for?**"

### 5. Conflict Detection

"Let's identify conflicts between requirements -- situations where satisfying one requirement makes another harder or impossible to satisfy.

**Conflict Types:**
- **Direct contradiction:** Two requirements ask for opposite behaviors
- **Resource competition:** Two requirements compete for the same limited resource (budget, time, people)
- **Quality trade-off:** FRs conflict with NFRs (e.g., feature richness vs. usability)
- **Stakeholder conflict:** Different stakeholders want different things from the same capability
- **Constraint conflict:** A requirement cannot be met given an identified constraint

**Conflict Discovery Questions:**
- Are there requirements from different stakeholders that contradict each other?
- Are there functional requirements that conflict with NFR targets?
- Are there requirements that cannot be met given the identified constraints?
- Are there requirements that depend on the same limited resource?"

**Document identified conflicts:**

| Conflict | Requirement 1 | Requirement 2 | Conflict Type | Resolution Approach | Decision Owner |
|----------|--------------|--------------|--------------|-------------------|---------------|
| [Description] | [FR/NFR-xxx] | [FR/NFR-yyy] | Contradiction/Competition/Trade-off | [Proposed approach] | [Who decides] |

### 6. Present Complete Traceability

"**Requirements Traceability for {{project_name}}:**

**Traceability Matrix:**
[Present the complete traceability table for all requirements]

**Traceability Statistics:**
- **Total requirements:** [Count]
- **Fully traced (source + stakeholder):** [Count] ([Percentage]%)
- **Partially traced:** [Count] ([Percentage]%)
- **Orphaned (no source):** [Count]

**Coverage Analysis:**
- **Stakeholder needs covered:** [Count of N] ([Percentage]%)
- **Problem dimensions addressed:** [Count of N] ([Percentage]%)
- **Capability gaps addressed:** [Count of N] ([Percentage]%)
- **Unaddressed needs/gaps:** [Count]

**Conflicts Identified:** [Count]
[Present conflict table]

**Key Findings:**
- **Traceability gaps:** [Requirements without clear sources]
- **Coverage gaps:** [Needs without requirements]
- **Critical conflicts:** [Conflicts that need resolution before prioritization]

**Is this traceability analysis complete?**

[A] **Advanced Elicitation** - Resolve specific traceability gaps or conflicts
[P] **Party Mode** - Debate conflicts from multiple stakeholder perspectives
[C] **Continue** - Save traceability and proceed to prioritization"

## APPEND TO DOCUMENT:

When user selects [C], update the Traceability Matrix section in `{output_file}` with the populated table. Append Traceability Validation and Conflicts as new subsections.

**Update frontmatter:**

```yaml
---
stepsCompleted: [1, 2, 3, 4]
traceability_coverage: '[percentage]%'
orphaned_requirements: [count]
requirement_conflicts: [count]
---
```

## SUCCESS METRICS:

✅ Every requirement traced to at least one source (stakeholder, problem, constraint)
✅ Orphaned requirements identified and addressed
✅ Reverse traceability checked (needs without requirements)
✅ Requirement conflicts identified with resolution approaches
✅ Coverage analysis showing addressed vs. unaddressed needs
✅ Cross-references to stakeholder map, problem assessment, and constraint landscape
✅ User confirmed or refined traceability before proceeding

## FAILURE MODES:

❌ Generating traceability links without user validation
❌ Not performing orphan checks (forward and reverse)
❌ Missing conflict detection between requirements
❌ Not connecting requirements to prior discovery documents
❌ Accepting 100% traceability without validation (too good to be true)
❌ Saving to document before user approves with C
❌ Not identifying who decides when conflicts arise

## NEXT STEP:

After user selects 'C' and content is saved, load `./step-05-prioritization.md`
