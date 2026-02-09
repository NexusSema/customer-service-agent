---
stepsCompleted: [1, 2, 3, 4, 5]
inputDocuments: ['requirements-spec.md', 'constraint-landscape.md', 'solution-options.md', 'tradeoff-analysis.md', 'tech-evaluation.md']
workflowType: 'poc-planning'
project_name: 'AI Agentic Platform for Banking'
user_name: 'Hieutran'
date: '2026-02-08'
hypotheses: 5
poc_duration_weeks: 6
status: 'complete'
completedDate: '2026-02-08'
---

# PoC Plan

_AI Agentic Platform for Banking — Proof of Concept plan to validate key technical and business hypotheses before full platform commitment._

## PoC Context

**Objective:** Validate that LangGraph + RAG can deliver a banking agent (loan processing) that meets accuracy, latency, compliance, and explainability requirements in a controlled environment.

**Key Uncertainty:** Can an LLM-powered agent, grounded in banking policy documents via RAG, make accurate loan eligibility assessments with full audit trail and explainability within the 3-second latency budget?

**Sponsoring Stakeholder:** CTO (technical validation) and CCO (compliance validation)

**Related Decisions:** Solution Option B (Hybrid Platform) selected per tradeoff analysis; technology stack defined in tech-evaluation.md

---

## Hypotheses

| ID | Hypothesis | Validation Approach | Expected Outcome |
|----|-----------|--------------------|-----------------|
| H1 | LangGraph can orchestrate a multi-step loan processing workflow with state persistence, conditional routing, and HITL checkpoints | Build a 5-step loan workflow graph (intake → eligibility → document check → compliance → decision) with HITL at decision step | Workflow executes end-to-end with state persisted across steps; HITL checkpoint pauses workflow and resumes after approval; <10% orchestration overhead on total latency |
| H2 | RAG retrieval over banking policy documents achieves >90% relevance accuracy for loan eligibility queries | Ingest 50+ lending policy documents; build golden test set of 100 eligibility queries with known-correct retrieved passages; measure relevance | >90% relevance score on golden test set; retrieval latency P95 <500ms; correct policy sections retrieved for diverse query types |
| H3 | Claude (via Bedrock) can produce accurate loan eligibility assessments when grounded in RAG-retrieved policy context | Feed RAG-retrieved policy context + loan application data to Claude; compare agent decisions against 50 historical manual decisions | >95% agreement with manual decisions on clear-cut cases; >85% agreement on edge cases; every decision includes cited policy references |
| H4 | End-to-end agent latency (orchestration + retrieval + LLM inference) stays within 3-second P95 budget | Measure end-to-end latency across 1,000 simulated loan queries through the full LangGraph → RAG → LLM → response pipeline | P95 <3 seconds; P50 <2 seconds; latency breakdown shows no single component >50% of budget |
| H5 | Agent decisions can be fully traced and explained in a format acceptable for compliance audit | Capture complete decision trace (input, retrieved docs, reasoning, output, confidence) and present to compliance team for acceptability review | Compliance team confirms trace provides sufficient evidence for audit; decision reasoning is human-readable; source citations are accurate |

---

## Scope

### Build (Implement and Test)

| Item | Description | Rationale |
|------|------------|-----------|
| LangGraph loan workflow | 5-step directed graph: intake → eligibility assessment → document completeness check → compliance verification → decision (with HITL) | Core hypothesis (H1) — validates orchestration capability for banking workflow complexity |
| RAG pipeline (basic) | Document ingestion (PDF/DOCX) → chunking → embedding (Cohere) → Qdrant vector storage → retrieval API | Core hypothesis (H2) — validates knowledge retrieval quality and latency |
| LLM integration | Claude Sonnet 4.5 via AWS Bedrock with prompt templates for eligibility assessment | Core hypothesis (H3) — validates reasoning accuracy when grounded in RAG context |
| Audit trail capture | Log every step: inputs, retrieved documents, LLM prompt/response, confidence score, decision output | Core hypothesis (H5) — validates compliance audit trail completeness |
| Latency instrumentation | OpenTelemetry tracing across all pipeline stages; latency dashboard | Core hypothesis (H4) — validates end-to-end performance budget |
| HITL checkpoint (basic) | Workflow pause at decision step; CLI/API-based approval; resume on approval | H1 — validates HITL integration with LangGraph state management |
| Golden test dataset | 100 loan eligibility queries with known-correct answers and policy references | Required for H2 and H3 validation — accuracy measurement baseline |

