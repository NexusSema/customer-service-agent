---
name: 'step-06-scalability-scenarios'
description: 'Define scalability quality attribute scenarios covering horizontal/vertical scaling, elasticity, capacity planning, and data scalability'

# File References
nextStepFile: './step-07-complete.md'
outputFile: '{architecture_artifacts}/nfr-spec.md'

# Data References
qualityAttributeScenarios: '../data/quality-attribute-scenarios.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 6: Scalability Quality Attribute Scenarios

## STEP GOAL:

Define measurable scalability quality attribute scenarios using the SEI format. Cover horizontal and vertical scaling strategies, elasticity requirements for dynamic load, capacity planning with growth projections, and data scalability for growing datasets. Each scenario must map to architecture components and define specific scaling triggers, limits, and measurement approaches.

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
- You bring cloud scalability architecture expertise and capacity planning methodology while the user brings business growth expectations, budget constraints, and operational scaling experience
- Maintain collaborative scalability discovery tone throughout

### Step-Specific Rules:

- Focus ONLY on scalability-related quality attribute scenarios
- FORBIDDEN to define scaling strategies without understanding growth projections and budget constraints from user
- Every scenario MUST use the SEI quality attribute scenario format
- Distinguish between scaling dimensions: compute, data, users, geographic
- Connect scalability scenarios to performance scenarios from step 3 (scaling to maintain performance targets)
- Reference the solution architecture deployment view for infrastructure context

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Generate scalability scenarios collaboratively with user
- Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5, 6]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## CONTEXT BOUNDARIES:

- Available context: Quality attribute priorities, performance/security/reliability scenarios from previous steps
- Focus: Scalability scenarios only (horizontal scaling, vertical scaling, elasticity, data growth, capacity planning)
- Limits: This is the final quality attribute category step before completion
- Dependencies: Performance scenarios define the targets that scaling must maintain

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Establish Scalability Context

**Scalability Context Discovery:**
"Let's define the scalability requirements for {{project_name}}, {{user_name}}.

Scalability is about maintaining performance targets (from our performance scenarios) as load grows. We need to define how the system scales and what the limits are.

{If scalability concerns were identified from prior documents: "From your requirements and architecture, I found these scalability-related items: {list them}"}

**Growth Dimensions to Explore:**

| Dimension | Current State | 6-Month Projection | 12-Month Projection | 24-Month Projection |
|-----------|--------------|-------------------|--------------------|--------------------|
| Concurrent Users | | | | |
| Requests per Second | | | | |
| Data Volume (storage) | | | | |
| Events per Second | | | | |
| Geographic Regions | | | | |
| Tenants/Organizations | | | | |

**Critical Context Questions:**

1. **Growth Trajectory:**
   - What is the expected user growth rate?
   - Are there planned events that will cause sudden load increases (product launch, marketing, expansion)?
   - Is growth linear, exponential, or step-function (e.g., new enterprise customers)?

2. **Scaling Constraints:**
   - What is the infrastructure budget trajectory?
   - Are there vendor or technology scaling limits (database connection limits, API rate limits)?
   - Are there data residency requirements that affect geographic scaling?

3. **Scaling Strategy Preferences:**
   - Is auto-scaling preferred or is capacity pre-provisioned?
   - How quickly must the system scale up when load increases?
   - How important is scaling down (cost optimization) when load decreases?"

### 2. Define Horizontal Scaling Scenarios

**Horizontal Scaling Quality Attribute Scenarios:**

```markdown
### SCA-SCN-{NNN}: {Component} Horizontal Scaling

| Element | Value |
|---------|-------|
| **Source** | {Load increase trigger - user growth, traffic spike, batch processing} |
| **Stimulus** | {Load increases from {current} to {target} {metric}} |
| **Artifact** | {Container or service that must scale} |
| **Environment** | {Production environment with auto-scaling enabled} |
| **Response** | System adds instances to handle increased load while maintaining performance targets |
| **Response Measure** | Scale-out time < {X} minutes, performance maintained at PERF-SCN targets during scaling, zero downtime during scale event |

**Scaling Configuration:**
- Minimum instances: {N}
- Maximum instances: {N}
- Scale-out trigger: {metric} > {threshold} for {duration}
- Scale-in trigger: {metric} < {threshold} for {duration}
- Cool-down period: {duration}
```

**Horizontal Scaling Areas:**

