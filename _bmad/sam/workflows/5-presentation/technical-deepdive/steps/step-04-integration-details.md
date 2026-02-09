# Step 4: Integration Details

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative technical documentation
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on integration architecture details only
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Present integration patterns with rationale
- Include sequence diagrams for key flows
- Detail API design conventions and event architecture
- Update frontmatter `stepsCompleted: [1, 2, 3, 4]` before loading next step
- FORBIDDEN to load next step until user approves integration details

## CONTEXT BOUNDARIES:

- Integration design document is the primary source
- Solution architecture provides the container-level integration view
- NFR spec provides reliability and performance targets for integrations
- ADRs may contain integration-related decisions

## YOUR TASK:

Detail integration patterns, API design, event architecture, and data flows with sequence diagrams for key interactions.

## INTEGRATION DETAILS SEQUENCE:

### 1. Integration Patterns Overview

"**Integration Patterns Used:**

| Pattern | Where Applied | Why This Pattern | Key Characteristics |
|---------|-------------|-----------------|-------------------|
| [e.g., Request-Reply (REST)] | [Between which components] | [Rationale] | [Sync, strong consistency] |
| [e.g., Pub-Sub (Events)] | [Between which components] | [Rationale] | [Async, loose coupling] |
| [e.g., Shared Database] | [Where] | [Rationale] | [Strong consistency, tight coupling trade-off] |

**Pattern selection rationale:**
- Synchronous patterns used for: [scenarios requiring immediate response]
- Asynchronous patterns used for: [scenarios where decoupling and resilience matter]
- Hybrid patterns: [where both are used and why]

**Does this pattern overview capture the integration philosophy?**"

### 2. API Design

"**API Design Conventions:**

| Convention | Choice | Rationale |
|-----------|--------|-----------|
| API Style | [REST / GraphQL / gRPC] | [Why] |
| Versioning | [URI / Header / Query param] | [Why] |
| Authentication | [OAuth2 / API Key / JWT] | [Why] |
| Rate Limiting | [Strategy] | [Limits and rationale] |
| Error Handling | [RFC 7807 / Custom / etc.] | [Format and conventions] |
| Pagination | [Cursor / Offset / Keyset] | [Why] |

**Key API contracts:**

For each critical API endpoint:
- **Endpoint:** [Path]
- **Purpose:** [What it does]
- **Request/Response:** [Summary of payload structure]
- **Error scenarios:** [Key failure modes and responses]

**Any API design decisions the audience will want to discuss?**"

### 3. Event Architecture

"**Event Architecture:**

**Event infrastructure:**
- **Broker:** [Technology and configuration]
- **Schema format:** [Avro / JSON Schema / Protobuf]
- **Schema registry:** [Yes/No, which one]

**Event catalog:**

| Event | Producer | Consumer(s) | Schema | Ordering | Idempotency |
|-------|---------|------------|--------|---------|-------------|
| [Event 1] | [Service] | [Service(s)] | [Format] | [Guarantee] | [Strategy] |

**Event flow patterns:**
- **Ordering guarantees:** [What's guaranteed and what's not]
- **Dead letter handling:** [Strategy for failed events]
- **Replay capability:** [Can events be replayed? How?]

**Is the event architecture section at the right depth?**"

### 4. Key Interaction Flows

Present sequence diagrams for the most important flows:

"**Key Interaction Flow 1: [Flow Name]**

```mermaid
sequenceDiagram
    participant User
    participant API
    participant Service
    participant Database
    participant External

    User->>API: [Action]
    API->>Service: [Call]
    Service->>Database: [Query/Update]
    Service->>External: [Integration call]
    External-->>Service: [Response]
    Service-->>API: [Result]
    API-->>User: [Response]
```

**Key points about this flow:**
- [What to notice about this interaction]
- [Error handling at each step]
- [Performance considerations]

**Key Interaction Flow 2: [Flow Name]**
[Second sequence diagram for another critical flow]

**Which additional flows would the audience want to see diagrammed?**"

### 5. Integration Resilience

"**Integration Resilience Patterns:**

| Pattern | Where Applied | Configuration |
|---------|-------------|--------------|
| Circuit Breaker | [External calls] | [Thresholds and fallback behavior] |
| Retry with Backoff | [Transient failure scenarios] | [Max retries, backoff strategy] |
| Timeout | [All external calls] | [Timeout values by integration] |
| Bulkhead | [Resource isolation] | [Thread pool / connection pool sizing] |

**Failure mode analysis:**
- [What happens when external system X is down]
- [What happens when the message broker is unavailable]
- [How does the system degrade gracefully]

**Any resilience concerns the audience will raise?**"

### 6. Update Output Document

Populate the Integration Architecture section of the template.

### 7. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3, 4]
integration_details_status: 'approved'
```

**[A] Amend** the integration details
**[P] Pause** and save progress
**[C] Continue** to NFR evidence

## SUCCESS METRICS:

- Integration patterns documented with rationale
- API design conventions clearly specified
- Event architecture detailed with schemas and guarantees
- Key flows illustrated with sequence diagrams
- Resilience patterns documented with configuration
- Failure mode analysis completed
- User approved integration details for the technical audience

## FAILURE MODES:

- Integration patterns listed without rationale
- Missing sequence diagrams for critical flows
- Event architecture without ordering or idempotency details
- No failure mode analysis
- API design without error handling conventions
- Proceeding without user approval

## NEXT STEP:

After user selects [C], load `./step-05-nfr-evidence.md`
