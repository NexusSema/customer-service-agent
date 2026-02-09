---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments: ['stakeholder-map.md', 'solution-proposal.md', 'technical-deepdive.md', 'solution-architecture.md', 'risk-register.md', 'implementation-handoff.md', 'problem-assessment.md', 'requirements-spec.md']
workflowType: 'stakeholder-presentation'
project_name: 'AI Agentic Platform for Banking'
user_name: 'Hieutran'
date: '2026-02-08'
target_audience: 'Mixed (Executive, Technical Leadership, Compliance, Operations)'
presentation_goal: 'Cross-functional alignment and project charter approval'
status: 'complete'
completedDate: '2026-02-08'
---

# Stakeholder Presentation: AI Agentic Platform for Banking

_Audience-tailored messaging, visual strategy, and narrative arc for cross-functional alignment._

---

## 1. Audience Analysis

### Attendee Mapping

| Attendee | Role | Persona Type | Primary Concern | Preferred Depth | Communication Style |
|----------|------|-------------|----------------|----------------|-------------------|
| **CTO** | Executive Sponsor | Executive Sponsor | Technology strategy, cost, ROI, competitive positioning | High-level with drill-down option | Strategic; outcomes-focused |
| **CCO** | Decision Maker | Security/Compliance | Regulatory compliance, audit trail, HITL, data sovereignty | Detailed on compliance specifics | Risk-aware; evidence-based |
| **Head of Risk** | Decision Maker | Business Stakeholder | Fraud risk, AI risk, operational risk | Summary with risk quantification | Conservative; risk-quantified |
| **Head of Digital Banking** | Sponsor | Business Stakeholder | Customer experience, adoption, timeline | Business impact focus | Customer-centric; outcome-driven |
| **Platform Engineering Lead** | Technical Lead | Technical Leadership | Architecture decisions, team capacity, technical feasibility | Deep technical detail | Technical; pattern-focused |
| **Data Engineering Lead** | Technical Lead | Technical Leadership | Data pipeline, integration complexity, RAG accuracy | Deep on data architecture | Data-centric; quality-focused |
| **Security Architect** | Influencer | Security/Compliance | Security posture, threat model, PII handling | Detailed on security controls | Threat-aware; defense-in-depth |
| **Tech Governance Board** | Decision Maker | Technical Leadership | Standards compliance, vendor risk, architectural soundness | Architecture overview | Governance; standards-focused |
| **IT Operations Lead** | Stakeholder | Operations Team | Operability, runbooks, monitoring, incident response | Operational detail | Process-oriented; SLA-focused |
| **Head of Lending Ops** | User Representative | End-User Representative | Loan processing impact, staff workflow, adoption | Business process focus | Practical; workflow-oriented |
| **HR Representative** | Stakeholder | Business Stakeholder | Hiring plan, change management, workforce impact | Organizational detail | People-focused; change-aware |

### Audience Segmentation Strategy

| Segment | Attendees | Key Question They Need Answered | Depth Level |
|---------|-----------|-------------------------------|-------------|
| **Strategic** | CTO, Head of Digital Banking, HR | "Why should we invest $8-11M, and what's the return?" | Executive summary + ROI |
| **Compliance** | CCO, Head of Risk, Security Architect | "How does this stay compliant and secure?" | Detailed compliance architecture |
| **Technical** | Platform Lead, Data Lead, Tech Governance | "Is this architecturally sound and feasible?" | Architecture walkthrough |
| **Operational** | IT Ops Lead, Head of Lending Ops | "How will this work in practice, and what changes for us?" | Operational impact + runbooks |

---

## 2. Tailored Key Messages

### Message Matrix

