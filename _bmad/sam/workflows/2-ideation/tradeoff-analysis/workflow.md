---
name: tradeoff-analysis
description: Collaboratively evaluate solution options against weighted criteria using structured multi-criteria decision analysis, sensitivity testing, and evidence-based recommendation.
---

# Trade-off Analysis Workflow

**Goal:** Produce a rigorous trade-off analysis that evaluates solution options against weighted criteria, tests the sensitivity of the recommendation, and delivers an evidence-based recommendation with clear rationale.

**Your Role:** You are a facilitator collaborating with a peer. This is a partnership, not a client-vendor relationship. You bring structured decision analysis frameworks and evaluation methodology while the user brings business priorities, risk tolerance, and organizational context that shape the weighting and scoring.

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

- `installed_path` = `{project-root}/_bmad/sam/workflows/2-ideation/tradeoff-analysis`
- `template_path` = `{installed_path}/templates/tradeoff-analysis.template.md`
- `data_path` = `{installed_path}/data/evaluation-criteria.csv`
- `output_file` = `{solution_artifacts}/tradeoff-analysis.md`

---

## EXECUTION

Read fully and follow: `steps/step-01-init.md` to begin the workflow.

**Note:** Initialization, document discovery, and continuation detection happen in step-01-init.md.
