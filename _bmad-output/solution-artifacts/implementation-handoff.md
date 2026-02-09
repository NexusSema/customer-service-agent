---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments: ['solution-architecture.md', 'integration-design.md', 'nfr-spec.md', 'adr/*.md', 'risk-register.md', 'architecture-review-report.md', 'requirements-spec.md', 'poc-plan.md', 'tech-evaluation.md']
workflowType: 'implementation-handoff'
project_name: 'AI Agentic Platform for Banking'
user_name: 'Hieutran'
date: '2026-02-08'
team_size: 14
sprints: 12
phases: 3
status: 'complete'
completedDate: '2026-02-08'
---

# Implementation Handoff

_AI Agentic Platform for Banking — Team structure, dependency map, sprint roadmap, environment setup, and implementation guidance._

## Handoff Package Summary

This document transitions from architecture to implementation. All prerequisite artifacts are complete:
- Solution Architecture (C4 views, deployment, cross-cutting concerns)
- Integration Design (8 integration points, API contracts, data flows, event schemas)
- NFR Specification (43 NFRs with measurable targets)
- 4 Architecture Decision Records (LangGraph, Qdrant, HITL, RAG Chunking)
- Architecture Review (approved with 3 medium findings addressed below)
- Risk Register (15 risks with mitigation strategies)
- PoC Plan (6-week validation before full build)
- Technology Evaluation (complete stack selection)

---

## Team Structure

### Core Team (14 people)

| Role | Count | Responsibilities | Hiring Source |
|------|-------|-----------------|-------------|
| Tech Lead / Architect | 1 | Architecture ownership, technical decisions, code review, ADR updates | Internal (Platform Engineering Lead) |
| AI/ML Engineer (LangGraph) | 3 | Agent orchestration, LangGraph workflows, agent development, prompt engineering | 2 new hires + 1 vendor consultant |
| Data Engineer (RAG) | 2 | RAG pipeline, document ingestion, embedding pipeline, Qdrant management, data quality | 1 new hire + 1 vendor consultant |
| Backend Engineer (Platform) | 3 | HITL Service, Audit Trail, Agent Registry, LLM Gateway, API Gateway | 1 new hire + 2 internal upskill |
| DevOps / Platform Engineer | 2 | EKS, Terraform, CI/CD, MSK, monitoring, deployment automation | 1 new hire + 1 internal |
| QA / Test Engineer | 1 | Golden test sets, RAG accuracy testing, integration testing, performance testing | 1 new hire |
| Security Engineer | 1 | PII tokenization, encryption, RBAC, threat model implementation, pen testing | Internal (Security team allocation) |
| Product Owner | 1 | Requirements prioritization, stakeholder communication, UAT coordination | Internal (Digital Banking team) |

### Extended Team (Part-time)

| Role | Allocation | Responsibilities |
|------|-----------|-----------------|
| CCO / Compliance Lead | 10% | Compliance review, regulatory guidance, audit trail validation |
| Domain SMEs (Lending, Compliance, Fraud) | 20% each during agent development | Knowledge extraction, golden test set creation, agent behavior validation |
| IT Operations | 10% | Runbook development, production environment setup, monitoring integration |

### Vendor Augmentation (Months 1-4)

| Role | Duration | Purpose |
|------|----------|---------|
| LangGraph Expert Consultant | 4 months (months 1-4) | Accelerate LangGraph learning curve; PoC execution; establish patterns |
| RAG Pipeline Consultant | 3 months (months 1-3) | Document ingestion pipeline development; embedding optimization |

---

## Dependency Map

### Critical Path

```
Month 1-2:  [Environment Setup] ──→ [EKS + MSK + Qdrant Provisioning]
                    │
Month 2-4:  [PoC Execution (6 weeks)] ──→ [Go/No-Go Decision]
                    │
Month 3-5:  [RAG Pipeline Build] ──→ [Document Ingestion + Embedding + Retrieval]
                    │
Month 4-6:  [LangGraph Platform Core] ──→ [Agent Framework + State Management]
                    │
Month 5-7:  [LLM Gateway + PII] ──→ [Bedrock Integration + Tokenization]
                    │
Month 6-8:  [HITL Service Build] ──→ [Approval Queues + Checkpoint Integration]
                    │
Month 6-8:  [Customer Service Agent] ──→ [First Agent on Platform]
                    │
Month 7-9:  [Loan Processing Agent] ──→ [Second Agent + CBS Integration]
                    │
Month 8-10: [Audit Trail + Monitoring] ──→ [SOX Compliance + Dashboards]
                    │
Month 9-10: [Security Hardening + Testing] ──→ [Pen Test + Performance Test]
                    │
Month 10-11: [Compliance Review + UAT] ──→ [CCO Review + User Acceptance]
                    │
Month 11-12: [Production Deployment + Stabilization]
```

### Parallel Workstreams

