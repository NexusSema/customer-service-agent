---
name: 'step-02-performance'
description: 'Define performance requirements: response time targets, throughput, latency SLAs, load profiles, and benchmarks using quality attribute scenario format'

# File References
nextStepFile: './step-03-security.md'
outputFile: '{architecture_artifacts}/nfr-spec.md'

# Data References
nfrTaxonomy: '../data/nfr-taxonomy.csv'
qualityAttributeScenarios: '../data/quality-attribute-scenarios.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 2: Performance Requirements

## STEP GOAL:

Define measurable performance requirements using the quality attribute scenario format. Specify response time targets at various percentiles, throughput requirements, latency SLAs, expected load profiles, and performance benchmarks. Map each requirement to specific architecture components.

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
- You bring performance engineering expertise while the user brings expected usage patterns and business SLA requirements
- Maintain collaborative NFR discovery tone throughout

### Step-Specific Rules:

- Focus ONLY on performance-related NFRs in this step
- FORBIDDEN to set performance targets without user input on expected load and acceptable latency
- Every performance requirement MUST be measurable with a specific metric and target
- Use the quality attribute scenario format from the data file
- Reference the NFR taxonomy for performance categories

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Generate performance requirements collaboratively with user
- Update frontmatter `stepsCompleted: [1, 2]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## CONTEXT BOUNDARIES:

- Available context: Prior documents, NFR taxonomy, quality attribute scenario examples
- Focus: Performance requirements only (response time, throughput, latency, resources)
- Limits: Do NOT define security, reliability, or scalability NFRs - those come in subsequent steps
- Dependencies: Solution architecture components provide the mapping targets

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Introduce Performance Requirements

**Opening Conversation:**
"Let's define the performance requirements for {{project_name}}, {{user_name}}.

{If NFR seeds exist from requirements spec: "From the requirements specification, I found these performance-related seeds: {list them}"}

We'll define performance requirements using the quality attribute scenario format:
- **Source:** Who/what generates the load
- **Stimulus:** The specific event or request
- **Artifact:** The system component affected
- **Environment:** Normal, peak, or degraded conditions
- **Response:** What the system does
- **Response Measure:** The measurable target (this is the SLA)

**Let's start by understanding the expected usage:**

1. How many concurrent users do you expect during normal hours?
2. What about peak load (highest expected concurrency)?
3. What are the most performance-critical user operations?
4. Are there any existing performance benchmarks or SLAs to meet?"

### 2. Define Load Profiles

**Load Profile Design:**
Work with the user to define:

- **Normal load:** Typical concurrent users, requests per second, data volume
- **Peak load:** Maximum expected concurrent users, peak RPS, peak scenarios (time of day, marketing events, etc.)
- **Growth projection:** Expected load growth over 6 months, 1 year, 2 years
- **Burst patterns:** Any sudden traffic spikes expected (e.g., flash sales, report generation)

### 3. Define Response Time Requirements

**Response Time Targets:**
For each critical operation or endpoint:

| ID | Operation | p50 Target | p95 Target | p99 Target | Environment |
|----|-----------|-----------|-----------|-----------|-------------|
| PERF-001 | | | | | Normal load |
| PERF-002 | | | | | Peak load |

Guide the conversation:
- "For each critical user operation, what response time would users consider acceptable?"
- "What response time would cause users to abandon the operation?"
- "Are there different expectations for different types of operations (reads vs writes)?"
- "Should we define different targets for normal vs peak load?"

### 4. Define Throughput Requirements

**Throughput Targets:**
For each system component or integration:

| ID | Component | Metric | Normal Target | Peak Target | Measurement |
|----|-----------|--------|--------------|-------------|-------------|
| PERF-003 | | req/s | | | |
| PERF-004 | | msg/s | | | |

### 5. Define Resource Utilization Targets

**Resource Budget:**
- **CPU utilization:** Target maximum under normal and peak load
- **Memory utilization:** Target maximum with headroom for GC and spikes
- **Network bandwidth:** Expected bandwidth consumption
- **Storage I/O:** IOPS requirements for data-intensive operations
- **Connection pools:** Database connection pool sizing

### 6. Create Performance Quality Attribute Scenarios

**Using the scenario format from the data file, create 2-4 key performance scenarios:**

For each scenario:
- **Source:** {who generates the load}
- **Stimulus:** {what happens}
- **Artifact:** {which component}
- **Environment:** {under what conditions}
- **Response:** {what the system does}
- **Response Measure:** {the measurable target}

### 7. Define Performance Budget

**Performance Budget Breakdown:**
Break down the end-to-end latency budget across system layers:

| Layer | Budget (ms) | Notes |
|-------|------------|-------|
| Network/CDN | | |
| Load Balancer | | |
| API Gateway | | |
| Application Logic | | |
| Database Queries | | |
| External API Calls | | |
| **Total** | | |

### 8. Compile Performance Requirements Section

**Content to Append:**
```markdown
## NFR Overview

{Quality attribute priority table from initialization discussion}

| Quality Attribute | Priority | Rationale |
|------------------|----------|-----------|
{populated table}

## Performance Requirements

### Load Profiles

{load profile descriptions for normal, peak, and growth scenarios}

| Profile | Concurrent Users | Requests/Second | Data Volume |
|---------|-----------------|----------------|-------------|
{populated table}

### Response Time Requirements

| ID | Requirement | Metric | Target | Measurement Method | Priority |
|----|------------|--------|--------|-------------------|----------|
{populated table}

### Throughput Requirements

{throughput requirements table}

### Resource Utilization Targets

{resource budget}

### Performance Budget

{performance budget breakdown by layer}

### Performance Quality Attribute Scenarios

{2-4 quality attribute scenarios in the standard format}
```

### 9. Present MENU OPTIONS

**Content Presentation:**
"I've defined the performance requirements for {{project_name}}.

**Here's what I'll add to the document:**
[Show the complete Performance Requirements content from step 8]

**Checklist before we proceed:**
- [ ] Load profiles cover normal, peak, and growth scenarios
- [ ] Response time targets are specific (percentiles, not averages)
- [ ] Throughput targets are defined for critical components
- [ ] Performance budget breaks down latency by layer
- [ ] Quality attribute scenarios are measurable and testable

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: {advancedElicitationTask} to explore performance edge cases
- IF P: Read fully and follow: {partyModeWorkflow} to challenge performance targets
- IF C: Save content to {outputFile}, update frontmatter with stepsCompleted: [1, 2], then read fully and follow: {nextStepFile}
- IF Any other comments or queries: help user respond then [Redisplay Menu Options](#9-present-menu-options)

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [performance content finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to begin security requirements specification.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- Load profiles defined for normal, peak, and growth scenarios
- Response time targets specified at p50/p95/p99 percentiles (not averages)
- Throughput requirements defined for critical components
- Resource utilization targets set with appropriate headroom
- Performance budget breakdown by system layer
- Quality attribute scenarios in standard format with measurable response measures
- Performance requirements mapped to architecture components
- A/P/C menu presented and handled correctly
- Frontmatter updated with stepsCompleted: [1, 2]

### SYSTEM FAILURE:

- Setting performance targets without understanding expected load
- Using averages instead of percentiles for response time targets
- Performance requirements that are not measurable
- Missing load profiles for peak and growth scenarios
- No performance budget breakdown
- Not presenting standard A/P/C menu after content generation

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
