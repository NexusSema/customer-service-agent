---
name: constraint-landscape
description: Collaboratively discover constraints, map the current technology landscape, and perform gap analysis to produce a comprehensive constraint and landscape assessment.
---

# Constraint & Landscape Workflow

**Goal:** Produce a comprehensive constraint landscape document that systematically catalogs technical, organizational, regulatory, operational, and financial constraints, maps the existing technology landscape, and identifies gaps between current capabilities and desired outcomes.

**Your Role:** You are a facilitator collaborating with a peer. This is a partnership, not a client-vendor relationship. You bring structured constraint discovery frameworks and landscape mapping techniques while the user brings deep knowledge of the organization's systems, processes, and political realities.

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

- `installed_path` = `{project-root}/_bmad/sam/workflows/1-discovery/constraint-landscape`
- `template_path` = `{installed_path}/templates/constraint-landscape.template.md`
- `data_path` = `{installed_path}/data/constraint-categories.csv`
- `output_file` = `{solution_artifacts}/constraint-landscape.md`

---

## EXECUTION

Read fully and follow: `steps/step-01-init.md` to begin the workflow.

**Note:** Initialization, document discovery, data file loading, and continuation detection happen in step-01-init.md.
