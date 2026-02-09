# Step 3: Problem-Solution Narrative

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative storytelling
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on the problem-solution narrative only
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Build a narrative arc: current pain, cost of inaction, proposed solution, how it addresses each pain
- Use concrete examples and business scenarios
- Update frontmatter `stepsCompleted: [1, 2, 3]` before loading next step
- FORBIDDEN to load next step until user approves the narrative

## CONTEXT BOUNDARIES:

- Problem assessment provides the detailed problem framing
- Stakeholder map identifies who is affected
- Requirements spec identifies what needs to be solved
- Solution architecture and options provide the "how"

## YOUR TASK:

Build a compelling problem-solution narrative covering current pain, opportunity cost of inaction, the proposed solution, and how it addresses each identified pain point.

## NARRATIVE CONSTRUCTION SEQUENCE:

### 1. Current Pain Points

Extract from problem assessment and stakeholder map:

"**Current Pain Points:**

Let me map out the pain points from our discovery work:

| Pain Point | Who is Affected | Current Impact | Evidence |
|-----------|----------------|---------------|---------|
| [Pain 1] | [Stakeholder group] | [Quantified impact] | [From problem assessment] |
| [Pain 2] | [Stakeholder group] | [Quantified impact] | [From problem assessment] |

**Are these the right pain points to lead with? Which resonates most with your target audience?**"

### 2. Opportunity Cost of Inaction

"**What happens if we do nothing?**

Draft narrative section:

---

[Frame what happens if the organization maintains the status quo. Include:]
- **Accumulating cost:** [How the current pain compounds over time]
- **Competitive risk:** [What competitors or market changes threaten]
- **Opportunity missed:** [What the organization cannot do without this solution]
- **Growing technical debt:** [How the current state deteriorates]

---

**Is this inaction framing accurate? Any additional consequences to include?**"

### 3. Proposed Solution Narrative

"**How the proposed solution addresses each pain point:**

| Pain Point | How the Solution Addresses It | Expected Outcome |
|-----------|------------------------------|-----------------|
| [Pain 1] | [Specific capability or approach that addresses this pain] | [Measurable improvement] |
| [Pain 2] | [Specific capability] | [Measurable improvement] |

**Solution differentiators:**
- [What makes this approach better than alternatives considered]
- [Why this solution and not just buying something off the shelf]
- [What unique value does this architecture provide]

**Does this problem-to-solution mapping feel complete and convincing?**"

### 4. Compile Narrative Section

Weave the elements into a flowing narrative:

"Here's the complete Problem & Opportunity section draft:

---

**Problem & Opportunity**

[Opening hook that makes the problem personal and urgent]

**Current State:** [Description of current pain with quantified impact]

**Cost of Inaction:** [What happens if nothing changes]

**The Opportunity:** [Positive framing of what becomes possible]

**Our Approach:** [How the proposed solution directly addresses each pain point]

**Why This Approach:** [Brief differentiators vs. alternatives]

---

**How does this narrative flow? Is the tone right for your audience?**"

### 5. Iterate Based on Feedback

Refine the narrative based on user input on tone, emphasis, and accuracy.

### 6. Update Output Document

Populate the Problem & Opportunity section of the template.

### 7. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3]
narrative_status: 'approved'
```

**[A] Amend** the narrative
**[P] Pause** and save progress
**[C] Continue** to architecture overview

## SUCCESS METRICS:

- Pain points clearly identified with quantified impact
- Cost of inaction creates appropriate urgency
- Solution mapped directly to each pain point
- Narrative flows naturally from problem to solution
- Differentiators clearly articulated
- User approved the narrative for their target audience

## FAILURE MODES:

- Pain points too vague or unquantified
- Inaction framing too alarmist or too mild
- Solution description too technical for the audience
- Gaps in problem-to-solution mapping
- Proceeding without user approval

## NEXT STEP:

After user selects [C], load `./step-04-architecture-overview.md`
