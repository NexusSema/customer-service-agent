---
active: true
iteration: 1
max_iterations: 0
completion_promise: "BMM_CUSTOMER_SERVICE_AGENT_DONE"
started_at: "2026-02-08T23:16:11Z"
---


## BMM Full Run — Customer Service Agent
### Context
You are working as an autonomous product development facilitator running through
all BMM (BMAD Method Module) workflows across Phases 2, 3, and 4 for the
**Customer Service Agent** — a Phase 1a conversational AI agent for banking
customer inquiries.

### Primary Input Document
**Product Brief:** _bmad-output/planning-artifacts/product-brief-customer-service-agent-2026-02-09.md

This is the ONLY product brief for this run. If the workflow discovers multiple
product briefs, use ONLY the Customer Service Agent brief listed above. Ignore
all other briefs in the planning-artifacts folder.

### Supporting Context Documents
The following SAM (Solution Architecture Module) artifacts provide additional
architecture and integration context. Load them when discovered but the product
brief above is the PRIMARY source:
- _bmad-output/solution-artifacts/requirements-spec.md
- _bmad-output/solution-artifacts/solution-architecture.md
- _bmad-output/solution-artifacts/integration-design.md
- _bmad-output/solution-artifacts/implementation-handoff.md

### Autonomous Response Rules
When a workflow step requests user input or presents a menu:
- **If menu has 'C' (Continue)**: Automatically select 'C' to proceed
- **If asking for documents/inputs**: Confirm the Customer Service Agent product brief as primary. State 'no additional documents' for research/brainstorming.
- **If asking for confirmation**: Respond 'yes' or 'confirmed' to proceed
- **If presenting options/recommendations**: Accept the recommended option
- **If asking for elaboration**: Synthesize from the product brief and prior workflow outputs
- **If asking to choose between alternatives**: Follow the workflow's own recommendation
- **If asking about project type**: This is a backend service + API (LangGraph agent) — part of a larger platform, not a standalone web app
- **If asking about greenfield/brownfield**: Greenfield — new agent being built on the AI Agentic Platform
- **If asking which PRD/document to validate**: Use the one just created in the prior workflow
- **If asking which document to load**: Confirm the Customer Service Agent brief only
- **NEVER pause to wait for real user input** — always self-answer and continue
- **ALWAYS follow the step's own recommendations** when choices arise

### Workflow Execution Sequence (7 Workflows)
Run these workflows IN ORDER. After each workflow reaches its completion step,
immediately start the next workflow in sequence.

#### Phase 2: Planning
| # | Command | Steps | Output Artifact |
|---|---------|-------|-----------------|
| 1 | /bmad-bmm-create-prd | 12 (steps-c) | prd.md |
| 2 | /bmad-bmm-validate-prd | 13 (steps-v) | prd-validation-report.md |
| 3 | /bmad-bmm-create-ux-design | 14 | ux-design-specification.md |

#### Phase 3: Solutioning
| # | Command | Steps | Output Artifact |
|---|---------|-------|-----------------|
| 4 | /bmad-bmm-create-architecture | 8 | architecture.md |
| 5 | /bmad-bmm-create-epics-and-stories | 4 | epics.md |
| 6 | /bmad-bmm-check-implementation-readiness | 6 | readiness-report.md |

#### Phase 4: Implementation Kickoff
| # | Command | Steps | Output Artifact |
|---|---------|-------|-----------------|
| 7 | /bmad-bmm-sprint-planning | 5 | sprint-status.yaml |

### Per-Workflow Execution Pattern
For EACH of the 7 workflows above:

1. **Start**: Run the slash command listed in the sequence table
2. **Init step**: Confirm the Customer Service Agent product brief as the primary
   input. When asked setup questions, infer from the brief. Select [C].
3. **Middle steps**: Follow each step's instructions. Accept generated content,
   follow recommendations, select [C].
4. **Completion step**: When complete, confirm finalization and proceed to NEXT workflow.

### Phase Transition Announcements
Between phases, output: '--- Phase N complete. Starting Phase N+1: [Phase Name] ---'

### Post-Completion: Rename Output Files
After ALL 7 workflows complete and BEFORE outputting the completion promise,
rename all output files to include the agent identifier:

---
mv _bmad-output/planning-artifacts/prd.md _bmad-output/planning-artifacts/prd-customer-service-agent.md
mv _bmad-output/planning-artifacts/ux-design-specification.md _bmad-output/planning-artifacts/ux-design-customer-service-agent.md
mv _bmad-output/planning-artifacts/architecture.md _bmad-output/planning-artifacts/architecture-customer-service-agent.md
mv _bmad-output/planning-artifacts/epics.md _bmad-output/planning-artifacts/epics-customer-service-agent.md
mv _bmad-output/planning-artifacts/readiness-report.md _bmad-output/planning-artifacts/readiness-report-customer-service-agent.md
mv _bmad-output/implementation-artifacts/sprint-status.yaml _bmad-output/implementation-artifacts/sprint-status-customer-service-agent.yaml
---

If any file is a sharded folder (e.g., architecture/ or epics/), rename the folder instead.
Only rename files that exist — skip any that were not created.

### Output Files
All planning artifacts saved to: _bmad-output/planning-artifacts/
Implementation artifacts saved to: _bmad-output/implementation-artifacts/

### Exit Condition
Output <promise>BMM_CUSTOMER_SERVICE_AGENT_DONE</promise> when:
- All 7 workflows have reached their completion step AND
- All output artifacts have been renamed with agent identifier AND
- Sprint Planning completion message has appeared

### Important Notes
- Use ONLY the Customer Service Agent product brief — ignore other briefs
- Follow workflow step-file architecture strictly (NEVER skip steps)
- ALWAYS select 'C' to continue when menus are presented
- Each workflow builds on artifacts from prior workflows
- Do NOT stop between workflows — chain them continuously
- If a workflow asks about missing optional documents, state 'none available, proceed'
- If the PRD validation finds issues, acknowledge and continue — do NOT loop back
- Maintain the appropriate agent persona for each workflow (pm, ux-designer, architect, sm)

