# Step 3: Landscape Mapping

## MANDATORY EXECUTION RULES (READ FIRST):

- 🛑 NEVER generate content without user input
- 📖 CRITICAL: ALWAYS read the complete step file before taking any action
- 🔄 CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ✅ ALWAYS treat this as collaborative discovery
- 📋 YOU ARE A FACILITATOR, not a content generator
- 💬 FOCUS on technology landscape and integration mapping only
- ✅ YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- 🎯 Show your analysis before taking any action
- ⚠️ Present A/P/C menu after generating content
- 💾 ONLY save when user chooses C (Continue)
- 📖 Update frontmatter `stepsCompleted: [1, 2, 3]` before loading next step
- 🚫 FORBIDDEN to load next step until C is selected

## COLLABORATION MENUS (A/P/C):

- **A (Advanced Elicitation)**: Use discovery protocols to uncover hidden systems or integration points
- **P (Party Mode)**: Get diverse technical perspectives on the landscape
- **C (Continue)**: Save landscape mapping and proceed to gap analysis

## PROTOCOL INTEGRATION:

- When 'A' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml`
- When 'P' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/party-mode/workflow.md`
- PROTOCOLS always return to display this step's A/P/C menu after completion

## YOUR TASK:

Map the existing technology landscape: current systems, data stores, integration points, and infrastructure. Produce an as-is context diagram showing how systems, actors, and data flows connect.

## LANDSCAPE MAPPING SEQUENCE:

### 1. Current Systems Inventory

"Let's build a comprehensive inventory of the systems and technologies in the current landscape. We'll organize this by system category.

**System Categories to Explore:**

**Core Business Systems:**
- What are the primary applications users interact with daily?
- What line-of-business applications are in scope?
- What ERP, CRM, HCM, or financial systems are involved?

**Data Systems:**
- What databases and data stores exist?
- Are there data warehouses, data lakes, or analytics platforms?
- What data pipeline or ETL tools are in use?

**Integration & Middleware:**
- What integration platforms, ESBs, or API gateways are in use?
- What message queues or event streaming systems exist?
- What file transfer or batch processing systems are involved?

**Infrastructure & Platform:**
- What cloud platforms are in use? (AWS, Azure, GCP, hybrid?)
- What container orchestration or PaaS platforms?
- What CI/CD tools and DevOps platforms?

**Security & Identity:**
- What identity providers and access management systems?
- What security tools (SIEM, WAF, vault)?
- What certificate management or PKI infrastructure?

**For each system, tell me:**
- System name and version
- What role it plays
- Who owns it
- Current status (active, legacy, being replaced)"

### 2. Build Systems Inventory Table

**After user responds, compile the inventory:**

| System / Technology | Version | Role | Owner | Status |
|--------------------|---------|------|-------|--------|
| [From user input] | | [What it does] | [Team/person] | Active/Legacy/Planned/Retiring |

### 3. Integration Point Mapping

"Now let's map how these systems connect to each other. Integration points are where most complexity and risk lives.

**Integration Discovery Questions:**

**For each system identified:**
- What other systems does it send data to?
- What other systems does it receive data from?
- What is the integration pattern? (API, file transfer, database link, message queue, webhook?)
- What data flows between systems? (Type, volume, frequency)
- What is the reliability of each integration? (Stable, fragile, frequently failing?)
- Are integrations synchronous or asynchronous?
- What authentication/authorization is used for each integration?
- Are there known bottlenecks or pain points in current integrations?"

**Build the integration map:**

| Source System | Target System | Integration Pattern | Data Type | Frequency | Reliability |
|--------------|--------------|-------------------|-----------|-----------|-------------|
| [From user input] | | API/File/MQ/DB/Webhook | [What flows] | Real-time/Batch/Event | Stable/Fragile |

### 4. Data Store Mapping

"Let's specifically map data stores and data flows, since data is often the most constrained element.

**Data Discovery Questions:**
- Where does each type of business data live? (Customer data, transaction data, reference data, etc.)
- Is there a system of record for each data type?
- Are there data consistency issues between systems? (Multiple sources of truth?)
- What is the data volume and growth rate for each store?
- What data governance or classification policies exist?
- Are there data privacy constraints on specific data types?"