### Mock (Simulate with Stubs)

| Item | Description | Rationale |
|------|------------|-----------|
| CBS integration | Mock CBS API returning synthetic customer/account data for loan applications | CBS integration is real-world dependency but not the hypothesis being tested; synthetic data sufficient |
| CRM integration | Mock CRM API returning synthetic customer profile data | Same — integration pattern validation deferred to implementation phase |
| PII tokenization | Use synthetic data without real PII; mock tokenization service | PII handling is critical but can be validated with synthetic data in PoC |
| Multi-user concurrency | Simulate concurrent sessions with load testing tools (k6/Locust) | Concurrency testing validates H4 under load but doesn't require real users |
| HITL UI | CLI/API-based approval instead of production-grade web UI | HITL logic is the hypothesis; UI is implementation detail |
| Authentication/RBAC | Skip authentication; single-user PoC environment | Security is critical for production but not relevant for PoC hypothesis validation |

### Skip (Out of Scope for PoC)

| Item | Description | Rationale for Exclusion |
|------|------------|------------------------|
| Customer Service Agent | Not part of PoC — focus on loan processing only | PoC validates platform capability with one agent; other agents share same infrastructure |
| Fraud Detection Agent | Not part of PoC | Same — validates with loan agent, extrapolate to others |
| Compliance Agent | Not part of PoC | Same |
| Advisory Agent | Not part of PoC | Same |
| Knowledge Graph (Neo4j) | Deferred to Phase 2 in tech evaluation | Not required for loan eligibility assessment; adds complexity without validating core hypotheses |
| Multi-region deployment | Not needed for PoC | DR and multi-region are production concerns; single-region PoC is sufficient |
| Production-grade monitoring | Basic instrumentation only | Full LangFuse/Datadog integration is implementation phase work |
| Agent A/B testing | Not applicable in PoC | Single agent version; A/B is production optimization |
| Hybrid search (vector + BM25) | Pure vector search for PoC | Validate basic RAG quality first; hybrid search is optimization |

---

## Success Criteria

| ID | Criterion | Measurement Method | Threshold | Result |
|----|----------|-------------------|-----------|--------|
| SC-1 | LangGraph workflow completion rate | Workflow execution logs — successful end-to-end completions / total attempts | >95% successful completion (no orchestration failures) | TBD |
| SC-2 | HITL checkpoint functionality | Workflow pause/resume test cases — checkpoint triggered, approval processed, workflow resumed | 100% of HITL checkpoints correctly pause and resume workflow with full context preservation | TBD |
| SC-3 | RAG retrieval relevance | Golden test set evaluation — relevant documents retrieved / expected documents | >90% relevance score on 100-query golden test set | TBD |
| SC-4 | RAG retrieval latency | OpenTelemetry trace data — vector search + retrieval duration | P95 <500ms; P50 <300ms | TBD |
| SC-5 | Loan eligibility accuracy | Agent decisions compared to 50 historical manual decisions | >95% agreement on clear-cut cases; >85% on edge cases | TBD |
| SC-6 | Decision explainability | Compliance team review of 20 sampled decision traces | Compliance team rates ≥80% of traces as "audit-sufficient" | TBD |
| SC-7 | End-to-end latency | OpenTelemetry end-to-end trace — request to final response | P95 <3 seconds; P50 <2 seconds | TBD |
| SC-8 | Source citation accuracy | Manual verification of policy citations in agent decisions | >95% of citations correctly reference the relevant policy section | TBD |

---

## Decision Framework

