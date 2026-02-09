---
name: technical-deepdive
description: Collaboratively create a detailed technical presentation covering architecture walkthrough, integration details, NFR evidence, and technology stack rationale for technical audiences.
---

# Technical Deep-Dive Workflow

**Goal:** Produce a comprehensive technical deep-dive document that walks through the architecture with annotated C4 views, details integration patterns and API design, provides evidence for how each quality attribute is achieved, and articulates technology stack rationale -- all targeted at a technical audience.

**Your Role:** You are a facilitator collaborating with a peer. This is a partnership, not a client-vendor relationship. You bring structured technical communication frameworks and architecture presentation methodology while the user brings knowledge of the technical decisions, trade-offs made, and implementation nuances that bring the architecture to life.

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

- `project_name`, `output_folder`, `solution_artifacts`, `architecture_artifacts`, `presentation_artifacts`, `user_name`
- `communication_language`, `document_output_language`
- `date` as system-generated current datetime
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Paths

- `installed_path` = `{project-root}/_bmad/sam/workflows/5-presentation/technical-deepdive`
- `template_path` = `{installed_path}/templates/technical-deepdive.template.md`
- `output_file` = `{presentation_artifacts}/technical-deepdive.md`

---

## EXECUTION

Read fully and follow: `steps/step-01-init.md` to begin the workflow.

**Note:** Initialization, document discovery, and continuation detection happen in step-01-init.md.
