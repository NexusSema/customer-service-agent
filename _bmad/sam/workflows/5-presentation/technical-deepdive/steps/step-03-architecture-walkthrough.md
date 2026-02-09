# Step 3: Architecture Walkthrough

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative presentation design
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on the architecture walkthrough only
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Present C4 views with annotations explaining design rationale
- Highlight key design patterns and their purpose
- Walk through the data flow, not just the component list
- Update frontmatter `stepsCompleted: [1, 2, 3]` before loading next step
- FORBIDDEN to load next step until user approves the walkthrough

## CONTEXT BOUNDARIES:

- Solution architecture is the primary source
- ADRs provide rationale for design decisions
- Tech evaluation provides technology choice context
- Focus areas from step-01 guide depth allocation

## YOUR TASK:

Create an annotated architecture walkthrough with C4 views, key design patterns, technology stack rationale, and component interaction flows.

## ARCHITECTURE WALKTHROUGH SEQUENCE:

### 1. System Context View (C4 Level 1)

"**System Context:**

[Present the C4 Level 1 diagram from solution-architecture.md]

**Annotations:**
- **Users/Actors:** [Who interacts with the system and how]
- **External Systems:** [Key integrations and their purpose]
- **System Boundary:** [What's in scope vs. out of scope]

**Talking points for this view:**
- [What the audience needs to understand from this diagram]
- [Key architectural decision visible at this level]

**Is this the right framing for the system context?**"

### 2. Container Architecture (C4 Level 2)

"**Container Architecture:**

[Present the C4 Level 2 diagram from solution-architecture.md]

**Annotations per container:**

| Container | Technology | Responsibility | Key Design Decision |
|-----------|-----------|---------------|-------------------|
| [Container 1] | [Tech] | [What it does] | [Why it exists as a separate container] |
| [Container 2] | [Tech] | [What it does] | [Why this technology was chosen] |

**Communication patterns:**
- [Synchronous vs. asynchronous patterns used and why]
- [Protocol choices (REST, gRPC, events) and rationale]

**Should any containers get more or less attention in the walkthrough?**"

### 3. Component Deep Dive

For architecturally significant containers (based on focus areas):

"**Component Deep Dive: [Container Name]**

[Present C4 Level 3 diagram if available]

**Internal Architecture:**
| Component | Pattern | Responsibility | Key Interaction |
|-----------|---------|---------------|----------------|
| [Component 1] | [e.g., Repository] | [What it does] | [How it interacts with others] |

**Design patterns used:**
- **[Pattern 1]:** [e.g., CQRS -- separates read and write operations for scalability]
  - Where applied: [specific component]
  - Why: [rationale from ADR or architecture doc]

- **[Pattern 2]:** [e.g., Event sourcing -- captures all state changes as events]
  - Where applied: [specific component]
  - Why: [rationale]

**Does this depth level match what the audience needs?**"

### 4. Data Architecture

"**Data Architecture:**

**Data stores and their roles:**
| Store | Technology | Data Held | Access Pattern | Consistency Model |
|-------|-----------|-----------|---------------|------------------|
| [Store 1] | [Tech] | [What data] | [Read-heavy/Write-heavy/Balanced] | [Strong/Eventual] |

**Data flow through the system:**
- [Describe the primary data flow path, following data from entry to storage to retrieval]

**Data architecture decisions:**
- [Key decisions about data partitioning, replication, caching]

**Is the data architecture section at the right depth?**"

### 5. Technology Stack Rationale

"**Technology Stack Rationale:**

| Layer | Technology | Alternatives Considered | Selection Rationale | ADR Reference |
|-------|-----------|------------------------|-------------------|--------------|
| [Frontend] | [Tech] | [Alternatives] | [Why this was chosen] | [ADR-XXX] |
| [API] | [Tech] | [Alternatives] | [Why] | [ADR-XXX] |
| [Services] | [Tech] | [Alternatives] | [Why] | [ADR-XXX] |
| [Data] | [Tech] | [Alternatives] | [Why] | [ADR-XXX] |
| [Infrastructure] | [Tech] | [Alternatives] | [Why] | [ADR-XXX] |

**Technology risks:**
- [Known risks with chosen technologies and planned mitigations]

**Any technology choices the audience will question? Let's prepare talking points for those.**"

### 6. Update Output Document

Populate the Architecture Walkthrough section of the template.

### 7. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3]
architecture_walkthrough_status: 'approved'
```

**[A] Amend** the walkthrough
**[P] Pause** and save progress
**[C] Continue** to integration details

## SUCCESS METRICS:

- C4 views presented with meaningful annotations
- Design patterns identified with rationale connected to ADRs
- Technology choices explained with alternatives and reasoning
- Data architecture covered with consistency and access patterns
- Depth calibrated to audience and focus areas
- User approved the walkthrough content

## FAILURE MODES:

- Presenting diagrams without annotations or context
- Design patterns listed without explaining why they were chosen
- Technology choices not connected to ADR rationale
- Missing data architecture
- Too much or too little depth for the audience
- Proceeding without user approval

## NEXT STEP:

After user selects [C], load `./step-04-integration-details.md`
