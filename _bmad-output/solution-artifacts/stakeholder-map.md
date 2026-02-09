---
stepsCompleted: [1, 2, 3, 4, 5]
inputDocuments: []
workflowType: 'stakeholder-analysis'
project_name: 'AI Agentic Platform for Banking'
user_name: 'Hieutran'
date: '2026-02-08'
solution_scope: 'enterprise-platform'
total_stakeholders: 27
key_influencers: 4
approval_chains: 5
political_dynamics: 5
raci_activities: 10
communication_channels: 14
status: 'complete'
completedDate: '2026-02-08'
---

# Stakeholder Map

_AI Agentic Platform for Banking — Enterprise platform deploying specialized banking agents orchestrated by LangGraph, grounded in institutional knowledge via RAG pipelines._

## Stakeholder Registry

### Sponsors

| Name | Role | Organization | Interest | Influence Level |
|------|------|-------------|----------|-----------------|
| CTO / Head of Technology | Executive Sponsor, Budget Owner | Technology Division | Platform strategy, technology standards, competitive advantage through AI | High |
| Head of Digital Banking | Co-Sponsor, Digital Champion | Digital Banking Division | Customer experience transformation, channel strategy, digital adoption KPIs | High |

### Decision Makers

| Name | Role | Organization | Decision Authority | Key Concerns |
|------|------|-------------|-------------------|--------------|
| CTO / Head of Technology | Technology Decision Authority | Technology Division | Final sign-off on architecture, technology selection, platform strategy | Technical feasibility, vendor selection, total cost of ownership |
| Chief Compliance Officer (CCO) | Compliance Veto Authority | Compliance Division | Veto on any automation affecting regulatory compliance; approval of audit trail design | Regulatory adherence, explainability, zero audit findings |
| Head of Risk Management | Risk Approval Authority | Risk Division | Approval of automation in risk-sensitive workflows (fraud, credit decisions) | Fraud prevention accuracy, credit risk exposure, operational risk |
| Technology Governance Board | Collective Oversight | Cross-divisional | Architecture standards, security policies, enterprise integration patterns | Alignment with enterprise architecture, security posture |

### Users

| User Group | Representative | Usage Context | Key Needs | Priority |
|-----------|---------------|--------------|-----------|----------|
| Customer Service Representatives | Contact Center Manager | Daily — handling customer inquiries via Customer Service Agent | Fast, accurate responses grounded in product catalog and policies; seamless handoff to human | P1 — Highest volume |
| Loan Officers | Head of Lending Operations | Daily — processing loan applications via Loan Processing Agent | Automated eligibility assessment, document collection, regulatory compliance checks | P1 — Revenue critical |
| Compliance Analysts | Senior Compliance Analyst | Daily — monitoring transactions via Compliance Agent | AML/KYC automation, regulatory report generation, policy adherence verification | P1 — Regulatory requirement |
| Fraud Analysts | Fraud Operations Lead | Real-time — investigating alerts via Fraud Detection Agent | Real-time anomaly detection, historical pattern matching, explainable escalations | P1 — Loss prevention |
| Financial Advisors | Advisory Team Lead | Periodic — using Advisory Agent for client portfolio insights | Market data integration, risk-appropriate recommendations, client context awareness | P2 — Value-add service |
| Branch/Regional Managers | Regional Operations Director | Weekly — monitoring dashboards, reviewing agent performance | Operational metrics, customer satisfaction scores, staff productivity KPIs | P2 — Management oversight |

### Technical Stakeholders

| Name | Role | Technical Domain | Integration Points | Constraints |
|------|------|-----------------|-------------------|-------------|
| IT Operations Lead | Infrastructure & Platform Ops | Cloud infrastructure, Kubernetes, networking | All platform components, monitoring, CI/CD pipelines | 99.99% uptime SLA, disaster recovery, multi-region deployment |
| Data Engineering Lead | Data Platforms & Pipelines | RAG pipelines, vector DB, knowledge graph, data ingestion | CBS data feeds, document management, embedding pipelines | Data freshness requirements, batch vs streaming, data quality |
| Security Architect | Information Security | Encryption, IAM, network security, threat modeling | API Gateway, data stores, LLM API calls, audit logging | PCI-DSS compliance, encryption at rest/transit, zero-trust architecture |
| Platform Engineering Lead | LangGraph & Agent Platform | Agent orchestration, workflow engine, state management | LangGraph runtime, agent registry, human-in-the-loop service | Scalability under load, agent versioning, deployment automation |

### Regulatory / Compliance

