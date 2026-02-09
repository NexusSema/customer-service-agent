# Step 5: Requirements Prioritization

## MANDATORY EXECUTION RULES (READ FIRST):

- 🛑 NEVER generate content without user input
- 📖 CRITICAL: ALWAYS read the complete step file before taking any action
- 🔄 CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ✅ ALWAYS treat this as collaborative discovery
- 📋 YOU ARE A FACILITATOR, not a content generator
- 💬 FOCUS on prioritization and MVP scope definition only
- ✅ YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- 🎯 Show your analysis before taking any action
- ⚠️ Present A/P/C menu after generating content
- 💾 ONLY save when user chooses C (Continue)
- 📖 Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5]` before loading next step
- 🚫 FORBIDDEN to load next step until C is selected

## COLLABORATION MENUS (A/P/C):

- **A (Advanced Elicitation)**: Use discovery protocols to refine priority decisions
- **P (Party Mode)**: Get diverse stakeholder perspectives on prioritization
- **C (Continue)**: Save prioritization and proceed to final review

## PROTOCOL INTEGRATION:

- When 'A' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml`
- When 'P' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/party-mode/workflow.md`
- PROTOCOLS always return to display this step's A/P/C menu after completion

## YOUR TASK:

Prioritize all requirements using MoSCoW or weighted scoring, leveraging the priority matrix data. Resolve conflicts identified in the traceability step. Define the MVP scope.

## DATA REFERENCE:

The priority matrix data (loaded in step 1) provides:
- `priority_level`: Must Have, Should Have, Could Have, Won't Have
- `definition`: What each level means
- `threshold_criteria`: Criteria for assigning each level

## PRIORITIZATION SEQUENCE:

### 1. Prioritization Framework Selection

"Let's choose the right prioritization approach for {{project_name}}.

**Option 1: MoSCoW Prioritization**
Simple, stakeholder-friendly, widely understood. Best when stakeholders need to participate directly.

**Priority Levels (from our taxonomy):**

| Level | Definition | Threshold Criteria |
|-------|-----------|-------------------|
| **Must Have** | Non-negotiable requirements the solution cannot launch without. Failure to deliver = project failure. | Regulatory/legal mandate; core process dependency; contractual obligation; safety-critical; executive mandate with no flexibility |
| **Should Have** | Important requirements expected by stakeholders, but solution viable without them initially. | Significant user impact (>50% users); major efficiency gain; competitive parity; high expectation but workaround exists |
| **Could Have** | Desirable enhancements with smaller impact if omitted. First candidates for descoping. | Nice-to-have UX improvement; affects <20% users; manual workaround acceptable; incremental efficiency gain |
| **Won't Have** | Explicitly excluded from current scope. Prevents scope creep. May be reconsidered for future. | Out of budget/timeline; technology not ready; organizational readiness insufficient; deferred to named future phase |

**Option 2: Weighted Scoring**
More rigorous, data-driven. Best when there are many requirements and objective criteria matter.

Criteria: Business Value (weight), Technical Risk (weight), Implementation Effort (weight), Strategic Alignment (weight)

**Which approach would you prefer? (Or a combination?)**"

### 2. Conflict Resolution

"Before we prioritize, let's resolve the [Count] conflicts identified in the traceability step.

**For each conflict:**"

"**Conflict: [Description]**
- **Requirement 1:** [FR/NFR-xxx] - [Description] - Stakeholder: [Who]
- **Requirement 2:** [FR/NFR-yyy] - [Description] - Stakeholder: [Who]
- **Conflict type:** [Contradiction/Competition/Trade-off]

**Resolution options:**
1. Prioritize Requirement 1 over Requirement 2
2. Prioritize Requirement 2 over Requirement 1
3. Find a compromise that partially satisfies both
4. Defer resolution to architecture/design phase
5. Escalate to [Decision Owner]

**Which resolution do you prefer?**"

**Document resolutions:**

| Conflict | Resolution | Rationale | Impact on Requirements |
|----------|-----------|-----------|----------------------|
| [Description] | [Chosen resolution] | [Why] | [Which requirements changed] |

### 3. Systematic Prioritization

#### If MoSCoW Selected:

"Let's work through requirements by capability area. For each requirement, we'll apply the threshold criteria to assign a MoSCoW level.

**Capability Area: [Area 1]**

For each requirement:
**[FR-xxx]: [Requirement name]**
- Does this meet 'Must Have' criteria? (Regulatory mandate? Core process dependency? Contractual? Safety-critical? Executive mandate?)
- If not Must Have, does it meet 'Should Have' criteria? (>50% user impact? Major efficiency gain? Competitive parity?)
- If not Should Have, does it meet 'Could Have' criteria? (<20% user impact? Manual workaround? Incremental gain?)
- Or is it a 'Won't Have' for this scope? (Out of budget? Tech not ready? Deferred to future phase?)

**What priority do you assign?**"

#### If Weighted Scoring Selected:

"Let's define scoring criteria and weights.

**Proposed Criteria:**

| Criterion | Weight | Scale (1-5) | Description |
|-----------|--------|------------|-------------|
| Business Value | [User defines] | 1=minimal, 5=critical | How much business value does this deliver? |
| Technical Risk | [User defines] | 1=high risk, 5=low risk | How risky is implementation? (Inverted: lower risk = higher score) |
| Implementation Effort | [User defines] | 1=high effort, 5=low effort | How much effort to implement? (Inverted: less effort = higher score) |
| Strategic Alignment | [User defines] | 1=none, 5=directly aligned | How well does this align with strategy? |
| Stakeholder Impact | [User defines] | 1=few affected, 5=all affected | How many stakeholders benefit? |

**Do these criteria and scales work? What weights would you assign?**"

Then score each requirement:

| Requirement ID | Business Value | Technical Risk | Effort | Strategic | Stakeholder | Weighted Score |
|---------------|---------------|---------------|--------|-----------|-------------|---------------|
| FR-001 | [1-5] | [1-5] | [1-5] | [1-5] | [1-5] | [Calculated] |

### 4. Prioritization Results

"**Prioritized Requirements for {{project_name}}:**"

| Requirement ID | Requirement | Business Value | Effort | Risk | Priority (M/S/C/W) |
|---------------|------------|---------------|--------|------|---------------------|
| [Sorted by priority] | | | | | |

**Priority Distribution:**
- **Must Have:** [Count] requirements ([Percentage]% of total)
- **Should Have:** [Count] requirements ([Percentage]% of total)
- **Could Have:** [Count] requirements ([Percentage]% of total)
- **Won't Have:** [Count] requirements ([Percentage]% of total)

**Sanity Check:**
"Let me validate the priority distribution:
- Must Have should typically be 40-60% of scope (currently [X]%)
- If Must Have > 60%, we may be over-committing the MVP
- If Must Have < 30%, we may be under-scoping the MVP

**Does this distribution feel right?**"

### 5. MVP Scope Definition

"Based on the prioritization, let's define the MVP (Minimum Viable Product) scope.

**MVP = All Must Have requirements.**

**MVP Scope:**"

| Requirement ID | Requirement | Rationale for Inclusion |
|---------------|------------|------------------------|
| [Must Have requirements] | | [Why this is essential for MVP] |

"**MVP Scope Assessment:**
- **Total MVP requirements:** [Count]
- **Estimated MVP complexity:** [Assessment based on requirement scope]
- **Key capability areas in MVP:** [List areas with Must Have requirements]
- **Capability areas NOT in MVP:** [List areas with no Must Have requirements]

**Is this a viable MVP? Does it deliver enough value to be useful?**"

### 6. Deferred Requirements Plan

"Requirements not in the MVP need a deferred plan to prevent scope creep later:

**Deferred Requirements:**"

| Requirement ID | Requirement | Priority | Target Phase | Rationale for Deferral |
|---------------|------------|----------|-------------|----------------------|
| [Should Have] | | Should | Phase 2 | [Why deferred from MVP] |
| [Could Have] | | Could | Phase 2-3 | [Why deferred] |
| [Won't Have] | | Won't | Future/TBD | [Why excluded] |

"**Phase Planning:**
- **Phase 1 (MVP):** [Must Have count] requirements
- **Phase 2 (Fast Follow):** [Should Have count] requirements
- **Phase 3+ (Future):** [Could/Won't Have count] requirements"

### 7. Present Complete Prioritization

"**Complete Prioritization for {{project_name}}:**

**Conflicts Resolved:** [Count]
[Present conflict resolution table]

**Prioritized Requirements:**
[Present full prioritization table sorted by priority]

**MVP Scope:** [Count] requirements
[Present MVP requirements table]

**Deferred Plan:** [Count] requirements across [N] future phases
[Present deferred table]

**Key Decisions Made:**
- [Decision 1 about conflict resolution or priority]
- [Decision 2]
- [Decision N]

**Is this prioritization and MVP scope complete?**

[A] **Advanced Elicitation** - Refine specific priority decisions
[P] **Party Mode** - Debate MVP scope from multiple perspectives
[C] **Continue** - Save prioritization and proceed to final review"

## APPEND TO DOCUMENT:

When user selects [C], update the Prioritization Table, MVP Scope Definition, and Deferred sections in `{output_file}`.

**Update frontmatter:**

```yaml
---
stepsCompleted: [1, 2, 3, 4, 5]
mvp_requirements: [count]
deferred_requirements: [count]
conflicts_resolved: [count]
prioritization_method: '[MoSCoW/Weighted Scoring]'
---
```

## SUCCESS METRICS:

✅ Prioritization framework selected and applied consistently
✅ All conflicts from traceability step resolved with documented rationale
✅ Every requirement assigned a priority level with threshold criteria applied
✅ Priority distribution validated for reasonableness
✅ MVP scope clearly defined with rationale for each inclusion
✅ Deferred requirements planned with target phases
✅ User confirmed prioritization and MVP scope

## FAILURE MODES:

❌ Assigning priorities without user input or stakeholder context
❌ Not resolving conflicts before prioritizing
❌ Must Have scope too large (everything is "must have")
❌ Not using the priority matrix threshold criteria
❌ MVP scope that doesn't deliver standalone value
❌ Not planning deferred requirements (leading to future scope creep)
❌ Saving to document before user approves with C
❌ Not validating priority distribution for reasonableness

## NEXT STEP:

After user selects 'C' and content is saved, load `./step-06-complete.md`
