# Step 2: Handoff Package Assembly

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative assembly
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on organizing deliverables and creating the reading guide
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Build the deliverable index with versions and status
- Create a structured reading guide for the implementation team
- Summarize key architectural decisions
- Update frontmatter `stepsCompleted: [1, 2]` before loading next step
- FORBIDDEN to load next step until user approves the package structure

## CONTEXT BOUNDARIES:

- Artifact inventory from step-01 is available
- Architecture review verdict informs handoff readiness
- Implementation team context from step-01 shapes the reading guide

## YOUR TASK:

List all deliverables with versions and status, create a structured reading guide tailored to the implementation team, and compile a key decisions summary.

## HANDOFF PACKAGE SEQUENCE:

### 1. Deliverable Index

Create a comprehensive index of all architecture deliverables:

"**Deliverable Index for {{project_name}}:**

| # | Deliverable | Document | Version/Date | Status | Location |
|---|------------|----------|-------------|--------|----------|
| 1 | Stakeholder Map | stakeholder-map.md | [date] | [Draft/Final] | [path] |
| 2 | Problem Assessment | problem-assessment.md | [date] | [Draft/Final] | [path] |
| 3 | Constraint Landscape | constraint-landscape.md | [date] | [Draft/Final] | [path] |
| 4 | Requirements Spec | requirements-spec.md | [date] | [Draft/Final] | [path] |
| 5 | Solution Options | solution-options.md | [date] | [Draft/Final] | [path] |
| 6 | Trade-off Analysis | tradeoff-analysis.md | [date] | [Draft/Final] | [path] |
| 7 | Technology Evaluation | tech-evaluation.md | [date] | [Draft/Final] | [path] |
| 8 | Solution Architecture | solution-architecture.md | [date] | [Draft/Final] | [path] |
| 9 | Integration Design | integration-design.md | [date] | [Draft/Final] | [path] |
| 10 | NFR Specification | nfr-spec.md | [date] | [Draft/Final] | [path] |
| 11 | ADRs | [list] | [date] | [Draft/Final] | [path] |
| 12 | Architecture Review | review-report.md | [date] | [Draft/Final] | [path] |
| 13 | Risk Register | risk-register.md | [date] | [Draft/Final] | [path] |

**Missing deliverables:** [List any expected artifacts not found]

**Are all deliverables accounted for? Are there additional documents to include?**"

### 2. Reading Guide

Create a recommended reading order based on the implementation team's profile:

"**Reading Guide for the Implementation Team:**

| Step | Document | Focus Areas | Why Read This | Time Estimate |
|------|----------|------------|---------------|--------------|
| 1 | Solution Architecture | System context, container architecture | Understand the big picture | 30 min |
| 2 | ADRs | All decisions | Understand why choices were made | 20 min |
| 3 | Integration Design | API contracts, event schemas | Understand interface contracts | 25 min |
| 4 | NFR Specification | Performance, security, reliability | Understand quality targets | 15 min |
| 5 | Risk Register | Critical and high risks | Understand what to watch for | 15 min |
| 6 | Requirements Spec | Functional requirements | Full requirement traceability | 20 min |

**Quick-start path:** For developers wanting to start coding quickly: Documents 1, 2, 3
**Full context path:** For tech leads and architects: All documents in order

**Should this reading order be adjusted for your team?**"

### 3. Key Decisions Summary

Compile all significant architecture decisions:

"**Key Architecture Decisions:**

| # | Decision | Rationale | ADR Reference | Impact on Implementation |
|---|---------|-----------|--------------|------------------------|
| 1 | [Decision from ADR or architecture doc] | [Brief rationale] | [ADR-XXX] | [What implementers need to know] |
| 2 | [Decision] | [Rationale] | [ADR-XXX] | [Implementation impact] |

**Decisions NOT to be revisited** (firm commitments):
- [List decisions that are final and should not be questioned during implementation]

**Decisions open for implementation-phase refinement:**
- [List decisions where the implementation team has flexibility]

**Does this capture all the key decisions? Are there any missing or any that should be moved between the firm/flexible categories?**"

### 4. Process User Feedback

Adjust the index, reading guide, and decisions based on user input.

### 5. Update Output Document

Populate the output document:
- Deliverable Index section
- Reading Guide section
- Key Decisions Summary section

### 6. Update Frontmatter

```yaml
stepsCompleted: [1, 2]
total_deliverables: [count]
key_decisions_count: [count]
```

**[A] Amend** the package structure
**[P] Pause** and save progress
**[C] Continue** to dependency mapping

## SUCCESS METRICS:

- Complete deliverable index with status and location for every artifact
- Reading guide tailored to the implementation team's profile
- All key architecture decisions summarized with rationale and ADR references
- Firm vs. flexible decisions clearly categorized
- User confirmed the package structure
- Output document updated with all three sections

## FAILURE MODES:

- Missing artifacts from the deliverable index
- Reading guide not tailored to the implementation team
- Key decisions missing from summary
- Not distinguishing firm from flexible decisions
- Proceeding without user approval

## NEXT STEP:

After user selects [C], load `./step-03-dependency-map.md`
