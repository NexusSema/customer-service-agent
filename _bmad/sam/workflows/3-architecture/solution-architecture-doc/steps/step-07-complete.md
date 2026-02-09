---
name: 'step-07-complete'
description: 'Complete the solution architecture workflow: final review, compile tech stack summary, update status, and suggest next workflows'

# File References
outputFile: '{architecture_artifacts}/solution-architecture.md'
---

# Step 7: Solution Architecture Completion

## STEP GOAL:

Complete the solution architecture workflow by performing a final review, compiling the technology stack summary table, validating architectural consistency, updating workflow status, and guiding the user to logical next workflows.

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
- Maintain collaborative completion tone throughout

### Step-Specific Rules:

- Focus only on completion, tech stack summary, and next step guidance
- FORBIDDEN to generate new architecture sections
- Approach: Systematic completion with quality validation and next step recommendations
- FINALIZE document and update workflow status appropriately

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Update the frontmatter with completion information
- Suggest potential next workflow steps for the user
- DO NOT load additional steps after this one (this is final)

## CONTEXT BOUNDARIES:

- Available context: Complete solution architecture document from all previous steps
- Focus: Completion validation, tech stack summary, status updates, and next step guidance
- Limits: No new architecture design, only completion and wrap-up activities
- Dependencies: All previous steps must be completed with content saved to document

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Compile Technology Stack Summary

**Tech Stack Table:**
Review all containers, data stores, and infrastructure decisions from the document and compile the technology stack summary table:

```markdown
## Technology Stack Summary

| Layer | Technology | Version | Purpose |
|-------|-----------|---------|---------|
| Frontend | {from container view} | {version if specified} | {purpose} |
| Backend | {from container view} | {version if specified} | {purpose} |
| Database | {from container/deployment view} | {version if specified} | {purpose} |
| Messaging | {from container view} | {version if specified} | {purpose} |
| Cache | {from container view} | {version if specified} | {purpose} |
| Infrastructure | {from deployment view} | {version if specified} | {purpose} |
| CI/CD | {from deployment view} | {version if specified} | {purpose} |
| Monitoring | {from cross-cutting} | {version if specified} | {purpose} |
| Identity | {from cross-cutting} | {version if specified} | {purpose} |
| Secret Mgmt | {from cross-cutting} | {version if specified} | {purpose} |
```

Present to user for validation before saving.

### 2. Document Quality Check

**Completeness Validation:**
Perform final validation of the architecture document:

- Does the Architecture Overview clearly state the architectural style and principles?
- Does the System Context diagram capture all external actors and systems?
- Does the Container View show all deployable units with technology choices?
- Are Component Views provided for architecturally significant containers?
- Does the Deployment View map all containers to infrastructure?
- Are Cross-Cutting Concerns comprehensive and consistent?
- Does the Tech Stack Summary accurately reflect all technology decisions?

**Consistency Validation:**

- Do all C4 levels align (nothing in Level 2 that contradicts Level 1)?
- Are technology choices consistent between container view and deployment view?
- Do cross-cutting concerns reference the actual containers from the architecture?
- Is the architecture style consistent throughout the document?

**Traceability Validation:**

- Can requirements from the requirements spec be traced to architecture decisions?
- Do constraints from the constraint landscape influence the architecture appropriately?
- Are technology evaluation conclusions reflected in the technology choices?

Report any gaps or inconsistencies to the user for resolution.

### 3. Update Document Status

**Frontmatter Update:**
- Set `stepsCompleted: [1, 2, 3, 4, 5, 6, 7]`
- Set `lastStep: 7`
- Set `status: complete`
- Save the final document with the tech stack summary appended

### 4. Announce Workflow Completion

**Completion Announcement:**
"**Solution Architecture Complete, {{user_name}}!**

I've successfully collaborated with you to create a comprehensive Solution Architecture Document for {{project_name}}.

**What we've accomplished:**

- Architecture Overview with style, principles, and quality attributes
- C4 Level 1 - System Context with all external actors and systems
- C4 Level 2 - Container View with technology choices and responsibilities
- C4 Level 3 - Component Views for architecturally significant containers
- Deployment Architecture with environments, CI/CD, and scaling strategy
- Cross-Cutting Concerns covering auth, observability, errors, config, and data
- Technology Stack Summary table

**The complete Solution Architecture Document is now available at:** `{outputFile}`

This document provides the architectural foundation for all subsequent design and implementation work."

### 5. Suggest Next Steps

**Recommended Next Workflows:**

1. **Integration Design** (`integration-design`) - Design API contracts, data flows, event schemas, and sequence diagrams for all integration points
   - Uses the solution architecture as its primary input
   - Critical for systems with multiple integration points

2. **NFR Specification** (`nfr-specification`) - Define measurable non-functional requirements for performance, security, reliability, and scalability
   - Uses both requirements spec and solution architecture as inputs
   - Important for setting quality attribute targets

3. **Architecture Decision Records** (`adr`) - Document key architectural decisions with context, options, and rationale
   - Capture the "why" behind major decisions made in this document
   - Important for team onboarding and future decision review

**Strategic Considerations:**

- Integration design should come first if the system has complex external integrations
- NFR specification is critical for systems with strict performance or reliability requirements
- ADRs can be created in parallel as decisions emerge
- All three workflows build on this solution architecture document

### 6. Final Guidance

"**Your Solution Architecture for {{project_name}} is now complete and ready for the next phase!**"

Recap that this document serves as the architectural foundation:

- Clear system boundaries and external context
- Defined technical building blocks with technology choices
- Detailed internal structure for critical containers
- Deployment strategy with environments and CI/CD
- Consistent cross-cutting patterns across all containers
- Complete technology stack reference

Solution Architecture complete. Read fully and follow: `_bmad/core/tasks/bmad-help.md` with argument `Architecture Design`.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- Technology stack summary table compiled from all architecture sections
- Completeness validation performed across all document sections
- Consistency validation performed across all C4 levels
- Traceability to requirements and constraints validated
- Workflow status file updated with completion information and timestamp
- Clear next step guidance provided with specific workflow recommendations
- Document quality validation completed with completeness and consistency checks
- User acknowledges completion and understands next available options
- Frontmatter properly updated with final completion status

### SYSTEM FAILURE:

- Not compiling the technology stack summary table
- Not performing completeness and consistency validation
- Not updating workflow status with completion information
- Missing clear next step guidance for user
- Not confirming document completeness with user
- Suggesting next steps without explaining priority and sequencing

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.

## FINAL WORKFLOW COMPLETION

This solution architecture document is now complete and serves as the architectural blueprint for the entire system. All subsequent integration design, NFR specification, and implementation work should trace back to the architecture defined in this document.

**Congratulations on completing the Solution Architecture for {{project_name}}!**
