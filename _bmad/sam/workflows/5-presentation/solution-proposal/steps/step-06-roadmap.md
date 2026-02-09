# Step 6: Implementation Roadmap

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative discovery
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on creating a realistic, achievable implementation roadmap only
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Present A/P/C menu after generating content
- ONLY save when user chooses C (Continue)
- Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5, 6]` before loading next step
- FORBIDDEN to load next step until C is selected

## COLLABORATION MENUS (A/P/C):

- **A (Advanced Elicitation)**: Challenge timeline assumptions, explore alternative phasing strategies, identify hidden dependencies, stress-test resource requirements
- **P (Party Mode)**: Brainstorm creative phasing approaches, explore different "quick win" strategies, generate alternative roadmap narratives
- **C (Continue)**: Approve the roadmap and proceed to final review

## PROTOCOL INTEGRATION:

- When 'A' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml`
- When 'P' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/party-mode/workflow.md`
- PROTOCOLS always return to display this step's A/P/C menu after completion

## YOUR TASK:

Create an implementation roadmap that defines phases and milestones, maps dependencies between phases, specifies resource requirements per phase, identifies quick wins vs. long-term value, and presents a risk-adjusted timeline. Pull from architecture artifacts, the implementation handoff (if available), and the cost-benefit analysis from step 5.

## ROADMAP SEQUENCE:

### 1. Gather Roadmap Context

"**Before building the roadmap, I need to understand:**

1. **Organizational cadence:** Does your organization work in sprints, quarterly planning cycles, or project phases?
2. **Team availability:** When can the implementation team start? Is there a ramp-up period?
3. **Decision gates:** Are there governance checkpoints where the project can be stopped/adjusted? (Phase gate reviews, steering committee, etc.)
4. **Budget release cadence:** Is budget released all at once or phased? (Affects what we can start in parallel)
5. **External constraints:** Any hard deadlines, blackout periods, or organizational events that affect scheduling?
6. **Quick win priority:** How important is demonstrating early value? (Some organizations need to show progress quickly to maintain sponsorship)"

### 2. Phase Definition

"**Implementation Phases:**

| Phase | Name | Duration | Objective | Key Deliverables | Success Criteria |
|-------|------|----------|-----------|-----------------|-----------------|
| Phase 0 | Mobilization | [2-4 weeks] | Establish team, environments, processes | Team onboarded, environments provisioned, CI/CD operational | Team can build and deploy |
| Phase 1 | Foundation | [duration] | [Core infrastructure and data layer] | [Specific deliverables] | [Measurable criteria] |
| Phase 2 | Core Capabilities | [duration] | [Primary business capabilities] | [Specific deliverables] | [Measurable criteria] |
| Phase 3 | Integration | [duration] | [External integrations and data flows] | [Specific deliverables] | [Measurable criteria] |
| Phase 4 | Hardening | [duration] | [Security, performance, reliability] | [Specific deliverables] | [Measurable criteria] |
| Phase 5 | Launch | [duration] | [Production deployment and stabilization] | [Specific deliverables] | [Measurable criteria] |

**Does this phasing make sense for your organization? Should any phases be combined or split?**"

### 3. Dependency and Sequencing Map

"**Phase Dependencies:**

```
Phase 0: Mobilization
    |
    +---> Phase 1: Foundation ----+
    |                              |
    +---> [Parallel: Design work] -+---> Phase 2: Core Capabilities
                                              |
                                              +---> Phase 3: Integration
                                              |          |
                                              +----------+---> Phase 4: Hardening
                                                                    |
                                                                    +---> Phase 5: Launch
