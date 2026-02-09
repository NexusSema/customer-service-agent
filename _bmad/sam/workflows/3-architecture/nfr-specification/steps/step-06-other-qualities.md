---
name: 'step-06-other-qualities'
description: 'Define additional quality attributes: maintainability, observability, testability, portability, accessibility, and internationalization'

# File References
nextStepFile: './step-07-complete.md'
outputFile: '{architecture_artifacts}/nfr-spec.md'

# Data References
nfrTaxonomy: '../data/nfr-taxonomy.csv'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 6: Additional Quality Attributes

## STEP GOAL:

Define requirements for additional quality attributes beyond performance, security, reliability, and scalability. Cover maintainability, observability, testability, portability, accessibility, and internationalization as relevant to the solution. Not every quality attribute is equally important for every system - focus on those that matter for this solution.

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
- You bring quality engineering expertise while the user brings operational and organizational context
- Maintain collaborative quality discovery tone throughout

### Step-Specific Rules:

- Focus on quality attributes NOT covered in steps 2-5
- Not every quality attribute is relevant - let the user decide which ones matter
- FORBIDDEN to generate exhaustive requirements for all attributes without user prioritization
- Keep requirements practical and achievable for the team size and maturity

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Generate quality attribute requirements collaboratively with user
- Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5, 6]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## CONTEXT BOUNDARIES:

- Available context: Prior NFR sections, solution architecture, NFR taxonomy
- Focus: Additional quality attributes beyond perf/security/reliability/scalability
- Limits: Do NOT revisit previously defined NFRs
- Dependencies: Solution architecture and team context inform what's practical

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Identify Relevant Quality Attributes

**Quality Attribute Selection:**
"We've covered the big four: performance, security, reliability, and scalability. Now let's address additional quality attributes that matter for {{project_name}}, {{user_name}}.

**Available quality attributes to consider:**

1. **Maintainability** - Code quality, deployability, technical debt management
2. **Observability** - Logging, monitoring, distributed tracing
3. **Testability** - Unit, integration, and end-to-end testing requirements
4. **Portability** - Cloud portability, platform independence
5. **Accessibility** - WCAG compliance, assistive technology support
6. **Internationalization** - Multi-language, locale support

**Which of these are important for your system?** Not all will apply equally. For example:
- A public-facing web app needs strong accessibility
- A multi-region SaaS product needs internationalization
- An internal API platform prioritizes observability and maintainability
- A startup MVP might deprioritize portability

Which are most important to specify?"

Wait for user to select relevant quality attributes before proceeding.

### 2. Define Maintainability Requirements (If Selected)

**Maintainability NFRs:**

| ID | Requirement | Target | Approach |
|----|------------|--------|---------|
| MNT-001 | Code coverage minimum | {target %}  | {enforcement in CI} |
| MNT-002 | Code complexity limits | {cyclomatic complexity max} | {static analysis} |
| MNT-003 | Dependency management | {update frequency, vulnerability scanning} | |
| MNT-004 | Documentation standards | {code docs, API docs, architecture docs} | |
| MNT-005 | Technical debt tracking | {approach, budget} | |
| MNT-006 | Deployment frequency target | {deployments per week/month} | |
| MNT-007 | Deployment duration | {max time for deployment} | |
| MNT-008 | Rollback capability | {time to rollback} | |

### 3. Define Observability Requirements (If Selected)

**Observability NFRs:**

| ID | Requirement | Target | Tooling |
|----|------------|--------|---------|
| OBS-001 | Structured logging coverage | {% of services} | |
| OBS-002 | Log retention period | {days/months} | |
| OBS-003 | Distributed tracing coverage | {% of requests traced} | |
| OBS-004 | Dashboard coverage | {per service/team} | |
| OBS-005 | Alert response SLA | {time to acknowledge} | |
| OBS-006 | Mean time to detect (MTTD) | {minutes} | |
| OBS-007 | Mean time to resolve (MTTR) | {minutes/hours} | |
| OBS-008 | Custom metrics | {business metrics tracked} | |

