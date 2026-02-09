---
stepsCompleted: [1, 2, 3, 4, 5, 6]
inputDocuments: [problem-assessment.md, requirements-spec.md, solution-options.md,
  solution-architecture.md, integration-design.md, tradeoff-analysis.md,
  implementation-handoff.md, stakeholder-map.md, constraint-landscape.md,
  tech-evaluation.md, poc-plan.md]
date: '2026-02-09'
author: Hieutran
---

# Product Brief: Customer Service Agent

## Executive Summary

The Customer Service Agent is an AI-powered conversational assistant that handles customer inquiries — account questions, product information, FAQ responses, and complaint routing — grounded in the bank's product catalog, policy documents, and customer history via RAG. It replaces the current keyword-based chatbot (30% resolution rate, 12-minute average handling time) with a contextually aware agent that targets >70% first-contact resolution and <4-minute handling time. As a Phase 1a agent, it is the highest-volume, highest-ROI, lowest-risk entry point to the AI Agentic Platform, serving both Customer Service Representatives (CSRs) and banking customers directly.

## Core Vision

### Problem Statement

Customer service operations are hampered by fragmented, manual-heavy workflows where representatives must search across 5-10 disconnected systems — CRM, product catalogs, policy documents, FAQs, and the Core Banking System — to answer each customer inquiry. The current chatbot resolves only 30% of inquiries using keyword matching with no contextual understanding, forcing the remaining 70% to escalate to human agents with no context preservation, resulting in repeated information gathering and 12-minute average handling times.

### Problem Impact

| Impact Dimension | Current State | Industry Benchmark | Gap |
|-----------------|-------------|-------------------|-----|
| Average handling time | 12 minutes | 4 minutes | 3x above benchmark |
| First-contact resolution | 30% | 65% | -35 percentage points |
| Net Promoter Score (NPS) | -5 | +20 | -25 points below average |
| Staff time on manual research | 40% of productive hours | 10-15% | 25-30 percentage points wasted |

The customer service gap drives an estimated $5-8M annually in excess staffing costs, contributes directly to the -5 NPS score, and increases customer churn as digitally-native competitors offer instant, contextual service.

### Why Existing Solutions Fall Short

- **Keyword-based chatbot:** No semantic understanding; fails on paraphrased queries, multi-topic questions, or anything not in scripted flows. 70% escalation rate.
- **CRM search:** Returns records, not answers. CSRs must manually interpret customer history and cross-reference with product catalogs and policies.
- **FAQ/Document Management System:** No semantic search capability. Staff cannot quickly find relevant policy sections; outdated documents create compliance risk.
- **RPA bots:** Rule-based task automation only; cannot reason across multiple knowledge sources or handle nuanced customer requests. High maintenance cost (~30% of implementation cost annually).

**Root Causes:** Absence of semantic knowledge infrastructure (RC-1), rule-based automation paradigm (RC-2), and siloed organizational data architecture (RC-3) prevent any current system from providing contextual, knowledge-grounded customer service.

### Proposed Solution

Deploy a LangGraph-orchestrated Customer Service Agent grounded in institutional knowledge via RAG. The agent:
- Receives customer inquiries via API gateway (FR-25) and routes through the Orchestrator Agent (FR-03)
- Retrieves relevant context from product catalog, FAQ, policy documents, and customer history using vector similarity search (FR-08)
- Generates contextual, cited responses using Claude LLM via Bedrock, with PII tokenization (NFR-07)
- Escalates to human CSRs when confidence is below threshold, preserving full conversation context (FR-15)
- Logs every decision to the audit trail (FR-26) with source citations and confidence scores

The agent is defined as a LangGraph StateGraph (FR-01) with typed state, conditional routing, and graceful degradation to human handoff.

### Key Differentiators