| Segment | Core Message | Supporting Evidence | Anticipated Objection | Response |
|---------|-------------|-------------------|----------------------|----------|
| **Strategic** | "This platform delivers 150-300% ROI over 3 years while positioning us ahead of competitors in AI-powered banking" | Break-even at 35% of projected benefits; $25-45M annual opportunity; 12-month Phase 1 with PoC gate | "Is $8-11M justified?" | PoC validation before full commitment ($35-55K); conservative ROI exceeds break-even by 3x; peer banks investing $10-50M |
| **Compliance** | "Compliance is architecturally embedded, not bolted on — every AI decision is auditable, every consequential decision requires human approval" | HITL mandatory for all consequential decisions (GDPR Art. 22); immutable audit trail (SOX); PII never reaches LLM (data sovereignty); CCO review at month 8 | "How do we know AI won't make unauthorized decisions?" | Phase 1: NO consequential decision without human approval. Audit trail captures 100% of decisions. External compliance audit before production. |
| **Technical** | "The architecture is proven (92% review score), hybrid approach balances control with velocity, and the PoC validates before we commit" | 4 ADRs with formal evaluation; 43 NFRs with measurable targets; architecture review approved with 0 critical findings; PoC validates 5 core hypotheses | "LangGraph is relatively new — is it production-ready?" | PoC specifically validates LangGraph; pin version for Phase 1; fallback patterns defined; vendor consultant for months 1-4; architecture designed for orchestrator replacement if needed |
| **Operational** | "The platform is designed for operability — managed services, clear monitoring, and runbooks developed alongside the platform" | 99.99% availability via multi-AZ; LangFuse + Grafana dashboards; runbook development as explicit Phase 1 deliverable; graceful degradation to human agents | "IT Ops has no AI expertise for support" | Plain-language runbooks co-developed with IT Ops; monitoring dashboards designed for non-AI specialists; LangFuse provides visual agent trace debugging; escalation path to platform engineering team |

### Per-Stakeholder Key Takeaways

| Stakeholder | #1 Takeaway | #2 Takeaway | #3 Takeaway |
|-------------|-----------|-----------|-----------|
| **CTO** | Hybrid approach is the right investment — $8-11M, 12 months, 150-300% ROI | PoC gate at month 4 de-risks the investment before full commit | Technology stack is modern, portable, and avoids deep vendor lock-in |
| **CCO** | HITL is mandatory for ALL consequential decisions — no exceptions in Phase 1 | Immutable audit trail meets SOX requirements — every decision traceable | CCO compliance review is scheduled at month 8, not as an afterthought |
| **Head of Risk** | AI hallucination risk is the #1 concern — addressed with 5-layer defense | 15 risks identified and mitigated — no unaddressed risks | Fraud Detection Agent in Phase 1b will transform real-time monitoring |
| **Head of Digital Banking** | Customer Service Agent live by month 8 — 80% auto-resolution target | <3 second response time — matches digital-native competitor experience | Graceful degradation ensures customers never see an error |
| **Platform Engineering Lead** | LangGraph + managed services — build banking-critical, manage the rest | 14-person team with vendor augmentation for months 1-4 | Clear sprint roadmap with 12 sprints of defined deliverables |
| **Security Architect** | Defense-in-depth: 5 security layers from network to audit | PII tokenization before ANY external API call — non-negotiable | Pen testing at month 9; threat model with 5 identified threats + mitigations |
| **IT Operations Lead** | Managed services (EKS, MSK, RDS) reduce operational burden | Runbooks as explicit Phase 1 deliverable — co-developed with IT Ops | Monitoring integrates with existing Datadog + Splunk stack |
| **Head of Lending Ops** | Loan processing from 5-7 days → 24-48 hours | Loan officers get AI-assisted recommendations, not replacement | HITL ensures loan officers make final decisions on complex cases |

---

## 3. Message Hierarchy

### Three-Level Message Architecture

**Level 1 — Headline (5 seconds)**
> We're building an AI platform that automates complex banking workflows while keeping humans in control of every consequential decision.

**Level 2 — Elevator Pitch (30 seconds)**
> Our bank processes 2M+ interactions monthly through manual, siloed workflows. Customer response times are 5-15x slower than digital-native competitors. We propose a $8-11M investment in an AI Agentic Platform — using LangGraph for multi-agent orchestration and RAG for knowledge-grounded responses — that will automate 60-80% of routine banking workflows while maintaining mandatory human oversight for consequential decisions. The platform delivers $25-45M in annual value with 150-300% ROI over 3 years, validated by a 6-week PoC before full commitment.

**Level 3 — Full Narrative (see Section 5 below)**

---

## 4. Visual Strategy

### Diagram Selection per Presentation Section

