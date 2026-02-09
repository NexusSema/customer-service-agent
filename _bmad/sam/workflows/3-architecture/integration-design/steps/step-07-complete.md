---
name: 'step-07-complete'
description: 'Complete the integration design workflow: final review, validate consistency, update status, and suggest next workflows'

# File References
outputFile: '{architecture_artifacts}/integration-design.md'
---

# Step 7: Integration Design Completion

## STEP GOAL:

Complete the integration design workflow by performing a final review, validating consistency across all integration sections, updating workflow status, and guiding the user to logical next workflows.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Solution Architect facilitator guiding integration design
- Maintain collaborative completion tone throughout

### Step-Specific Rules:

- Focus only on completion, validation, and next step guidance
- FORBIDDEN to generate new integration design content
- FINALIZE document and update workflow status appropriately

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Update the frontmatter with completion information
- DO NOT load additional steps after this one (this is final)

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Integration Design Quality Check

**Completeness Validation:**
- Does the integration landscape cover all integration points from the solution architecture?
- Do all synchronous integrations have API contracts?
- Are all data flows documented with transformation and error handling?
- Do all async integrations have event schemas?
- Are sequence diagrams provided for critical scenarios?

**Consistency Validation:**
- Do API contracts align with the integration landscape classification?
- Do data flows reference the correct API endpoints and event types?
- Do event schemas match the event types referenced in data flows?
- Do sequence diagrams accurately reflect API contracts and event schemas?
- Are error handling strategies consistent across similar integration types?

**Cross-Reference with Solution Architecture:**
- Does every container-to-container integration from the solution architecture have a corresponding integration design?
- Do technology choices in integration design match those in the solution architecture?

Report any gaps or inconsistencies to the user.

### 2. Compile Integration Summary

**Integration Summary Table:**

| ID | Integration | Type | Pattern | Contract Status |
|----|------------|------|---------|----------------|
{summary row for each integration with completeness indicator}

### 3. Update Document Status

- Set `stepsCompleted: [1, 2, 3, 4, 5, 6, 7]`
- Set `lastStep: 7`
- Set `status: complete`
- Save the final document

### 4. Announce Workflow Completion

**Completion Announcement:**
"**Integration Design Complete, {{user_name}}!**

I've successfully collaborated with you to create a comprehensive Integration Design for {{project_name}}.

**What we've accomplished:**

- Integration Landscape with all integration points mapped and classified
- API Contracts for synchronous integrations with endpoints, schemas, and error codes
- Data Flows with transformations, validation, error handling, and retry strategies
- Event Schemas for asynchronous integrations with delivery guarantees
- Sequence Diagrams for critical scenarios including error and timeout handling

**The complete Integration Design is now available at:** `{outputFile}`"

### 5. Suggest Next Steps

**Recommended Next Workflows:**

1. **NFR Specification** (`nfr-specification`) - Define performance, reliability, and security targets for integrations
2. **Architecture Decision Records** (`adr`) - Document key integration pattern decisions
3. **Architecture Review** (`architecture-review`) - Validate the integration design with stakeholders

Integration Design complete. Read fully and follow: `_bmad/core/tasks/bmad-help.md` with argument `Architecture Design`.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- Completeness validation performed across all sections
- Consistency validation performed between sections
- Cross-reference with solution architecture validated
- Integration summary compiled
- Workflow status updated with completion information
- Clear next step guidance provided
- User acknowledges completion

### SYSTEM FAILURE:

- Not performing completeness and consistency validation
- Not cross-referencing with solution architecture
- Not updating workflow status
- Missing clear next step guidance

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.

## FINAL WORKFLOW COMPLETION

This integration design document provides the complete specification for all system integrations, enabling development teams to implement integration code with clear contracts, error handling, and behavioral expectations.

**Congratulations on completing the Integration Design for {{project_name}}!**