### 4. Define Testability Requirements (If Selected)

**Testability NFRs:**

| ID | Requirement | Target | Approach |
|----|------------|--------|---------|
| TST-001 | Unit test coverage | {target %} | |
| TST-002 | Integration test coverage | {target %} | |
| TST-003 | E2E test coverage | {critical paths covered} | |
| TST-004 | Contract testing | {API contract validation} | |
| TST-005 | Performance testing | {load test frequency} | |
| TST-006 | Security testing | {SAST/DAST frequency} | |
| TST-007 | Test environment parity | {prod-like environment} | |
| TST-008 | Test data management | {approach} | |

### 5. Define Portability Requirements (If Selected)

**Portability NFRs:**

| ID | Requirement | Target | Approach |
|----|------------|--------|---------|
| PRT-001 | Cloud provider independence | {level of abstraction} | |
| PRT-002 | Container compatibility | {OCI compliant} | |
| PRT-003 | Vendor lock-in assessment | {cloud-specific services count} | |
| PRT-004 | Infrastructure-as-code portability | {Terraform/Pulumi vs cloud-native} | |

### 6. Define Accessibility Requirements (If Selected)

**Accessibility NFRs:**

| ID | Requirement | Target | Measurement |
|----|------------|--------|-------------|
| ACC-001 | WCAG conformance level | {A / AA / AAA} | |
| ACC-002 | Screen reader compatibility | {tested with which tools} | |
| ACC-003 | Keyboard navigation | {full keyboard accessibility} | |
| ACC-004 | Color contrast | {minimum ratio} | |
| ACC-005 | Accessibility testing | {automated + manual frequency} | |

### 7. Define Internationalization Requirements (If Selected)

**Internationalization NFRs:**

| ID | Requirement | Target | Approach |
|----|------------|--------|---------|
| I18N-001 | Supported locales | {initial + planned locales} | |
| I18N-002 | Translation coverage | {% of UI strings} | |
| I18N-003 | RTL support | {right-to-left languages} | |
| I18N-004 | Date/time/currency formatting | {locale-aware formatting} | |
| I18N-005 | Content localization | {beyond UI strings} | |

### 8. Compile Additional Quality Attributes Section

**Content to Append:**
```markdown
## Additional Quality Attributes

{Overview of which additional quality attributes are prioritized and why}

### Maintainability
{If selected - populated table and details}

### Observability
{If selected - populated table and details}

### Testability
{If selected - populated table and details}

### Portability
{If selected - populated table and details}

### Accessibility
{If selected - populated table and details}

### Internationalization
{If selected - populated table and details}
```

### 9. Present MENU OPTIONS

**Content Presentation:**
"I've defined the additional quality attribute requirements for {{project_name}}.

**Quality attributes addressed:**
{List selected quality attributes with requirement count}

**Here's what I'll add to the document:**
[Show the complete Additional Quality Attributes content from step 8]

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: {advancedElicitationTask} to explore quality attributes deeper
- IF P: Read fully and follow: {partyModeWorkflow} to challenge quality targets
- IF C: Save content to {outputFile}, update frontmatter with stepsCompleted: [1, 2, 3, 4, 5, 6], then read fully and follow: {nextStepFile}
- IF Any other comments or queries: help user respond then [Redisplay Menu Options](#9-present-menu-options)

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [additional quality content finalized and saved], will you then read fully and follow: `{nextStepFile}` to begin the completion step.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- User selected which quality attributes are relevant (not all assumed)
- Each selected quality attribute has measurable requirements
- Requirements are practical for the team size and maturity
- Only relevant quality attributes are specified (not exhaustive for every attribute)
- A/P/C menu presented and handled correctly
- Frontmatter updated with stepsCompleted: [1, 2, 3, 4, 5, 6]

### SYSTEM FAILURE:

- Generating exhaustive requirements for all quality attributes without user prioritization
- Requirements that are not measurable or practical
- Missing quality attributes the user identified as important
- Not presenting standard A/P/C menu after content generation

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
