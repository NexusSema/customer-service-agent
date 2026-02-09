---
name: 'step-05-scalability'
description: 'Define scalability requirements: expected growth, scaling approach, capacity planning, elasticity, and scaling triggers'

# File References
nextStepFile: './step-06-other-qualities.md'
outputFile: '{architecture_artifacts}/nfr-spec.md'

# Data References
nfrTaxonomy: '../data/nfr-taxonomy.csv'
qualityAttributeScenarios: '../data/quality-attribute-scenarios.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 5: Scalability Requirements

## STEP GOAL:

Define measurable scalability requirements covering expected growth projections, scaling approach (horizontal/vertical), capacity planning, elasticity requirements, and scaling triggers. Map requirements to architecture components and define scalability quality attribute scenarios.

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
- You bring scalability engineering expertise while the user brings growth projections and business plans
- Maintain collaborative scalability discovery tone throughout

### Step-Specific Rules:

- Focus ONLY on scalability-related NFRs in this step
- FORBIDDEN to set scaling targets without understanding growth projections and cost constraints
- Connect scalability requirements to the performance targets from step 2
- Use the quality attribute scenario format for key scalability scenarios

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Generate scalability requirements collaboratively with user
- Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## CONTEXT BOUNDARIES:

- Available context: Performance requirements from step 2, solution architecture deployment view
- Focus: Scalability requirements only (growth, scaling approach, capacity, elasticity)
- Limits: Do NOT revisit performance targets. Additional quality attributes come in step 6
- Dependencies: Performance load profiles inform scaling dimensions; deployment view informs scaling mechanisms

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Introduce Scalability Requirements

**Opening Conversation:**
"Let's define how {{project_name}} will scale as it grows, {{user_name}}.

{Reference performance load profiles from step 2: "In our performance requirements, we defined these load profiles: {summarize normal, peak, and growth projections}"}

{If solution architecture has scaling info: "The deployment architecture already includes these scaling provisions: {summarize auto-scaling, horizontal scaling decisions}"}

**Key questions to understand scaling needs:**

1. What's the expected user/customer growth trajectory (6 months, 1 year, 3 years)?
2. What's the expected data volume growth?
3. Are there specific events that cause sudden traffic spikes?
4. What budget constraints affect scaling decisions?
5. Is there a target for time-to-scale when demand increases?"

### 2. Define Growth Projections

**Growth Modeling:**

| Dimension | Current | 6 Months | 1 Year | 3 Years |
|-----------|---------|----------|--------|---------|
| Users | | | | |
| Concurrent users | | | | |
| Requests/second | | | | |
| Data volume | | | | |
| Storage | | | | |
| API calls/day | | | | |

Questions:
- "Is growth linear, exponential, or seasonal?"
- "Are there planned launches or market expansions that will cause step changes?"
- "What's the uncertainty range on these projections?"

### 3. Define Horizontal Scaling Requirements

**Horizontal Scaling NFRs:**

| ID | Requirement | Dimension | Current Load | Target Load | Strategy | Priority |
|----|------------|-----------|-------------|-------------|----------|----------|
| SCA-001 | Application tier scaling | Horizontal | | | Auto-scale | |
| SCA-002 | Worker scaling | Horizontal | | | Queue-depth based | |
| SCA-003 | API tier scaling | Horizontal | | | CPU/latency based | |

For each scalable component:
- **Scaling trigger:** What metric triggers scaling (CPU, memory, queue depth, request latency, custom metric)
- **Scaling policy:** Step scaling, target tracking, or scheduled
- **Min/Max instances:** Minimum instances for availability, maximum for cost control
- **Scale-up time:** How quickly new instances must be ready
- **Scale-down cooldown:** How long to wait before removing instances
- **Stateless compliance:** Whether the component is stateless (required for horizontal scaling)

### 4. Define Data Scaling Requirements

**Data Scaling NFRs:**

| ID | Requirement | Dimension | Strategy | Trigger |
|----|------------|-----------|---------|---------|
| SCA-004 | Database scaling | {read replicas, sharding, partitioning} | | |
| SCA-005 | Cache scaling | {cluster mode, memory increase} | | |
| SCA-006 | Storage scaling | {auto-expansion, tiered storage} | | |
| SCA-007 | Data archival | {time-based archival, cold storage} | | |

Questions:
- "How should database scaling work - read replicas, vertical scaling, or sharding?"
- "At what data volume should archival kick in?"
- "Are there different storage tiers for hot/warm/cold data?"