| Name | Role | Regulatory Body | Requirements | Impact Areas |
|------|------|----------------|-------------|--------------|
| Chief Compliance Officer (CCO) | Internal Compliance Head | Internal Compliance Division | AML/BSA transaction monitoring, KYC verification, policy adherence for all agent decisions | All agent workflows, especially compliance and fraud agents |
| Data Protection Officer (DPO) | Privacy & Data Governance | Internal / Regulatory Interface | GDPR compliance, data sovereignty (customer data in-region), privacy impact assessments | Data storage, LLM API calls (data residency), customer data handling |
| Banking Regulators | External Regulatory Authority | Central Bank, Financial Conduct Authority | Banking license compliance, capital adequacy, operational resilience, AI governance | Platform-wide — all automated decisions affecting customers |
| External Auditors | Annual Audit Partners | Big 4 Audit Firm | SOX financial controls, PCI-DSS card data security, operational audit trail | Audit trail completeness, decision explainability, control evidence |

### External Stakeholders

| Name | Organization | Relationship | Interest | Engagement Level |
|------|-------------|-------------|----------|-----------------|
| LLM Provider (Anthropic/OpenAI) | AI Technology Vendor | Strategic technology partner | Platform adoption, API usage, enterprise features, model performance | High — Core dependency |
| Cloud Infrastructure Provider | AWS/Azure/GCP | Infrastructure partner | Platform hosting, managed services, compliance certifications | High — Infrastructure dependency |
| Vector DB / Knowledge Graph Vendor | Qdrant/Neo4j/FalkorDB | Technology vendor | Product adoption, enterprise support, banking vertical features | Medium — Component dependency |
| Banking Customers | Retail & Commercial Clients | End beneficiaries (indirect) | Faster service, accurate responses, privacy protection, seamless experience | Low direct — High indirect impact |
| Audit Firms | External Auditors | Compliance verification partner | Audit readiness, control documentation, evidence accessibility | Medium — Periodic engagement |
| Industry Standards Bodies | Banking industry groups | Standards & best practices | AI governance in banking, responsible AI frameworks | Low — Monitoring |

### Hidden / Commonly Overlooked Stakeholders

| Name | Role | Category | Why Often Missed | Impact |
|------|------|---------|-----------------|--------|
| L1/L2 Support Team | Agent incident triage & resolution | Operational | Not involved in build phase but critical for operations | Escalation handling, agent failure remediation |
| Training & L&D Team | Staff onboarding & upskilling | Change Management | Automation adoption requires significant change management | User adoption rates, staff confidence with AI tools |
| HR / Union Liaison | Workforce transition management | Organizational | Automation in banking has union and workforce implications | Staff morale, labor relations, redeployment planning |
| Risk Reporting Team | Downstream consumer of agent outputs | Downstream | Consumes fraud/compliance agent outputs for risk dashboards | Data format requirements, reporting SLAs |
| Procurement / Vendor Management | LLM API and cloud contract management | Commercial | Ongoing vendor relationship beyond initial procurement | Contract terms, SLA enforcement, cost management |

## Power/Interest Grid

_Stakeholders mapped to quadrants based on their level of power and interest._

| Quadrant | Strategy | Stakeholders |
|----------|----------|-------------|
| High Power / High Interest | Manage Closely — regular engagement, involve in key decisions, address concerns proactively | CTO, CCO, Head of Digital Banking, Head of Risk Management, Banking Regulators |
| High Power / Low Interest | Keep Satisfied — periodic updates, escalate only when needed, don't overwhelm with detail | Technology Governance Board, External Auditors, DPO |
| Low Power / High Interest | Keep Informed — regular communication, leverage as advocates, gather feedback actively | Customer Service Reps, Loan Officers, Compliance Analysts, Fraud Analysts, IT Operations, Data Engineering, Platform Engineering, Security Architect, Support Team |
| Low Power / Low Interest | Monitor — minimal effort, periodic check-ins, watch for changes in power or interest | Banking Customers (indirect), Industry Standards Bodies, Procurement, LLM Provider, Cloud Provider |

**Observations:**
- **Most critical quadrant:** High Power / High Interest — The CTO-CCO-Risk triad must remain aligned. Any misalignment between innovation speed (CTO/Digital Banking) and compliance rigor (CCO/Risk) will stall the project.
- **Potential advocates:** Loan Officers and Compliance Analysts are high-interest users who, once they see the platform working, become powerful internal champions for adoption.
- **Risk areas:** Technology Governance Board (High Power / Low Interest) could become a blocker if not proactively engaged with clear architecture decisions and standards compliance evidence.

## Key Influencers

