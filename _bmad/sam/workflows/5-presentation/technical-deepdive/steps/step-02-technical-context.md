# Step 2: Technical Context

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative framing
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on setting the technical context only
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Frame the architecture drivers, constraints, and design philosophy
- Set the stage for the technical audience
- Update frontmatter `stepsCompleted: [1, 2]` before loading next step
- FORBIDDEN to load next step until user approves the context section

## CONTEXT BOUNDARIES:

- Solution architecture provides architecture drivers and design principles
- Constraint landscape provides key constraints
- Tech evaluation provides technology landscape context
- ADRs reveal the design philosophy through decisions made

## YOUR TASK:

Set the technical context by articulating architecture drivers, key constraints, the technology landscape, and the overarching design philosophy.

## TECHNICAL CONTEXT SEQUENCE:

### 1. Architecture Drivers

Extract from solution architecture and requirements:

"**Architecture Drivers:**

These are the forces that shaped the architecture:

**Business Drivers:**
- [Driver 1: business requirement that directly influenced architecture]
- [Driver 2: market or competitive pressure]

**Technical Drivers:**
- [Driver 1: scalability requirement, performance target, etc.]
- [Driver 2: integration requirement, security mandate, etc.]

**Organizational Drivers:**
- [Driver 1: team structure, skill set, existing technology investments]
- [Driver 2: compliance, governance, operational maturity]

**Are these the right drivers to present? Any that should be emphasized or de-emphasized for this audience?**"

### 2. Key Constraints

Extract from constraint landscape:

"**Key Constraints:**

| Constraint | Type | Impact on Design | How We Addressed It |
|-----------|------|-----------------|-------------------|
| [Constraint 1] | Technical/Org/Regulatory | [How it limited options] | [Design decision made] |
| [Constraint 2] | | | |

**Which constraints are most relevant to highlight for this audience?**"

### 3. Technology Landscape

"**Technology Landscape Context:**

**Current state:**
- [Existing systems and technologies]
- [Current architecture patterns in use]
- [Team's technology strengths]

**Industry context:**
- [Relevant technology trends]
- [Patterns adopted by comparable organizations]

**Does this landscape context set the right frame?**"

### 4. Design Philosophy

Derive from ADRs and architecture patterns:

"**Design Philosophy:**

The architecture is guided by these principles:

1. **[Principle 1]** -- [e.g., Modularity: independently deployable components with clear boundaries]
   - Evidenced by: [specific architecture decision]

2. **[Principle 2]** -- [e.g., Resilience: design for failure with graceful degradation]
   - Evidenced by: [specific architecture decision]

3. **[Principle 3]** -- [e.g., Observability: built-in monitoring and tracing from day one]
   - Evidenced by: [specific architecture decision]

**Do these principles accurately represent the design philosophy? Any to add or refine?**"

### 5. Compile Technical Context Section

Assemble the complete section with target audience, scope, prerequisites, and related documents.

### 6. Update Output Document

Populate the Technical Context section of the template.

### 7. Update Frontmatter

```yaml
stepsCompleted: [1, 2]
technical_context_status: 'approved'
```

**[A] Amend** the technical context
**[P] Pause** and save progress
**[C] Continue** to architecture walkthrough

## SUCCESS METRICS:

- Architecture drivers clearly articulated across business, technical, and organizational dimensions
- Key constraints documented with their design impact
- Technology landscape context established
- Design philosophy derived from actual decisions, not abstract principles
- User approved the context for their technical audience

## FAILURE MODES:

- Design philosophy disconnected from actual architecture decisions
- Missing important constraints
- Technology landscape too generic (not specific to this project)
- Not calibrating depth for the specific technical audience
- Proceeding without user approval

## NEXT STEP:

After user selects [C], load `./step-03-architecture-walkthrough.md`
