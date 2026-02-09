---
name: 'step-05-reliability-scenarios'
description: 'Define reliability quality attribute scenarios covering availability, fault tolerance, recoverability, and data integrity'

# File References
nextStepFile: './step-06-scalability-scenarios.md'
outputFile: '{architecture_artifacts}/nfr-spec.md'

# Data References
qualityAttributeScenarios: '../data/quality-attribute-scenarios.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 5: Reliability Quality Attribute Scenarios

## STEP GOAL:

Define measurable reliability quality attribute scenarios using the SEI format. Cover availability targets with SLA definitions, fault tolerance patterns for component failures, recoverability with RTO/RPO objectives, and data integrity guarantees. Each scenario must map to specific architecture components and define concrete measurement methods.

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
- You bring reliability engineering expertise (SRE principles, chaos engineering, disaster recovery planning) while the user brings business criticality context, cost constraints, and operational maturity knowledge
- Maintain collaborative reliability discovery tone throughout

### Step-Specific Rules:

- Focus ONLY on reliability-related quality attribute scenarios
- FORBIDDEN to set availability targets without understanding business impact of downtime from user
- Every scenario MUST use the SEI quality attribute scenario format
- Availability targets MUST be expressed as measurable SLA with clear calculation method
- Distinguish between planned and unplanned downtime
- RTO and RPO must be defined for each critical system component

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Generate reliability scenarios collaboratively with user
- Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## CONTEXT BOUNDARIES:

- Available context: Quality attribute priorities, performance and security scenarios from previous steps
- Focus: Reliability scenarios only (availability, fault tolerance, recoverability, data integrity)
- Limits: Do NOT define scalability scenarios - that comes in step 6
- Dependencies: Solution architecture deployment view informs redundancy and failover patterns

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Establish Reliability Context

**Reliability Context Discovery:**
"Let's define the reliability requirements for {{project_name}}, {{user_name}}.

{If reliability concerns were identified from prior documents: "From your requirements and architecture, I found these reliability-related items: {list them}"}

**Understanding the availability nines:**

| Target | Annual Downtime | Monthly Downtime | Daily Downtime | Typical Use Case |
|--------|----------------|------------------|----------------|-----------------|
| 99.0% | 3.65 days | 7.31 hours | 14.4 min | Internal tools |
| 99.9% | 8.76 hours | 43.8 min | 1.44 min | Business applications |
| 99.95% | 4.38 hours | 21.9 min | 43.2 sec | Important customer-facing |
| 99.99% | 52.6 min | 4.38 min | 8.64 sec | Critical services |
| 99.999% | 5.26 min | 26.3 sec | 0.864 sec | Life-critical / financial |

**Critical Context Questions:**

1. **Business Impact of Downtime:**
   - What is the financial cost of 1 hour of downtime? 1 day?
   - Which user operations are most impacted by downtime?
   - Are there downstream systems that depend on this system's availability?
   - Are there time periods where downtime is more costly (business hours, month-end)?

2. **Current Operational Maturity:**
   - Is there an existing operations team? On-call rotation?
   - What monitoring and alerting infrastructure exists?
   - What is the current incident response process?
   - Are there existing SLAs with customers or partners?"

### 2. Define Availability Scenarios

**Availability Quality Attribute Scenarios:**

```markdown
### REL-SCN-{NNN}: {Component} Availability Target

| Element | Value |
|---------|-------|
| **Source** | {End users, upstream systems, scheduled operations} |
| **Stimulus** | {Service request during operating window} |
| **Artifact** | {Container or service from solution architecture} |
| **Environment** | {Normal operation, including expected maintenance} |
| **Response** | System processes the request successfully |
| **Response Measure** | {Availability target}% uptime measured over {rolling 30 days / calendar month / quarter} |

**SLA Calculation Method:** {Include/exclude planned maintenance? Error budget approach?}
**Measurement Method:** {Synthetic monitoring, health checks, user-facing error rate}
**Maintenance Windows:** {Scheduled downtime windows, if any}
**Error Budget:** {Monthly error budget in minutes based on target}
```

**Availability Decomposition:**
If the system has multiple components with different criticality levels:

