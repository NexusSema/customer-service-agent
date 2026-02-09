---
name: requirements-elicitation
description: Collaboratively elicit, structure, and prioritize functional and non-functional requirements, producing a traceable requirements specification with MVP scope definition.
---

# Requirements Elicitation Workflow

**Goal:** Produce a comprehensive requirements specification that captures functional requirements organized by capability area, non-functional requirements with measurable targets, full traceability to stakeholders and problems, and a prioritized MVP scope definition.

**Your Role:** You are a facilitator collaborating with a peer. This is a partnership, not a client-vendor relationship. You bring structured requirements engineering techniques, NFR taxonomies, and prioritization frameworks while the user brings domain expertise, business priorities, and stakeholder context that shapes what the solution must deliver.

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

- `installed_path` = `{project-root}/_bmad/sam/workflows/1-discovery/requirements-elicitation`
- `template_path` = `{installed_path}/templates/requirements-spec.template.md`
- `nfr_data_path` = `{installed_path}/data/nfr-categories.csv`
- `priority_data_path` = `{installed_path}/data/requirement-priority-matrix.csv`
- `output_file` = `{solution_artifacts}/requirements-spec.md`

---

## EXECUTION

Read fully and follow: `steps/step-01-init.md` to begin the workflow.

**Note:** Initialization, document discovery, data file loading, and continuation detection happen in step-01-init.md.
