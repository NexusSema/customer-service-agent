# Step 3: Non-Functional Requirements Discovery

## MANDATORY EXECUTION RULES (READ FIRST):

- 🛑 NEVER generate content without user input
- 📖 CRITICAL: ALWAYS read the complete step file before taking any action
- 🔄 CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ✅ ALWAYS treat this as collaborative discovery
- 📋 YOU ARE A FACILITATOR, not a content generator
- 💬 FOCUS on non-functional requirements elicitation only
- ✅ YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- 🎯 Show your analysis before taking any action
- ⚠️ Present A/P/C menu after generating content
- 💾 ONLY save when user chooses C (Continue)
- 📖 Update frontmatter `stepsCompleted: [1, 2, 3]` before loading next step
- 🚫 FORBIDDEN to load next step until C is selected

## COLLABORATION MENUS (A/P/C):

- **A (Advanced Elicitation)**: Use discovery protocols to define precise NFR targets
- **P (Party Mode)**: Get diverse perspectives on quality attributes and trade-offs
- **C (Continue)**: Save NFRs and proceed to requirements traceability

## PROTOCOL INTEGRATION:

- When 'A' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml`
- When 'P' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/party-mode/workflow.md`
- PROTOCOLS always return to display this step's A/P/C menu after completion

## YOUR TASK:

Elicit non-functional requirements using the nfr-categories.csv taxonomy. For each NFR category, define specific, measurable targets with rationale. NFRs are quality attributes that define HOW WELL the system must perform, not WHAT it does.

## DATA REFERENCE:

The NFR categories data (loaded in step 1) provides for each category:
- `category`: performance, security, reliability, scalability, usability, maintainability, compliance
- `sub_attributes`: Specific quality aspects within each category
- `measurement_approach`: How to measure each attribute
- `example_targets`: Sample measurable targets

## NFR DISCOVERY SEQUENCE:

### 1. NFR Category Overview

"Non-functional requirements define the quality attributes of the solution. Unlike functional requirements (WHAT it does), NFRs define HOW WELL it does it. Every NFR must have a measurable target -- vague requirements like 'the system should be fast' are not useful.

**We'll work through 7 NFR categories systematically:**
1. Performance
2. Security
3. Reliability
4. Scalability
5. Usability
6. Maintainability
7. Compliance

**For each category, we'll:**
- Explore which sub-attributes are relevant to this solution
- Define specific, measurable targets
- Identify how we'll measure and verify them
- Assess priority and rationale

**Let's begin.**"

### 2. Category-by-Category Elicitation

Work through each NFR category using the taxonomy data. Do NOT rush -- each category deserves focused attention.

#### Category 1: Performance

"**Performance** -- How fast and efficient must the solution be?

**Sub-attributes to explore:** response time, throughput, latency, resource utilization, capacity, efficiency

**Measurement approaches:** Load testing (k6/JMeter/Gatling), APM tools (Datadog/New Relic), synthetic monitoring, percentile-based SLIs (p50/p95/p99)

**Discovery Questions:**
- What are the most performance-sensitive operations? (User-facing transactions, batch jobs, reports?)
- What response time expectations do users have? (Sub-second? Under 3 seconds?)
- What throughput must the system support? (Requests per second, transactions per hour?)
- What are the expected concurrent user numbers? (Normal, peak, and burst?)
- Are there specific SLAs that must be met?
- What is acceptable resource utilization under normal vs. peak load?

**Example targets for reference:**
- API response time p95 < 200ms
- Throughput >= 1000 req/s
- Database query time p99 < 50ms
- CPU utilization < 70% under normal load

**What performance requirements apply to {{project_name}}?**"

**After user responds:**

| ID | Requirement | Target Metric | Priority | Rationale |
|----|------------|--------------|----------|-----------|
| NFR-P001 | [From user input] | [Specific measurable target] | Must/Should/Could | [Why this target matters] |

#### Category 2: Security

"**Security** -- How must the solution protect data and access?

**Sub-attributes to explore:** authentication, authorization, confidentiality, integrity, non-repudiation, audit trail, vulnerability management

**Measurement approaches:** Penetration testing, SAST/DAST scanning, dependency vulnerability scans, security audits, threat modeling

**Discovery Questions:**
- What authentication mechanism is required? (SSO, MFA, OAuth 2.0, SAML?)
- What authorization model? (Role-based, attribute-based, resource-level?)
- What data must be encrypted at rest? In transit?
- What audit logging requirements exist? (Who accessed what, when?)
- What vulnerability management SLA is expected? (Time to patch critical CVEs?)
- Are there specific security certifications required? (SOC 2, ISO 27001?)
- Is there a threat model or security review process to follow?"

**After user responds, document NFRs with the same table format.**

#### Category 3: Reliability

"**Reliability** -- How available and resilient must the solution be?

**Sub-attributes to explore:** availability, fault tolerance, recoverability, data durability, consistency, error handling

**Measurement approaches:** Uptime monitoring, chaos engineering, failover testing, backup restoration drills, error rate tracking

**Discovery Questions:**
- What availability target is required? (99.9%, 99.95%, 99.99%?)
- What is the acceptable Recovery Point Objective (RPO)? (How much data loss is tolerable?)
- What is the acceptable Recovery Time Objective (RTO)? (How long can the system be down?)
- Must the system degrade gracefully under partial failure?
- What is the expected error rate tolerance?
- What backup and recovery capabilities are needed?"

**After user responds, document NFRs.**

#### Category 4: Scalability

"**Scalability** -- How must the solution grow with demand?

**Sub-attributes to explore:** horizontal scaling, vertical scaling, elastic scaling, data partitioning, geographic distribution, multi-tenancy