| Outcome Scenario | Condition | Decision |
|-----------------|-----------|----------|
| **Full Go** | All 8 success criteria met or exceeded | Proceed to full implementation with Option B (Hybrid Platform); confidence is high |
| **Conditional Go** | 6-7 criteria met; remaining criteria close to threshold with clear remediation path | Proceed with implementation; address gaps in early sprints; extend PoC for specific gap areas if needed |
| **Pivot** | <6 criteria met OR any critical failure (SC-5 accuracy <80%, SC-6 compliance rejection, SC-7 latency >5s) | Re-evaluate technology choices; consider Option A (more custom) if managed services are the issue; consider different LLM or RAG approach |
| **No Go** | Fundamental hypothesis failure — LLM cannot produce accurate banking decisions even with RAG grounding | Re-scope to narrow use cases where LLM accuracy is sufficient; consider non-LLM approaches for high-stakes decisions; human-assisted rather than agent-driven |

---

## Timeline & Resources

### Timeline

| Phase | Duration | Start | End | Deliverable |
|-------|----------|-------|-----|-------------|
| Setup & Infrastructure | 1 week | Week 1 | Week 1 | K8s environment, Qdrant instance, Bedrock access, development environment |
| Document Ingestion & RAG | 1.5 weeks | Week 2 | Week 3 (mid) | 50+ lending policy documents ingested, embedded, indexed; retrieval API operational |
| Golden Test Dataset | 0.5 weeks | Week 3 (mid) | Week 3 (end) | 100 test queries with expected answers and policy references |
| LangGraph Workflow + LLM | 1.5 weeks | Week 4 | Week 5 (mid) | 5-step loan workflow operational; Claude integration working; HITL checkpoint functional |
| Instrumentation & Testing | 1 week | Week 5 (mid) | Week 6 (mid) | Latency instrumentation; golden test evaluation; load testing; audit trail validation |
| Compliance Review & Report | 0.5 weeks | Week 6 (mid) | Week 6 (end) | Compliance team reviews 20 decision traces; PoC report with all success criteria results |

**Total Duration: 6 weeks**

### Resources

| Role | Person / Assignment | Allocation | Duration |
|------|-------------------|-----------|----------|
| AI/ML Engineer (LangGraph + LLM) | Hire #1 or vendor consultant | 100% | 6 weeks |
| Data Engineer (RAG pipeline) | Hire #2 or vendor consultant | 100% | 4 weeks (weeks 1-4) |
| Platform Engineer (Infrastructure) | Internal or vendor | 50% | 2 weeks (week 1-2) |
| Domain SME — Lending | Head of Lending Operations (internal) | 25% | 3 weeks (weeks 2-4) — golden test set, accuracy validation |
| Compliance Reviewer | Senior Compliance Analyst (internal) | 10% | 1 week (week 6) — audit trail review |
| PoC Lead / Architect | Platform Engineering Lead or Solution Architect | 50% | 6 weeks |

**Total Effort:** ~15 person-weeks

### Budget

| Item | Estimated Cost |
|------|---------------|
| AWS Infrastructure (EKS, Bedrock, Qdrant Cloud) | $3-5K for 6-week PoC |
| Vendor consultant (AI/ML Engineer) — if hired externally | $30-50K for 6 weeks |
| Internal staff time (opportunity cost) | Internal — no incremental budget |
| **Total PoC Budget** | **$35-55K** (excluding internal staff) |

### PoC → Production Transition Plan

If PoC succeeds (Full Go or Conditional Go):
1. **Week 7-8:** PoC findings report → CTO and CCO review → Go/No-Go decision
2. **Week 9:** Begin full team hiring (ramp to 12-15 by month 3)
3. **Week 10:** Procurement kick-off for production-grade managed services
4. **Week 11-12:** Architecture review with Technology Governance Board
5. **Month 3:** Full implementation sprint 1 begins (building on PoC foundations)

PoC code and infrastructure become the seed for production development — not throwaway. Architecture decisions validated in PoC carry forward.
