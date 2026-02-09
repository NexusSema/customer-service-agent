# Solution Architecture Presentation Structure Guide

## Narrative Arc

Every solution architecture presentation should follow a clear narrative arc that takes
the audience from understanding the problem to confidence in the proposed solution.

### 1. Problem Statement (10% of presentation time)
- Start with the business problem, not the technology
- Quantify the pain: cost of current state, missed opportunities, customer impact
- Make it personal to the audience: "This affects your team because..."
- Use concrete examples or brief user stories, not abstract descriptions
- End with a clear problem statement in one sentence

### 2. Discovery Journey (15% of presentation time)
- Summarize constraints discovered: technical, organizational, regulatory
- Highlight key stakeholder input and how it shaped the approach
- Show that the solution was informed by real investigation, not assumptions
- Present the most important non-functional requirements and their targets
- Acknowledge complexity honestly without creating fear

### 3. Options Considered (15% of presentation time)
- Present 2-3 options that were genuinely evaluated (not straw men)
- For each option, give a one-sentence summary and key trade-off
- Show the evaluation criteria and how they were weighted
- Use a simple comparison matrix (not a wall of text)
- Explain why the recommended option was chosen in terms of business value

### 4. Recommended Solution (35% of presentation time)
- Lead with the architecture overview (C4 Level 1 and Level 2 diagrams)
- Walk through the solution following the data flow, not the component list
- Address each key requirement with the specific tactic used
- Show integration points and how they handle failure
- Present the deployment architecture and operational model
- Include security architecture at the appropriate depth for the audience

### 5. Risk and Mitigation (10% of presentation time)
- Present the top 3-5 risks (not the entire risk register)
- For each risk: one sentence on the risk, one on the mitigation
- Show that risks have been thought through, not that you are worried
- Frame mitigations as actions already planned, not problems to solve later

### 6. Next Steps and Roadmap (15% of presentation time)
- Present a phased delivery plan (not a Gantt chart)
- Show what is in Phase 1 (MVP) vs later phases
- Identify decisions that need to be made and by whom
- State what you need from the audience (approval, resources, decisions)
- End with a clear call to action

---

## Visual Hierarchy Principles

### Diagram Guidelines
- One key diagram per section maximum; supporting diagrams in appendix
- Use consistent color coding throughout: blue for internal, grey for external, red for risk
- Every diagram must have a title and be referenced in the narrative
- Prefer simple diagrams with 5-8 elements over comprehensive ones with 20+
- Animate or reveal diagram elements progressively when presenting live

### Text Guidelines
- Maximum 5 bullet points per slide or section
- Each bullet point should be a complete thought in one line
- Use sentence fragments, not full paragraphs, on visual slides
- Put detailed explanations in speaker notes or a separate written document
- Use consistent font sizes: titles 28pt+, body 18pt+, never below 14pt

### Data Presentation
- Use comparison tables for options analysis (3 columns maximum)
- Use simple bar or radar charts for scoring, not complex visualizations
- Highlight the recommended option clearly with color or borders
- Include the source or basis for any numbers presented

---

## Audience Depth Guidance

### Executive Audience (C-Suite, VP)
- Spend 50% on problem and business impact, 30% on solution overview, 20% on next steps
- Use only Level 1 (System Context) diagrams
- Focus on business outcomes: revenue, cost, risk, time-to-market
- Keep total presentation to 20-30 minutes maximum
- Prepare for questions about cost, timeline, and organizational impact

### Technical Leadership (Engineering Directors, Architects)
- Spend 20% on problem context, 50% on solution detail, 30% on risks and next steps
- Use Level 1 and Level 2 diagrams; Level 3 in appendix
- Discuss trade-offs explicitly with reasoning
- Address NFR strategies and how they will be validated
- Allow 45-60 minutes including discussion

### Implementation Team (Developers, DevOps)
- Spend 10% on problem context, 60% on solution detail, 30% on implementation guidance
- Use Level 2 and Level 3 diagrams; include sequence diagrams for key flows
- Discuss technology choices, patterns, and anti-patterns to avoid
- Walk through ADRs and the reasoning behind key decisions
- Allow 60-90 minutes; plan for interactive Q&A throughout

---

## Section Structure Template

For each major section, follow this structure:

1. **Headline**: One sentence that states the key message of this section
2. **Visual**: The primary diagram, table, or chart
3. **Narrative**: 3-5 talking points that explain the visual
4. **Transition**: One sentence that connects to the next section

### Example
- **Headline**: "The order processing bottleneck costs us $2M annually in delayed fulfillment"
- **Visual**: Current state architecture with the bottleneck highlighted in red
- **Narrative**: "Today, all orders flow through a single synchronous pipeline..."
- **Transition**: "To solve this, we evaluated three architectural approaches"

---

## Diagram Usage by Section

| Section | Primary Diagram | Purpose |
|---------|----------------|---------|
| Problem Statement | Current state architecture (simplified) | Show where the pain is |
| Discovery | Constraint map or stakeholder concern matrix | Show due diligence |
| Options Considered | Comparison table or radar chart | Enable decision-making |
| Solution Overview | C4 Level 1 System Context | Show the big picture |
| Solution Detail | C4 Level 2 Container | Show technical building blocks |
| Integration | Sequence diagrams for key flows | Show how components interact |
| Deployment | Deployment architecture diagram | Show infrastructure and environments |
| Risk | Risk matrix (top 5 only) | Show awareness and preparedness |
| Roadmap | Phase diagram or timeline | Show the path forward |