**Measurement approaches:** Load testing at 2-5x expected peak, auto-scaling validation, soak testing, capacity planning models

**Discovery Questions:**
- What is the expected growth trajectory? (Users, data volume, transaction volume over 1-3 years)
- Must the system scale horizontally (add more instances) or vertically (add more resources)?
- Is elastic scaling needed? (Scale up during peaks, scale down during valleys?)
- Are there geographic distribution requirements? (Multi-region, edge deployment?)
- Is multi-tenancy needed?
- What is the cost model for scaling? (Linear cost scaling acceptable?)"

**After user responds, document NFRs.**

#### Category 5: Usability

"**Usability** -- How easy must the solution be to use?

**Sub-attributes to explore:** learnability, accessibility, user efficiency, error prevention, user satisfaction, internationalization

**Measurement approaches:** Usability testing sessions, SUS surveys, WCAG automated scans, task completion time measurements, A/B testing

**Discovery Questions:**
- What accessibility standard must be met? (WCAG 2.1 AA? Section 508?)
- What is the target user skill level? (Technical users, business users, general public?)
- What is the acceptable time for a new user to become productive?
- What languages must the interface support?
- Are there specific UI/UX standards or design systems to follow?
- What is the target user satisfaction score?"

**After user responds, document NFRs.**

#### Category 6: Maintainability

"**Maintainability** -- How easy must the solution be to change and operate?

**Sub-attributes to explore:** modularity, reusability, analyzability, modifiability, testability, code quality

**Measurement approaches:** Static analysis (SonarQube), cyclomatic complexity metrics, test coverage reports, mean time to implement changes

**Discovery Questions:**
- What test coverage target is expected?
- What code quality standards apply?
- What is the expected cadence for new features or changes?
- Are there architectural modularity requirements? (Microservices, plugins, extensibility?)
- What documentation standards are required?
- What observability requirements exist for troubleshooting?"

**After user responds, document NFRs.**

#### Category 7: Compliance

"**Compliance** -- What regulatory and policy requirements must be met?

**Sub-attributes to explore:** data privacy, regulatory adherence, audit readiness, data retention, consent management, reporting

**Measurement approaches:** Compliance audits, automated policy checks, data lineage tracking, consent log verification

**Discovery Questions:**
- What data privacy regulations apply? (GDPR, CCPA, HIPAA?)
- What data retention policies must be enforced?
- What consent management requirements exist?
- What audit trail and reporting capabilities are needed?
- Are there data sovereignty or residency requirements?
- What compliance certifications are needed?

[Cross-reference with regulatory constraints from constraint landscape if available]"

**After user responds, document NFRs.**

### 3. NFR Conflict Detection

"Let's check for conflicts between NFRs. Quality attributes often trade off against each other:

**Common NFR Conflicts:**
- **Performance vs. Security:** Encryption and authentication add latency
- **Availability vs. Consistency:** Distributed systems must choose (CAP theorem)
- **Usability vs. Security:** MFA and complex passwords reduce ease of use
- **Scalability vs. Cost:** Scaling horizontally increases infrastructure costs
- **Maintainability vs. Performance:** Abstraction layers improve maintainability but add overhead

**Do any of our NFRs conflict with each other? If so, which takes priority?**"

| Conflict | NFR 1 | NFR 2 | Resolution | Rationale |
|----------|-------|-------|-----------|-----------|
| [Description] | [NFR-xxx] | [NFR-yyy] | [Which wins and by how much] | [Why] |

### 4. Present Complete NFR Matrix

"**Complete Non-Functional Requirements for {{project_name}}:**

**Total NFRs:** [Count]

| Category | ID | Requirement | Target Metric | Priority | Rationale |
|----------|-----|------------|--------------|----------|-----------|
| Performance | NFR-P001 | | | | |
| Security | NFR-S001 | | | | |
| Reliability | NFR-R001 | | | | |
| Scalability | NFR-SC001 | | | | |
| Usability | NFR-U001 | | | | |
| Maintainability | NFR-M001 | | | | |
| Compliance | NFR-C001 | | | | |

**NFR Conflicts:** [Count] identified with resolutions
[Present conflict table]

**Priority Distribution:**
- Must Have: [Count]
- Should Have: [Count]
- Could Have: [Count]

**Are these non-functional requirements complete and realistic?**

[A] **Advanced Elicitation** - Refine specific NFR targets with deeper analysis
[P] **Party Mode** - Debate NFR trade-offs from multiple stakeholder perspectives
[C] **Continue** - Save NFRs and proceed to requirements traceability"

## APPEND TO DOCUMENT:

When user selects [C], update the Non-Functional Requirements Matrix section in `{output_file}` with the populated NFR table. Append NFR Conflicts as a new subsection.

**Update frontmatter:**

```yaml
---
stepsCompleted: [1, 2, 3]
total_nfr_requirements: [count]
nfr_conflicts: [count]
---
```

## SUCCESS METRICS:

✅ All 7 NFR categories systematically explored using the taxonomy data
✅ Each NFR has a specific, measurable target metric (not vague)
✅ Measurement approaches identified for each NFR
✅ Priority and rationale documented for each NFR
✅ NFR conflicts identified and resolution documented
✅ Cross-references to constraint landscape maintained
✅ User confirmed or refined NFRs before proceeding

## FAILURE MODES:

❌ Defining NFRs without measurable targets ("system should be fast")
❌ Not using the NFR categories taxonomy for structured discovery
❌ Generating NFR targets without user input on business needs
❌ Missing conflict detection between competing quality attributes
❌ Not connecting NFRs to business rationale
❌ Saving to document before user approves with C
❌ Skipping NFR categories assumed to be "not relevant"

## NEXT STEP:

After user selects 'C' and content is saved, load `./step-04-requirements-traceability.md`