- **RAG-grounded responses:** Every answer is backed by retrieved documents with source citations — no hallucinated financial information
- **Context preservation on escalation:** When confidence is low, the agent hands off to a human CSR with full conversation context, retrieved documents, and reasoning chain — no information re-gathering
- **PII-safe architecture:** Customer data is tokenized before LLM calls and de-tokenized in responses; no raw PII leaves the bank's infrastructure
- **Auditable decisions:** Every interaction is logged with inputs, retrieved context, reasoning, output, and confidence score for compliance review
- **Graceful degradation:** Agent failure always routes to human with full context; customers never see an error message
- **Multi-source knowledge synthesis:** Unlike current keyword search, the agent reasons across product catalogs, policies, customer history, and FAQs simultaneously

## Target Users

### Primary Users

| User Group | Description | Usage Pattern | Key Need |
|-----------|-------------|--------------|----------|
| Customer Service Representatives (CSRs) | Contact center staff handling inbound customer inquiries | Daily, high-volume — agent assists with every interaction | Fast, accurate responses grounded in product catalog and policies; seamless handoff when agent cannot resolve |
| Banking Customers (Direct) | Retail and commercial banking customers using self-service channels | On-demand via web/mobile — seeking account information, product questions, complaint status | Instant, accurate answers without waiting for human agent; contextual understanding of their question |

### Secondary Users

| User Group | Description | Usage Pattern | Key Need |
|-----------|-------------|--------------|----------|
| Contact Center Manager | Manages CSR team performance and operations | Weekly — reviews agent performance dashboards, escalation patterns | Operational metrics, customer satisfaction scores, agent resolution rates |
| Branch/Regional Managers | Oversee regional customer service quality | Weekly/Monthly — monitors customer satisfaction trends | NPS improvement, handling time reduction, staff productivity gains |
| Head of Digital Banking | Executive sponsor for digital customer experience | Monthly — reviews adoption and business impact | Adoption KPIs, CSAT improvement, cost savings evidence |

### User Journey

1. **Discovery:** Customer contacts bank via web chat, mobile app, or phone IVR; CSR receives inbound inquiry in contact center platform
2. **Onboarding:** Customer or CSR submits query to the agent via natural language; agent classifies intent and retrieves relevant context from knowledge bases
3. **Core Usage:** Agent provides contextual, cited response drawing from product catalog, policy documents, FAQ, and customer account history; CSR reviews and delivers (or customer receives directly in self-service mode)
4. **Escalation:** If confidence is below threshold or query requires human judgment, agent escalates with full context to human CSR — no information loss
5. **Success Moment:** Customer receives an accurate, instant answer with source citations; CSR handles inquiry in <4 minutes instead of 12; CSAT improves

## Success Metrics

### Business Objectives

| Objective | Description | Strategic Value |
|----------|-------------|----------------|
| Operational efficiency | Reduce CSR average handling time from 12 minutes to <4 minutes through AI-assisted responses | $5-8M annual FTE savings from CSR productivity improvement (40% of customer service cost reduction) |
| Customer experience | Improve first-contact resolution from 30% to >70%, reducing repeat contacts and escalations | NPS improvement from -5 to +20; customer retention improvement; competitive parity with digital-native banks |
| Knowledge democratization | Make institutional knowledge accessible to all CSRs and customers via natural language queries | Faster new CSR onboarding (weeks to days); reduced dependency on senior staff knowledge |

### Key Performance Indicators

| KPI | Baseline | Target | Measurement Method | Frequency |
|-----|----------|--------|-------------------|-----------|
| First-contact resolution rate | 30% | >70% | Agent interaction logs + escalation tracking | Weekly |
| Average handling time | 12 minutes | <4 minutes | Agent interaction duration metrics | Weekly |
| Customer satisfaction (CSAT) | 3.2/5 | >4.5/5 | Post-interaction customer survey | Weekly |
| Agent response accuracy | N/A (new) | >90% (vs golden test set) | Golden test set evaluation (100 queries) | Weekly |
| Hallucination rate | N/A (new) | <2% on factual queries | Automated factual grounding check against source documents | Weekly |
| Escalation rate | 70% (current chatbot) | <30% | Escalation events / total interactions | Weekly |
| Agent response latency (P95) | N/A (new) | <3 seconds | Agent performance monitoring (LangFuse) | Real-time |
| RAG retrieval relevance | N/A (new) | >95% relevance score | RAG evaluation pipeline (golden dataset) | Weekly |

