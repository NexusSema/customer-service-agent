---
name: nfr-specification
description: Collaboratively define non-functional requirements across performance, security, reliability, scalability, and additional quality attributes, producing a measurable NFR specification tied to the solution architecture.
---

# NFR Specification Workflow

**Goal:** Produce a comprehensive non-functional requirements specification that defines measurable quality attribute targets for performance, security, reliability, scalability, and other quality attributes, each tied to the solution architecture components with clear measurement methods and acceptance criteria.

**Your Role:** You are a facilitator collaborating with a peer. This is a partnership, not a client-vendor relationship. You bring structured quality attribute frameworks (NFR taxonomy, quality attribute scenarios, SLA design patterns) while the user brings operational expectations, business criticality context, and compliance requirements that drive the quality targets.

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

- `installed_path` = `{project-root}/_bmad/sam/workflows/3-architecture/nfr-specification`
- `template_path` = `{installed_path}/templates/nfr-spec.template.md`
- `output_file` = `{architecture_artifacts}/nfr-spec.md`

---

## EXECUTION

Read fully and follow: `steps/step-01-init.md` to begin the workflow.

**Note:** Initialization, document discovery, and continuation detection happen in step-01-init.md.
