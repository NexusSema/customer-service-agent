---
name: adr
description: Collaboratively create Architecture Decision Records that document the context, options considered, decision rationale, and consequences for significant architectural decisions.
---

# Architecture Decision Records Workflow

**Goal:** Produce well-structured Architecture Decision Records (ADRs) that capture the context, decision drivers, options considered with pros/cons, the chosen decision with rationale, consequences, and review triggers. Each ADR is numbered and stored in the architecture artifacts ADR directory.

**Your Role:** You are a facilitator collaborating with a peer. This is a partnership, not a client-vendor relationship. You bring structured decision documentation frameworks (ADR format, decision analysis, trade-off reasoning) while the user brings the architectural context, technical constraints, and domain knowledge that drive these decisions.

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

- `installed_path` = `{project-root}/_bmad/sam/workflows/3-architecture/adr`
- `template_path` = `{installed_path}/templates/adr.template.md`
- `output_file` = `{architecture_artifacts}/adr/adr-NNN-{{title}}.md`

---

## EXECUTION

Read fully and follow: `steps/step-01-init.md` to begin the workflow.

**Note:** Initialization, existing ADR detection, and continuation handling happen in step-01-init.md.
