---
name: 'step-04-reliability'
description: 'Define reliability requirements: availability targets (SLA), fault tolerance, disaster recovery, backup strategy, data durability, RPO/RTO'

# File References
nextStepFile: './step-05-scalability.md'
outputFile: '{architecture_artifacts}/nfr-spec.md'

# Data References
nfrTaxonomy: '../data/nfr-taxonomy.csv'
qualityAttributeScenarios: '../data/quality-attribute-scenarios.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 4: Reliability Requirements

## STEP GOAL:

Define measurable reliability requirements covering availability targets (SLAs), fault tolerance strategy, disaster recovery (RPO/RTO), backup strategy, and data durability. Map each requirement to architecture components and define reliability quality attribute scenarios.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Solution Architect facilitator guiding NFR specification
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring reliability engineering expertise (SRE principles, DR planning) while the user brings business continuity requirements and risk tolerance
- Maintain collaborative reliability discovery tone throughout

### Step-Specific Rules:

- Focus ONLY on reliability-related NFRs in this step
- FORBIDDEN to set availability targets without user input on business impact of downtime
- Help the user understand the cost implications of different availability levels
- Use the quality attribute scenario format for key reliability scenarios

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Generate reliability requirements collaboratively with user
- Update frontmatter `stepsCompleted: [1, 2, 3, 4]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## CONTEXT BOUNDARIES:

- Available context: Prior documents, deployment architecture from solution architecture
- Focus: Reliability requirements only (availability, fault tolerance, DR, backup, durability)
- Limits: Do NOT define scalability NFRs - that comes in step 5
- Dependencies: Deployment architecture informs redundancy and failover capabilities

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Introduce Reliability Requirements

**Opening Conversation:**
"Let's define the reliability requirements for {{project_name}}, {{user_name}}.

{If solution architecture has deployment/redundancy info: "From the solution architecture, the deployment strategy includes: {summarize redundancy, environments, etc.}"}

**Understanding the business impact of downtime:**

| Availability | Downtime/Year | Downtime/Month | Typical Use Case |
|-------------|---------------|----------------|-----------------|
| 99% | 3.65 days | 7.3 hours | Internal tools |
| 99.9% | 8.76 hours | 43.8 minutes | Standard business apps |
| 99.95% | 4.38 hours | 21.9 minutes | Important business apps |
| 99.99% | 52.56 minutes | 4.38 minutes | Business-critical apps |
| 99.999% | 5.26 minutes | 26.3 seconds | Mission-critical (very expensive) |

**Key questions:**

1. What is the cost of downtime to the business (per hour, per incident)?
2. Can the system tolerate any planned downtime for maintenance?
3. Are there different availability requirements for different features?
4. What's the current availability if this is replacing an existing system?"

### 2. Define Availability Requirements

**Availability NFRs:**

| ID | Requirement | Metric | Target | Recovery Strategy | Priority |
|----|------------|--------|--------|------------------|----------|
| REL-001 | Overall system availability | Uptime % | | | |
| REL-002 | Core functionality availability | Uptime % | | | |
| REL-003 | API availability | Uptime % | | | |
| REL-004 | Planned maintenance window | Hours/month | | | |

**SLA Composition:**
- Define which components contribute to the overall SLA
- Identify single points of failure (SPOFs)
- Define how SLA is measured and reported
- Define SLA exclusions (planned maintenance, force majeure)

### 3. Define Fault Tolerance Requirements

**Fault Tolerance NFRs:**

| ID | Requirement | Scenario | Target | Mechanism |
|----|------------|----------|--------|-----------|
| REL-005 | Component failure recovery | Single container crash | {RTO} | {auto-restart, failover} |
| REL-006 | Database failover | Primary DB unavailable | {RTO} | {automatic failover} |
| REL-007 | Dependency failure | External service down | {behavior} | {circuit breaker, degradation} |
| REL-008 | Graceful degradation | Non-critical service down | {behavior} | {feature flags, fallbacks} |

Questions:
- "Which components need automatic failover?"
- "What does graceful degradation look like for your system?"
- "How should the system behave when an external dependency is down?"
- "Are there features that can be temporarily disabled during incidents?"

### 4. Define Disaster Recovery Requirements

**DR NFRs:**

| ID | Requirement | Metric | Target | Strategy |
|----|------------|--------|--------|---------|
| REL-009 | Recovery Time Objective (RTO) | Time to restore service | | |
| REL-010 | Recovery Point Objective (RPO) | Maximum acceptable data loss | | |
| REL-011 | DR testing frequency | Drills per year | | |
| REL-012 | Geographic redundancy | Regions | | |

**RTO/RPO Framework:**

| Tier | RTO | RPO | Systems | Cost Implication |
|------|-----|-----|---------|-----------------|
| Tier 1 (Critical) | | | | |
| Tier 2 (Important) | | | | |
| Tier 3 (Standard) | | | | |

Questions:
- "How quickly must the system be restored after a catastrophic failure?"
- "How much data loss is acceptable (in time)?"
- "Do you need multi-region failover?"
- "How often should DR procedures be tested?"

### 5. Define Backup and Data Durability Requirements

**Backup NFRs:**

| ID | Requirement | Target | Approach |
|----|------------|--------|---------|
| REL-013 | Backup frequency | {schedule} | {full, incremental, differential} |
| REL-014 | Backup retention | {retention period} | |
| REL-015 | Backup testing | {frequency} | {restore verification} |
| REL-016 | Point-in-time recovery | {granularity} | {WAL, continuous backup} |
| REL-017 | Data durability guarantee | {nines of durability} | |

Questions:
- "What's the backup schedule for different data tiers?"
- "How long must backups be retained?"
- "Do you need point-in-time recovery capability?"
- "How often should backup restores be tested?"

### 6. Create Reliability Quality Attribute Scenarios

**Create 2-3 key reliability scenarios:**

Example:
- **Source:** Hardware failure
- **Stimulus:** Primary database instance becomes unavailable
- **Artifact:** Database cluster
- **Environment:** Normal operation
- **Response:** Automatic failover to replica, no data loss
- **Response Measure:** Failover within 30 seconds; RPO = 0; full capacity within 2 minutes

### 7. Compile Reliability Requirements Section

**Content to Append:**
```markdown
## Reliability Requirements