| Influencer | Influence Type | Sphere of Influence | Relationship to Project | Engagement Strategy |
|-----------|---------------|--------------------|-----------------------|-------------------|
| Security Architect | Expert / Gatekeeper | Security architecture decisions, compliance certifications | Security assessment can block or enable architecture decisions across entire platform | Early engagement in architecture design, co-author security patterns, give ownership of security NFRs |
| Data Engineering Lead | Technical Gatekeeper | Data pipeline quality, RAG pipeline performance | Controls data infrastructure that all RAG agents depend on | Include in technology evaluation, co-design RAG pipeline architecture, give ownership of data quality SLAs |
| Senior Compliance Analyst | Institutional Knowledge | Regulatory interpretation, compliance workflow design | Deep understanding of regulatory nuance that informs compliance agent behavior design | Knowledge extraction sessions, subject matter expert for compliance agent rules, validate agent outputs |
| Head of Lending Operations | Process Expert | Loan workflow design, lending policy interpretation | Understands loan process intricacies that determine loan agent effectiveness | Co-design loan agent workflows, validate eligibility rules, pilot program champion |

## Approval Chains

| Decision Type | Approval Sequence | Typical Timeline | Escalation Path |
|--------------|-------------------|-----------------|----------------|
| Project Scope Changes | Platform Engineering Lead → CTO → Technology Governance Board | 2-4 weeks | CTO direct escalation to Board |
| Budget Allocation | CTO → CFO → Board Committee | 4-8 weeks | CEO intervention |
| Technology Selection | Platform Engineering → Security Architect → CTO → Governance Board | 3-6 weeks | CTO override with Board notification |
| Compliance-Impacting Changes | Compliance Analyst → CCO → Regulatory Affairs → External Regulator (if required) | 4-12 weeks | CCO direct escalation to Board |
| Data Handling / Privacy Changes | DPO → Security Architect → CCO | 2-4 weeks | DPO escalation to Board |

## Political Dynamics

| Dynamic | Stakeholders Involved | Risk Level | Mitigation Approach |
|---------|----------------------|------------|-------------------|
| Automation displacement anxiety | Branch staff, Union representatives, HR | High | Early change management engagement; position as "staff augmentation" not replacement; upskilling programs; pilot with willing teams first |
| Division sovereignty vs centralization | Division heads, Central platform team | Medium | Federated governance model — central platform with divisional customization authority; division-specific agent configurations |
| Compliance vs innovation tension | CCO vs Head of Digital Banking | Medium | Joint steering committee; compliance-by-design architecture; CCO involved from architecture phase; demonstrate compliance automation as innovation |
| Legacy system ownership resistance | CBS team, existing automation owners | Medium | Integration-first approach; coexistence strategy; no "rip and replace" messaging; gradual migration path |
| Vendor lock-in concerns | CTO, Procurement, IT Operations | Low | Multi-vendor LLM strategy; abstraction layers for vector DB and LLM; contractual exit clauses; open-source alternatives evaluated |

## Communication Plan

### Manage Closely (High Power / High Interest)

| Stakeholder | Channel | Frequency | Content Focus | Escalation Trigger | Owner |
|-------------|---------|-----------|--------------|-------------------|-------|
| CTO | 1:1 meeting + Steering Committee | Bi-weekly 1:1, Monthly steering | Architecture decisions, budget tracking, technology roadmap, risk register | Budget overrun >10%, critical architecture change, vendor issue | Platform Engineering Lead |
| CCO | 1:1 meeting + Compliance Review | Bi-weekly 1:1, Monthly compliance review | Compliance-by-design evidence, audit trail design, regulatory alignment | Any compliance gap, regulatory inquiry, agent decision accuracy issue | Compliance Analyst Lead |
| Head of Digital Banking | Steering Committee + Sprint Reviews | Bi-weekly steering, Sprint demos | Customer experience metrics, adoption KPIs, feature roadmap, pilot results | Customer-facing incident, adoption below target, UX issue | Product Owner |
| Head of Risk Management | Risk Review Board | Monthly risk review | Risk agent accuracy metrics, false positive/negative rates, operational risk | Fraud false negative, risk model drift, operational incident | Risk Reporting Lead |
| Banking Regulators | Formal regulatory submissions | Quarterly formal, Ad-hoc as needed | Regulatory compliance evidence, AI governance framework, audit trail samples | Regulatory inquiry, compliance gap discovery, material change | CCO |

### Keep Satisfied (High Power / Low Interest)

