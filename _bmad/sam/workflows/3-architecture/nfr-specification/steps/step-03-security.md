---
name: 'step-03-security'
description: 'Define security requirements: authentication, authorization, encryption, data protection, audit logging, and compliance, mapped to architecture components'

# File References
nextStepFile: './step-04-reliability.md'
outputFile: '{architecture_artifacts}/nfr-spec.md'

# Data References
nfrTaxonomy: '../data/nfr-taxonomy.csv'
qualityAttributeScenarios: '../data/quality-attribute-scenarios.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 3: Security Requirements

## STEP GOAL:

Define measurable security requirements covering authentication, authorization, encryption, data protection, audit logging, and compliance. Map each requirement to specific architecture components and define security quality attribute scenarios.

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
- You bring security architecture expertise while the user brings compliance requirements and organizational security policies
- Maintain collaborative security discovery tone throughout

### Step-Specific Rules:

- Focus ONLY on security-related NFRs in this step
- FORBIDDEN to set security requirements without user input on compliance needs and threat landscape
- Every security requirement MUST be testable and verifiable
- Use the quality attribute scenario format for key security scenarios
- Reference the solution architecture cross-cutting concerns for auth/security decisions already made

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Generate security requirements collaboratively with user
- Update frontmatter `stepsCompleted: [1, 2, 3]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## CONTEXT BOUNDARIES:

- Available context: Prior documents, solution architecture (especially cross-cutting concerns), NFR taxonomy
- Focus: Security requirements only (auth, encryption, data protection, compliance)
- Limits: Do NOT define performance, reliability, or scalability NFRs
- Dependencies: Solution architecture cross-cutting concerns inform the security approach

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Introduce Security Requirements

**Opening Conversation:**
"Now let's define the security requirements for {{project_name}}, {{user_name}}.

{If solution architecture has cross-cutting security concerns: "From the solution architecture, the following security approach is already defined: {summarize auth strategy, encryption approach, etc.}"}

{If requirements spec has security requirements: "From the requirements spec, these security needs were identified: {list them}"}

**Let's explore the security landscape:**

1. What regulations or compliance standards apply (GDPR, HIPAA, SOC 2, PCI-DSS)?
2. What types of data does the system handle (PII, financial, health, intellectual property)?
3. What is the data classification scheme (public, internal, confidential, restricted)?
4. Are there any specific threat scenarios you're concerned about?
5. Does the organization have existing security policies the system must comply with?"

### 2. Define Authentication Requirements

**Authentication NFRs:**

| ID | Requirement | Target | Verification |
|----|------------|--------|-------------|
| SEC-001 | Authentication mechanism | {OAuth 2.0/OIDC, API keys, etc.} | |
| SEC-002 | Multi-factor authentication | {where required, which methods} | |
| SEC-003 | Session management | {timeout, max sessions, invalidation} | |
| SEC-004 | Credential policy | {password rules, rotation, brute-force protection} | |
| SEC-005 | Service-to-service auth | {mTLS, API keys, JWT, etc.} | |

### 3. Define Authorization Requirements

**Authorization NFRs:**

| ID | Requirement | Target | Verification |
|----|------------|--------|-------------|
| SEC-006 | Authorization model | {RBAC, ABAC, or hybrid} | |
| SEC-007 | Least privilege enforcement | {how enforced} | |
| SEC-008 | Permission granularity | {resource-level, field-level, etc.} | |
| SEC-009 | Privilege escalation prevention | {controls in place} | |
| SEC-010 | Authorization audit | {how permissions are reviewed} | |

### 4. Define Data Protection Requirements

**Data Protection NFRs:**

| ID | Requirement | Category | Target | Compliance Ref |
|----|------------|----------|--------|---------------|
| SEC-011 | Encryption at rest | Data Protection | {algorithm, key management} | |
| SEC-012 | Encryption in transit | Data Protection | {TLS version, cipher suites} | |
| SEC-013 | PII handling | Data Protection | {masking, tokenization, retention} | |
| SEC-014 | Data classification | Data Protection | {classification scheme} | |
| SEC-015 | Key management | Data Protection | {key rotation, HSM, KMS} | |

Questions:
- "What data fields are considered PII or sensitive?"
- "What encryption standards are required or preferred?"
- "How are encryption keys managed and rotated?"
- "Are there data residency requirements (data must stay in a specific region)?"

### 5. Define Audit and Compliance Requirements

**Audit NFRs:**

| ID | Requirement | Target | Retention |
|----|------------|--------|-----------|
| SEC-016 | Audit logging | {what actions are logged} | {retention period} |
| SEC-017 | Audit log integrity | {tamper-proof, immutable storage} | |
| SEC-018 | Compliance certification | {SOC 2, ISO 27001, etc.} | |
| SEC-019 | Vulnerability management | {scan frequency, remediation SLAs} | |
| SEC-020 | Penetration testing | {frequency, scope} | |

### 6. Create Security Quality Attribute Scenarios

**Create 2-3 key security scenarios using the standard format:**

Example:
- **Source:** Malicious actor
- **Stimulus:** 100 failed login attempts from single IP in 5 minutes
- **Artifact:** Authentication service
- **Environment:** Normal operation
- **Response:** Lock account, block IP, alert security team
- **Response Measure:** Account locked within 10 attempts; IP blocked within 1 minute; alert within 30 seconds

### 7. Define Threat Model Summary

**High-Level Threat Assessment:**
- **Key threat categories:** What threats are most relevant (based on STRIDE or similar)
- **Attack surface:** What parts of the system are exposed
- **Mitigations:** Controls in place for each threat category
- **Residual risk:** Accepted risks after mitigations

### 8. Compile Security Requirements Section

**Content to Append:**
```markdown
## Security Requirements

