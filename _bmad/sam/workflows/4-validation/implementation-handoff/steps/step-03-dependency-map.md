# Step 3: Dependency Map

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative mapping
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on mapping dependencies and sequencing
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Map technology setup order, integration sequence, and prerequisites
- Identify external dependencies with lead times
- Update frontmatter `stepsCompleted: [1, 2, 3]` before loading next step
- FORBIDDEN to load next step until user approves the dependency map

## CONTEXT BOUNDARIES:

- Architecture artifacts provide the technical dependency information
- Integration design specifies integration sequencing
- Risk register may flag dependency-related risks
- User knowledge of organizational dependencies is critical

## YOUR TASK:

Map technology setup order, integration sequence, prerequisite infrastructure, and external dependencies that the implementation team needs to understand and manage.

## DEPENDENCY MAPPING SEQUENCE:

### 1. Technology Setup Dependencies

Extract from the architecture artifacts the order in which technologies must be set up:

"**Technology Setup Order:**

| Phase | Technology/Component | Depends On | Setup Complexity | Lead Time |
|-------|---------------------|-----------|-----------------|-----------|
| 0 (Foundation) | [Infrastructure: cloud accounts, networks, IAM] | Nothing | [L/M/H] | [estimate] |
| 1 | [Core data stores: databases, caches] | Phase 0 | [L/M/H] | [estimate] |
| 2 | [Message infrastructure: queues, event buses] | Phase 0 | [L/M/H] | [estimate] |
| 3 | [Core services] | Phase 1, 2 | [L/M/H] | [estimate] |
| 4 | [Integration layer] | Phase 3 | [L/M/H] | [estimate] |
| 5 | [Frontend/client applications] | Phase 3, 4 | [L/M/H] | [estimate] |

**Does this setup sequence look right? Are there setup steps I'm missing?**"

### 2. Integration Sequence

Map the order in which integrations should be built and tested:

"**Integration Sequence:**

| Order | Integration | Systems Involved | Protocol | Dependency | Test Strategy |
|-------|------------|-----------------|----------|-----------|--------------|
| 1 | [First integration to build] | [System A <-> System B] | [REST/Event/etc.] | [What must exist first] | [How to test] |
| 2 | [Next integration] | | | | |

**Integration dependencies:**
- [Integration B cannot be tested until Integration A is operational]
- [External system X must provide sandbox access before integration Y can begin]

**Any integration sequencing concerns?**"

### 3. Prerequisite Infrastructure

Document infrastructure that must be in place before development begins:

"**Infrastructure Prerequisites:**

| Prerequisite | Category | Owner | Current Status | Required By | Risk if Delayed |
|-------------|----------|-------|---------------|-------------|----------------|
| [Cloud environment provisioning] | Infrastructure | [Team/person] | [Status] | [Date] | [Impact] |
| [CI/CD pipeline setup] | Tooling | [Team/person] | [Status] | [Date] | [Impact] |
| [Database provisioning] | Infrastructure | [Team/person] | [Status] | [Date] | [Impact] |
| [Monitoring/observability setup] | Infrastructure | [Team/person] | [Status] | [Date] | [Impact] |
| [Security tool configuration] | Security | [Team/person] | [Status] | [Date] | [Impact] |

**Which of these are already in progress? Which need to be initiated?**"

### 4. External Dependencies

Map dependencies on external parties:

"**External Dependencies:**

| Dependency | External Party | Type | Current Status | Lead Time | Mitigation if Unavailable |
|-----------|---------------|------|---------------|-----------|--------------------------|
| [API access/credentials] | [Vendor/partner] | Integration | [Status] | [Time] | [Alternative] |
| [License procurement] | [Vendor] | Licensing | [Status] | [Time] | [Alternative] |
| [Third-party service onboarding] | [Provider] | Service | [Status] | [Time] | [Alternative] |

**Are there external dependencies I'm not aware of? Any procurement processes needed?**"

### 5. Dependency Visualization

Present a simplified dependency graph:

"**Dependency Flow:**
```
Foundation Infrastructure
    |
    +---> Data Layer ---> Core Services ---> Integration Layer ---> Frontend
    |                         |                    |
    +---> Message Layer ------+                    |
    |                                              |
    +---> External System Access ------------------+
```

**Critical path:** [Identify the longest chain of sequential dependencies]
**Parallelizable work:** [Identify work streams that can proceed in parallel]"

### 6. Process User Feedback

Adjust dependency maps based on user's organizational knowledge.

### 7. Update Output Document

Populate the Dependency Map section of the output document.

### 8. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3]
total_dependencies: [count]
external_dependencies: [count]
critical_path_length: '[estimated duration]'
```

**[A] Amend** the dependency map
**[P] Pause** and save progress
**[C] Continue** to implementation guidance

## SUCCESS METRICS:

- Technology setup order clearly sequenced
- Integration sequence defined with test strategies
- All prerequisite infrastructure documented with owners and timelines
- External dependencies mapped with lead times and mitigations
- Critical path identified
- Parallelizable work streams identified
- User validated all dependency information
- Output document updated with dependency map section

## FAILURE MODES:

- Missing infrastructure prerequisites
- Not identifying external dependency lead times
- Not mapping integration sequence
- Missing the critical path analysis
- Not asking user about organizational dependencies
- Proceeding without user approval

## NEXT STEP:

After user selects [C], load `./step-04-implementation-guidance.md`