| Section | Diagram | Source | Simplification Applied |
|---------|---------|--------|----------------------|
| Problem statement | **Impact heatmap** — 5 pain points with quantified gaps | problem-assessment.md | Reduce to top 5 metrics; traffic-light colors |
| Solution overview | **Simplified platform diagram** — 4 layers (Channels → Agents → Knowledge+Compliance → Integration) | solution-architecture.md | Remove internal components; show data flow arrows only |
| Agent workflow | **Loan processing sequence** — 8-step visual flow | integration-design.md | Simplify to request → retrieve → reason → review → respond |
| Compliance architecture | **HITL + Audit flow** — Decision → HITL Queue → Reviewer → Audit Log | adr-003, nfr-spec.md | Focus on the compliance story; remove technical details |
| Technology stack | **Logo grid** — 8 technology choices with one-line rationale | tech-evaluation.md | Logos + one-line "why" — no scores or alternatives |
| Risk posture | **Risk matrix 2x2** — Probability vs Impact with top 5 risks plotted | risk-register.md | Show only top 5 risks; color-coded by severity |
| Roadmap | **Timeline swim lanes** — 12-month view with 4 workstreams | implementation-handoff.md | Collapse 8 workstreams to 4 visible lanes; highlight milestones |
| ROI | **Break-even chart** — Investment vs cumulative benefit over 3 years | solution-proposal.md | Single line chart; mark payback point |

### Analogies & Metaphors for Non-Technical Audiences

| Concept | Analogy | For Audience |
|---------|---------|-------------|
| **Multi-agent orchestration** | "Like a branch manager who assigns specialists to each customer — the system routes to the right expert automatically" | Strategic, Operational |
| **RAG (knowledge-grounded AI)** | "The AI reads our policy manuals before answering — like a new employee who always checks the handbook, except instantly" | All audiences |
| **HITL (human-in-the-loop)** | "The AI recommends, the human decides — like a junior analyst preparing a recommendation for a senior banker to approve" | Compliance, Strategic |
| **PII tokenization** | "Before the AI sees any data, we replace all personal information with codes — the AI works with puzzles pieces, never the real picture" | Compliance, Security |
| **Audit trail** | "Every decision leaves a permanent paper trail — who asked, what the AI found, what it recommended, who approved, and why" | Compliance, Operational |
| **Graceful degradation** | "If the AI can't help, it hands off to a human agent with everything it learned — the customer never notices the switch" | Strategic, Operational |
| **Vector database (Qdrant)** | "A library where you can find books by meaning, not just by title — 'find policies about mortgage default' works even if those exact words aren't in the document" | Technical, Operational |

---

## 5. Narrative Arc

### Presentation Flow (60 minutes)

#### Opening (5 min) — Set the Stakes

> **Opening statement:** "Last quarter, our average customer inquiry took 22 minutes to resolve. Our fastest digital-native competitor resolves in under 3 minutes. That 19-minute gap isn't just an efficiency metric — it's customers choosing to bank elsewhere."
>
> **Framing:** The competitive landscape has shifted. AI-powered banking is no longer experimental — peer institutions are deploying production AI. We have a 18-24 month window before this becomes table stakes. This presentation proposes how we seize that window.

#### Problem & Opportunity (10 min) — Build Urgency

| Pain Point | Current State | Industry Best | Gap |
|-----------|--------------|---------------|-----|
| Customer inquiry resolution | 15-45 minutes | <5 minutes | 3-9x slower |
| Loan processing cycle | 5-7 days | 24-48 hours | 3-5x slower |
| Fraud detection latency | 8-24 hours | <30 seconds | 480-960x slower |
| Compliance review effort | 85%+ manual | 30% manual | 2.8x more manual |
| Cross-system data access | Siloed, manual | Real-time, unified | No AI capability |

**Quantified opportunity: $25-45M annual value potential**

> **Transition:** "The problem isn't that we lack technology — it's that our current architecture was designed for an era before AI could reason about banking policies, retrieve relevant regulations, and coordinate multi-step workflows. Let me show you what we propose."

#### Solution (15 min) — Present the Vision

**Simplified platform diagram** (see Visual Strategy section)

Walk through the Loan Processing Agent workflow as the anchor example:
1. Loan officer submits application
2. Platform retrieves relevant lending policies (RAG)
3. Platform queries CBS for customer financial data
4. AI assesses eligibility with citations to source documents
5. PII is tokenized — AI never sees real customer data
6. HITL: recommendation queued for human reviewer
7. Reviewer approves/rejects with rationale
8. Full audit trail captured at every step

> **Key point for compliance audience:** "Notice that the AI recommends — it never decides. Every consequential decision goes through human review. This isn't a feature we added — it's how the architecture works."

