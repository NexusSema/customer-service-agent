# Step 3: Message Tailoring

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative message crafting
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on tailoring messages per audience type
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Craft messages that resonate with each audience segment's concerns and criteria
- Use the communication style recommended for each persona type
- Update frontmatter `stepsCompleted: [1, 2, 3]` before loading next step
- FORBIDDEN to load next step until user approves tailored messages

## CONTEXT BOUNDARIES:

- Audience analysis from step 2 defines the segments and their concerns
- Solution artifacts provide the raw content to shape into messages
- Persona types define communication style preferences
- Desired outcome from step 1 frames the call to action

## YOUR TASK:

Tailor key messages per audience type. Create per-audience talking points that address their specific concerns in their preferred communication style.

## MESSAGE TAILORING SEQUENCE:

### 1. Core Message Definition

"**Core Messages:**

Before tailoring, let's define the universal messages:

- **Primary message:** [The single most important takeaway for everyone]
- **Secondary messages:**
  1. [Supporting point 1]
  2. [Supporting point 2]
  3. [Supporting point 3]
- **Call to action:** [What we want the audience to do/decide]

**Do these core messages capture what you want to communicate?**"

### 2. Per-Audience Message Tailoring

For each audience segment identified in step 2:

"**Messages for [Persona Type / Segment Name]:**

| # | Message | Framing for This Audience | Supporting Evidence | How to Deliver |
|---|---------|--------------------------|--------------------|--------------| 
| 1 | [Primary message reframed] | [In terms of their concerns] | [Data point or reference] | [Style: direct/narrative/data-driven] |
| 2 | [Secondary message] | [Framed for their decision criteria] | [Evidence] | [Style] |
| 3 | [Secondary message] | [Framed for their priorities] | [Evidence] | [Style] |

**Talking points for this segment:**
- [Specific thing to say that will resonate with this persona type]
- [How to connect the solution to their specific concern]
- [What to avoid saying to this audience]

**Language notes:**
- Use: [Terms and phrases that resonate with this persona]
- Avoid: [Jargon or framing that will not work for this persona]"

### 3. Message Hierarchy

"**Message Hierarchy across the presentation:**

| Presentation Phase | Primary Audience for This Phase | Key Message | Supporting Points |
|-------------------|-------------------------------|-------------|------------------|
| Opening | [All / Specific segment] | [Message] | [Points] |
| Problem Statement | [Segment most affected] | [Message] | [Points] |
| Solution Overview | [Decision makers] | [Message] | [Points] |
| Evidence / Detail | [Technical / Business as appropriate] | [Message] | [Points] |
| Call to Action | [Decision makers] | [Message] | [Points] |

**Message transitions:**
- From [Phase 1] to [Phase 2]: [Transition phrase that bridges segments]

**Does this message hierarchy work for the room dynamics you expect?**"

### 4. Anticipated Objections and Responses

"**Anticipated Objections:**

| # | Likely Objection | From Which Persona | Prepared Response | Supporting Data |
|---|-----------------|-------------------|-------------------|----------------|
| 1 | [Objection] | [Persona type] | [Response] | [Data/evidence] |
| 2 | [Objection] | [Persona type] | [Response] | [Data/evidence] |
| 3 | [Objection] | [Persona type] | [Response] | [Data/evidence] |

**Any additional objections you expect based on organizational politics or history?**"

### 5. Update Output Document

Populate the Tailored Key Messages section and Q&A / Anticipated Objections section.

### 6. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3]
message_tailoring_status: 'approved'
audience_segments_addressed: [count]
anticipated_objections: [count]
```

**[A] Amend** the tailored messages
**[P] Pause** and save progress
**[C] Continue** to visual strategy

## SUCCESS METRICS:

- Core messages defined with primary, secondary, and call to action
- Messages tailored for each identified audience segment
- Communication style matched to persona type preferences
- Language dos and don'ts defined per segment
- Message hierarchy mapped to presentation phases
- Anticipated objections prepared with responses
- User approved all tailored messages

## FAILURE MODES:

- Same message for all audience segments (not actually tailored)
- Messages not framed in terms of each segment's concerns
- Communication style mismatched with persona type
- Missing anticipated objections
- No message transitions between presentation phases
- Proceeding without user approval

## NEXT STEP:

After user selects [C], load `./step-04-visual-strategy.md`