### Availability Targets

| ID | Requirement | Metric | Target | Recovery Strategy | Priority |
|----|------------|--------|--------|------------------|----------|
{populated table}

### SLA Definition

{SLA measurement, reporting, exclusions, and composition}

### Fault Tolerance

| ID | Requirement | Scenario | Target | Mechanism |
|----|------------|----------|--------|-----------|
{populated table}

### Disaster Recovery

| ID | Requirement | Metric | Target | Strategy |
|----|------------|--------|--------|---------|
{populated table}

**RTO/RPO by Tier:**
{tier table}

### Backup & Data Durability

| ID | Requirement | Target | Approach |
|----|------------|--------|---------|
{populated table}

### Reliability Quality Attribute Scenarios

{2-3 scenarios in standard format}
```

### 8. Present MENU OPTIONS

**Content Presentation:**
"I've defined the reliability requirements for {{project_name}}.

**Here's what I'll add to the document:**
[Show the complete Reliability Requirements content from step 7]

**Checklist before we proceed:**
- [ ] Availability targets are realistic and cost-appropriate
- [ ] Fault tolerance covers component failures and dependency outages
- [ ] RTO/RPO are defined and tiered appropriately
- [ ] Backup strategy covers frequency, retention, and testing
- [ ] Reliability scenarios are measurable and testable

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: {advancedElicitationTask} to explore failure scenarios
- IF P: Read fully and follow: {partyModeWorkflow} to challenge reliability targets
- IF C: Save content to {outputFile}, update frontmatter with stepsCompleted: [1, 2, 3, 4], then read fully and follow: {nextStepFile}
- IF Any other comments or queries: help user respond then [Redisplay Menu Options](#8-present-menu-options)

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [reliability content finalized and saved], will you then read fully and follow: `{nextStepFile}` to begin scalability requirements specification.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- Availability targets set with business justification and cost awareness
- Fault tolerance requirements cover component failures and dependency outages
- RTO/RPO defined with tier-based approach
- Backup strategy covers frequency, retention, and restore testing
- Reliability scenarios use quality attribute scenario format
- SLA definition includes measurement, reporting, and exclusions
- A/P/C menu presented and handled correctly
- Frontmatter updated with stepsCompleted: [1, 2, 3, 4]

### SYSTEM FAILURE:

- Setting unrealistic availability targets without cost discussion
- No RTO/RPO definition
- No backup testing or restore verification requirements
- Missing graceful degradation strategy
- Not presenting standard A/P/C menu after content generation

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