> **Key point for strategic audience:** "The first two agents — Customer Service and Loan Processing — deliver the highest-value automation. Once the platform is built, adding the next agent (Fraud, Compliance, Advisory) reuses 80% of the infrastructure."

#### Evidence & Feasibility (15 min) — Build Confidence

**Architecture Review Results:**
- Completeness: 92% — All major views documented
- Consistency: 95% — Cross-artifact alignment verified
- Feasibility: 88% — Technically feasible within constraints
- Alignment: 94% — Strong alignment with requirements
- **Overall: Approved with 0 critical, 0 high findings**

**Technology Selection (for Technical segment):**
- 8 technology categories evaluated; 24 candidates scored
- LangGraph selected for native HITL + stateful workflow management
- Claude via Bedrock for sovereign LLM deployment
- Every choice evaluated against compliance, performance, and sovereignty criteria

**Risk Posture (for Compliance/Risk segment):**
- 15 risks identified; all with active mitigation strategies
- Top risk (LLM hallucination): 5-layer defense strategy
- PoC validates core technical hypotheses before full investment

#### Investment & ROI (10 min) — Justify the Ask

| | Conservative | Base | Optimistic |
|--|-------------|------|-----------|
| 3-Year Investment | $17M | $15M | $13M |
| 3-Year Benefit | $40M | $55M | $72M |
| ROI | 135% | 267% | 454% |
| Payback | 18 months | 15 months | 12 months |

> **Key point:** "Even the conservative scenario delivers 135% ROI. The platform breaks even if we achieve just 35% of projected benefits — a significant margin of safety."

**Phase 1 investment: $8-11M over 12 months, 14-person team**

#### Roadmap (5 min) — Show the Path

```
       Month:  1   2   3   4   5   6   7   8   9   10  11  12
              ├───┤───┤───┤───┤───┤───┤───┤───┤───┤───┤───┤───┤
Setup:        ████████
              └── Infra + Team + Procurement

PoC:              ████████████
                  └── 6-week validation ──→ [GO/NO-GO]

Platform:                     ████████████████████
                              └── RAG + LLM GW + Agent Framework + HITL

Agents:                                   ████████████████
                                          └── CS Agent → Loan Agent

Launch:                                               ████████████
                                                      └── Compliance + UAT + Production

Milestones:   △                 △              △            △        △
              Team              PoC            CS Agent     Compliance Production
              formed            Go/No-Go       live         review    launch
```

> **Decision gates:** PoC Go/No-Go at month 4 ($35-55K invested, not $8-11M). Phase 1a checkpoint at month 8. Production gate at month 10.

#### Close (5 min) — Call to Action

> **Summary:** We have a $25-45M annual opportunity. The architecture is reviewed and approved. The technology stack is evaluated and selected. The risks are identified and mitigated. The team structure is defined. The roadmap has built-in decision gates.

> **What we need:**
> 1. **Board approval** for $8-11M Phase 1 investment
> 2. **Procurement authorization** for AWS Bedrock, Qdrant Cloud, vendor consultants
> 3. **HR authorization** to begin AI engineer recruiting immediately
> 4. **CBS team commitment** for Q2-Q3 integration window

> **What you get:** A compliant, scalable AI platform that transforms customer service resolution from 15 minutes to 3 minutes, loan processing from 5 days to 48 hours, and establishes the foundation for AI-powered banking across all divisions.

---

## 6. Supporting Evidence

### Evidence Index

| Claim | Source Artifact | Specific Reference |
|-------|---------------|-------------------|
| $25-45M annual opportunity | problem-assessment.md | Opportunity Analysis section |
| 150-300% ROI over 3 years | solution-proposal.md | ROI Analysis table |
| Architecture score 92% | architecture-review-report.md | Review Summary |
| 43 NFRs with measurable targets | nfr-spec.md | Full NFR catalog |
| 15 risks with mitigations | risk-register.md | Full risk register |
| P95 <3s latency achievable | nfr-spec.md | Performance Budget |
| HITL mandatory for consequential decisions | adr-003.md | Decision Outcome |
| Technology evaluation (24 candidates) | tech-evaluation.md | Fitness Assessment |
| 14-person team structure | implementation-handoff.md | Team Structure |
| 12-sprint roadmap | implementation-handoff.md | Sprint Roadmap |

---

## 7. Anticipated Objections & Q&A Preparation

