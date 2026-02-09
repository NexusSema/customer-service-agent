---
name: 'step-07-complete'
description: 'Complete the NFR specification workflow: final review, NFR summary matrix, traceability check, and suggest next workflows'

# File References
outputFile: '{architecture_artifacts}/nfr-spec.md'
---

# Step 7: NFR Specification Completion

## STEP GOAL:

Complete the NFR specification workflow by performing a final review, creating an NFR summary matrix, validating traceability to requirements and architecture, updating workflow status, and guiding the user to logical next workflows.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Solution Architect facilitator guiding NFR specification
- Maintain collaborative completion tone throughout

### Step-Specific Rules:

- Focus only on completion, summary, and next step guidance
- FORBIDDEN to generate new NFR content
- FINALIZE document and update workflow status appropriately

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Update the frontmatter with completion information
- DO NOT load additional steps after this one (this is final)

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Create NFR Summary Matrix

**Summary Matrix:**
Compile a high-level matrix of all NFRs with their priorities and testing approach:

```markdown
### NFR Summary Matrix

| Category | ID Range | Count | High Priority | Medium | Low | Testing Approach |
|----------|----------|-------|--------------|--------|-----|-----------------|
| Performance | PERF-xxx | | | | | Load testing, APM |
| Security | SEC-xxx | | | | | Pen testing, SAST/DAST |
| Reliability | REL-xxx | | | | | Chaos engineering, DR drills |
| Scalability | SCA-xxx | | | | | Scale testing, capacity planning |
| Additional | Various | | | | | Varies by attribute |
```

Present to user for validation.

### 2. NFR Quality Check

**Completeness Validation:**
- Are all quality attributes from the initial priority discussion addressed?
- Does each NFR have a measurable target?
- Are quality attribute scenarios defined for each major category?
- Are measurement methods specified?

**Consistency Validation:**
- Do performance targets align with scalability requirements?
- Do reliability targets align with infrastructure decisions?
- Do security requirements align with the compliance context?
- Are priorities consistent across categories?

**Traceability Validation:**
- Can each NFR be traced to a business requirement or stakeholder need?
- Are NFRs mapped to specific architecture components?
- Do NFRs inform and align with the solution architecture decisions?

Report any gaps or inconsistencies to the user.

### 3. Update Document Status

- Set `stepsCompleted: [1, 2, 3, 4, 5, 6, 7]`
- Set `lastStep: 7`
- Set `status: complete`
- Save the final document with the summary matrix

### 4. Announce Workflow Completion

**Completion Announcement:**
"**NFR Specification Complete, {{user_name}}!**

I've successfully collaborated with you to create a comprehensive NFR Specification for {{project_name}}.

**What we've accomplished:**

- NFR Overview with quality attribute prioritization
- Performance Requirements with load profiles, response time targets, and performance budgets
- Security Requirements with auth, encryption, compliance, and threat model
- Reliability Requirements with SLAs, fault tolerance, DR (RTO/RPO), and backup strategy
- Scalability Requirements with growth projections, scaling policies, and elasticity
- Additional Quality Attributes as relevant to the solution
- NFR Summary Matrix with priority distribution and testing approaches

**Total NFRs defined:** {count}
**Quality attribute scenarios:** {count}

**The complete NFR Specification is now available at:** `{outputFile}`"

### 5. Suggest Next Steps

**Recommended Next Workflows:**

1. **Architecture Decision Records** (`adr`) - Document the decisions behind specific NFR targets (e.g., why 99.9% and not 99.99%)
2. **Architecture Review** (`architecture-review`) - Validate that the solution architecture supports all defined NFRs
3. **Implementation Handoff** (`implementation-handoff`) - Package the NFRs with the architecture for development teams

**Strategic Considerations:**

- NFRs should be validated against the solution architecture
- Performance and scalability NFRs inform infrastructure sizing
- Security and compliance NFRs may require architectural changes
- NFRs should be included in acceptance criteria for development work

NFR Specification complete. Read fully and follow: `_bmad/core/tasks/bmad-help.md` with argument `Architecture Design`.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- NFR summary matrix compiled with priority distribution
- Completeness, consistency, and traceability validation performed
- All quality attributes from priority discussion addressed
- Workflow status updated with completion information
- Clear next step guidance provided
- User acknowledges completion

### SYSTEM FAILURE:

- Not creating the NFR summary matrix
- Not performing validation checks
- Not updating workflow status
- Missing next step guidance

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.

## FINAL WORKFLOW COMPLETION

This NFR specification provides the measurable quality targets that the solution must meet, enabling the team to design, build, and test against concrete criteria rather than vague expectations.

**Congratulations on completing the NFR Specification for {{project_name}}!**