## MVP Scope

### Core Features

| Feature | Requirement ID | Description | Priority |
|---------|---------------|-------------|----------|
| Conversational Q&A over product catalog and FAQ | FR-17 | Agent answers customer questions about products, accounts, rates, and policies grounded in RAG | Must Have |
| Vector similarity search with metadata filtering | FR-08 | Sub-500ms retrieval from product catalog, FAQ, and policy knowledge bases with source/division filters | Must Have |
| Document ingestion for customer service knowledge | FR-07 | Ingest product catalogs, FAQ documents, policy PDFs, and operational guides into vector store | Must Have |
| Knowledge base management (CS division) | FR-09 | CRUD operations on customer service knowledge bases with division-level access control | Must Have |
| CRM integration for customer context | FR-23 | Read customer profile, interaction history, and account summary from CRM during conversations | Must Have |
| Confidence-based escalation to human CSR | FR-17, FR-14 | Escalate to human when confidence < threshold with configurable triggers | Must Have |
| Full context preservation on escalation | FR-15 | Preserve conversation history, retrieved documents, reasoning chain, and confidence when handing off to CSR | Must Have |
| HITL approval queue for CSR review | FR-13 | Queue for CSRs to review, approve, modify, or reject agent-proposed responses | Must Have |
| Audit trail for every interaction | FR-26 | Log inputs, retrieved context, reasoning, output, confidence score, and approval status | Must Have |
| LangGraph workflow orchestration | FR-01 | Agent defined as StateGraph with typed state, conditional routing, and state persistence | Must Have |
| Supervisor routing from Orchestrator | FR-03 | Agent receives routed requests from Orchestrator Agent based on intent classification | Must Have |
| PII tokenization on LLM calls | NFR-07 | All customer PII tokenized before sending to Bedrock; de-tokenized in response | Must Have |

### Out of Scope for MVP

- Voice/speech integration (agent operates via text API; voice transcription is a wrapper concern)
- Proactive outbound customer engagement (agent responds to inbound queries only)
- Sentiment analysis and emotional intelligence features
- Multi-language support beyond English
- Integration with social media channels
- Customer self-service portal UI (agent exposed as API; UI is a separate workstream)
- Advisory or financial planning capabilities (handled by Advisory Agent, Phase 2)

### MVP Success Criteria

| Criterion | Threshold | Measurement |
|----------|-----------|-------------|
| First-contact resolution | >70% | Interaction logs — resolved without escalation |
| Response accuracy | >90% vs golden test set | 100-query golden test evaluation |
| Escalation with context preservation | 100% of escalations preserve full context | HITL queue audit — context completeness check |
| Response latency (P95) | <3 seconds | End-to-end trace timing |
| Audit trail completeness | 100% of interactions logged | Audit service coverage metric |
| Source citation accuracy | >95% correct citations | Manual verification of 50 sampled interactions |
| Customer satisfaction | >4.0/5 on post-interaction survey | CSAT survey results (pilot users) |
| Zero customer-visible errors | 0 error responses to customers | Error monitoring — all failures gracefully degrade to human handoff |

### Future Vision

**Phase 1b (months 9-15):**
- Hybrid search (vector + BM25) for improved recall on edge-case queries (FR-11)
- RAG quality evaluation automation with weekly regression testing (FR-10)
- Agent A/B testing for prompt optimization (FR-06)
- HITL SLA monitoring for escalation queue performance (FR-16)

**Phase 2 (months 15-24):**
- Multi-modal document support for processing images and tables in customer communications (FR-12)
- Proactive customer engagement based on account events
- Multi-language support
- Integration with Advisory Agent for cross-sell recommendations
- Knowledge graph integration for entity relationship queries (e.g., "What products does customer X have?")