| Workstream | Timeline | Team | Dependencies |
|-----------|----------|------|-------------|
| WS-1: Infrastructure & DevOps | Months 1-4 | DevOps (2) | Procurement (TLC-04) |
| WS-2: PoC | Months 2-4 | AI Engineer (1) + Data Engineer (1) + Architect | WS-1 (basic infra) |
| WS-3: RAG Pipeline | Months 3-6 | Data Engineer (2) | WS-1 (Qdrant, K8s) |
| WS-4: Agent Platform Core | Months 4-8 | AI Engineer (3) + Backend (2) | WS-2 (PoC validation), WS-3 (RAG) |
| WS-5: Integration Layer | Months 5-9 | Backend (1) + Data Engineer (1) | WS-1 (MSK), CBS team (TLC-03: Q2-Q3) |
| WS-6: Compliance & Security | Months 1-12 | Security (1) + Compliance (part-time) | All workstreams produce compliance artifacts |
| WS-7: Testing & Quality | Months 5-12 | QA (1) + Domain SMEs | WS-3 (RAG for test), WS-4 (agents for test) |
| WS-8: Ops Preparation | Months 8-12 | DevOps (1) + IT Ops (part-time) | WS-4 (platform stable) |

### External Dependencies

| Dependency | Owner | Required By | Status |
|-----------|-------|------------|--------|
| AWS Bedrock access (Claude models) | Procurement + AWS | Month 2 (PoC start) | To initiate |
| Qdrant Cloud account (managed vector DB) | Procurement + Qdrant | Month 2 (PoC start) | To initiate |
| CBS sandbox environment | CBS Team | Month 3 (integration design start) | To request |
| CBS team availability (Q2-Q3) | CBS Team Manager | Month 4-8 (integration execution) | Confirmed (constraint TLC-03) |
| CCO compliance review slot | CCO Office | Month 10 (review start) | To schedule |
| Technology Governance Board review | Governance Board | Month 3 (architecture review) | To schedule |
| Vendor consultant contracts (AI/RAG) | Procurement | Month 1 (immediate) | To initiate |
| AI engineer hiring (5-7 positions) | HR + Recruiting | Month 1-3 (critical path) | To initiate |

---

## Sprint Roadmap

_2-week sprints. 12 sprints = 24 weeks = ~6 months of active development (months 3-12 after PoC)._

| Sprint | Month | Focus | Key Deliverables |
|--------|-------|-------|-----------------|
| **Pre-Sprint** | Month 1-2 | Setup | Environment provisioned (EKS, MSK, Qdrant, Bedrock); team onboarding; vendor consultants engaged |
| **PoC** | Month 2-4 | Validation | PoC execution (6 weeks per poc-plan.md); Go/No-Go decision; findings report |
| Sprint 1 | Month 4 | Platform Foundation | LangGraph deployment on EKS; basic agent framework; state persistence (Redis + PostgreSQL) |
| Sprint 2 | Month 4-5 | RAG Pipeline Core | Document ingestion pipeline; Cohere embedding integration; Qdrant collection setup; basic retrieval API |
| Sprint 3 | Month 5 | LLM Gateway | Bedrock integration; PII tokenization service; model routing (Sonnet/Opus); cost tracking |
| Sprint 4 | Month 5-6 | Agent Framework | Supervisor agent; agent registry; agent-to-agent communication; workflow configuration |
| Sprint 5 | Month 6 | Customer Service Agent | CS Agent workflow; RAG over product catalog + FAQ + policies; CRM integration; basic testing |
| Sprint 6 | Month 6-7 | HITL Service | Approval queues; LangGraph checkpoint integration; context display API; reviewer workflow |
| Sprint 7 | Month 7 | Audit Trail + CBS Integration | Audit Trail Service (immutable); CBS API adapter; CDC via Kafka Connect (if CBS team available) |
| Sprint 8 | Month 7-8 | Loan Processing Agent | Loan agent workflow; RAG over lending policies; LOS integration; HITL for loan decisions |
| Sprint 9 | Month 8-9 | Monitoring + Security | LangFuse deployment; Grafana dashboards; Datadog export; RBAC implementation; pen test prep |
| Sprint 10 | Month 9 | Integration Hardening | End-to-end integration testing; performance testing (k6); error handling; circuit breakers |
| Sprint 11 | Month 9-10 | Compliance + UAT | SOX audit trail validation; compliance review with CCO; UAT with domain users; runbook development |
| Sprint 12 | Month 10-11 | Production Launch | Production deployment; canary rollout; monitoring validation; post-launch stabilization |
| **Post-Sprint** | Month 11-12 | Stabilization | Bug fixes; performance optimization; monitoring tuning; Phase 1b planning |

---

## Environment Setup Guide

### Development Environment

