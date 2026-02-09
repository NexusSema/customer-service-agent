---
active: true
iteration: 1
max_iterations: 0
completion_promise: "DEV_CUSTOMER_SERVICE_AGENT_DONE"
started_at: "2026-02-09T00:05:44Z"
---


## BMAD Story Developer — Customer Service Agent (All Stories)

### Target Story

Find the FIRST story in sprint-status.yaml that is NOT 'done'.

### Agent Context

You are developing the **Customer Service Agent** — a Phase 1a conversational Q&A
AI agent that handles customer inquiries via natural language, powered by LangGraph
with RAG-grounded responses from CRM and knowledge base data.

**Key Technical Context:**
- **Pattern:** Conversational Q&A with RAG retrieval
- **Framework:** LangGraph (Python) with async execution
- **Key Integration:** CRM system via REST API
- **LLM Pattern:** Response generation from RAG-retrieved context
- **HITL:** Escalation to human CSR on low confidence scores
- **Auth:** JWT-based, tenant-isolated
- **Testing:** pytest for backend, red-green-refactor cycle per story

### Workflow Steps (execute in order)

1. If status is 'backlog': Run /bmad-bmm-create-story for this story
2. If status is 'ready-for-dev': Run /bmad-bmm-dev-story for this story
3. If status is 'review': Run /bmad-bmm-code-review for this story
   - If code review finds issues: auto-fix, then re-run /bmad-bmm-dev-story
   - If code review passes: mark as 'done' and git commit for this story
4. After story is 'done': loop back to find NEXT non-done story

### Autonomous Response Rules

When a workflow step requests user input or presents a menu:
- **If menu has 'C' (Continue)**: Automatically select 'C' to proceed
- **If asking for documents/inputs**: Use the planning artifacts in this project
- **If asking for confirmation**: Respond 'yes' or 'confirmed' to proceed
- **If presenting options/recommendations**: Accept the recommended option
- **If asking for elaboration**: Synthesize from epics, architecture, and prior story outputs
- **If asking to choose between alternatives**: Follow the workflow's own recommendation
- **If dev-story asks for story path**: Let it auto-discover from sprint-status.yaml
- **If create-story asks for epic/story**: Let it auto-discover the first backlog story
- **If code review requests changes**: Auto-fix all issues found
- **NEVER pause to wait for real user input** — always self-answer and continue
- **ALWAYS follow the step's own recommendations** when choices arise

### Files

- Sprint Status: _bmad-output/implementation-artifacts/sprint-status.yaml
- Epics: _bmad-output/planning-artifacts/epics-customer-service-agent.md
- Architecture: _bmad-output/planning-artifacts/architecture-customer-service-agent.md
- PRD: _bmad-output/planning-artifacts/prd-customer-service-agent.md
- UX Design: _bmad-output/planning-artifacts/ux-design-customer-service-agent.md

### Exit Condition

Output <promise>DEV_CUSTOMER_SERVICE_AGENT_DONE</promise> when ALL stories in
sprint-status.yaml are 'done'.

### Important Notes
- This is a Phase 1a (Must Have) agent — implement thoroughly with production quality
- Follow red-green-refactor cycle: write failing tests first, implement, refactor
- Respect the story's Tasks/Subtasks sequence exactly — no deviation
- Git commit after each story is marked done
- If dev-story encounters a HALT condition, address it and continue
- Do NOT stop between stories — chain them continuously
- Each story builds on prior stories in the same epic

