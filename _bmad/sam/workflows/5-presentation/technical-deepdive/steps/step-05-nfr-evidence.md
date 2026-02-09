# Step 5: NFR Evidence

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative evidence building
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on NFR strategy and evidence only
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Map each quality attribute to specific architecture mechanisms
- Present evidence for how targets are achievable
- Address performance, security, scalability, and reliability specifically
- Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5]` before loading next step
- FORBIDDEN to load next step until user approves NFR evidence

## CONTEXT BOUNDARIES:

- NFR specification is the primary source for targets and requirements
- Solution architecture shows how NFRs are addressed architecturally
- Integration design shows reliability and performance patterns
- Risk register may contain NFR-related risks

## YOUR TASK:

Demonstrate how each quality attribute is achieved through specific architecture mechanisms. Present evidence for performance targets, security architecture, scalability strategy, and reliability approach.

## NFR EVIDENCE SEQUENCE:

### 1. NFR Strategy Matrix

"**NFR Strategy Summary:**

| NFR | Target | Architecture Strategy | Supporting Mechanism | Validation Approach |
|-----|--------|----------------------|---------------------|-------------------|
| [Performance] | [e.g., <200ms p99 response] | [e.g., Caching + async processing] | [Specific components/patterns] | [How we'll prove it] |
| [Availability] | [e.g., 99.9% uptime] | [e.g., Multi-AZ + circuit breakers] | [Specific components/patterns] | [How we'll measure it] |
| [Scalability] | [e.g., 10x current load] | [e.g., Horizontal scaling + event-driven] | [Specific components/patterns] | [How we'll test it] |
| [Security] | [e.g., SOC2 compliant] | [e.g., Zero-trust + encryption at rest/transit] | [Specific components/patterns] | [How we'll verify it] |

**Does this matrix capture all the critical NFRs?**"

### 2. Performance Analysis

"**Performance Strategy:**

**Hot path analysis:**
- [Identify the critical performance path in the system]
- [Expected latency budget breakdown per hop]
- [Where caching is applied and expected hit rates]

**Performance architecture:**

| Concern | Strategy | Expected Result |
|---------|---------|----------------|
| Response latency | [Caching, connection pooling, async offloading] | [Target met because...] |
| Throughput | [Horizontal scaling, load balancing, batching] | [Target met because...] |
| Resource efficiency | [Right-sizing, auto-scaling, connection management] | [Optimization approach] |

**Performance risks and mitigations:**
- [From risk register: performance-related risks and how they're addressed]

**Evidence / validation approach:**
- [POC results if available]
- [Vendor benchmarks or reference architectures]
- [Load testing plan]

**Is this performance evidence convincing for the technical audience?**"

### 3. Security Architecture

"**Security Architecture:**

**Authentication and Authorization:**
- **Authentication:** [Mechanism, flow, token management]
- **Authorization:** [RBAC/ABAC, enforcement points, policy management]
- **Session management:** [Strategy, token lifetime, refresh approach]

**Data Protection:**
- **At rest:** [Encryption method, key management]
- **In transit:** [TLS version, certificate management]
- **In use:** [Any additional protections]

**Security boundaries:**
- [Network segmentation approach]
- [API security (rate limiting, input validation, CORS)]
- [Container/service security]

**Compliance mapping:**
- [How each compliance requirement is addressed architecturally]

**Threat mitigations:**
- [OWASP Top 10 or relevant threat model coverage]

**Any security concerns the audience will raise?**"

### 4. Scalability Strategy

"**Scalability Strategy:**

**Horizontal scaling:**
- [Which components scale horizontally]
- [Scaling triggers and limits]
- [State management for scaled components]

**Vertical scaling:**
- [Where vertical scaling is used and its limits]

**Data scalability:**
- [Database scaling strategy (read replicas, sharding, partitioning)]
- [Cache scaling strategy]
- [Event/message scaling strategy]

**Scaling evidence:**
- [Current load vs. target load analysis]
- [Bottleneck identification and mitigation]
- [Cost of scaling (linear vs. sub-linear vs. super-linear)]

**Is the scalability story convincing?**"

### 5. Reliability and Resilience

"**Reliability Strategy:**

**Failure modes and responses:**

| Failure Scenario | Detection | Response | Recovery Time |
|-----------------|-----------|----------|--------------|
| [Service failure] | [Health check] | [Auto-restart + circuit break] | [Target] |
| [Database failure] | [Connection monitoring] | [Failover to replica] | [Target] |
| [Network partition] | [Timeout detection] | [Graceful degradation] | [Target] |

**Disaster recovery:**
- **RPO (Recovery Point Objective):** [Target]
- **RTO (Recovery Time Objective):** [Target]
- **DR strategy:** [Active-passive, active-active, backup-restore]

**Observability:**
- **Metrics:** [What's measured and how]
- **Logging:** [Structured logging approach, correlation IDs]
- **Tracing:** [Distributed tracing implementation]
- **Alerting:** [Alert routing, escalation, on-call model]

**Is the reliability evidence sufficient for this audience?**"

### 6. Update Output Document

Populate the NFR Strategy & Evidence section of the template.

### 7. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3, 4, 5]
nfr_evidence_status: 'approved'
```

**[A] Amend** the NFR evidence
**[P] Pause** and save progress
**[C] Continue** to completion

## SUCCESS METRICS:

- Every critical NFR mapped to specific architecture mechanisms
- Performance analysis includes hot path and latency budget
- Security architecture covers auth, data protection, and compliance
- Scalability strategy addresses horizontal, vertical, and data scaling
- Reliability includes failure modes, DR, and observability
- Evidence or validation approach provided for each NFR
- User approved NFR evidence for the technical audience

## FAILURE MODES:

- NFRs listed without specific architecture mechanisms
- Performance claims without evidence or validation plan
- Security architecture too high-level (no specific mechanisms)
- Scalability without bottleneck analysis
- Reliability without failure mode analysis
- Proceeding without user approval

## NEXT STEP:

After user selects [C], load `./step-06-complete.md`