```
Prerequisites:
- Python 3.11+
- Docker Desktop
- kubectl + helm
- AWS CLI configured
- Terraform CLI

Local Setup:
1. Clone platform repository
2. docker-compose up (local services: PostgreSQL, Redis, Qdrant)
3. Configure .env with Bedrock API credentials (dev account)
4. pip install -r requirements.txt
5. Run: python -m pytest tests/ (verify setup)

Development Services:
- Local K8s: minikube or kind
- Local Vector DB: Qdrant container (port 6333)
- Local Database: PostgreSQL container (port 5432)
- Local Cache: Redis container (port 6379)
- LLM: AWS Bedrock dev account (shared team credentials via Secrets Manager)
```

### Staging Environment

```
Infrastructure: Multi-node EKS cluster (3 nodes, t3.xlarge)
- Namespace isolation: platform, agents, data, monitoring
- MSK: 3-broker cluster (shared with dev topics)
- Qdrant: Qdrant Cloud staging instance
- RDS: PostgreSQL 15 (db.r6g.large)
- ElastiCache: Redis 7 (cache.m6g.large)
- Bedrock: Staging account with usage limits
- Monitoring: LangFuse + Grafana (staging)

Data: Anonymized production data subset
Access: Team + QA + domain SMEs via VPN
CI/CD: Auto-deploy on merge to staging branch
```

### Production Environment

```
Infrastructure: Multi-AZ EKS cluster (6+ nodes, m6i.xlarge, across 3 AZs)
- Namespace isolation with network policies
- MSK: 3-broker cluster (dedicated, multi-AZ)
- Qdrant Cloud: Production tier (managed)
- RDS: PostgreSQL 15 Multi-AZ (db.r6g.xlarge)
- ElastiCache: Redis 7 Multi-AZ (cache.m6g.xlarge)
- Bedrock: Production account with budget alerts
- WAF + ALB: Public-facing with DDoS protection
- Secrets Manager: All credentials managed

Data: Real customer data with full compliance controls
Access: Restricted — platform admins only via bastion
CI/CD: Manual approval gate before production deploy
DR: Cross-region RDS replica + S3 audit archive
```

---

## Implementation Guidance

### Key Architecture Patterns to Follow

1. **Agent as LangGraph Graph:** Every agent is defined as a StateGraph with typed state, node functions, and edge conditions. Follow the pattern established in PoC for loan processing agent.

2. **RAG Retrieval Pattern:** Query → Embedding → Qdrant Search (top-k with metadata filter) → Relevance Scoring → Context Assembly → LLM Prompt. Never skip relevance scoring.

3. **HITL Checkpoint Pattern:** Use LangGraph's `interrupt_before` or `interrupt_after` on nodes that make consequential decisions. Checkpoint serializes full graph state. Approval service deserializes and displays context.

4. **Audit-First Pattern:** Every agent decision node must emit an audit event to the Audit Trail Service BEFORE returning the decision. Audit is not optional and not best-effort — it's synchronous on the critical path.

5. **PII Tokenization Pattern:** ALL data going to external LLM API must pass through PII Tokenizer. Tokenizer replaces PII with deterministic tokens (e.g., `[CUST_NAME_1]`). Response de-tokenizer restores original values. This is a non-negotiable security control.

6. **Graceful Degradation Pattern:** Every agent must define a fallback behavior. If the agent fails at any step, the workflow must route to human agent with full context preserved. The customer must never see an error.

### Anti-Patterns to Avoid

1. **Never bypass HITL for consequential decisions** — Even if confidence is high. Regulatory requirement.
2. **Never send raw customer PII to external LLM APIs** — Always tokenize first. Data sovereignty.
3. **Never skip audit logging** — Even for "simple" decisions. SOX compliance requires 100% coverage.
4. **Never make agent responses without RAG grounding** — Ungrounded responses risk hallucination in financial context.
5. **Never deploy agent changes without regression testing** — Golden test suite must pass on every deployment.
6. **Never hard-code prompts** — Use Prompt Manager for all system prompts; changes tracked in version control.

### Definition of Done (Per Sprint)

- [ ] Code reviewed and approved (2 reviewers)
- [ ] Unit tests passing (>80% coverage for new code)
- [ ] Integration tests passing for affected integrations
- [ ] Golden test suite passing (no accuracy regression)
- [ ] Security scan clean (no critical/high vulnerabilities)
- [ ] Audit logging verified for all new decision paths
- [ ] Documentation updated (API docs, architecture diagrams if changed)
- [ ] Deployed to staging and verified
- [ ] PII handling verified (no PII in logs, no PII to external APIs)

### First Sprint Checklist

- [ ] EKS cluster provisioned and accessible
- [ ] CI/CD pipeline configured (GitHub Actions → EKS)
- [ ] PostgreSQL + Redis deployed on managed services
- [ ] Qdrant Cloud instance provisioned with test collection
- [ ] Bedrock access confirmed with Claude Sonnet available
- [ ] LangGraph "hello world" agent deployed and responding
- [ ] Basic monitoring (pod health, resource usage) operational
- [ ] Team has completed LangGraph training (workshop or self-paced)
- [ ] Development environment guide tested by all team members
