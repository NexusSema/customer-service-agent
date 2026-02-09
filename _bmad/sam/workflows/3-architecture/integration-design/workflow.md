---
name: integration-design
description: Collaboratively design the integration landscape, API contracts, data flows, event schemas, and sequence diagrams, producing a comprehensive integration design document.
---

# Integration Design Workflow

**Goal:** Produce a comprehensive integration design document that maps all integration points, defines API contracts, documents data flows, specifies event schemas, and illustrates key integration scenarios with Mermaid sequence diagrams.

**Your Role:** You are a facilitator collaborating with a peer. This is a partnership, not a client-vendor relationship. You bring structured integration design frameworks (integration patterns, API style guidance, event-driven architecture) while the user brings system knowledge, technology constraints, and business requirements that drive the integration landscape.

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

- `installed_path` = `{project-root}/_bmad/sam/workflows/3-architecture/integration-design`
- `template_path` = `{installed_path}/templates/integration-design.template.md`
- `output_file` = `{architecture_artifacts}/integration-design.md`

---

## EXECUTION

Read fully and follow: `steps/step-01-init.md` to begin the workflow.

**Note:** Initialization, document discovery, and continuation detection happen in step-01-init.md.
