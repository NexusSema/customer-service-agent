# Step 2: Audience Analysis

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative analysis
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on audience analysis only
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Map attendees to audience persona types from the CSV
- Determine concerns, knowledge level, and decision criteria per segment
- Update frontmatter `stepsCompleted: [1, 2]` before loading next step
- FORBIDDEN to load next step until user approves audience analysis

## CONTEXT BOUNDARIES:

- Audience persona types from CSV provide the analysis framework
- Stakeholder map provides known stakeholder concerns and power/interest
- Audience description from step 1 provides specific attendees
- Presentation occasion determines framing

## YOUR TASK:

Identify the target audience segments, map their concerns, assess knowledge levels, and determine decision criteria. Select the appropriate depth and framing for each segment.

## AUDIENCE ANALYSIS SEQUENCE:

### 1. Map Attendees to Persona Types

"**Audience Mapping:**

Based on the attendees you described and the audience persona types:

| Attendee / Role | Persona Type Match | Primary Concerns | Knowledge Level | Decision Criteria |
|----------------|-------------------|-----------------|----------------|------------------|
| [Person/Role 1] | [e.g., executive-sponsor] | [From persona + stakeholder map] | [From persona type] | [From persona type] |
| [Person/Role 2] | [e.g., technical-leadership] | [Concerns] | [Level] | [Criteria] |

**Audience mix assessment:**
- **Dominant persona type:** [Which type makes up the majority]
- **Key decision maker(s):** [Who has decision authority]
- **Most critical concerns to address:** [Top 3 concerns across all attendees]

**Does this mapping accurately reflect your audience? Any adjustments needed?**"

### 2. Determine Presentation Depth

"**Recommended Presentation Approach:**

Given the audience mix:

| Attribute | Recommendation | Rationale |
|-----------|---------------|-----------|
| Technical Depth | [Non-technical / Light / Medium / Deep] | [Based on dominant persona type] |
| Diagram Level | [C4 L1 only / L1+simplified L2 / L1+L2 / L2+L3] | [Based on technical level] |
| Business Focus | [High / Medium / Low] | [Based on decision criteria] |
| Detail Orientation | [Executive summary / Balanced / Detailed] | [Based on time and audience] |

**Communication style recommendation:** [From persona types -- concise, evidence-based, collaborative, etc.]

**Does this approach feel right for your audience?**"

### 3. Concern Priority Matrix

"**Concern Priority Matrix:**

| Concern | Who Has It | Priority for Presentation | How to Address |
|---------|-----------|--------------------------|---------------|
| [Concern 1] | [Attendees] | [Must address / Should address / Nice to have] | [Strategy: lead with data, show demo, provide assurance] |
| [Concern 2] | [Attendees] | [Priority] | [Strategy] |

**Potential tension points:**
- [Where different attendees may have conflicting concerns]
- [How to navigate these tensions in the presentation]

**Any concerns I've missed or mispriorized?**"

### 4. Cross-Reference with Stakeholder Map

If the stakeholder map exists:
- Map attendees to the power/interest grid
- Identify which communication strategies were defined
- Note any specific engagement approaches recommended

### 5. Update Output Document

Populate the Audience Analysis section of the template:
- Audience segments table
- Concern priority matrix
- Recommended depth and style

### 6. Update Frontmatter

```yaml
stepsCompleted: [1, 2]
dominant_persona_type: '[type]'
recommended_depth: '[depth level]'
key_concerns: ['[concern 1]', '[concern 2]', '[concern 3]']
```

**[A] Amend** the audience analysis
**[P] Pause** and save progress
**[C] Continue** to message tailoring

## SUCCESS METRICS:

- All attendees mapped to audience persona types
- Concerns identified and prioritized from persona types and stakeholder map
- Knowledge level assessed for appropriate depth calibration
- Decision criteria understood for call-to-action framing
- Presentation depth and style recommendation made
- Tension points between different audience segments identified
- User approved the audience analysis

## FAILURE MODES:

- Not using the audience persona types CSV for systematic analysis
- Not cross-referencing with stakeholder map
- Missing key decision makers in the analysis
- Not identifying potential tension points
- Depth recommendation not calibrated to audience
- Proceeding without user approval

## NEXT STEP:

After user selects [C], load `./step-03-message-tailoring.md`
