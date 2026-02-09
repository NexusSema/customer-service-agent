# Step 4: Architecture Overview

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative simplification
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on creating a simplified architecture view for non-technical audiences
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Simplify the architecture for the target audience -- no more than 5-8 elements
- Translate technical components into business terms
- Follow the presentation structure guide's visual hierarchy principles
- Update frontmatter `stepsCompleted: [1, 2, 3, 4]` before loading next step
- FORBIDDEN to load next step until user approves the overview

## CONTEXT BOUNDARIES:

- Solution architecture provides the detailed technical view
- Target audience from step-01 determines simplification level
- Presentation structure guide provides diagram guidelines

## YOUR TASK:

Create a simplified architecture overview for non-technical audiences. Translate technical architecture into a high-level diagram with key components described in business terms.

## ARCHITECTURE OVERVIEW SEQUENCE:

### 1. Assess Audience Technical Level

Based on the target audience from step 1:

"**Audience calibration:**
- Target audience: [audience from step 1]
- Recommended diagram level: [C4 Level 1 only / Level 1 + simplified Level 2]
- Technical depth: [Business outcomes only / Light technical detail / Some technical detail]
- Terminology approach: [All business terms / Business terms with light tech / Mixed]"

### 2. Simplify the Architecture

Extract the C4 Level 1 diagram from solution-architecture.md and simplify:

"**Simplified Architecture View:**

From the detailed architecture, I've distilled the key components:

```
[Simplified architecture diagram using Mermaid or text-based visualization]
[Maximum 5-8 boxes/elements]
[Labeled with business-friendly names, not technical names]
[Arrows showing data/value flow, not protocols]
```

**Component translations:**

| Technical Name | Business-Friendly Name | What It Does (Business Terms) |
|---------------|----------------------|-------------------------------|
| [e.g., API Gateway] | [e.g., Secure Access Point] | [e.g., Controls who can access the system and how] |
| [e.g., Message Queue] | [e.g., Reliable Task Manager] | [e.g., Ensures no work is lost even during peak times] |

**Does this simplified view capture the essence? Should any elements be added or removed?**"

### 3. Key Technology Choices (Simplified)

"**Key Technology Choices:**

| Area | What We Chose | Why (Business Rationale) |
|------|--------------|------------------------|
| [e.g., Cloud Platform] | [e.g., AWS] | [e.g., Industry leader with proven reliability; reduces infrastructure management overhead] |
| [e.g., Data Storage] | [e.g., PostgreSQL] | [e.g., Open-source, no licensing costs; proven at our scale] |

**Note:** Kept to [N] key choices. The full technology rationale is in the Technical Deep-Dive document.

**Are these the right technology choices to highlight for this audience?**"

### 4. Architecture Benefits Mapping

"**How the Architecture Delivers Business Value:**

| Business Need | Architecture Approach | Benefit |
|--------------|---------------------|---------|
| [e.g., Handle growth] | [e.g., Cloud-native design that scales automatically] | [e.g., System grows with the business without rebuilding] |
| [e.g., Stay secure] | [e.g., Security built into every layer] | [e.g., Protects customer data and meets compliance requirements] |
| [e.g., Move fast] | [e.g., Modular design with independent components] | [e.g., Teams can update one part without affecting others] |

**Does this connect the architecture to what the audience cares about?**"

### 5. Compile Architecture Overview Section

Assemble the complete section with diagram, technology choices, and benefits mapping.

### 6. Update Output Document

Populate the Architecture Overview section of the template.

### 7. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3, 4]
architecture_overview_status: 'approved'
```

**[A] Amend** the architecture overview
**[P] Pause** and save progress
**[C] Continue** to cost-benefit analysis

## SUCCESS METRICS:

- Architecture simplified to 5-8 key elements
- All technical terms translated to business language
- Technology choices presented with business rationale
- Architecture benefits connected to business needs
- Diagram appropriate for target audience's technical level
- User approved the overview for their audience

## FAILURE MODES:

- Too much technical detail for the audience
- More than 8 elements in the simplified view
- Technical jargon not translated
- Benefits not connected to business value
- Proceeding without user approval

## NEXT STEP:

After user selects [C], load `./step-05-cost-benefit.md`