```

**Dependency Details:**

| Dependency | From | To | Type | Risk if Delayed |
|-----------|------|-----|------|----------------|
| [Environment provisioning] | Phase 0 | Phase 1 | Hard | Blocks all development |
| [Core API completion] | Phase 2 | Phase 3 | Hard | Blocks integration work |
| [External system access] | External | Phase 3 | External | [Mitigation needed] |
| [Security review] | Phase 4 | Phase 5 | Governance | Cannot launch without approval |

**Parallel work streams:**
- [What can proceed simultaneously and by whom]
- [Maximum useful parallelism given team size]

**Are there additional dependencies I should capture?**"

### 4. Resource Requirements Per Phase

"**Resource Requirements:**

| Phase | Developers | Tech Lead | PM | QA | DevOps | Other | Total FTEs |
|-------|-----------|-----------|----|----|--------|-------|-----------|
| Phase 0 | [N] | [N] | [N] | [N] | [N] | [Roles] | [Total] |
| Phase 1 | [N] | [N] | [N] | [N] | [N] | [Roles] | [Total] |
| Phase 2 | [N] | [N] | [N] | [N] | [N] | [Roles] | [Total] |
| Phase 3 | [N] | [N] | [N] | [N] | [N] | [Roles] | [Total] |
| Phase 4 | [N] | [N] | [N] | [N] | [N] | [Roles] | [Total] |
| Phase 5 | [N] | [N] | [N] | [N] | [N] | [Roles] | [Total] |

**Key staffing notes:**
- [Ramp-up: When do we need the full team?]
- [Ramp-down: When can team members transition to other work?]
- [Critical roles: Which roles are hardest to fill?]
- [External support: Any phases requiring vendor or specialist support?]

**Does this staffing plan match your available resources?**"

### 5. Quick Wins vs. Long-Term Value

"**Quick Wins (Early Value Delivery):**

| # | Quick Win | Phase | Effort | Business Value | Visibility |
|---|-----------|-------|--------|---------------|-----------|
| 1 | [Feature or capability deliverable early] | Phase 1-2 | [Low/Med] | [Description] | [High -- good for stakeholder confidence] |
| 2 | [Automation of manual process] | Phase 1-2 | [Low/Med] | [Description] | [Med -- internal team benefit] |
| 3 | [Dashboard or reporting capability] | Phase 2 | [Low/Med] | [Description] | [High -- executives can see it] |

**Long-Term Value (Strategic Payoff):**

| # | Value | Phase | Why It Takes Time | Strategic Importance |
|---|-------|-------|-------------------|---------------------|
| 1 | [Platform capability / ecosystem value] | Phase 3-4 | [Dependencies, complexity] | [Critical for long-term vision] |
| 2 | [Data insights / ML capability] | Phase 4-5 | [Needs data accumulation] | [Competitive differentiator] |
| 3 | [Operational excellence] | Phase 5+ | [Needs stabilization first] | [Cost reduction at scale] |

**Recommendation:** Lead with quick wins in Phase 1-2 to build organizational confidence and secure continued investment.

**Which quick wins would have the most impact on maintaining executive sponsorship?**"

### 6. Risk-Adjusted Timeline

"**Risk-Adjusted Timeline:**

| Phase | Planned Duration | Risk Buffer | Risk-Adjusted Duration | Confidence |
|-------|-----------------|-------------|----------------------|-----------|
| Phase 0 | [duration] | +[buffer] | [adjusted] | High |
| Phase 1 | [duration] | +[buffer] | [adjusted] | [H/M/L] |
| Phase 2 | [duration] | +[buffer] | [adjusted] | [H/M/L] |
| Phase 3 | [duration] | +[buffer] | [adjusted] | [H/M/L] |
| Phase 4 | [duration] | +[buffer] | [adjusted] | [H/M/L] |
| Phase 5 | [duration] | +[buffer] | [adjusted] | [H/M/L] |
| **TOTAL** | **[duration]** | **+[buffer]** | **[adjusted total]** | |

**Key timeline risks:**

| Risk | Phase Affected | Impact | Mitigation | Buffer Allocated |
|------|---------------|--------|-----------|-----------------|
| [External dependency delay] | Phase 3 | +[weeks] | [Early engagement] | [Included in buffer] |
| [Team ramp-up slower than expected] | Phase 1 | +[weeks] | [Pair programming, documentation] | [Included in buffer] |
| [Scope change from stakeholder feedback] | Phase 2-3 | +[weeks] | [Change control process] | [Included in buffer] |

**Timeline scenarios:**
- **Best case:** [Total duration if no risks materialize]
- **Expected:** [Total duration with expected risks]
- **Worst case:** [Total duration if multiple risks materialize]

**Is this risk adjustment appropriate? Too conservative? Too aggressive?**"

### 7. Milestone Summary for Executives

"**Key Milestones:**

| # | Milestone | Target Date | Significance | Decision Point? |
|---|-----------|------------|-------------|----------------|
| M1 | Team mobilized, environments ready | [Date] | Can begin building | No |
| M2 | [First quick win delivered] | [Date] | First visible value | Phase gate review |
| M3 | [Core capabilities operational] | [Date] | Major capability delivered | Go/no-go for next phase |
| M4 | [All integrations live] | [Date] | Full functionality available | Phase gate review |
| M5 | [Production launch] | [Date] | Solution available to users | Launch approval |
| M6 | [Stabilization complete] | [Date] | Operational steady state | Transition to BAU |

**These milestones should be presented as the 'drumbeat' of the implementation.**"

### 8. Process User Feedback

Refine based on user input. Focus on:
- Are phase durations realistic given team capacity?
- Are the right quick wins identified?
- Is the risk buffer appropriate for the organization's risk appetite?
- Do decision gates align with existing governance processes?

### 9. Update Output Document

Populate the Implementation Roadmap and Risk Summary sections in `{output_file}`.

### 10. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3, 4, 5, 6]
implementation_phases: [count]
total_duration_expected: '[duration]'
total_duration_risk_adjusted: '[duration]'
quick_wins_identified: [count]
key_milestones: [count]
```

**[A] Advanced Elicitation** -- challenge timeline assumptions
**[P] Party Mode** -- brainstorm phasing alternatives
**[C] Continue** to final review

## APPEND TO DOCUMENT:

When user selects [C], update the Implementation Roadmap and Risk Summary sections in `{output_file}`.

## SUCCESS METRICS:

- Phases clearly defined with objectives, deliverables, and success criteria
- Dependencies mapped between phases and to external factors
- Resource requirements specified per phase
- Quick wins identified for early value delivery
- Risk-adjusted timeline with three scenarios
- Milestones defined as executive-level progress markers
- User confirmed the roadmap is realistic and achievable

## FAILURE MODES:

- Phases defined without success criteria (no way to know when done)
- Missing dependencies leading to unrealistic parallel work assumptions
- Resource requirements exceeding available team capacity
- No quick wins identified (risk of losing executive sponsorship)
- Timeline not risk-adjusted (sets unrealistic expectations)
- Not aligning phases with organizational governance cadence
- Milestones not meaningful to executive audience

## NEXT STEP:

After user selects 'C' and content is saved, load `./step-07-complete.md`
