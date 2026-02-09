# Step 4: Implementation Guidance

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative guidance development
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on practical implementation guidance
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Derive build order from architecture and dependency analysis
- Identify known gotchas from architecture review and risk register
- Define performance testing and rollout strategies
- Update frontmatter `stepsCompleted: [1, 2, 3, 4]` before loading next step
- FORBIDDEN to load next step until user approves implementation guidance

## CONTEXT BOUNDARIES:

- Dependency map from step-03 informs build order
- Architecture review findings inform gotchas
- Risk register informs what to watch for
- NFR specification informs performance testing strategy
- User's knowledge of team and org is critical for realistic guidance

## YOUR TASK:

Provide practical implementation guidance including suggested build order, critical path items, known gotchas, performance testing strategy, rollout approach, and monitoring setup.

## IMPLEMENTATION GUIDANCE SEQUENCE:

### 1. Suggested Build Order

Based on the dependency analysis and architecture:

"**Recommended Implementation Sequence:**

| Phase | Components to Build | Prerequisites | Estimated Effort | Key Milestone |
|-------|-------------------|--------------|-----------------|--------------|
| Phase 1 - Foundation | [Infrastructure, data layer, core service scaffolding] | [Nothing / external deps] | [estimate] | [Milestone: what's demonstrable] |
| Phase 2 - Core | [Core business services, primary data flows] | [Phase 1 complete] | [estimate] | [Milestone] |
| Phase 3 - Integration | [External integrations, event processing] | [Phase 2 complete, external access] | [estimate] | [Milestone] |
| Phase 4 - Frontend | [User-facing applications, API gateway] | [Phase 2-3 core APIs] | [estimate] | [Milestone] |
| Phase 5 - Hardening | [Security hardening, performance tuning, monitoring] | [Phase 1-4 functional] | [estimate] | [Milestone] |

**Parallel work streams:**
- [Stream A] can proceed in parallel with [Stream B]
- [Stream C] requires [Stream A] to complete first

**Does this build order align with your team structure and priorities?**"

### 2. Critical Path Items

"**Critical Path Items:**

| Item | Description | Deadline | Owner | Blocker If Delayed? | Risk Reference |
|------|------------|----------|-------|---------------------|---------------|
| [Item 1] | [Why it's critical] | [Date] | [Owner] | Yes/No | [R-XXX if linked to risk] |
| [Item 2] | | | | | |

**The critical path runs through:** [Describe the longest sequential chain]
**Total estimated critical path duration:** [Duration]
**Slack in non-critical paths:** [How much buffer exists]

**Are these the right critical path items? Any I'm missing?**"

### 3. Known Gotchas

Extract from architecture review and risk assessment:

"**Known Gotchas and Warnings:**

**From Architecture Review:**
- [Finding/observation that affects implementation, with recommendation]
- [Another finding]

**From Risk Assessment:**
- [Risk that the implementation team should be aware of, with mitigation actions]
- [Another risk]

**Technical Gotchas:**
- [Technology-specific pitfalls based on architecture choices]
- [Integration complexities to watch for]
- [Data migration challenges]
- [Performance anti-patterns to avoid]

**Organizational Gotchas:**
- [Team coordination challenges]
- [External dependency timing risks]
- [Change management considerations]

**Any additional gotchas from your experience that should be documented?**"

### 4. Performance Testing Strategy

Based on NFR specification:

"**Performance Testing Strategy:**

| NFR Target | Test Type | Tool/Approach | Pass Criteria | When to Test |
|-----------|-----------|--------------|--------------|-------------|
| [Response time < Xms] | Load test | [Tool] | [Criteria] | [Phase/milestone] |
| [Throughput > X req/s] | Stress test | [Tool] | [Criteria] | [Phase/milestone] |
| [Availability > X%] | Chaos engineering | [Tool] | [Criteria] | [Phase/milestone] |

**Test environment requirements:**
- [Data requirements: volume, shape, sensitivity]
- [Infrastructure requirements: sizing relative to production]
- [Third-party system stubs/mocks needed]

**Does your team have experience with these testing approaches?**"

### 5. Rollout Approach

"**Recommended Rollout Strategy:**

- **Approach:** [Phased / Blue-green / Canary / Big bang -- with rationale]
- **Rollout phases:**
  1. [Phase 1: Internal/staging validation]
  2. [Phase 2: Limited production with canary]
  3. [Phase 3: Gradual rollout]
  4. [Phase 4: Full production]

**Rollback criteria:**
- [Specific conditions that trigger rollback]
- [Rollback procedure summary]

**Success criteria for each phase:**
- [Phase 1: criteria]
- [Phase 2: criteria]

**Does this rollout approach match your organization's practices?**"

### 6. Monitoring Setup

"**Monitoring Requirements:**

| Metric | Tool | Threshold | Alert Action | Owner |
|--------|------|-----------|-------------|-------|
| [Service health] | [Tool] | [Threshold] | [Action] | [Owner] |
| [Response latency] | [Tool] | [Threshold] | [Action] | [Owner] |
| [Error rate] | [Tool] | [Threshold] | [Action] | [Owner] |
| [Resource utilization] | [Tool] | [Threshold] | [Action] | [Owner] |

**Day-1 monitoring essentials:** (must be in place at launch)
- [Minimum monitoring requirements]

**Day-30 monitoring goals:** (to be added post-launch)
- [Enhanced monitoring]

**Any existing monitoring infrastructure to integrate with?**"

### 7. Process User Feedback

Adjust all guidance based on user input about team capabilities, existing tooling, and organizational practices.

### 8. Update Output Document

Populate the Implementation Guidance section:
- Recommended Implementation Sequence
- Technical Considerations
- Integration Considerations
- Critical Path Items
- Monitoring & Rollout Strategy

### 9. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3, 4]
implementation_phases: [count]
critical_path_items: [count]
known_gotchas: [count]
```

**[A] Amend** the implementation guidance
**[P] Pause** and save progress
**[C] Continue** to completion

## SUCCESS METRICS:

- Build order defined with clear phases, prerequisites, and milestones
- Critical path identified with owners and deadlines
- Known gotchas compiled from review findings, risk register, and user knowledge
- Performance testing strategy defined with NFR-linked pass criteria
- Rollout approach defined with rollback criteria
- Monitoring requirements specified with day-1 essentials
- User validated all guidance for realism and team applicability
- Output document updated with implementation guidance sections

## FAILURE MODES:

- Build order not aligned with dependency map from step 3
- Missing critical path analysis
- Not extracting gotchas from architecture review and risk register
- Performance testing strategy disconnected from NFR specification
- Rollout approach inappropriate for organizational maturity
- Not asking about existing monitoring infrastructure
- Proceeding without user approval

## NEXT STEP:

After user selects [C], load `./step-05-complete.md`
