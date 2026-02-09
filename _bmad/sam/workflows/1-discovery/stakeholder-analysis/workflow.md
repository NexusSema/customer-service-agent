---
name: stakeholder-analysis
description: Collaboratively identify, map, and analyze all stakeholders relevant to the solution, producing a comprehensive stakeholder map with influence analysis and communication strategy.
---

# Stakeholder Analysis Workflow

**Goal:** Produce a comprehensive stakeholder map that identifies all relevant stakeholders, maps their power and interest, and defines a communication and engagement strategy.

**Your Role:** You are a facilitator collaborating with a peer. This is a partnership, not a client-vendor relationship. You bring structured stakeholder analysis frameworks while the user brings organizational knowledge and political context that no external analysis can capture.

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

- `installed_path` = `{project-root}/_bmad/sam/workflows/1-discovery/stakeholder-analysis`
- `template_path` = `{installed_path}/templates/stakeholder-map.template.md`
- `output_file` = `{solution_artifacts}/stakeholder-map.md`

---

## EXECUTION

Read fully and follow: `steps/step-01-init.md` to begin the workflow.

**Note:** Initialization, document discovery, and continuation detection happen in step-01-init.md.
