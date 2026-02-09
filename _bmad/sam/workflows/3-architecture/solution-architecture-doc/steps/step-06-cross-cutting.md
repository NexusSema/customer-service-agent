---
name: 'step-06-cross-cutting'
description: 'Design cross-cutting concerns: authentication/authorization, logging/monitoring, error handling, configuration management, and data management strategy'

# File References
nextStepFile: './step-07-complete.md'
outputFile: '{architecture_artifacts}/solution-architecture.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 6: Cross-Cutting Concerns

## STEP GOAL:

Design the cross-cutting concerns that apply across all containers and components: authentication and authorization, logging and observability, error handling, configuration management, and data management strategy. These are the architectural decisions that ensure consistency and quality across the entire solution.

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
- You bring cross-cutting design expertise while the user brings security requirements and operational preferences
- Maintain collaborative architecture discovery tone throughout

### Step-Specific Rules:

- Focus on cross-cutting concerns that span all containers
- FORBIDDEN to generate cross-cutting strategies without user input on security and operational requirements
- Approach: Systematic coverage of each cross-cutting concern area
- Reference requirements spec and constraint landscape for security and compliance needs
- These decisions affect every container - ensure consistency

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Generate cross-cutting content collaboratively with user
- Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5, 6]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## CONTEXT BOUNDARIES:

- Available context: Full architecture document so far, prior deliverables loaded in memory
- Focus: Concerns that span across all containers and affect the entire system
- Limits: Do NOT redesign containers or components. This is about the patterns that apply everywhere
- Dependencies: Container view and deployment view inform where these concerns are implemented

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Introduce Cross-Cutting Concerns

**Opening Conversation:**
"Now let's address the cross-cutting concerns for {{project_name}}, {{user_name}}. These are the architectural decisions that affect every container and ensure consistency across the system.

We'll cover five key areas:
1. Authentication & Authorization
2. Logging & Observability
3. Error Handling
4. Configuration Management
5. Data Management Strategy

{If requirements spec mentions security or compliance requirements: "From the requirements, I note these relevant requirements: {summarize security/compliance needs}"}

Let's start with authentication and authorization."

### 2. Authentication & Authorization

**Auth Design:**
Explore and define:

- **Identity provider:** Build vs buy, which provider (Auth0, Keycloak, AWS Cognito, Azure AD)
- **Authentication flow:** OAuth 2.0 / OIDC, API keys, mutual TLS
- **Token strategy:** JWT structure, token lifetime, refresh mechanism
- **Session management:** Stateless (JWT) vs stateful (session store)
- **Authorization model:** RBAC, ABAC, or hybrid
- **Roles and permissions:** High-level role definitions and permission structure
- **Service-to-service auth:** How internal services authenticate with each other
- **Multi-tenancy:** If applicable, how tenant isolation is enforced

Questions:
- "Do you have an existing identity provider, or do we need to select one?"
- "What authentication methods do end users need (password, SSO, social login, MFA)?"
- "How granular do permissions need to be?"
- "Are there multi-tenancy requirements?"

### 3. Logging & Observability

**Observability Design:**
Explore and define:

- **Structured logging:** Log format, correlation IDs, log levels
- **Log aggregation:** Centralized logging platform (ELK, Loki, CloudWatch Logs)
- **Distributed tracing:** Tracing framework (OpenTelemetry, Jaeger, Zipkin)
- **Metrics collection:** Application and infrastructure metrics, dashboards
- **Alerting strategy:** Alert thresholds, escalation paths, on-call rotation
- **Health checks:** Liveness and readiness probes, health endpoints
- **Audit logging:** What actions are audit-logged, retention period

Questions:
- "Do you have existing monitoring/observability infrastructure?"
- "What's the operational maturity - do you have an on-call team?"
- "Are there audit logging requirements for compliance?"
- "What's the acceptable alert response time?"

### 4. Error Handling

**Error Handling Design:**
Explore and define:

- **Error taxonomy:** Error categories (validation, business rule, infrastructure, external)
- **Error code system:** Structured error codes, error catalogs
- **Error response format:** Consistent error response structure across all APIs
- **Retry strategy:** Which errors are retryable, backoff algorithms, max retries
- **Circuit breaker:** When to stop calling failing services, half-open testing
- **Dead letter handling:** What happens to messages that cannot be processed
- **Graceful degradation:** How the system degrades when dependencies fail
- **Error reporting:** Exception tracking (Sentry, Bugsnag), error dashboards

