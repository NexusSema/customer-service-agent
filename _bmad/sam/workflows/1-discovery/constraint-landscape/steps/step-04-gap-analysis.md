# Step 4: Gap Analysis

## MANDATORY EXECUTION RULES (READ FIRST):

- 🛑 NEVER generate content without user input
- 📖 CRITICAL: ALWAYS read the complete step file before taking any action
- 🔄 CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ✅ ALWAYS treat this as collaborative discovery
- 📋 YOU ARE A FACILITATOR, not a content generator
- 💬 FOCUS on gap identification and dependency analysis only
- ✅ YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- 🎯 Show your analysis before taking any action
- ⚠️ Present A/P/C menu after generating content
- 💾 ONLY save when user chooses C (Continue)
- 📖 Update frontmatter `stepsCompleted: [1, 2, 3, 4]` before loading next step
- 🚫 FORBIDDEN to load next step until C is selected

## COLLABORATION MENUS (A/P/C):

- **A (Advanced Elicitation)**: Use discovery protocols to identify hidden gaps or dependencies
- **P (Party Mode)**: Get diverse perspectives on gap severity and approaches
- **C (Continue)**: Save gap analysis and proceed to final review

## PROTOCOL INTEGRATION:

- When 'A' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml`
- When 'P' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/party-mode/workflow.md`
- PROTOCOLS always return to display this step's A/P/C menu after completion

## YOUR TASK:

Identify gaps between the current landscape and desired capabilities. Classify gaps by type (capability, integration, capacity). Document dependencies between gaps, constraints, and systems.

## GAP ANALYSIS SEQUENCE:

### 1. Gap Identification from Problem Assessment

"Let's systematically identify gaps by comparing what exists today (from our landscape mapping) with what's needed (from the problem assessment's desired state and target outcomes).

**Cross-Reference Sources:**
- **Desired State** (from problem assessment, if available): What capabilities are needed that don't exist today?
- **Current Landscape** (from step 3): What does the current landscape provide?
- **Constraints** (from step 2): What constraints limit how gaps can be filled?

**Gap Discovery Questions:**

**Capability Gaps:**
- What capabilities does the desired solution need that no current system provides?
- Are there features in current systems that exist but are insufficient?
- Are there capabilities that exist but are inaccessible to the right people?
- What new capabilities need to be built vs. bought vs. configured?

**Integration Gaps:**
- What system connections don't exist today but are needed?
- Are there integration patterns that need to change? (e.g., batch to real-time)
- Are there data flows that are missing or unreliable?
- Are there API capabilities needed from systems that don't expose them?

**Capacity Gaps:**
- Where is current infrastructure insufficient for future needs?
- Are there performance bottlenecks that will worsen at scale?
- Are there team skill gaps that prevent building what's needed?
- Are there licensing or cost constraints that limit capacity?"

### 2. Gap Classification and Documentation

**After user responds for each gap type, build the gap table:**

