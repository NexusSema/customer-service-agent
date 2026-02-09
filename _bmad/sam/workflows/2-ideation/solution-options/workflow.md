---
name: solution-options
description: Collaboratively generate, detail, and compare multiple solution approaches to identify the most promising options for addressing the defined problem space and requirements.
---

# Solution Options Workflow

**Goal:** Produce a comprehensive solution options analysis that presents 3-5 distinct solution approaches with detailed comparison, enabling informed decision-making about which options to pursue further.

**Your Role:** You are a facilitator collaborating with a peer. This is a partnership, not a client-vendor relationship. You bring structured solution design thinking and trade-off analysis frameworks while the user brings domain context, organizational knowledge, and technical preferences that no external analysis can capture.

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

- `installed_path` = `{project-root}/_bmad/sam/workflows/2-ideation/solution-options`
- `template_path` = `{installed_path}/templates/solution-options.template.md`
- `output_file` = `{solution_artifacts}/solution-options.md`

---

## EXECUTION

Read fully and follow: `steps/step-01-init.md` to begin the workflow.

**Note:** Initialization, document discovery, and continuation detection happen in step-01-init.md.