| Objection | Likely From | Prepared Response |
|-----------|------------|------------------|
| "What if the AI makes a wrong financial decision?" | CCO, Head of Risk | Phase 1 has mandatory HITL for ALL consequential decisions. AI recommends; humans decide. 5-layer hallucination defense. Golden test set regression testing. |
| "Why not use an off-the-shelf commercial platform?" | CTO, Governance Board | Evaluated (Option C, score 5.61/10). Commercial platforms lack the compliance controls banking requires — HITL, audit trail, PII tokenization must be custom. Vendor lock-in risk unacceptable for core banking AI. |
| "Is 12 months realistic?" | Platform Engineering Lead, Governance Board | PoC validates core tech in weeks 2-4. Parallel workstreams compress critical path. Minimum viable Phase 1 defined if needed. Vendor consultants bridge hiring gap. Architecture review scored timeline feasibility at 88%. |
| "What about job displacement? Will this replace staff?" | HR, Head of Lending Ops | "Augmentation, not replacement" — AI handles routine 60-80%, staff handle complex cases. Loan officers become reviewers and decision-makers with AI assistance. No involuntary redundancies in Phase 1 commitment. |
| "How do we know customer data is safe?" | CCO, Security Architect, DPO | PII tokenization before ANY external API call. Sovereign AWS deployment. AES-256 encryption at rest, TLS 1.3 in transit. Column-level encryption for sensitive fields. Data never leaves sovereign boundary. |
| "What if LangGraph or Qdrant fail as products?" | Governance Board, Platform Engineering Lead | LangGraph is open-source (MIT license) — community continuation if LangChain fails. Qdrant has self-hosted fallback tested quarterly. Multi-provider LLM strategy. All infrastructure choices are portable (K8s, Kafka, PostgreSQL). |
| "Why can't IT Ops support this?" | IT Ops Lead | Managed services reduce ops burden (EKS, MSK, RDS). Runbooks co-developed with IT Ops as Phase 1 deliverable. Monitoring integrates with existing Datadog + Splunk. LangFuse dashboards designed for non-AI specialists. |
| "What's the minimum we could spend to test this?" | CTO, Head of Risk | PoC at $35-55K validates 5 core hypotheses in 6 weeks. Clear Go/No-Go criteria. If PoC fails, we've invested <1% of Phase 1 budget. |

---

## 8. Sensitive Topics

### Topics Requiring Careful Framing

| Topic | Sensitivity | Framing Approach |
|-------|-----------|-----------------|
| **Workforce impact** | High — union sensitivity, staff anxiety | Lead with "augmentation not replacement"; commit to no involuntary redundancies in Phase 1; emphasize upskilling program; involve union early |
| **LLM hallucination risk** | High — regulatory concern | Don't minimize — acknowledge as #1 technical risk; present 5-layer defense; emphasize HITL as non-negotiable control; reference golden test regression |
| **Budget magnitude ($8-11M)** | Medium — Board scrutiny | Frame as phased investment with PoC gate ($35-55K to validate); break-even at 35% of projected benefits; competitive necessity (peers investing $10-50M) |
| **Timeline confidence** | Medium — delivery track record | Present with decision gates, not as fixed commitment; minimum viable Phase 1 defined; vendor augmentation addresses hiring gap; architecture review 88% feasibility |
| **Data sovereignty with cloud AI** | High — DPO/CCO concern | PII tokenization is the hero story — the AI never sees real data; Bedrock sovereign deployment; self-hosted fallbacks for every managed service; legal review of all vendor DPAs |
| **Vendor dependency on AWS** | Medium — Governance Board | Acknowledge honestly; show portability (K8s, Kafka, PostgreSQL are open standards); multi-provider LLM; self-hosted Vector DB fallback; annual vendor strategy review |

### Topics to Avoid in Open Forum

| Topic | Why | Where to Discuss Instead |
|-------|-----|------------------------|
| Specific salary/compensation for AI hires | Competitive sensitivity | Closed session with HR + CTO |
| Detailed vendor pricing | Commercial sensitivity | Procurement + CTO session |
| Specific CBS integration timeline risks | CBS team relationship | Direct meeting with CBS team lead |
| Competitor-specific AI capabilities | Competitive intelligence sensitivity | Strategy session with CTO + Digital Banking Head |

---

_Presentation designed for 60-minute session with 15-minute Q&A buffer. All evidence traceable to completed architecture artifacts. Recommend dry-run with Platform Engineering Lead and CCO before full stakeholder presentation._