| Component | Availability Target | Error Budget (monthly) | Business Justification |
|-----------|--------------------|-----------------------|----------------------|
| {critical path component} | 99.9% | 43.8 min | {justification} |
| {supporting component} | 99.5% | 3.65 hours | {justification} |
| {batch processing} | 99.0% | 7.31 hours | {justification} |

**Discovery Questions:**
- "What availability target is appropriate for this system? Let me explain the implications of each level."
- "Should we have different availability targets for different components?"
- "Are planned maintenance windows acceptable? When?"
- "Do you want to use an error budget approach for managing availability?"

### 3. Define Fault Tolerance Scenarios

**Fault Tolerance Quality Attribute Scenarios:**

```markdown
### REL-SCN-{NNN}: {Failure Type} Fault Tolerance

| Element | Value |
|---------|-------|
| **Source** | {Infrastructure failure, software bug, dependency failure, network partition} |
| **Stimulus** | {Specific failure scenario - single instance crash, database failover, network partition, dependency timeout} |
| **Artifact** | {Affected container or infrastructure component} |
| **Environment** | {Normal operation when failure occurs} |
| **Response** | {System detects failure and continues operating with graceful degradation} |
| **Response Measure** | {Detection time < {X}s, failover time < {Y}s, zero data loss during failover, degraded mode serves {Z}% of requests} |

**Degradation Strategy:** {What functionality is preserved vs sacrificed during degraded operation}
**Detection Mechanism:** {Health checks, heartbeats, circuit breakers}
```

**Fault Scenarios to Explore:**

| Failure Type | Scenario | Expected Behavior | Recovery |
|-------------|----------|-------------------|----------|
| Single instance failure | Container crashes | Auto-restart, traffic rerouted | Automatic |
| Database failover | Primary DB unavailable | Promote replica, reconnect | Semi-automatic |
| External dependency down | Third-party API unavailable | Circuit breaker, cached/default response | Automatic |
| Network partition | Zone connectivity lost | Traffic shifted to healthy zone | Automatic |
| Cascading failure | Downstream overload | Circuit breaker, bulkhead isolation | Automatic |
| Data corruption | Invalid data detected | Quarantine, alert, manual review | Manual |

**Discovery Questions:**
- "What's the most likely failure scenario for this system?"
- "Can the system operate in a degraded mode? What features would be unavailable?"
- "How quickly must failures be detected?"
- "What level of automation is expected for failure recovery?"

### 4. Define Recoverability Scenarios

**Recovery Quality Attribute Scenarios:**

```markdown
### REL-SCN-{NNN}: {Recovery Scenario Name}

| Element | Value |
|---------|-------|
| **Source** | {Catastrophic failure, data center loss, ransomware, human error} |
| **Stimulus** | {Major system failure requiring recovery from backup/DR} |
| **Artifact** | {System-wide or specific component} |
| **Environment** | {Disaster scenario} |
| **Response** | System is recovered to operational state from backup or DR site |
| **Response Measure** | RTO: {X hours}, RPO: {Y minutes/hours}, Recovery verification within {Z minutes} |

**Recovery Strategy:** {Active-passive, active-active, cold standby, backup restore}
**Recovery Procedure:** {Automated / semi-automated / manual}
**Recovery Testing:** {Frequency of DR testing}
```

**RTO/RPO Matrix:**

| Component | Data Type | RPO (Max Data Loss) | RTO (Max Downtime) | Backup Strategy | DR Strategy |
|-----------|-----------|---------------------|--------------------|--------------------|-------------|
| {component} | {transactional / config / analytics} | {0 min / 15 min / 1 hour / 24 hours} | {0 min / 1 hour / 4 hours / 24 hours} | {continuous / hourly / daily} | {active-active / active-passive / cold} |

**Discovery Questions:**
- "How much data can you afford to lose in a worst-case scenario? (RPO)"
- "How long can the system be completely unavailable in a disaster? (RTO)"
- "Is a disaster recovery site required? Same region or different region?"
- "How often should disaster recovery procedures be tested?"

### 5. Define Data Integrity Scenarios

**Data Integrity Quality Attribute Scenarios:**

