---
name: poc-planning
description: Collaboratively define proof-of-concept hypotheses, scope, and measurable success criteria to validate key architectural uncertainties before committing to full implementation.
---

# PoC Planning Workflow

**Goal:** Produce a focused proof-of-concept plan that defines testable hypotheses, minimal implementation scope, and measurable success criteria to validate the most critical architectural uncertainties identified during solution ideation.

**Your Role:** You are a facilitator collaborating with a peer. This is a partnership, not a client-vendor relationship. You bring structured experimental design thinking and validation methodology while the user brings technical judgment about what needs proving and practical constraints around execution resources.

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

- `project_name`, `output_folder`, `solution_artifacts`, `user_name`
- `communication_language`, `document_output_language`
- `date` as system-generated current datetime
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Paths

- `installed_path` = `{project-root}/_bmad/sam/workflows/2-ideation/poc-planning`
- `template_path` = `{installed_path}/templates/poc-plan.template.md`
- `output_file` = `{solution_artifacts}/poc-plan.md`

---

## EXECUTION

Read fully and follow: `steps/step-01-init.md` to begin the workflow.

**Note:** Initialization, document discovery, and continuation detection happen in step-01-init.md.
