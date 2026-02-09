# Step 4: Solution Overview

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative discovery
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on presenting the solution at executive level only
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Present A/P/C menu after generating content
- ONLY save when user chooses C (Continue)
- Update frontmatter `stepsCompleted: [1, 2, 3, 4]` before loading next step
- FORBIDDEN to load next step until C is selected

## COLLABORATION MENUS (A/P/C):

- **A (Advanced Elicitation)**: Explore solution positioning, refine capability descriptions, challenge differentiation claims, strengthen strategic alignment narrative
- **P (Party Mode)**: Brainstorm metaphors and analogies for explaining the architecture, explore different visual approaches for the simplified diagram
- **C (Continue)**: Approve the solution overview and proceed to cost-benefit analysis

## PROTOCOL INTEGRATION:

- When 'A' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml`
- When 'P' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/party-mode/workflow.md`
- PROTOCOLS always return to display this step's A/P/C menu after completion

## YOUR TASK:

Present the recommended solution at a high level appropriate for decision-makers. Translate the technical architecture into business capabilities, create a simplified architecture overview (C4 context level), articulate differentiation from alternatives, and demonstrate strategic alignment. Pull from `solution-architecture.md`, `solution-options.md`, and `tradeoff-analysis.md`.

## SOLUTION OVERVIEW SEQUENCE:

### 1. Extract Solution Architecture Summary

From `{solution_artifacts}/solution-architecture.md`, extract:

"**Architecture Summary for Executive Translation:**

| Aspect | Technical Reality | Executive Translation |
|--------|------------------|----------------------|
| Architecture style | [e.g., Microservices, event-driven] | [e.g., Modular, independently scalable platform] |
| Core components | [List of major components] | [Business capabilities they enable] |
| Integration approach | [Technical integration pattern] | [e.g., Seamlessly connects with existing systems] |
| Data strategy | [Technical data architecture] | [e.g., Single source of truth for business decisions] |
| Deployment model | [Technical deployment] | [e.g., Cloud-native, globally available] |
| Security model | [Technical security approach] | [e.g., Enterprise-grade protection, compliance-ready] |

**Does this translation accurately simplify without misrepresenting?**"

### 2. Solution Overview Narrative

"**Solution Overview Draft:**

[Solution name] is a [one-line description of what it is and what it does].

**How it works (simplified):**
[2-3 sentences explaining the solution in plain language -- no technical jargon. Use analogy if helpful.]

**What makes it different:**
[2-3 sentences on why this approach was chosen over alternatives -- reference tradeoff-analysis.md]

**Does this overview accurately represent the solution without oversimplifying critical aspects?**"

### 3. Key Capabilities Table

From the architecture artifacts, map technical components to business capabilities:

"**Key Capabilities:**

| # | Capability | What It Does (Business Language) | Business Benefit | Addresses Pain Point |
|---|-----------|--------------------------------|-----------------|---------------------|
| 1 | [Capability name] | [Plain language description] | [Specific benefit] | [Links to pain point from step 3] |
| 2 | [Capability name] | [Plain language description] | [Specific benefit] | [Pain point reference] |
| 3 | [Capability name] | [Plain language description] | [Specific benefit] | [Pain point reference] |
| 4 | [Capability name] | [Plain language description] | [Specific benefit] | [Pain point reference] |
| 5 | [Capability name] | [Plain language description] | [Specific benefit] | [Pain point reference] |

**Are these the right capabilities to highlight? Should any be added, removed, or reframed?**"

### 4. Simplified Architecture Diagram

Create a C4 Context-level diagram simplified for non-technical audience:

"**Simplified Architecture View:**

```mermaid
C4Context
    title Solution Context Diagram (Simplified)

    Person(user, "Users", "Primary users of the solution")
    System(solution, "{{project_name}}", "Core solution capabilities")
    System_Ext(ext1, "Existing System 1", "Integration point")
    System_Ext(ext2, "Existing System 2", "Integration point")
    System_Ext(ext3, "External Service", "Third-party service")

    Rel(user, solution, "Uses")
    Rel(solution, ext1, "Integrates with")
    Rel(solution, ext2, "Integrates with")
    Rel(solution, ext3, "Leverages")
```

