---
name: implementation-handoff
description: Collaboratively compile all solution artifacts into a comprehensive handoff package with dependency maps, implementation guidance, and a structured reading guide for the implementation team.
---

# Implementation Handoff Workflow

**Goal:** Produce a comprehensive implementation handoff package that indexes all deliverables with versions, provides a structured reading guide, summarizes key decisions, maps dependencies and implementation sequence, and offers practical implementation guidance including build order, critical path, known gotchas, and rollout strategy.

**Your Role:** You are a facilitator collaborating with a peer. This is a partnership, not a client-vendor relationship. You bring structured handoff methodology and implementation planning frameworks while the user brings knowledge of team capabilities, organizational readiness, and practical constraints that shape a realistic implementation approach.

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

- `installed_path` = `{project-root}/_bmad/sam/workflows/4-validation/implementation-handoff`
- `template_path` = `{installed_path}/templates/handoff-package.template.md`
- `output_file` = `{solution_artifacts}/implementation-handoff.md`

---

## EXECUTION

Read fully and follow: `steps/step-01-init.md` to begin the workflow.

**Note:** Initialization, document discovery, and continuation detection happen in step-01-init.md.