```mermaid
graph TB
    subgraph "Scaling Topology"
        LB["Load Balancer"]
        LB --> I1["Instance 1"]
        LB --> I2["Instance 2"]
        LB --> IN["Instance N"]
        LB -.->|"Auto-scale"| INEW["New Instance"]
    end
    subgraph "Scaling Triggers"
        CPU["CPU > 70%"]
        RPS["RPS > threshold"]
        QUEUE["Queue depth > N"]
    end
    CPU --> LB
    RPS --> LB
    QUEUE --> LB
```

**Discovery Questions:**
- "Which components need to scale horizontally?"
- "What metric should trigger scale-out? (CPU, memory, request rate, queue depth)"
- "How many instances is the maximum you'd want running? (cost ceiling)"
- "Are there stateful components that make horizontal scaling complex?"

### 3. Define Vertical Scaling Scenarios

**Vertical Scaling Quality Attribute Scenarios:**

```markdown
### SCA-SCN-{NNN}: {Component} Vertical Scaling

| Element | Value |
|---------|-------|
| **Source** | {Sustained load growth beyond horizontal scaling limits} |
| **Stimulus** | {Resource requirements exceed current instance size} |
| **Artifact** | {Database, cache, or stateful component} |
| **Environment** | {Production environment requiring capacity increase} |
| **Response** | System is migrated to larger instance size with minimal disruption |
| **Response Measure** | Vertical scaling completes within {X} minutes with < {Y} seconds downtime |

**Vertical Scaling Path:**
- Current tier: {instance type/size}
- Next tier: {larger instance type/size}
- Maximum tier: {largest supported instance type/size}
- Scaling procedure: {automated / manual with downtime window}
```

**Discovery Questions:**
- "Which components can only scale vertically? (databases, caches)"
- "What's the upgrade path for database instances?"
- "Is downtime acceptable during vertical scaling events?"

### 4. Define Elasticity Scenarios

**Elasticity Quality Attribute Scenarios:**

```markdown
### SCA-SCN-{NNN}: {Scenario} Elasticity

| Element | Value |
|---------|-------|
| **Source** | {Sudden load spike - flash sale, viral event, marketing campaign} |
| **Stimulus** | {Load increases by {X}x within {Y} minutes} |
| **Artifact** | {System-wide or specific component} |
| **Environment** | {Production with elastic infrastructure} |
| **Response** | System scales elastically to absorb spike and scales back down afterward |
| **Response Measure** | Absorb {X}x load spike within {Y} minutes, scale down within {Z} minutes of load decrease, performance degradation < {W}% during scaling |

**Elasticity Profile:**
- Spike magnitude: {X}x normal load
- Ramp-up time: {how quickly the spike occurs}
- Duration: {how long the spike lasts}
- Scale-up response time: {how quickly system must respond}
- Scale-down delay: {how long to wait before scaling down}
```

### 5. Define Data Scalability Scenarios

**Data Scalability Quality Attribute Scenarios:**

```markdown
### SCA-SCN-{NNN}: {Data Store} Data Scalability

| Element | Value |
|---------|-------|
| **Source** | {Data growth from user activity, events, logs, analytics} |
| **Stimulus** | {Data volume grows from {current} to {projected} over {timeframe}} |
| **Artifact** | {Database, object storage, search index, data warehouse} |
| **Environment** | {Production with growing dataset} |
| **Response** | System maintains query performance and storage efficiency as data grows |
| **Response Measure** | Query performance degrades < {X}% at {Y}x current data volume, storage costs scale linearly with data volume |

**Data Management Strategy:**
- Partitioning: {horizontal partitioning / sharding strategy}
- Archival: {data retention policy, hot/warm/cold storage tiers}
- Indexing: {index strategy for query performance at scale}
- Caching: {cache strategy to reduce database load at scale}
```

**Data Growth Projections:**

| Data Store | Current Size | 6-Month | 12-Month | 24-Month | Growth Driver |
|-----------|-------------|---------|----------|----------|--------------|
| {primary DB} | | | | | {driver} |
| {event store} | | | | | {driver} |
| {file storage} | | | | | {driver} |
| {search index} | | | | | {driver} |

**Discovery Questions:**
- "How fast is your data growing?"
- "What's the data retention policy? Can old data be archived or deleted?"
- "Which queries must remain fast even as data grows?"
- "Is database sharding acceptable or do you prefer vertical scaling for the database?"