| Stakeholder | Channel | Frequency | Content Focus | Owner |
|-------------|---------|-----------|--------------|-------|
| Technology Governance Board | Architecture Review presentation | Monthly | Standards compliance evidence, integration patterns, security posture | Platform Engineering Lead |
| External Auditors | Formal audit preparation package | Quarterly | Control evidence, audit trail completeness, decision explainability documentation | Compliance Analyst Lead |
| DPO | Privacy review meeting | Monthly | Data flow diagrams, DPIA updates, data sovereignty evidence, LLM data handling | Security Architect |

### Keep Informed (Low Power / High Interest)

| Stakeholder | Channel | Frequency | Content Focus | Owner |
|-------------|---------|-----------|--------------|-------|
| User groups (CSRs, Loan Officers, Compliance Analysts, Fraud Analysts) | Town halls + Newsletter + Training sessions | Monthly town hall, Weekly newsletter, Training as scheduled | Feature previews, training schedules, feedback collection, success stories | Change Management Lead |
| Technical teams (IT Ops, Data Eng, Platform Eng, Security) | Sprint reviews + Technical standups + Slack channel | Weekly standups, Bi-weekly sprint reviews | Technical details, integration progress, blockers, architecture decisions | Platform Engineering Lead |
| Financial Advisors | Newsletter + Quarterly demo | Quarterly | Advisory agent capabilities, market data integration, client insight features | Product Owner |
| Branch/Regional Managers | Monthly operations dashboard + Quarterly review | Monthly dashboard, Quarterly review | Operational metrics, customer satisfaction scores, staff productivity impact | Head of Digital Banking |

### Monitor (Low Power / Low Interest)

| Stakeholder | Channel | Frequency | Content Focus | Owner |
|-------------|---------|-----------|--------------|-------|
| Banking Customers | NPS surveys + Service communications | Quarterly surveys | Service quality improvements, new capabilities, privacy assurance | Head of Digital Banking |
| Industry Standards Bodies | Annual review + Conference participation | Annual | Standards alignment, responsible AI practices | CTO |
| Vendors (LLM, Cloud, DB) | Monthly operational review | Monthly | SLA performance, roadmap alignment, cost optimization | Procurement / IT Ops |

## Escalation Framework

| Severity | Trigger | Notification | Response Time | Format |
|----------|---------|-------------|--------------|--------|
| Critical | Agent producing incorrect financial advice; data breach; regulatory violation; customer data exposure | CTO + CCO + Head of Risk immediately | 1 hour | Phone call + incident report; war room activation |
| High | Agent downtime >15min; compliance check failure; fraud false negative; P95 latency >10s | CTO + relevant division head | 4 hours | Email + war room if needed |
| Medium | Performance degradation; RAG accuracy drop below threshold; non-critical integration failure | Platform Engineering Lead + IT Operations | 24 hours | Email with incident template |
| Low | Non-critical bug; cosmetic UI issues; minor accuracy improvements needed; documentation gap | Development team lead | 1 week | Ticket in project management tool |

## RACI Matrix

| Activity / Decision | Responsible | Accountable | Consulted | Informed |
|--------------------|------------|------------|-----------|----------|
| Platform architecture design | Platform Engineering Lead | CTO | Security Architect, Data Engineering Lead | CCO, Head of Digital Banking, Technology Governance Board |
| Technology selection (LLM, Vector DB, Knowledge Graph) | Platform Engineering Lead | CTO | Security Architect, Procurement, Data Engineering Lead | Technology Governance Board, IT Operations |
| Agent workflow design (per domain) | Platform Engineering + Domain SMEs | Head of Digital Banking | Compliance Analysts, Loan Officers, Fraud Analysts | CTO, Branch Managers |
| Compliance framework design | Compliance Analyst Lead | CCO | DPO, Security Architect, Legal | CTO, Banking Regulators, External Auditors |
| Budget approval and allocation | CTO | CFO | Head of Digital Banking, Procurement | Board Committee, Division Heads |
| Go/No-Go decisions (phase gates) | Platform Engineering Lead | CTO | CCO, Head of Risk, Security Architect | All stakeholders |
| RAG knowledge base curation and quality | Data Engineering Lead | CTO | Domain SMEs (Lending, Compliance, Fraud, Advisory) | IT Operations, Platform Engineering |
| Production deployment decisions | IT Operations Lead | CTO | Security Architect, Platform Engineering Lead | All user groups, CCO, Head of Risk |
| User acceptance testing | Domain User Representatives | Head of Digital Banking | Platform Engineering, Compliance Analyst Lead | CTO, Branch Managers |
| Risk management and monitoring | Risk Reporting Team | Head of Risk Management | CCO, Security Architect, Fraud Analysts | CTO, Board, Banking Regulators |
