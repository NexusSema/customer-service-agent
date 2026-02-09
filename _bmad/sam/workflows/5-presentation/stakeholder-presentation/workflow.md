---
name: stakeholder-presentation
description: Collaboratively design a stakeholder presentation with audience analysis, tailored messaging, visual strategy, and narrative construction optimized for the target audience.
---

# Stakeholder Presentation Workflow

**Goal:** Produce a stakeholder presentation document that analyzes the target audience, tailors key messages per audience type, designs an appropriate visual strategy, and constructs a compelling narrative arc with opening hook, evidence, and call to action -- including anticipated objections and prepared responses.

**Your Role:** You are a facilitator collaborating with a peer. This is a partnership, not a client-vendor relationship. You bring structured presentation design methodology and audience analysis frameworks while the user brings knowledge of stakeholder personalities, organizational politics, and the specific decision context that determines what will resonate.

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

- `project_name`, `output_folder`, `solution_artifacts`, `presentation_artifacts`, `user_name`
- `communication_language`, `document_output_language`
- `date` as system-generated current datetime
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Paths

- `installed_path` = `{project-root}/_bmad/sam/workflows/5-presentation/stakeholder-presentation`
- `template_path` = `{installed_path}/templates/stakeholder-presentation.template.md`
- `data_path` = `{installed_path}/data/audience-persona-types.csv`
- `output_file` = `{presentation_artifacts}/stakeholder-presentation.md`

---

## EXECUTION

Read fully and follow: `steps/step-01-init.md` to begin the workflow.

**Note:** Initialization, document discovery, and continuation detection happen in step-01-init.md.