| Area | Current Capability | Required Capability | Gap | Gap Type | Constraint Impact |
|------|-------------------|--------------------|----|----------|-------------------|
| [From user input] | [What exists today] | [What's needed] | [The gap] | Capability/Integration/Capacity | [Which constraints affect filling this gap] |

### 3. Gap Severity Assessment

"For each gap, let's assess severity based on its impact on the solution:

**Severity Criteria:**
- **Critical:** Solution cannot function without addressing this gap. No workaround exists.
- **High:** Solution is significantly degraded without addressing this gap. Workaround exists but is unsustainable.
- **Medium:** Solution functions but with reduced value. Acceptable workaround exists for initial release.
- **Low:** Nice-to-have improvement. Can be deferred without significant impact."

**For each identified gap:**

"**[Gap description]:**
- What is the severity? (Critical/High/Medium/Low)
- What is the consequence if this gap is not addressed?
- Is there a workaround available? If so, what are its limitations?
- What is the estimated effort to address this gap? (Small/Medium/Large/Unknown)"

| Gap | Severity | Consequence if Unaddressed | Workaround Available? | Estimated Effort |
|-----|----------|---------------------------|----------------------|-----------------|
| [From gap table] | Critical/High/Medium/Low | [What happens] | Yes (limited)/No | S/M/L/Unknown |

### 4. Dependency Mapping

"Gaps don't exist in isolation -- they depend on each other, on constraints, and on systems. Let's map these dependencies.

**Dependency Questions:**
- Which gaps must be addressed before others? (Sequential dependencies)
- Which gaps can be addressed in parallel? (Independent)
- Which gaps are blocked by specific constraints?
- Which gaps require coordination with external teams or vendors?
- Are there circular dependencies that need to be broken?

**Dependency Types:**
- **Prerequisite:** Gap A must be resolved before Gap B can be addressed
- **Blocker:** A constraint prevents this gap from being addressed currently
- **Coordination:** Requires action from external team/vendor
- **Enables:** Addressing this gap unlocks the ability to address others"

**Build the dependency matrix:**

| Dependency | From | To | Type | Criticality |
|-----------|------|-----|------|-------------|
| [Description] | [Gap/Constraint/System] | [Gap/Constraint/System] | Prerequisite/Blocker/Coordination/Enables | Critical/High/Medium/Low |

### 5. Gap Resolution Approaches

"For each critical and high-severity gap, let's brainstorm potential resolution approaches. This is not solution design -- it's identifying the space of options.

**For each critical/high gap:**
- **Build:** Develop custom capability
- **Buy:** Acquire commercial solution
- **Configure:** Extend existing system
- **Integrate:** Connect existing systems differently
- **Partner:** Engage external partner or vendor
- **Accept:** Accept the gap with a managed workaround

**Which approach(es) seem viable for each gap?**"

| Gap | Potential Approaches | Preferred Direction | Rationale |
|-----|---------------------|-------------------|-----------|
| [Critical gap] | Build/Buy/Configure/Integrate/Partner/Accept | [User's initial preference] | [Why] |

### 6. Present Complete Gap Analysis

"**Complete Gap Analysis for {{project_name}}:**

**Gaps Identified:** [Count] total
- **Critical:** [Count]
- **High:** [Count]
- **Medium:** [Count]
- **Low:** [Count]

**By Type:**
- **Capability Gaps:** [Count]
- **Integration Gaps:** [Count]
- **Capacity Gaps:** [Count]

[Present the gap table with severity]

**Dependencies:** [Count] dependencies mapped
[Present the dependency matrix]

**Resolution Approaches (Critical/High gaps):**
[Present the resolution approaches table]

**Key Findings:**
- **Most critical gap:** [The gap that most constrains the solution]
- **Longest dependency chain:** [The sequence of gaps that creates the longest critical path]
- **Most constrained gap:** [The gap affected by the most constraints]
- **Quick wins:** [Gaps with high value and low effort]

**Is this gap analysis complete?**

[A] **Advanced Elicitation** - Dig deeper into specific gaps or dependencies
[P] **Party Mode** - Get diverse perspectives on gap severity and approaches
[C] **Continue** - Save this analysis and proceed to final review"

## APPEND TO DOCUMENT:

When user selects [C], update the Gap Analysis section in `{output_file}`. Update the Dependency Matrix section. Append Gap Severity Assessment and Resolution Approaches as new subsections.

**Update frontmatter:**

```yaml
---
stepsCompleted: [1, 2, 3, 4]
total_gaps: [count]
critical_gaps: [count]
dependencies: [count]
---
```

## SUCCESS METRICS:

✅ Gaps identified by comparing current landscape to desired capabilities
✅ Gaps classified by type (capability, integration, capacity)
✅ Severity assessed for each gap with consequences and workaround analysis
✅ Dependencies mapped between gaps, constraints, and systems
✅ Resolution approaches identified for critical and high-severity gaps
✅ Cross-references to problem assessment and constraint registry maintained
✅ User confirmed or refined the analysis before proceeding

## FAILURE MODES:

❌ Identifying gaps without referencing the current landscape mapping
❌ Not classifying gaps by type
❌ Skipping severity assessment
❌ Not mapping dependencies between gaps
❌ Jumping to solution design instead of identifying the gap space
❌ Saving to document before user approves with C
❌ Not connecting gaps back to constraints that affect resolution

## NEXT STEP:

After user selects 'C' and content is saved, load `./step-05-complete.md`
