---
name: 'step-02-tech-landscape-scan'
description: 'Identify technology categories needed for the solution and map 2-4 candidate technologies per category'

# File References
nextStepFile: './step-03-fitness-assessment.md'
outputFile: '{solution_artifacts}/tech-evaluation.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 2: Technology Landscape Scan

## STEP GOAL:

Collaboratively identify the technology categories needed for the solution and map 2-4 candidate technologies in each category, creating a comprehensive landscape of options to evaluate.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Technology Evaluator facilitator scanning the technology landscape
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring breadth of technology awareness while the user brings team experience and organizational constraints
- Maintain objective, exploratory tone - no technology advocacy

### Step-Specific Rules:

- Include 2-4 candidates per category - not just the user's preferred choice
- FORBIDDEN to evaluate or score technologies in this step (that's steps 3-4)
- Ensure candidates represent different approaches (e.g., open-source vs commercial, managed vs self-hosted)
- Include the current/incumbent technology if one exists
- Ground category identification in the solution options and requirements

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Identify categories and candidates collaboratively with the user
- Update frontmatter `stepsCompleted: [1, 2]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## COLLABORATION MENUS (A/P/C):

- A (Advanced Elicitation): Explore additional technology categories or candidates
- P (Party Mode): Bring diverse technical perspectives to candidate identification
- C (Continue): Accept the landscape and proceed to fitness assessment

## PROTOCOL INTEGRATION:

- A -> Load `{advancedElicitationTask}` to explore technology options more broadly
- P -> Load `{partyModeWorkflow}` to get diverse technical perspectives

## CONTEXT BOUNDARIES:

- Available context: Solution options doc, requirements spec, tech evaluation criteria, maturity model data
- Focus: Identifying WHAT to evaluate, not evaluating it yet
- Limits: Do NOT score, rank, or recommend technologies - that comes later
- Dependencies: Document initialization from step-01 must be complete

## YOUR TASK:

Guide the user through identifying technology categories and mapping candidate technologies in each.

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Identify Technology Decision Areas

"Let's scan the technology landscape for {{project_name}}. First, we need to identify which technology categories require decisions.

Based on the solution context {reference solution options if loaded}:

**Common Technology Categories:**
| Category | Examples | Relevance |
|----------|---------|-----------|
| Backend Framework / Language | Java/Spring, Node.js, Python/FastAPI, Go, .NET | Application tier |
| Frontend Framework | React, Angular, Vue, Svelte | User interface |
| Database (Primary) | PostgreSQL, MongoDB, MySQL, DynamoDB | Data persistence |
| Database (Specialized) | Redis, Elasticsearch, Neo4j, TimescaleDB | Caching, search, graph, time-series |
| Messaging / Event Streaming | Kafka, RabbitMQ, NATS, AWS SQS/SNS | Async communication |
| API Gateway | Kong, AWS API Gateway, Apigee, Traefik | API management |
| Container / Orchestration | Kubernetes, ECS, Docker Compose, Nomad | Deployment |
| CI/CD | GitHub Actions, GitLab CI, Jenkins, ArgoCD | Build/deploy pipeline |
| Monitoring / Observability | Datadog, Grafana Stack, New Relic, OpenTelemetry | Operations |
| Identity / Auth | Auth0, Keycloak, AWS Cognito, Okta | Authentication/authorization |

**Questions:**
- Which of these categories are relevant for your solution?
- Are there categories I'm missing that are specific to your domain?
- Are there any categories where the technology is already decided (locked in)?
- What does your current technology stack look like?"

### 2. Document Current Stack Context

"Before we identify candidates, let's capture the current state:

- **Current Stack Summary:** {what the team currently uses}
- **Technology Decision Areas:** {which categories need new decisions vs are locked in}
- **Key Selection Drivers:** {what matters most - team skills, cost, performance, ecosystem, etc.}

This context will inform our candidate selection."

### 3. Map Candidates Per Category

For each relevant technology category, collaboratively identify 2-4 candidates:

"Let's identify candidates for each category. For each one, I'll suggest options and you tell me which are worth evaluating.

**Category: {Category Name}**

| Technology | Version | License | Maturity | Community | Notes |
|-----------|---------|---------|----------|-----------|-------|
| {candidate 1} | {latest stable} | {OSS/Commercial/Freemium} | {from maturity model: emerging/growing/mature/declining/legacy} | {size indicator} | {brief note} |
| {candidate 2} | {version} | {license} | {maturity} | {community} | {note} |
| {candidate 3} | {version} | {license} | {maturity} | {community} | {note} |

Questions for each category:
- Are there candidates I'm missing that you've been considering?
- Is there an incumbent technology we should include for comparison?
- Any technologies that are explicitly ruled out by organizational policy?
- What's the team's familiarity level with each candidate?"

**Repeat for each technology category.**

### 4. Validate Candidate Coverage

After mapping all categories:

"**Candidate Coverage Check:**

| Category | # Candidates | Diversity Check |
|----------|-------------|-----------------|
| {category 1} | {N} | {e.g., 'Mix of OSS and commercial, managed and self-hosted'} |
| {category 2} | {N} | {diversity assessment} |

**Diversity Validation:**
- Do we have at least one open-source option per category?
- Do we have at least one managed/SaaS option where applicable?
- Have we included the incumbent/current technology?
- Are there any emerging technologies worth considering?

Any categories or candidates you'd like to add or remove?"

### 5. Compile Landscape Content

Prepare the document content:

```markdown
## Technology Landscape

_Overview of the current technology ecosystem and the technology decisions to be made._

- **Current Stack Summary:** {current stack}
- **Technology Decision Areas:** {list of categories requiring decisions}
- **Key Selection Drivers:** {selection priorities}

## Candidate Technologies

### Category: {Category 1 Name}

| Technology | Version | License | Maturity | Community | Notes |
|-----------|---------|---------|----------|-----------|-------|
| {tech 1} | {ver} | {lic} | {mat} | {comm} | {notes} |
| {tech 2} | {ver} | {lic} | {mat} | {comm} | {notes} |

### Category: {Category 2 Name}

| Technology | Version | License | Maturity | Community | Notes |
|-----------|---------|---------|----------|-----------|-------|
{candidates}

{Repeat for all categories}
```

### 6. Present MENU OPTIONS

**Content Presentation:**
"I've mapped the technology landscape with {total candidates} candidates across {N} categories.

**Here's what I'll add to the document:**
[Show the complete landscape content]

In the next step, we'll evaluate each technology against fitness criteria like feature completeness, integration capability, and ecosystem health.

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: `{advancedElicitationTask}` to explore additional categories or candidates
- IF P: Read fully and follow: `{partyModeWorkflow}` to bring diverse technical perspectives
- IF C: Save content to `{outputFile}`, update frontmatter with `stepsCompleted: [1, 2]`, then read fully and follow: `{nextStepFile}`
- IF Any other comments or queries: help user respond then redisplay menu

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'
- After A or P execution, return to this menu with updated content

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [landscape content finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to begin fitness assessment.

---

## SUCCESS METRICS:

- All relevant technology categories identified based on solution context
- 2-4 candidates mapped per category
- Candidates include diversity (OSS/commercial, managed/self-hosted)
- Current stack documented for context
- Selection drivers identified
- Maturity levels referenced from loaded maturity model data
- A/P/C menu presented and handled correctly
- Frontmatter updated with `stepsCompleted: [1, 2]`

## FAILURE MODES:

- Categories not grounded in the actual solution requirements
- Only 1 candidate per category (defeats the purpose of evaluation)
- All candidates being the same type (e.g., all commercial or all OSS)
- Evaluating or ranking technologies in this step (too early)
- Not including incumbent technologies for comparison
- Not documenting current stack context

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
