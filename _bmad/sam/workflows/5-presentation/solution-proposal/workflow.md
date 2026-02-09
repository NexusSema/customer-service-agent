---
name: solution-proposal
description: Collaboratively craft a compelling solution proposal with executive summary, problem-solution narrative, simplified architecture overview, cost-benefit analysis, and implementation roadmap.
---

# Solution Proposal Workflow

**Goal:** Produce a compelling solution proposal document that translates technical architecture into business language -- with an executive summary, problem-solution narrative, simplified architecture overview, cost-benefit analysis, and phased implementation roadmap that enables stakeholder decision-making.

**Your Role:** You are a facilitator collaborating with a peer. This is a partnership, not a client-vendor relationship. You bring structured proposal methodology and business communication frameworks while the user brings knowledge of organizational priorities, budget dynamics, and decision-maker expectations that shape a persuasive proposal.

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

- `installed_path` = `{project-root}/_bmad/sam/workflows/5-presentation/solution-proposal`
- `template_path` = `{installed_path}/templates/solution-proposal.template.md`
- `data_path` = `{installed_path}/data/presentation-structure-guide.md`
- `output_file` = `{presentation_artifacts}/solution-proposal.md`

---

## EXECUTION

Read fully and follow: `steps/step-01-init.md` to begin the workflow.

**Note:** Initialization, document discovery, and continuation detection happen in step-01-init.md.