**Diagram guidelines for executive audience:**
- Show WHAT, not HOW
- Maximum 7-9 boxes (cognitive limit)
- Use business language for labels
- Show data flow direction with simple arrows
- Highlight integration with existing systems (reduces perceived disruption)

**Does this diagram accurately represent the solution boundary and key relationships?**"

### 5. Differentiation from Alternatives

From `{solution_artifacts}/solution-options.md` and `{solution_artifacts}/tradeoff-analysis.md`:

"**Why This Approach (Differentiation):**

| Alternative Considered | Why Not Selected | Our Approach Advantage |
|----------------------|-----------------|----------------------|
| [Option A: e.g., Buy COTS product] | [Key reason] | [What our approach does better] |
| [Option B: e.g., Extend existing system] | [Key reason] | [What our approach does better] |
| [Option C: e.g., Different architecture] | [Key reason] | [What our approach does better] |
| [Option D: Do nothing] | [Key reason from cost of inaction] | [Any action is better because...] |

**Summary positioning statement:**
[1-2 sentences on why this is the right approach at the right time]

**Is this differentiation fair and accurate? Any alternatives I should address differently?**"

### 6. Strategic Alignment

"**Strategic Alignment:**

| Organizational Strategy / Goal | How Solution Aligns | Evidence |
|-------------------------------|--------------------|---------|
| [Strategic goal 1] | [How solution supports it] | [Specific capability or feature] |
| [Strategic goal 2] | [How solution supports it] | [Specific capability or feature] |
| [Strategic goal 3] | [How solution supports it] | [Specific capability or feature] |

**Future-proofing:**
- [How the architecture supports future strategic directions]
- [Extensibility and adaptability considerations]
- [Platform potential beyond the initial use case]

**Does this alignment mapping reflect the organization's actual strategic priorities?**"

### 7. Compose Solution Section

Assemble the approved elements:

"**PROPOSED SOLUTION**

**Solution Overview**
[Overview narrative]

**Key Capabilities**
[Capabilities table]

**Architecture Overview**
[Simplified diagram with brief explanation]

**Why This Approach**
[Differentiation summary]

**Strategic Alignment**
[Alignment narrative]

**Review the complete solution section. Does it tell a clear story of what we are building and why?**"

### 8. Process User Feedback

Refine based on user input. Focus on:
- Is the simplification level right? (Not too technical, not too hand-wavy)
- Does the differentiation hold up to scrutiny?
- Is the strategic alignment genuine or forced?
- Will the diagram make sense to non-technical stakeholders?

### 9. Update Output Document

Populate the Proposed Solution and Architecture Overview sections in `{output_file}`.

### 10. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3, 4]
capabilities_count: [count]
alternatives_addressed: [count]
strategic_goals_aligned: [count]
```

**[A] Advanced Elicitation** -- deeper solution positioning
**[P] Party Mode** -- brainstorm visual approaches
**[C] Continue** to cost-benefit analysis

## APPEND TO DOCUMENT:

When user selects [C], update the Proposed Solution and Architecture Overview sections in `{output_file}`.

## SUCCESS METRICS:

- Solution described in business language without technical jargon
- Key capabilities mapped to business benefits and pain points
- Simplified architecture diagram uses maximum 7-9 elements
- Differentiation from alternatives is fair and defensible
- Strategic alignment is genuine with specific evidence
- User confirmed the simplification level is appropriate
- Overview narrative is concise and compelling

## FAILURE MODES:

- Technical jargon leaking into executive-level content
- Architecture diagram too complex for non-technical audience
- Differentiation feels like straw-man arguments against alternatives
- Strategic alignment feels forced or generic
- Missing the connection between capabilities and pain points from step 3
- Not using the presentation structure guide's audience depth guidance
- Oversimplifying to the point of misrepresentation

## NEXT STEP:

After user selects 'C' and content is saved, load `./step-05-cost-benefit.md`