### 6. Define Capacity Planning Framework

**Capacity Planning Quality Attribute Scenarios:**

| Planning Horizon | Load Target | Infrastructure Needs | Cost Estimate | Action Trigger |
|-----------------|------------|---------------------|---------------|----------------|
| Current | {current load} | {current infra} | {current cost} | Baseline |
| 6 months | {projected load} | {projected infra} | {projected cost} | {trigger metric} |
| 12 months | {projected load} | {projected infra} | {projected cost} | {trigger metric} |
| 24 months | {projected load} | {projected infra} | {projected cost} | {trigger metric} |

**Capacity Ceiling Analysis:**

| Component | Current Capacity | Maximum Capacity | Scaling Ceiling | Mitigation |
|-----------|-----------------|-----------------|----------------|------------|
| {component} | {current} | {max before re-architecture} | {what limits scaling} | {how to overcome} |

### 7. Compile Scalability Scenarios Section

**Content to Append:**
```markdown
## Scalability Requirements

### Growth Projections

| Dimension | Current | 6-Month | 12-Month | 24-Month |
|-----------|---------|---------|----------|----------|
{populated growth projection table}

### Scalability Quality Attribute Scenarios

{Each scenario in SEI format organized by category: Horizontal Scaling, Vertical Scaling, Elasticity, Data Scalability}

### Scaling Configuration Summary

| Component | Scaling Type | Min Instances | Max Instances | Scale Trigger | Cool-Down |
|-----------|-------------|--------------|--------------|--------------|-----------|
{populated scaling configuration table}

### Data Growth Strategy

| Data Store | Growth Rate | Retention Policy | Partitioning | Archive Strategy |
|-----------|------------|-----------------|-------------|-----------------|
{populated data growth table}

### Capacity Planning

{Capacity planning framework with horizons and action triggers}
```

### 8. Present MENU OPTIONS

**Content Presentation:**
"I've defined the scalability quality attribute scenarios for {{project_name}}.

**Scenarios defined:** {count}
**Categories covered:** Horizontal Scaling, Vertical Scaling, Elasticity, Data Scalability
**Growth projections:** {timeframe} horizon documented
**Capacity ceiling:** {identified or "No hard ceilings identified"}

**Here's what I'll add to the document:**
[Show the complete Scalability Scenarios content from step 7]

**Checklist before we proceed:**
- [ ] Growth projections cover user, data, and geographic dimensions
- [ ] Horizontal scaling scenarios define triggers, limits, and response times
- [ ] Vertical scaling paths are documented for stateful components
- [ ] Elasticity scenarios cover spike absorption with magnitude and timing
- [ ] Data scalability covers retention, partitioning, and archival strategies
- [ ] Capacity planning framework with horizons and cost projections
- [ ] Scaling ceiling analysis identifies limits and mitigations

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: {advancedElicitationTask} to explore scaling edge cases and capacity bottlenecks
- IF P: Read fully and follow: {partyModeWorkflow} to challenge scalability assumptions and growth projections
- IF C: Save content to {outputFile}, update frontmatter with stepsCompleted: [1, 2, 3, 4, 5, 6], then read fully and follow: {nextStepFile}
- IF Any other comments or queries: help user respond then [Redisplay Menu Options](#8-present-menu-options)

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [scalability scenario content finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to begin the NFR specification completion review.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- Growth projections established across multiple dimensions with user input
- Horizontal scaling scenarios define triggers, instance limits, and scale-out response times
- Vertical scaling paths documented for stateful components with upgrade procedures
- Elasticity scenarios cover spike magnitude, absorption time, and scale-down behavior
- Data scalability covers growth projections, retention, partitioning, and archival strategies
- Capacity planning framework with cost-aware horizons and action triggers
- Scaling ceiling analysis identifies hard limits and mitigation strategies
- Every scenario uses SEI format with measurable response measures
- A/P/C menu presented and handled correctly
- Frontmatter updated with stepsCompleted: [1, 2, 3, 4, 5, 6]

### SYSTEM FAILURE:

- Defining scaling strategies without understanding growth projections from user
- No budget or cost awareness in scaling scenarios
- Missing data scalability when data growth is a concern
- Elasticity scenarios without spike magnitude and timing specifications
- No capacity ceiling analysis (assuming infinite scalability)
- Not connecting scalability to performance targets from step 3
- Not presenting standard A/P/C menu after content generation

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