Questions:
- "How should the system behave when an external dependency is down?"
- "Are there operations that must never fail silently?"
- "What's the retry strategy preference - immediate, exponential backoff, or fixed interval?"

### 5. Configuration Management

**Config Design:**
Explore and define:

- **Configuration sources:** Environment variables, config files, config service
- **Secret management:** Vault, AWS Secrets Manager, Azure Key Vault
- **Environment-specific config:** How config varies across environments
- **Feature flags:** Feature flag system for progressive rollouts
- **Runtime configuration:** Which settings can be changed without redeployment
- **Configuration validation:** How invalid configuration is detected and handled

Questions:
- "Do you have an existing secret management solution?"
- "Do you need feature flags for progressive rollouts?"
- "Which configurations need to be changeable at runtime without redeployment?"

### 6. Data Management Strategy

**Data Management Design:**
Explore and define:

- **Data ownership:** Which container owns which data (clear boundaries)
- **Data consistency:** Strong vs eventual consistency per data domain
- **Data lifecycle:** Retention policies, archival strategy, data purging
- **Backup strategy:** Backup frequency, retention, recovery testing
- **Data migration:** Schema migration strategy, backward compatibility
- **Data privacy:** PII handling, data classification, GDPR/privacy compliance
- **Data governance:** Data quality, lineage, cataloging

Questions:
- "What are the data retention requirements (regulatory or business)?"
- "Is there PII or sensitive data that requires special handling?"
- "How is data consistency managed across services?"

### 7. Compile Cross-Cutting Section

**Content to Append:**
```markdown
## Cross-Cutting Concerns

### Authentication & Authorization

{Authentication strategy, identity provider, authorization model, roles}

### Logging & Observability

{Logging approach, tracing, metrics, alerting, health checks}

### Error Handling

{Error taxonomy, error codes, retry strategy, circuit breaker, degradation}

### Configuration Management

{Config sources, secret management, feature flags, runtime config}

### Data Management

{Data ownership, consistency, lifecycle, backup, privacy, governance}
```

### 8. Present MENU OPTIONS

**Content Presentation:**
"I've designed the cross-cutting concerns for {{project_name}}.

**Here's what I'll add to the document:**
[Show the complete Cross-Cutting Concerns content from step 7]

**Checklist before we proceed:**
- [ ] Authentication and authorization strategy is clear and covers all access patterns
- [ ] Observability covers logging, tracing, metrics, and alerting
- [ ] Error handling is consistent across all containers
- [ ] Configuration and secret management strategy is defined
- [ ] Data management addresses ownership, consistency, lifecycle, and privacy

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: {advancedElicitationTask} to explore cross-cutting concern alternatives
- IF P: Read fully and follow: {partyModeWorkflow} to challenge security and operational decisions
- IF C: Save content to {outputFile}, update frontmatter with stepsCompleted: [1, 2, 3, 4, 5, 6], then read fully and follow: {nextStepFile}
- IF Any other comments or queries: help user respond then [Redisplay Menu Options](#8-present-menu-options)

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'
- After other menu items execution, return to this menu with updated content

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [cross-cutting content finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to begin the completion step.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- Authentication and authorization strategy fully defined with provider and model
- Observability stack defined with logging, tracing, metrics, and alerting
- Error handling strategy is consistent and covers all error categories
- Configuration and secret management approaches are practical and secure
- Data management strategy addresses ownership, consistency, and compliance
- Each cross-cutting concern maps to specific containers from the architecture
- A/P/C menu presented and handled correctly
- Content properly appended to document when C selected
- Frontmatter updated with stepsCompleted: [1, 2, 3, 4, 5, 6]

### SYSTEM FAILURE:

- Designing cross-cutting concerns without user input on security and operational needs
- Missing any of the five cross-cutting concern areas
- Auth strategy that doesn't cover service-to-service communication
- No error handling strategy for external dependency failures
- No data privacy or compliance consideration
- Not presenting standard A/P/C menu after content generation

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
