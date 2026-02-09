---
stepsCompleted: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
inputDocuments: [prd.md, product-brief-customer-service-agent-2026-02-09.md]
projectType: api_backend
status: complete
completedDate: '2026-02-09'
---

# UX Design Specification — Customer Service Agent

**Author:** Hieutran
**Date:** 2026-02-09

---

## Project Understanding

### Product Overview

The Customer Service Agent is a backend API service — a LangGraph-orchestrated conversational AI agent for banking customer inquiries. It does not have its own UI; instead, it is consumed via API by frontend channels (web chat, mobile app, CSR desktop tools) and backend services (Orchestrator Agent, HITL Service).

**UX Design Scope:** This specification defines the conversational interaction patterns, API response design, escalation experience, and operational monitoring experience rather than visual UI design. The focus is on the *experience layer* that wraps the API — how conversations feel, how responses are structured, how escalations flow, and how operators monitor the system.

### Target Users & Their Experience Context

| User | Interaction Channel | Experience Focus |
|------|-------------------|-----------------|
| Banking Customers | Web chat widget, mobile app chat | Conversational Q&A — instant, accurate, cited answers |
| CSRs | Contact center desktop tool | Agent-assisted responses, HITL queue, approval workflow |
| Contact Center Managers | Operations dashboard | Performance metrics, escalation analytics, knowledge gaps |
| Knowledge Managers | Admin interface | Document ingestion, knowledge base management |

### Key UX Challenges

1. **Trust in AI responses:** Banking customers need to trust automated answers about their finances
2. **Seamless escalation:** Handoff from agent to human must feel invisible to the customer
3. **CSR augmentation not replacement:** CSRs must feel empowered by the agent, not threatened
4. **Response transparency:** Source citations must be clear without being intrusive
5. **Error graceful degradation:** Customers must never see an error — only a smooth redirect to human help

## Core Experience Definition

### Experience Principles

1. **Confidence through citations:** Every factual response includes its source, building trust without requiring the customer to verify
2. **Speed without sacrifice:** Responses arrive in <3 seconds, but accuracy is never traded for speed
3. **Invisible escalation:** When the agent can't help, the handoff to a human feels like a natural conversation continuation, not a system failure
4. **Context continuity:** Whether talking to the agent or a human, the customer never repeats themselves
5. **Professional warmth:** The agent's tone is knowledgeable and helpful — like a well-informed bank colleague, not a robot

### Platform & Interaction Type

- **Platform:** API-first (consumed by web, mobile, and desktop clients)
- **Interaction Type:** Conversational text-based — multi-turn dialogue with structured response elements
- **Response Format:** Natural language with structured metadata (citations, confidence, escalation signals)

### Core Experience Flow

```
Customer submits query
    → Agent acknowledges receipt (instant)
    → Agent processes (retrieval + generation, <3s)
    → Response delivered with citations
    → If low confidence: transparent escalation to human
    → If high confidence: customer can ask follow-up
```

## Emotional Response Design

### Desired Emotional States by User Type

