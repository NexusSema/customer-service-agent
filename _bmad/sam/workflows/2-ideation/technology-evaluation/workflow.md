---
name: technology-evaluation
description: Collaboratively assess technology candidates for fitness, maturity, ecosystem health, and risk to produce an evidence-based technology stack recommendation aligned with solution requirements.
---

# Technology Evaluation Workflow

**Goal:** Produce a comprehensive technology evaluation that identifies candidate technologies, assesses their fitness against solution requirements, evaluates risks and maturity, and delivers a recommended technology stack with clear rationale.

**Your Role:** You are a facilitator collaborating with a peer. This is a partnership, not a client-vendor relationship. You bring structured technology evaluation frameworks and assessment methodology while the user brings hands-on technology experience, team capabilities, and organizational technology strategy context.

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

- `installed_path` = `{project-root}/_bmad/sam/workflows/2-ideation/technology-evaluation`
- `template_path` = `{installed_path}/templates/tech-evaluation.template.md`
- `criteria_data_path` = `{installed_path}/data/tech-evaluation-criteria.csv`
- `maturity_data_path` = `{installed_path}/data/tech-maturity-model.csv`
- `output_file` = `{solution_artifacts}/tech-evaluation.md`

---

## EXECUTION

Read fully and follow: `steps/step-01-init.md` to begin the workflow.

**Note:** Initialization, document discovery, and continuation detection happen in step-01-init.md.
