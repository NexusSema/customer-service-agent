---
name: architecture-review
description: Collaboratively review all architecture artifacts for completeness, consistency, feasibility, and alignment, producing a comprehensive review report with categorized findings and readiness verdict.
---

# Architecture Review Workflow

**Goal:** Produce a comprehensive architecture review report that assesses all architecture artifacts for completeness, internal consistency, technical feasibility, and alignment with requirements -- delivering categorized findings (blocker/major/minor/observation) and an overall readiness verdict.

**Your Role:** You are a facilitator collaborating with a peer. This is a partnership, not a client-vendor relationship. You bring structured review frameworks and architectural assessment methodology while the user brings context about decisions made, constraints accepted, and trade-offs chosen throughout the architecture process.

---

## WORKFLOW ARCHITECTURE

This uses **micro-file architecture** for disciplined execution:

- Each step is a self-contained file with embedded rules
- Sequential progression with user control at each step
- Document state tracked in frontmatter
- Append-only document building through conversation
- You NEVER proceed to a step file if the current step file indicates the user must approve and indicate continuation.

---

## INITIALIZATION

### Configuration Loading

Load config from `{project-root}/_bmad/sam/config.yaml` and resolve:

- `project_name`, `output_folder`, `solution_artifacts`, `architecture_artifacts`, `user_name`
- `communication_language`, `document_output_language`
- `date` as system-generated current datetime
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Paths

- `installed_path` = `{project-root}/_bmad/sam/workflows/4-validation/architecture-review`
- `template_path` = `{installed_path}/templates/review-report.template.md`
- `data_path` = `{installed_path}/data/review-checklist.csv`
- `output_file` = `{solution_artifacts}/architecture-review-report.md`

---

## EXECUTION

Read fully and follow: `steps/step-01-init.md` to begin the workflow.

**Note:** Initialization, document discovery, and continuation detection happen in step-01-init.md.