```markdown
### REL-SCN-{NNN}: {Data Integrity Scenario Name}

| Element | Value |
|---------|-------|
| **Source** | {Concurrent users, system processes, hardware failure} |
| **Stimulus** | {Concurrent writes, transaction failure mid-process, storage corruption} |
| **Artifact** | {Database, message queue, file storage} |
| **Environment** | {High concurrency / Hardware failure / Network issue} |
| **Response** | System maintains data consistency and detects/corrects integrity issues |
| **Response Measure** | {Zero orphaned records, transaction consistency 100%, corruption detection within {X} minutes} |

**Consistency Model:** {Strong consistency / Eventual consistency / Causal consistency}
**Integrity Checks:** {Checksums, referential integrity, reconciliation jobs}
```

**Data Integrity Areas:**
- Transaction consistency across distributed components
- Eventual consistency convergence time for async operations
- Backup integrity verification (regularly verified restores)
- Data reconciliation between systems
- Orphan record prevention and detection

### 6. Compile Reliability Scenarios Section

**Content to Append:**
```markdown
## Reliability Requirements

### Availability Targets

| Component | Availability Target | Error Budget (monthly) | SLA Calculation | Measurement |
|-----------|--------------------|-----------------------|----------------|-------------|
{populated availability table}

### Reliability Quality Attribute Scenarios

{Each scenario in SEI format organized by category: Availability, Fault Tolerance, Recoverability, Data Integrity}

### Fault Tolerance Matrix

| Failure Type | Detection Time | Failover Time | Data Loss | Degradation Mode |
|-------------|---------------|---------------|-----------|-----------------|
{populated fault tolerance matrix}

### Recovery Objectives (RTO/RPO)

| Component | RPO | RTO | Backup Strategy | DR Strategy | Test Frequency |
|-----------|-----|-----|-----------------|-------------|----------------|
{populated RTO/RPO matrix}
```

### 7. Present MENU OPTIONS

**Content Presentation:**
"I've defined the reliability quality attribute scenarios for {{project_name}}.

**Scenarios defined:** {count}
**Categories covered:** Availability, Fault Tolerance, Recoverability, Data Integrity
**Overall availability target:** {target}
**Recovery objectives:** RPO: {value}, RTO: {value}

**Here's what I'll add to the document:**
[Show the complete Reliability Scenarios content from step 6]

**Checklist before we proceed:**
- [ ] Availability targets are set with error budgets and measurement methods
- [ ] Fault tolerance scenarios cover likely failure modes with degradation strategies
- [ ] RTO/RPO defined for each critical component with recovery strategies
- [ ] Data integrity scenarios cover consistency models and integrity checks
- [ ] Every scenario has specific, measurable response measures
- [ ] Scenarios are mapped to architecture components from solution architecture

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: {advancedElicitationTask} to explore failure mode edge cases and chaos engineering scenarios
- IF P: Read fully and follow: {partyModeWorkflow} to challenge availability targets and recovery assumptions
- IF C: Save content to {outputFile}, update frontmatter with stepsCompleted: [1, 2, 3, 4, 5], then read fully and follow: {nextStepFile}
- IF Any other comments or queries: help user respond then [Redisplay Menu Options](#7-present-menu-options)

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [reliability scenario content finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to begin scalability scenario definition.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- Availability targets established with business impact justification and error budgets
- SLA calculation method defined (include/exclude maintenance, measurement period)
- Fault tolerance scenarios cover likely failure modes with detection and failover times
- Graceful degradation strategies defined for each failure type
- RTO and RPO defined for each critical component with recovery strategies
- Data integrity scenarios cover consistency models and integrity verification
- Every scenario uses SEI format with measurable response measures
- A/P/C menu presented and handled correctly
- Frontmatter updated with stepsCompleted: [1, 2, 3, 4, 5]

### SYSTEM FAILURE:

- Setting availability targets without understanding business impact of downtime
- Availability targets without SLA calculation method or error budget
- Missing fault tolerance scenarios for likely failure modes
- No RTO/RPO defined for critical components
- Reliability scenarios that are not measurable
- No data integrity scenarios for distributed data
- Not presenting standard A/P/C menu after content generation

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
