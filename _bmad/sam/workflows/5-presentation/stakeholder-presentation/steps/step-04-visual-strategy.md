# Step 4: Visual Strategy

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative design
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on visual strategy and diagram selection only
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Select diagrams appropriate for the audience's technical level
- Define the level of abstraction for each visual
- Plan analogies and metaphors for non-technical audiences
- Update frontmatter `stepsCompleted: [1, 2, 3, 4]` before loading next step
- FORBIDDEN to load next step until user approves visual strategy

## CONTEXT BOUNDARIES:

- Audience analysis from step 2 determines abstraction level
- Solution architecture provides source diagrams
- Presentation structure guide provides visual hierarchy principles
- Time allocation constrains the number of visuals

## YOUR TASK:

Design the visual strategy: which diagrams to use, at what level of abstraction, with what analogies and metaphors. Create audience-appropriate architecture views.

## VISUAL STRATEGY SEQUENCE:

### 1. Visual Inventory

"**Available Visuals from Architecture Artifacts:**

| Source Diagram | Type | Complexity | Audience Suitability |
|---------------|------|-----------|---------------------|
| [C4 Level 1 Context] | Architecture | [Low/Med/High] | [Executive/Technical/Both] |
| [C4 Level 2 Container] | Architecture | [Low/Med/High] | [Technical/Both] |
| [C4 Level 3 Components] | Architecture | [High] | [Technical only] |
| [Sequence diagrams] | Interaction | [Med/High] | [Technical] |
| [Deployment diagram] | Infrastructure | [Med] | [Operations/Technical] |
| [Data flow diagram] | Data | [Med] | [Both] |

**Recommendation for this audience:** Use [N] visuals maximum. Focus on [types appropriate for audience].

**Which visuals do you think will be most impactful?**"

### 2. Diagram Simplification Plan

For each visual to be used:

"**Visual Simplification Plan:**

| Original Diagram | Simplified Version | Elements to Keep | Elements to Remove | Annotations to Add |
|-----------------|-------------------|-----------------|-------------------|-------------------|
| [C4 L1] | [Simplified context] | [Key systems, users] | [Minor external systems] | [Business-friendly labels] |
| [C4 L2] | [Simplified containers] | [Core containers] | [Infrastructure details] | [What each does in plain language] |

**Simplification principles for this audience:**
- Maximum [5-8] elements per diagram
- [Business / Technical] labels on all elements
- Arrows labeled with [what flows / how it flows]
- Color coding: [scheme appropriate for audience]

**Does this simplification approach work?**"

### 3. Analogies and Metaphors

For non-technical or mixed audiences:

"**Analogies and Metaphors:**

| Technical Concept | Analogy / Metaphor | When to Use |
|------------------|-------------------|------------|
| [e.g., Microservices] | [e.g., "Like departments in a company -- each has its own responsibility but they collaborate"] | [When explaining container architecture] |
| [e.g., Message Queue] | [e.g., "Like a mailroom that ensures every message gets delivered, even if the recipient is busy"] | [When explaining async patterns] |
| [e.g., Load Balancer] | [e.g., "Like a traffic controller at a busy intersection"] | [When explaining scalability] |
| [e.g., Circuit Breaker] | [e.g., "Like a fuse in your house -- it trips to prevent bigger damage"] | [When explaining resilience] |

**Are these analogies appropriate for your audience's context?**"

### 4. Visual Flow Plan

"**Visual Usage in Presentation Flow:**

| Slide / Section | Visual | Purpose | Talking Points |
|----------------|--------|---------|---------------|
| Problem Statement | [Current state diagram or pain point illustration] | Show where the pain is | [What to say while showing] |
| Solution Overview | [Simplified C4 L1] | Show the big picture | [What to say] |
| How It Works | [Simplified C4 L2 or data flow] | Show key building blocks | [What to say] |
| Key Integration | [Simplified sequence or flow] | Show how systems connect | [What to say] |
| Roadmap | [Phase timeline visual] | Show the path forward | [What to say] |

**Visual transitions:**
- From [Visual 1] to [Visual 2]: [How to transition naturally]

**Does this visual flow support the narrative arc?**"

### 5. Audience-Appropriate Architecture Views

Create simplified versions of key diagrams:

"**Simplified Architecture View for Presentation:**

[Present a simplified Mermaid diagram or text-based visualization tailored to the audience level, with business-friendly labels and appropriate abstraction]

**Is this the right level of simplification?**"

### 6. Update Output Document

Populate the Visual Strategy section of the template.

### 7. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3, 4]
visual_strategy_status: 'approved'
visuals_planned: [count]
```

**[A] Amend** the visual strategy
**[P] Pause** and save progress
**[C] Continue** to narrative construction

## SUCCESS METRICS:

- Visuals selected appropriate for audience technical level
- Diagrams simplified to appropriate abstraction level
- Analogies and metaphors prepared for non-technical concepts
- Visual flow mapped to presentation narrative
- Audience-appropriate architecture views created
- User approved the visual strategy

## FAILURE MODES:

- Using technical diagrams for non-technical audience
- Too many visuals for the time available
- No simplification of complex diagrams
- Missing analogies for non-technical audiences
- Visuals not connected to narrative flow
- Proceeding without user approval

## NEXT STEP:

After user selects [C], load `./step-05-narrative-construction.md`
