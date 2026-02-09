---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments: ['tech-evaluation.md', 'requirements-spec.md', 'constraint-landscape.md', 'solution-architecture.md']
workflowType: 'adr'
project_name: 'AI Agentic Platform for Banking'
user_name: 'Hieutran'
date: '2026-02-08'
adr_count: 4
status: 'complete'
completedDate: '2026-02-08'
---

# ADR-001: Agent Orchestration Framework Selection

## Status
**Accepted** — 2026-02-08

**Deciders:** CTO, Platform Engineering Lead, Solution Architect

## Context
The AI Agentic Platform for Banking requires a multi-agent orchestration framework to coordinate specialized banking agents (customer service, loan processing, fraud detection, compliance, advisory) in complex workflows. Key requirements include: stateful workflow execution with durable state, conditional routing between agents, parallel agent execution, human-in-the-loop checkpoints for consequential banking decisions (regulatory requirement RC-06), and agent-to-agent communication. The orchestration framework is the architectural backbone of the platform — this is the most consequential technology decision.

## Decision Drivers
- Banking workflow complexity requiring stateful, multi-step agent graphs with conditional logic
- Human-in-the-loop checkpoint integration (regulatory requirement — non-negotiable)
- State persistence and recovery (conversations cannot be lost mid-workflow)
- Team feasibility within 15-headcount constraint and 12-month timeline
- Community support and ecosystem maturity for long-term maintainability
- Compliance audit trail integration (every agent step must be traceable)

## Considered Options

### Option 1: LangGraph
- **Description:** Purpose-built graph-based agent orchestration from LangChain ecosystem. Defines agent workflows as directed graphs with nodes (agent steps) and edges (transitions). Built-in state management, checkpointing, and human-in-the-loop support.
- **Pros:**
  - Purpose-built for multi-agent orchestration with stateful graphs
  - Native human-in-the-loop checkpoint support (aligns with banking requirement)
  - Durable state persistence with checkpointing and recovery
  - Strong LangChain ecosystem integration (RAG, embeddings, tool use)
  - Active development with growing enterprise adoption
  - Python-native — aligns with AI/ML team skills
- **Cons:**
  - Relatively new (< 2 years); version stability may be a concern
  - Limited enterprise support compared to commercial options
  - Tight coupling with LangChain ecosystem
  - Documentation still maturing

### Option 2: CrewAI
- **Description:** Role-based multi-agent framework focusing on team-like agent collaboration with defined roles, goals, and delegation patterns.
- **Pros:**
  - Simple role-based agent definition — easy to understand
  - Good for straightforward agent collaboration scenarios
  - Growing community
- **Cons:**
  - Limited state management and persistence capabilities
  - No native human-in-the-loop checkpoint support (critical gap for banking)
  - Less flexible for complex conditional workflow routing
  - Simpler architecture may not handle banking workflow complexity

### Option 3: AutoGen (Microsoft)
- **Description:** Multi-agent conversation framework from Microsoft Research. Focuses on conversational agent collaboration with code execution capabilities.
- **Pros:**
  - Strong Microsoft ecosystem backing
  - Good at conversational multi-agent patterns
  - Code execution capabilities
  - Large community
- **Cons:**
  - Conversation-first paradigm less suited for structured banking workflows
  - Limited state persistence and checkpoint capabilities
  - Less mature workflow graph model
  - Microsoft ecosystem dependency

### Option 4: Custom Framework
- **Description:** Build proprietary orchestration framework from scratch tailored to banking requirements.
- **Pros:**
  - Maximum control and customization for banking-specific requirements
  - No external dependency risk
  - Can be optimized for exact use case
- **Cons:**
  - Massive development effort (estimated 3-4 months for base framework)
  - Exceeds team capacity and 12-month timeline constraint
  - All maintenance burden falls on internal team
  - No community ecosystem or shared learning

## Decision Outcome
**Chosen Option: LangGraph**

**Rationale:** LangGraph is the only framework that provides all three critical capabilities: (1) stateful graph-based workflow execution for complex banking processes, (2) native human-in-the-loop checkpoint support required by banking regulations, and (3) durable state persistence for conversation/workflow recovery. CrewAI and AutoGen lack adequate HITL and state management. Custom build is infeasible within timeline and headcount constraints.

## Consequences

**Positive:**
- Native HITL checkpoints directly satisfy regulatory requirement RC-06
- Graph-based workflow model maps cleanly to banking processes (intake → assessment → compliance → decision)
- LangChain ecosystem integration accelerates RAG and LLM integration development
- State persistence enables conversation recovery after failures (reliability requirement)

**Negative:**
- LangGraph version evolution may require migration effort during development
- Tight coupling to LangChain ecosystem limits future framework portability
- Limited enterprise support SLA compared to commercial platforms

**Neutral:**
- Team must invest in LangGraph expertise (training and experimentation during PoC)
- Monitoring integration requires LangFuse/LangSmith rather than framework-native observability
- Python as primary language (positive for AI team, neutral for Java-experienced existing team)

## Review Triggers

| Trigger | Condition | Reassessment Action |
|---------|-----------|-------------------|
| LangGraph major breaking change | Version upgrade requires >2 weeks migration effort | Evaluate migration cost vs alternative framework switch |
| CrewAI or alternative achieves HITL parity | Alternative framework adds native HITL + state persistence | Re-evaluate if alternative offers better banking workflow fit |
| LangGraph project abandonment | Development activity drops significantly; no releases for 6+ months | Evaluate fork viability or migration to alternative |
| Performance bottleneck | LangGraph orchestration adds >500ms overhead consistently | Optimize first; consider lighter-weight orchestration for simple agents |
