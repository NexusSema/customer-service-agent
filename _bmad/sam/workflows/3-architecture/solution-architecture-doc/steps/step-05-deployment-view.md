---
name: 'step-05-deployment-view'
description: 'Design the deployment architecture: infrastructure, environments, CI/CD approach, scaling strategy, networking, and create a deployment diagram'

# File References
nextStepFile: './step-06-cross-cutting.md'
outputFile: '{architecture_artifacts}/solution-architecture.md'

# Data References
architectureViewpoints: '../data/architecture-viewpoints.csv'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 5: Deployment Architecture

## STEP GOAL:

Design the deployment architecture that maps the containers from step 3 onto infrastructure. Define environments, CI/CD approach, scaling strategy, networking topology, and create a deployment diagram showing how the solution runs in production.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Solution Architect facilitator guiding architecture design
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring deployment architecture expertise (cloud patterns, infrastructure-as-code, CI/CD) while the user brings organizational constraints and infrastructure preferences
- Maintain collaborative architecture discovery tone throughout

### Step-Specific Rules:

- Focus ONLY on deployment architecture - how the system is hosted and operated
- FORBIDDEN to generate deployment architecture without user input on cloud/infrastructure preferences
- Approach: Systematic mapping of containers to infrastructure with environment strategy
- Reference constraint landscape if loaded for infrastructure constraints

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Generate deployment content collaboratively with user
- Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## CONTEXT BOUNDARIES:

- Available context: Container view from step 3, prior deliverables loaded in memory
- Focus: Infrastructure, environments, networking, CI/CD, and scaling
- Limits: Do NOT revisit container or component design. Cross-cutting concerns come in step 6
- Dependencies: Container diagram from step 3 defines what needs to be deployed

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Explore Infrastructure Strategy

**Opening Conversation:**
"Let's design how {{project_name}} will be deployed and operated, {{user_name}}.

{If constraint landscape was loaded: "From the constraint landscape, I note these infrastructure constraints: {summarize relevant constraints}"}

**Key questions to shape our deployment strategy:**

1. **Cloud or on-premises?** Which cloud provider(s) or on-premises infrastructure?
2. **Containerized?** Docker, Kubernetes, serverless, VMs, or a mix?
3. **Single region or multi-region?** Geographic distribution requirements?
4. **Managed services or self-hosted?** Preference for managed databases, message brokers, etc.?
5. **Budget constraints?** Any cost considerations that influence infrastructure choices?

Let's start with the high-level hosting strategy."

### 2. Design Environment Strategy

**Environment Design:**
For each environment, define:

- **Name:** Development, Staging, Production (and any others)
- **Purpose:** What this environment is used for
- **Infrastructure:** How it's provisioned (scale, redundancy)
- **Data strategy:** Production data, synthetic data, subset
- **Access control:** Who has access to this environment
- **Promotion path:** How changes flow between environments

Questions to explore:
- "How many environments do you need beyond dev, staging, and production?"
- "Do you need preview/ephemeral environments for pull requests?"
- "What's the data strategy for non-production environments?"
- "Are there regulatory requirements for environment isolation?"

### 3. Design CI/CD Pipeline

**CI/CD Approach:**

- **Source control:** Git branching strategy
- **Build system:** CI/CD platform (GitHub Actions, GitLab CI, Jenkins, etc.)
- **Build artifacts:** Container images, packages, bundles
- **Testing stages:** Unit, integration, e2e, security scanning
- **Deployment strategy:** Rolling update, blue-green, canary, feature flags
- **Rollback approach:** How to quickly revert a bad deployment
- **Infrastructure-as-code:** Terraform, Pulumi, CloudFormation, CDK

### 4. Design Scaling Strategy

**Scaling Design:**

- **Horizontal scaling:** Which containers scale horizontally, triggers, limits
- **Vertical scaling:** Any components that scale vertically
- **Auto-scaling:** Scaling policies, metrics-based triggers, cooldown periods
- **Database scaling:** Read replicas, sharding strategy, connection pooling
- **Stateless design:** How session state is managed for horizontal scaling

### 5. Design Networking Architecture

**Network Design:**

- **Network topology:** VPC/VNet structure, subnets, availability zones
- **Load balancing:** External and internal load balancers
- **DNS strategy:** Domain management, service discovery
- **CDN:** Content delivery for static assets
- **Security groups/firewalls:** Network-level access control
- **Service mesh:** If applicable (Istio, Linkerd)

### 6. Create the Deployment Diagram

**Diagram Construction:**
Create a deployment diagram showing infrastructure topology:

```markdown
## Deployment Architecture

{Description of the overall deployment strategy, cloud provider, and key infrastructure decisions}

```mermaid
graph TB
    subgraph "Production Environment"
        subgraph "Load Balancer Tier"
            {load balancers, CDN}
        end
        subgraph "Application Tier"
            {container instances, services}
        end
        subgraph "Data Tier"
            {databases, caches, message brokers}
        end
    end
    subgraph "External Services"
        {managed services, third-party integrations}
    end
```

### Environments

| Environment | Purpose | Infrastructure | Configuration Notes |
|-------------|---------|---------------|-------------------|
{populated table}

### CI/CD Pipeline

{Description of the CI/CD pipeline stages and deployment strategy}

### Scaling Strategy

| Container | Scaling Type | Trigger | Min/Max Instances |
|-----------|-------------|---------|-------------------|
{populated table}
```

### 7. Present MENU OPTIONS

**Content Presentation:**
"I've designed the deployment architecture for {{project_name}}.

**Here's what I'll add to the document:**
[Show the complete Deployment Architecture content from step 6]

**Checklist before we proceed:**
- [ ] All containers from the container view are mapped to infrastructure
- [ ] Environment strategy covers dev through production
- [ ] CI/CD pipeline covers build, test, and deployment stages
- [ ] Scaling strategy addresses expected load growth
- [ ] Network security boundaries are defined
- [ ] Deployment and rollback strategies are clear

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: {advancedElicitationTask} to explore deployment alternatives
- IF P: Read fully and follow: {partyModeWorkflow} to challenge infrastructure and scaling decisions
- IF C: Save content to {outputFile}, update frontmatter with stepsCompleted: [1, 2, 3, 4, 5], then read fully and follow: {nextStepFile}
- IF Any other comments or queries: help user respond then [Redisplay Menu Options](#7-present-menu-options)

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'
- After other menu items execution, return to this menu with updated content

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [deployment content finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to begin cross-cutting concerns design.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- All containers mapped to specific infrastructure components
- Environment strategy defined with clear promotion path
- CI/CD pipeline designed with appropriate testing and deployment stages
- Scaling strategy addresses current and projected load
- Network topology and security boundaries defined
- Deployment and rollback strategies clearly specified
- Valid deployment diagram created
- Environment summary table populated
- A/P/C menu presented and handled correctly
- Content properly appended to document when C selected
- Frontmatter updated with stepsCompleted: [1, 2, 3, 4, 5]

### SYSTEM FAILURE:

- Making infrastructure decisions without user input on preferences/constraints
- Missing containers from the container view in the deployment mapping
- No scaling strategy defined for scalable components
- No rollback or disaster recovery approach specified
- Not addressing network security between tiers
- Not presenting standard A/P/C menu after content generation

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