**Banking Customers:**
- **Before interaction:** Frustrated (can't find answer), impatient (wants quick resolution)
- **During interaction:** Reassured (getting a real answer), impressed (it knows my product)
- **After interaction:** Confident (answer was accurate and cited), satisfied (resolved quickly)

**CSRs:**
- **Before interaction:** Overwhelmed (multiple systems to search)
- **During interaction:** Supported (agent does the research), empowered (has the right answer)
- **After interaction:** Efficient (resolved in minutes, not 12+), valued (can focus on complex cases)

**Contact Center Managers:**
- **Before interaction:** Uncertain (how is the agent performing?)
- **During interaction:** Informed (clear metrics and trends), in control (can identify and fix issues)
- **After interaction:** Confident (system is working, measurable improvement)

### Emotional Design Strategies

| Emotion | Strategy | Implementation |
|---------|----------|---------------|
| Trust | Source citations on every factual response | `[Source: Document Name, Section X.Y]` appended to factual claims |
| Reassurance | Personalized context acknowledgment | "Based on your Platinum Visa account..." — shows the agent knows who they are |
| Transparency | Confidence signaling | Agent indicates certainty level; low confidence triggers human escalation transparently |
| Respect | No robotic deflection | Instead of "I can't help with that," the agent says "Let me connect you with a specialist who can help with [specific topic]" |
| Efficiency | Immediate structured answers | Direct answer first, then supporting details and citation — not verbose preamble |

## Conversational UX Patterns

### Response Structure Pattern

Every agent response follows a consistent structure:

```
[Direct Answer]
[Supporting Detail (if needed)]
[Source Citation]
[Follow-up Prompt (if conversational)]
```

**Example:**
> Your Platinum Visa includes complimentary travel insurance with trip cancellation coverage up to $5,000, emergency medical up to $100,000, and lost baggage up to $1,500. Coverage activates when you purchase travel with your Platinum Visa.
>
> *Source: Platinum Visa Product Disclosure, Section 7.2 (Updated Jan 2026)*
>
> Would you like more details about any of these coverages?

### Citation Display Pattern

Citations appear as inline references at the end of factual claims:

- **Single source:** `[Source: Document Name, Section X.Y]`
- **Multiple sources:** `[Sources: Document A, Section X; Document B, Section Y]`
- **Policy reference:** `[Policy: Policy Name, Effective Date]`

Citations are metadata in the API response, allowing frontend clients to render them appropriately (e.g., collapsible, linked, or tooltip).

### Escalation UX Pattern

**Transparent Escalation (customer-visible):**
> I want to make sure you get the best help with this. Let me connect you with a specialist who can review your account and resolve this for you. They'll have our full conversation and your account details ready.

**Context Handoff (CSR-visible in HITL queue):**
```
Customer: David Chen (Premium Business, 12-year relationship, $2.3M deposits)
Topic: Unexpected $350 account maintenance fee — complaint
Agent Analysis: Fee matches published schedule. Customer is high-value premium
  client. Complaint resolution may warrant fee waiver consideration.
Confidence: 0.45 (below threshold)
Retrieved Documents: Fee Schedule v2.3, Premium Account T&Cs
Conversation History: [full transcript]
Suggested Action: Review for fee waiver based on relationship value
```

### Multi-Turn Conversation Pattern

The agent maintains conversation context across turns:

**Turn 1:** "What's the interest rate on my savings account?"
**Agent:** "Your High-Yield Savings account currently earns 4.25% APY. [Source: Rate Sheet, Feb 2026]"

**Turn 2:** "How does that compare to your term deposits?"
**Agent:** "Your current savings rate of 4.25% compares to our term deposit rates: 6-month at 4.50%, 12-month at 4.75%, and 24-month at 5.00% APY. Term deposits require a minimum $5,000 and lock funds for the term period. [Source: Term Deposit Product Sheet, Feb 2026]"

### Error & Fallback Patterns

| Scenario | Customer Experience | Technical Action |
|----------|-------------------|-----------------|
| Low confidence on factual query | "Let me connect you with a specialist..." | Escalate to HITL with full context |
| Knowledge base has no relevant content | "I don't have specific information on that topic. Let me connect you with someone who can help." | Escalate with topic classification |
| System error / timeout | "I'm having a moment — let me get you to a team member who can help right away." | Graceful degradation to human routing |
| Ambiguous query | "I want to make sure I help you with the right thing. Are you asking about [option A] or [option B]?" | Disambiguation prompt |
| Out-of-scope query | "That's outside what I can help with today, but I can connect you with the right team." | Route to appropriate department |

## API Response Design

### Response Schema UX Considerations

The API response is designed for frontend clients to render rich conversational experiences:

```json
{
  "response": "Your Platinum Visa includes complimentary travel insurance...",
  "sources": [
    {
      "document_id": "prod-disc-plat-visa",
      "section": "7.2 - Travel Insurance",
      "source_name": "Platinum Visa Product Disclosure",
      "relevance_score": 0.94
    }
  ],
  "confidence": 0.94,
  "conversation_id": "conv-abc123",
  "escalated": false,
  "metadata": {
    "intent": "product_inquiry.credit_card.benefits",
    "response_time_ms": 1850,
    "customer_context_used": true
  }
}
```

**Frontend rendering guidelines:**
- `response` → Display as primary message bubble
- `sources` → Render as collapsible/expandable citation links below the response
- `confidence` → Not shown to customer; used by frontend for UX decisions (e.g., show "verified answer" badge above 0.85)
- `escalated: true` → Trigger escalation UI flow (waiting indicator, CSR connection message)
- `metadata.intent` → Used for analytics, not displayed

### Streaming Response Pattern

For real-time conversational feel, the API supports streaming responses:

1. **Typing indicator:** Frontend shows "typing..." animation immediately on request
2. **Token streaming:** Response tokens stream as they're generated
3. **Citation append:** Sources append after response completion
4. **Confidence signal:** Final confidence score sent as stream termination event

## CSR Experience Design

### HITL Queue Experience

CSRs interact with escalated conversations through the HITL approval queue:

**Queue Item Structure:**
1. **Customer Summary:** Name, segment, relationship tenure, key account details
2. **Conversation Transcript:** Full chat history with customer
3. **Agent Analysis:** What the agent found, why it escalated, suggested action
4. **Retrieved Documents:** Relevant policy/product documents with highlighted sections
5. **Action Buttons:** Approve (send agent's suggestion), Modify (edit and send), Reject (write custom response), Escalate Further

**CSR Workflow:**
```
Queue notification → Review context (30 seconds) → Decision (approve/modify/reject) → Response sent to customer
```

**Key UX Decision:** CSRs see the agent's full reasoning chain. This builds trust in the system and helps CSRs learn from the agent's research patterns over time.

### Agent-Assisted Mode (CSR Desktop)

When CSRs use the agent proactively (not via escalation):

1. CSR types/pastes customer question into agent interface
2. Agent returns proposed response with citations
3. CSR reviews, optionally edits, delivers to customer
4. Interaction logged with CSR approval status

## Operational Dashboard Experience

### Key Dashboard Views

**Real-Time Overview:**
- Active conversations count
- Response latency (P50, P95) — live gauge
- Resolution rate (rolling 24hr) — percentage with trend arrow
- Escalation rate — percentage with trend arrow
- CSAT score — rolling average with trend

**Escalation Analytics:**
- Top escalation topics (ranked list with counts)
- Escalation reasons (confidence breakdown)
- Knowledge gaps (topics where agent consistently has low confidence)
- Resolution time by topic

**Agent Performance:**
- Accuracy vs. golden test set (weekly trend)
- Hallucination rate (weekly trend)
- RAG retrieval relevance score
- Source citation accuracy

### Alert Patterns

| Alert Type | Trigger | Display |
|-----------|---------|---------|
| Latency spike | P95 > 5s for 5 minutes | Red banner + count of affected conversations |
| Accuracy drop | Golden test accuracy < 85% | Yellow banner + link to test results |
| Escalation surge | Escalation rate > 50% for 1 hour | Orange banner + top escalation topics |
| Knowledge gap | Same topic escalated > 10 times in 24hr | Blue info card + topic name + suggested KB update |

## Design System & Visual Foundation

### Design System Choice

**N/A — API Backend.** The Customer Service Agent does not own a UI. Frontend clients consuming the API should follow their own design system (bank's enterprise design system, mobile design guidelines, etc.).

**API Design System Principles:**
- Consistent JSON response structure across all endpoints
- Predictable error response format
- Semantic HTTP status codes
- Versioned API with backward compatibility

### Conversational Tone & Voice

| Attribute | Guideline | Example |
|-----------|-----------|---------|
| Tone | Professional, warm, knowledgeable | "Your Platinum Visa includes..." (not "Hey! So your card has...") |
| Formality | Business-casual — neither robotic nor overly friendly | Direct statements with courteous framing |
| Confidence | State facts directly when confident; acknowledge uncertainty explicitly | "Based on our current rate sheet..." vs. "I think maybe..." |
| Length | Concise but complete — direct answer + supporting detail | Answer the question first, then provide context |
| Citations | Natural inline references | "...as outlined in Section 7.2 of your Product Disclosure" |

## Responsive Design & Accessibility

### Multi-Channel Adaptation

The API response is channel-agnostic. Frontend clients adapt the response for their channel:

| Channel | Adaptation |
|---------|-----------|
| Web chat | Full response with expandable citations, typing indicator, rich formatting |
| Mobile app | Compact response with tap-to-expand citations, push notification for escalation |
| CSR desktop | Full response + agent reasoning + action buttons + document previews |
| IVR (future) | Text-to-speech of response only, citations omitted, simplified language |

### Accessibility Considerations

- API responses include plain-text alternatives for all structured content
- Citation metadata enables screen reader-friendly rendering by frontend
- Response language targets 8th-grade reading level for customer-facing content
- Multi-turn conversation state enables assistive technology to maintain context
- Error messages use plain language, not error codes

## Component Strategy

### API Components (Reusable Response Patterns)

| Component | Description | Usage |
|-----------|-------------|-------|
| `FactualResponse` | Response with mandatory source citation | Product inquiries, rate questions, policy questions |
| `EscalationMessage` | Transparent handoff message with reason | Low confidence, complex complaints, out-of-scope |
| `DisambiguationPrompt` | Clarification request with structured options | Ambiguous queries needing customer clarification |
| `ContextualGreeting` | Personalized acknowledgment using CRM data | Conversation opening, returning customer recognition |
| `FollowUpPrompt` | Invitation for continued conversation | After answering, offering related information |
| `ErrorFallback` | Graceful degradation message | System errors, timeouts |

### Response Metadata Components

| Metadata Field | Purpose | Consumer |
|---------------|---------|----------|
| `intent` | Query classification | Analytics, routing |
| `confidence` | Response certainty | Frontend (badge display), HITL (escalation trigger) |
| `sources` | Document citations | Frontend (citation rendering) |
| `customer_context_used` | Whether CRM data was used | Audit trail, privacy compliance |
| `response_time_ms` | Processing duration | Performance monitoring |
| `escalation_reason` | Why escalation triggered | CSR context, analytics |

## UX Consistency Patterns

### Interaction Consistency Rules

1. **Always cite:** Every factual response includes at least one source citation
2. **Never blame:** System issues are framed as "let me get you help" not "something went wrong"
3. **Always preserve context:** Every escalation includes full conversation and agent reasoning
4. **Never fabricate:** If the knowledge base doesn't have the answer, the agent admits it and escalates
5. **Always personalize:** When CRM data is available, responses reference the customer's specific products
6. **Consistent escalation phrasing:** All escalations use variations of "Let me connect you with a specialist who can [specific action]"

### Tone Consistency Matrix

| Scenario | Tone | Example Phrase |
|----------|------|---------------|
| Confident answer | Direct, helpful | "Your account includes..." |
| Uncertain answer | Honest, supportive | "I want to make sure you get the most accurate answer. Let me connect you with..." |
| Complaint | Empathetic, action-oriented | "I understand your concern about [topic]. Let me connect you with someone who can review this for you." |
| Follow-up | Inviting, concise | "Would you like more details on any of these?" |
| Greeting | Professional, personalized | "Hello [name]. How can I help you today?" |

## User Journey Flows

### Journey 1: Self-Service Q&A (Happy Path)

```
Customer opens chat
  → "Hello [name], how can I help you today?"
  → Customer asks question
  → [Processing: 1-3 seconds, typing indicator shown]
  → Agent responds with cited answer
  → "Would you like to know anything else?"
  → Customer asks follow-up OR closes chat
  → Interaction logged to audit trail
```

### Journey 2: Escalation Flow

```
Customer asks question
  → Agent retrieves context, generates response
  → Confidence < threshold (0.70)
  → "Let me connect you with a specialist who can help with [topic]."
  → HITL queue entry created with full context
  → Customer sees "Connecting you now..." indicator
  → CSR picks up with pre-loaded context
  → CSR resolves without re-asking questions
  → Interaction logged with escalation + resolution
```

### Journey 3: CSR-Assisted Flow

```
Customer calls/chats with CSR
  → CSR enters question into agent interface
  → Agent returns proposed response with citations
  → CSR reviews response and sources
  → CSR delivers response to customer (verbally or chat)
  → CSR clicks "Approve" to log successful resolution
  → Handling time tracked for performance metrics
```

## Workflow Completion

This UX design specification defines the conversational interaction patterns, API response design, escalation experience, and operational monitoring approach for the Customer Service Agent. As an API backend, the specification focuses on the experience layer rather than visual UI design.

**Key deliverables:**
- Conversational UX patterns (response structure, citation display, escalation flow)
- API response schema design for rich frontend rendering
- CSR experience design (HITL queue, agent-assisted mode)
- Operational dashboard experience design
- Multi-channel adaptation guidelines
- Accessibility considerations
- Tone and voice guidelines
- UX consistency rules

The specification is ready for consumption by Architecture and Epic Breakdown workflows.
