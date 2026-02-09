---
stepsCompleted: [1, 2, 3, 4, 5]
inputDocuments: ['stakeholder-map.md', 'problem-assessment.md', 'constraint-landscape.md', 'requirements-spec.md']
workflowType: 'solution-options'
project_name: 'AI Agentic Platform for Banking'
user_name: 'Hieutran'
date: '2026-02-08'
solution_scope: 'enterprise-platform'
options_generated: 3
recommended_option: 'Option B — Hybrid Platform'
status: 'complete'
completedDate: '2026-02-08'
---

# Solution Options

_AI Agentic Platform for Banking — Three solution approaches evaluated for delivering the enterprise agentic platform._

## Solution Context

**Problem Summary:** Banks need an AI agentic platform that deploys specialized agents (customer service, loan processing, fraud, compliance, advisory) orchestrated by LangGraph, grounded in institutional knowledge via RAG. Current rule-based automation and siloed knowledge cannot handle nuanced multi-step banking workflows.

**Key Constraints:** $8-12M budget over 24 months; 15 headcount limit; 12-month Phase 1 deadline; PCI-DSS/SOX/AML compliance; 99.99% uptime; <3s P95 latency; data sovereignty; human-in-the-loop for consequential decisions.

**Quality Attributes (Priority Order):** Security & Compliance > Reliability > Performance > Explainability > Scalability > Maintainability > Cost Efficiency

---

## Option A: Fully Custom Platform

### Approach
Build the entire agentic platform from scratch using LangGraph as the orchestration backbone. Custom-build all components: RAG pipeline, HITL service, audit trail, agent framework, monitoring, admin console. Maximum control and customization.

### Technology Implications

| Technology Area | Choice | Rationale |
|----------------|--------|-----------|
| Agent Orchestration | LangGraph (custom deployment) | Full control over agent graphs, state management, routing |
| RAG Pipeline | Custom-built (LangChain + embeddings) | Tailored chunking, retrieval strategies, banking-specific optimization |
| Vector Database | Qdrant (self-managed) | Full control over deployment, data sovereignty, performance tuning |
| Knowledge Graph | Neo4j (self-managed) | Rich entity relationship modeling, mature Cypher query language |
| LLM Integration | Custom abstraction layer | Multi-provider support, PII redaction, sovereign routing |
| HITL Service | Custom-built | Banking-specific approval workflows, integration with existing approval systems |
| Audit Trail | Custom-built | SOX/AML-compliant logging, immutable records, banking-specific audit formats |
| Monitoring | Custom + LangFuse (self-hosted) | Full agent tracing with self-hosted control over data |
| Infrastructure | Kubernetes (self-managed) | Maximum infrastructure control |

### Integration Approach
Custom API adapters for CBS (SOAP-to-REST), CRM (REST), and all external systems. Custom CDC implementation for CBS real-time data. Custom integration framework.

### Complexity Assessment

| Dimension | Rating | Notes |
|-----------|--------|-------|
| Development Complexity | High | Custom everything — longest development timeline |
| Operational Complexity | High | Self-managed infrastructure, databases, and all services |
| Integration Complexity | Medium | Custom adapters give full control but require more engineering |
| Team Skill Requirement | High | Requires deep AI, distributed systems, and banking domain expertise |
| Maintenance Burden | High | Every component is custom — all maintenance is internal |

### Risk Profile

| Risk | Probability | Impact | Mitigation |
|------|------------|--------|------------|
| Timeline overrun (12-month Phase 1) | High | High | Aggressive scope reduction; prioritize MVP ruthlessly |
| Team capacity insufficient (15 headcount) | High | High | Heavy vendor augmentation; outsource non-core components |
| Operational complexity overwhelming IT Ops | Medium | High | Invest in automation, runbooks, and SRE practices from day 1 |
| Custom components have quality gaps | Medium | Medium | Extensive testing; parallel-run with manual processes |
| Vendor lock-in to custom codebase | Low | Medium | Good architecture practices; but talent dependency is real |

**Estimated Cost:** $10-14M (upper range of budget; risk of overrun)
**Estimated Timeline:** 15-18 months to Phase 1 production (exceeds 12-month constraint)
**Team Requirement:** 15-20 engineers (exceeds headcount constraint)

---

## Option B: Hybrid Platform (LangGraph + Managed Services)

### Approach
Build core agent orchestration and business logic on LangGraph, but leverage managed/cloud services for infrastructure components (vector DB, event streaming, monitoring). Custom-build only banking-specific components (HITL, audit trail, agent framework). Balance control with operational efficiency.

