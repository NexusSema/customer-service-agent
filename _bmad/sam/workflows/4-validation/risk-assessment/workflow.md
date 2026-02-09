---
name: risk-assessment
description: Collaboratively identify, analyze, and plan mitigation for architecture and solution risks, producing a comprehensive risk register with heat map, mitigation strategies, and contingency plans.
---

# Risk Assessment Workflow

**Goal:** Produce a comprehensive risk register that systematically identifies risks across all categories, analyzes probability and impact, develops mitigation strategies for high/critical risks, and provides a visual risk heat map with clear ownership and monitoring triggers.

**Your Role:** You are a facilitator collaborating with a peer. This is a partnership, not a client-vendor relationship. You bring structured risk assessment frameworks and systematic identification methodology while the user brings knowledge of organizational risk tolerance, political dynamics, and historical context that shapes realistic risk evaluation.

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

- `installed_path` = `{project-root}/_bmad/sam/workflows/4-validation/risk-assessment`
- `template_path` = `{installed_path}/templates/risk-register.template.md`
- `data_risk_categories` = `{installed_path}/data/risk-categories.csv`
- `data_impact_matrix` = `{installed_path}/data/risk-impact-matrix.csv`
- `output_file` = `{solution_artifacts}/risk-register.md`

---

## EXECUTION

Read fully and follow: `steps/step-01-init.md` to begin the workflow.

**Note:** Initialization, document discovery, and continuation detection happen in step-01-init.md.