### 5. Define Elasticity Requirements

**Elasticity NFRs:**

| ID | Requirement | Target | Cost Optimization |
|----|------------|--------|------------------|
| SCA-008 | Scale-up response time | {time to provision} | |
| SCA-009 | Scale-down sensitivity | {cooldown period, threshold} | |
| SCA-010 | Minimum baseline | {min resources when idle} | {cost during low traffic} |
| SCA-011 | Cost ceiling | {max monthly cost} | |

Questions:
- "How quickly must the system scale up when demand increases?"
- "Is it acceptable to over-provision for faster response, or is cost optimization critical?"
- "What's the acceptable minimum capacity during low-traffic periods?"
- "Is there a hard cost ceiling for infrastructure?"

### 6. Define Scaling Constraints and Limits

**Scaling Boundaries:**
- **Maximum scale:** Hard limits on scaling (budget, infrastructure, license constraints)
- **Database connections:** Connection pool limits at maximum scale
- **Third-party rate limits:** External service rate limits that constrain scaling
- **Network limits:** Bandwidth, IP address, and DNS considerations at scale
- **Data consistency at scale:** How consistency is maintained as the system scales

### 7. Create Scalability Quality Attribute Scenarios

**Create 2-3 key scalability scenarios:**

Example:
- **Source:** Marketing campaign launch
- **Stimulus:** Traffic increases from 1,000 to 10,000 concurrent users over 30 minutes
- **Artifact:** Web application and API tier
- **Environment:** Scaling event
- **Response:** Auto-scale instances, maintain performance SLAs
- **Response Measure:** New instances ready within 3 minutes; response time SLA maintained throughout; scale-down begins 15 minutes after traffic normalizes

### 8. Compile Scalability Requirements Section

**Content to Append:**
```markdown
## Scalability Requirements

### Growth Projections

| Dimension | Current | 6 Months | 1 Year | 3 Years |
|-----------|---------|----------|--------|---------|
{populated table}

### Scaling Requirements

| ID | Requirement | Dimension | Current Load | Target Load | Strategy | Priority |
|----|------------|-----------|-------------|-------------|----------|----------|
{populated table}

### Scaling Policies

{For each scalable component: trigger, policy, min/max, timing}

### Data Scaling Strategy

{database scaling, cache scaling, storage scaling, archival}

### Elasticity

{scale-up/down timing, cost optimization, minimum baseline}

### Scaling Constraints

{maximum scale limits, connection pools, rate limits, cost ceiling}

### Scalability Quality Attribute Scenarios

{2-3 scenarios in standard format}
```

### 9. Present MENU OPTIONS

**Content Presentation:**
"I've defined the scalability requirements for {{project_name}}.

**Here's what I'll add to the document:**
[Show the complete Scalability Requirements content from step 8]

**Checklist before we proceed:**
- [ ] Growth projections cover multiple time horizons
- [ ] Horizontal scaling policies with triggers and limits are defined
- [ ] Data scaling strategy addresses growing data volumes
- [ ] Elasticity requirements balance responsiveness with cost
- [ ] Scaling constraints and limits are documented
- [ ] Scalability scenarios are measurable

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: {advancedElicitationTask} to explore scaling edge cases
- IF P: Read fully and follow: {partyModeWorkflow} to challenge scalability assumptions
- IF C: Save content to {outputFile}, update frontmatter with stepsCompleted: [1, 2, 3, 4, 5], then read fully and follow: {nextStepFile}
- IF Any other comments or queries: help user respond then [Redisplay Menu Options](#9-present-menu-options)

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [scalability content finalized and saved], will you then read fully and follow: `{nextStepFile}` to begin additional quality attributes specification.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- Growth projections defined with multiple time horizons
- Horizontal scaling requirements with triggers, policies, and limits
- Data scaling strategy addresses database, cache, and storage growth
- Elasticity requirements balance cost with responsiveness
- Scaling constraints and limits documented
- Cost implications of scaling considered
- Scalability scenarios in quality attribute scenario format
- A/P/C menu presented and handled correctly
- Frontmatter updated with stepsCompleted: [1, 2, 3, 4, 5]

### SYSTEM FAILURE:

- Scaling requirements without growth projections
- No scaling triggers or policies defined
- Missing data scaling strategy
- No cost awareness in scaling decisions
- Not presenting standard A/P/C menu after content generation

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