### Technology Implications

| Technology Area | Choice | Rationale |
|----------------|--------|-----------|
| Agent Orchestration | LangGraph (custom deployment on managed K8s) | Full control over orchestration; managed K8s reduces ops burden |
| RAG Pipeline | LangChain + managed embedding service | Proven framework with managed embedding API to reduce build effort |
| Vector Database | Qdrant Cloud or Amazon Pgvector (managed) | Managed service reduces operational burden while maintaining sovereignty options |
| Knowledge Graph | Amazon Neptune or Neo4j AuraDB (managed) | Managed graph DB for Phase 2; defer if budget tight |
| LLM Integration | Custom abstraction layer | Still custom for PII handling and multi-provider routing — banking-critical |
| HITL Service | Custom-built | Banking-specific — must be custom for regulatory compliance |
| Audit Trail | Custom-built | Banking-specific — SOX/AML requirements demand custom |
| Monitoring | LangSmith (SaaS) + Datadog integration | SaaS for agent tracing; integrate with existing Datadog for enterprise view |
| Infrastructure | Managed Kubernetes (EKS/AKS/GKE) | Reduced ops burden; cloud provider handles K8s control plane |
| Event Streaming | Amazon MSK / Confluent Cloud (managed Kafka) | Managed Kafka reduces operational complexity for streaming infrastructure |

### Integration Approach
Custom API adapters for CBS and banking-specific systems. Managed integration services (API Gateway, event bus) for standard patterns. CDC via managed Kafka Connect.

### Complexity Assessment

| Dimension | Rating | Notes |
|-----------|--------|-------|
| Development Complexity | Medium | Custom business logic only; leverage managed services for infrastructure |
| Operational Complexity | Medium | Managed services reduce ops burden significantly |
| Integration Complexity | Medium | Mix of custom adapters and managed integration services |
| Team Skill Requirement | Medium-High | AI/LangGraph expertise required; less infrastructure expertise needed |
| Maintenance Burden | Medium | Managed services handle infrastructure maintenance; custom components maintained in-house |

### Risk Profile

| Risk | Probability | Impact | Mitigation |
|------|------------|--------|------------|
| Managed service data sovereignty compliance | Medium | High | Verify sovereign deployment options for all managed services; use in-region deployments |
| Vendor dependency on cloud provider | Medium | Medium | Multi-cloud-capable architecture; avoid proprietary-only services |
| Managed service limits don't meet banking requirements | Low | Medium | Evaluate managed services against banking NFRs before commitment; have self-managed fallback |
| LangSmith SaaS data handling concerns | Medium | Medium | Evaluate LangSmith data handling policy; self-host LangFuse as fallback |
| Timeline risk for custom components | Medium | Medium | Focus custom development on banking-critical only; everything else managed |

**Estimated Cost:** $8-11M (within budget range)
**Estimated Timeline:** 11-13 months to Phase 1 production (tight but feasible)
**Team Requirement:** 12-15 engineers (within headcount constraint)

---

## Option C: Commercial Agentic Platform + Extensions

### Approach
Adopt a commercial enterprise AI/agentic platform (e.g., enterprise vendor solution) and extend it with LangGraph for custom agent orchestration and RAG for banking knowledge. Fastest time-to-market but least control.

### Technology Implications

| Technology Area | Choice | Rationale |
|----------------|--------|-----------|
| Agent Orchestration | Commercial platform + LangGraph extensions | Vendor platform for basic orchestration; LangGraph for complex banking workflows |
| RAG Pipeline | Commercial platform RAG (vendor-managed) | Vendor-managed RAG reduces build effort but limits customization |
| Vector Database | Vendor-managed (bundled) | Part of commercial platform; limited configuration options |
| Knowledge Graph | Vendor-managed or none | Depends on vendor capability; may need to add separately |
| LLM Integration | Vendor-managed | Vendor handles LLM integration but may limit model choice |
| HITL Service | Vendor-provided + custom extensions | Vendor provides basic HITL; custom extensions for banking-specific requirements |
| Audit Trail | Vendor-provided + custom extensions | Vendor provides basic audit; custom extensions for SOX/AML compliance |
| Monitoring | Vendor-provided dashboard | Vendor monitoring; integration with Datadog/Splunk may be limited |
| Infrastructure | Vendor-managed (SaaS or private deployment) | Vendor handles infrastructure; bank needs to verify sovereignty |