### Compliance Context

{compliance standards, data types, classification scheme}

| ID | Requirement | Category | Target | Compliance Ref | Priority |
|----|------------|----------|--------|---------------|----------|
{populated table with all SEC requirements}

### Security Quality Attribute Scenarios

{2-3 security scenarios in standard format}

### Threat Model Summary

{threat categories, attack surface, mitigations, residual risk}
```

### 9. Present MENU OPTIONS

**Content Presentation:**
"I've defined the security requirements for {{project_name}}.

**Here's what I'll add to the document:**
[Show the complete Security Requirements content from step 8]

**Checklist before we proceed:**
- [ ] Authentication requirements cover all access patterns
- [ ] Authorization model is defined with appropriate granularity
- [ ] Data protection covers encryption at rest and in transit
- [ ] PII handling meets compliance requirements
- [ ] Audit logging requirements are defined with retention periods
- [ ] Security scenarios are measurable and testable

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: {advancedElicitationTask} to explore security threat scenarios
- IF P: Read fully and follow: {partyModeWorkflow} to challenge security assumptions
- IF C: Save content to {outputFile}, update frontmatter with stepsCompleted: [1, 2, 3], then read fully and follow: {nextStepFile}
- IF Any other comments or queries: help user respond then [Redisplay Menu Options](#9-present-menu-options)

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [security content finalized and saved], will you then read fully and follow: `{nextStepFile}` to begin reliability requirements specification.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- Authentication, authorization, encryption, audit, and compliance requirements defined
- Each security requirement is testable and verifiable
- Data protection requirements address PII and sensitive data
- Compliance requirements reference specific standards
- Security scenarios use quality attribute scenario format
- Threat model summary addresses key threats
- Security requirements mapped to architecture components
- A/P/C menu presented and handled correctly
- Frontmatter updated with stepsCompleted: [1, 2, 3]

### SYSTEM FAILURE:

- Security requirements that are not testable or verifiable
- Missing data protection or encryption requirements
- No compliance or regulatory consideration
- No threat model summary
- Not presenting standard A/P/C menu after content generation

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