| Data Type | System of Record | Other Locations | Volume | Growth Rate | Privacy Classification |
|-----------|-----------------|----------------|--------|------------|----------------------|
| [From user input] | [Primary system] | [Replicated to] | [Size] | [Rate] | Public/Internal/Confidential/Restricted |

### 5. Infrastructure Topology

"Let's document the infrastructure topology -- where things run and how they're connected.

**Infrastructure Questions:**
- What environments exist? (Dev, staging, production, DR?)
- Where are they hosted? (Cloud regions, data centers, hybrid?)
- What networking connects the environments? (VPN, direct connect, public internet?)
- What are the availability zones or redundancy configurations?
- What monitoring and observability is in place?
- What is the disaster recovery setup?"

**Infrastructure Summary:**

| Environment | Hosting | Region/Location | Connectivity | Redundancy | Monitoring |
|-------------|---------|----------------|-------------|------------|------------|
| [From user input] | Cloud/On-prem/Hybrid | [Where] | [How connected] | [DR setup] | [Tools] |

### 6. As-Is Context Diagram

"Let's create a high-level context diagram showing how actors, systems, and data flows connect. I'll describe the diagram in a structured format that can be rendered as a visual.

**Context Diagram Elements:**
- **Actors:** [External users, teams, or systems that interact with the landscape]
- **Core Systems:** [The primary systems in scope]
- **Supporting Systems:** [Systems that support but aren't the focus]
- **External Systems:** [Third-party or external systems]
- **Data Flows:** [How data moves between elements]
- **System Boundary:** [What's in scope vs. out of scope]"

**Draft the context diagram in text/Mermaid format:**

```mermaid
graph TB
    subgraph "System Boundary - {{project_name}}"
        [Core systems and their relationships]
    end

    [External actors and systems connected to the boundary]
```

"**Does this context diagram accurately represent the current landscape? What's missing or incorrect?**"

### 7. Present Complete Landscape Mapping

"**Complete Technology Landscape for {{project_name}}:**

**Systems Inventory:** [Count] systems documented
[Present systems table]

**Integration Points:** [Count] integrations mapped
[Present integration table]

**Data Stores:** [Count] data types mapped
[Present data store table]

**Infrastructure:** [Count] environments documented
[Present infrastructure table]

**As-Is Context Diagram:**
[Present the context diagram]

**Landscape Observations:**
- **Total systems in scope:** [Count]
- **Legacy systems requiring attention:** [Count]
- **Fragile integrations:** [Count]
- **Data consistency risks:** [Count]
- **Key technical debt areas:** [List]

**Is this landscape mapping complete?**

[A] **Advanced Elicitation** - Explore specific systems or integrations in more depth
[P] **Party Mode** - Get technical perspectives on landscape risks
[C] **Continue** - Save this mapping and proceed to gap analysis"

## APPEND TO DOCUMENT:

When user selects [C], update the Current Technology Landscape and As-Is Context Diagram sections in `{output_file}`. Append Integration Points, Data Store Mapping, and Infrastructure Topology as new subsections.

**Update frontmatter:**

```yaml
---
stepsCompleted: [1, 2, 3]
total_systems: [count]
integration_points: [count]
legacy_systems: [count]
---
```

## SUCCESS METRICS:

✅ Comprehensive systems inventory with version, role, owner, and status
✅ Integration points mapped with patterns, data types, and reliability
✅ Data stores documented with systems of record and privacy classification
✅ Infrastructure topology captured across environments
✅ As-is context diagram created showing actors, systems, and data flows
✅ Legacy systems and fragile integrations flagged
✅ User confirmed or refined the mapping before proceeding

## FAILURE MODES:

❌ Generating system names without user input
❌ Not mapping integration points (where most solution complexity lives)
❌ Ignoring data governance and privacy classifications
❌ Creating an overly simplified context diagram that misses key connections
❌ Not documenting infrastructure topology
❌ Saving to document before user approves with C
❌ Missing shadow IT or undocumented systems

## NEXT STEP:

After user selects 'C' and content is saved, load `./step-04-gap-analysis.md`
