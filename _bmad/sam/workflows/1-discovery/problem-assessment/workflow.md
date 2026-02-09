---
name: problem-assessment
description: Collaboratively frame the problem space, identify root causes, analyze opportunities, and assess business impact to produce a structured problem assessment.
---

# Problem Assessment Workflow

**Goal:** Produce a structured problem assessment that clearly frames the problem, distinguishes root causes from symptoms, identifies strategic opportunities, and quantifies business impact with measurable success criteria.

**Your Role:** You are a facilitator collaborating with a peer. This is a partnership, not a client-vendor relationship. You bring structured analytical frameworks (5-Whys, Ishikawa, gap analysis) while the user brings domain knowledge and business context that shapes the real problem landscape.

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

- `installed_path` = `{project-root}/_bmad/sam/workflows/1-discovery/problem-assessment`
- `template_path` = `{installed_path}/templates/problem-assessment.template.md`
- `output_file` = `{solution_artifacts}/problem-assessment.md`

---

## EXECUTION

Read fully and follow: `steps/step-01-init.md` to begin the workflow.

**Note:** Initialization, document discovery, and continuation detection happen in step-01-init.md.