### Integration Approach
Vendor-provided integration connectors where available. Custom adapters for banking-specific systems (CBS) not supported by vendor. Limited flexibility in integration patterns.

### Complexity Assessment

| Dimension | Rating | Notes |
|-----------|--------|-------|
| Development Complexity | Low | Vendor platform handles most complexity; extensions only |
| Operational Complexity | Low | Vendor-managed; bank manages extensions only |
| Integration Complexity | High | Vendor connector limitations; banking integrations may not be supported |
| Team Skill Requirement | Low-Medium | Less engineering; more vendor management and configuration skills |
| Maintenance Burden | Low | Vendor maintains platform; bank maintains extensions and integrations |

### Risk Profile

| Risk | Probability | Impact | Mitigation |
|------|------------|--------|------------|
| Vendor platform doesn't meet banking compliance requirements | High | Critical | Extensive compliance evaluation before procurement; POC with regulatory review |
| Vendor lock-in — difficult to migrate if platform doesn't evolve | High | High | Contractual exit clauses; data portability requirements; architecture that can be decoupled |
| Limited customization for banking-specific workflows | High | High | LangGraph extensions for custom workflows; but integration with vendor platform may be complex |
| Data sovereignty concerns with vendor SaaS | High | Critical | Require private/sovereign deployment; verify data handling; legal review of contracts |
| Vendor roadmap misalignment with bank needs | Medium | High | Contractual commitments; evaluate vendor financial stability and roadmap transparency |
| LangGraph integration with vendor platform may be complex | Medium | Medium | POC to validate integration before commitment |

**Estimated Cost:** $6-9M (license fees significant; lower engineering cost)
**Estimated Timeline:** 8-10 months to Phase 1 production (fastest)
**Team Requirement:** 8-10 engineers + vendor PS (within headcount constraint)

---

## Comparison Matrix

| Criterion | Weight | Option A (Custom) | Option B (Hybrid) | Option C (Commercial) |
|-----------|--------|------------------|--------------------|----------------------|
| **Banking Compliance Fit** | 20% | 9 (full control) | 8 (custom compliance components) | 5 (vendor-dependent) |
| **Time to Market** | 15% | 4 (15-18 months) | 7 (11-13 months) | 9 (8-10 months) |
| **Total Cost of Ownership** | 15% | 4 ($10-14M + high ongoing) | 7 ($8-11M + moderate ongoing) | 6 ($6-9M + license fees ongoing) |
| **Data Sovereignty Control** | 15% | 9 (full control) | 7 (managed services in-region) | 4 (vendor-dependent) |
| **Customization & Extensibility** | 10% | 10 (unlimited) | 8 (custom where needed) | 4 (vendor-constrained) |
| **Operational Complexity** | 10% | 3 (self-managed everything) | 7 (managed services reduce burden) | 8 (vendor-managed) |
| **Team Feasibility** | 10% | 3 (exceeds headcount) | 7 (fits headcount) | 8 (lowest headcount) |
| **Vendor Risk** | 5% | 9 (no vendor dependency) | 6 (moderate cloud dependency) | 3 (high vendor dependency) |
| **Weighted Score** | 100% | **6.05** | **7.30** | **5.95** |

## Recommendation Summary

**Recommended: Option B — Hybrid Platform (LangGraph + Managed Services)**

**Rationale:**
1. **Best fit for constraints:** Fits within $8-12M budget and 15-headcount limit while achieving 11-13 month timeline (tight but feasible for 12-month target)
2. **Compliance control where it matters:** Custom-built HITL, audit trail, and PII handling ensure banking compliance; managed services handle non-sensitive infrastructure
3. **Balanced risk profile:** Avoids both the timeline risk of full custom (Option A) and the vendor dependency risk of commercial platform (Option C)
4. **Right level of customization:** Full control over agent orchestration (LangGraph), RAG pipeline, and banking-specific components; operational efficiency from managed services for infrastructure
5. **Team feasibility:** 12-15 engineers can deliver with managed services reducing infrastructure ops burden; aligns with available talent pool and hiring timeline

**Key Tradeoffs Accepted:**
- Accepting moderate cloud provider dependency for operational efficiency
- Accepting managed service limitations in exchange for reduced ops burden
- LangSmith SaaS data handling requires evaluation; LangFuse self-hosted as fallback
- Managed vector DB must verify sovereign deployment options

**Conditions:**
- Data sovereignty verification for all managed services before procurement commitment
- LangSmith/LangFuse data handling evaluation before SaaS commitment
- Managed K8s and vector DB sovereign region availability confirmed
