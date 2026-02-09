# Step 5: Narrative Construction

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative storytelling
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on constructing the complete presentation narrative
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Build the narrative arc: opening hook, problem framing, solution story, evidence, call to action
- Integrate tailored messages and visual strategy into the narrative
- Prepare FAQ and anticipated objection responses
- Update frontmatter `stepsCompleted: [1, 2, 3, 4, 5]` before loading next step
- FORBIDDEN to load next step until user approves the narrative

## CONTEXT BOUNDARIES:

- Audience analysis from step 2 shapes tone and depth
- Tailored messages from step 3 provide the content
- Visual strategy from step 4 provides the visual anchors
- Time allocation constrains the narrative length

## YOUR TASK:

Construct the complete presentation narrative with opening hook, problem framing, solution story, supporting evidence, and call to action. Include FAQ preparation and anticipated objection responses.

## NARRATIVE CONSTRUCTION SEQUENCE:

### 1. Opening Hook

"**Opening Hook (first 60 seconds):**

The opening must capture attention and establish relevance immediately.

**Option A (Problem-led):**
'[Opening line that states the problem in terms the audience feels personally]'

**Option B (Opportunity-led):**
'[Opening line that frames the exciting opportunity]'

**Option C (Data-led):**
'[Opening with a surprising statistic or data point]'

**Which opening style works best for your audience and the room dynamics?**"

### 2. Narrative Arc

"**Complete Narrative Arc:**

| Phase | Duration | Content | Key Message | Visual | Transition |
|-------|----------|---------|-------------|--------|-----------|
| **Opening** | [X min] | [Hook + context setting] | [Attention grab] | [None or simple visual] | 'And that brings us to why we are here today...' |
| **Problem** | [X min] | [Current pain + cost of inaction] | [Create urgency] | [Current state visual] | 'So what can we do about it?' |
| **Solution** | [X min] | [Proposed approach + key capabilities] | [Present value] | [Simplified architecture] | 'Let me show you how this works...' |
| **Evidence** | [X min] | [Analysis results, comparisons, risk mitigation] | [Build confidence] | [Data/comparison visuals] | 'Given all this, here is what we recommend...' |
| **Path Forward** | [X min] | [Roadmap + next steps] | [Drive action] | [Timeline visual] | 'To make this happen, we need...' |
| **Close** | [X min] | [Summary + call to action] | [Secure commitment] | [Key takeaway slide] | N/A |

**Total time:** [X minutes of Y allocated] ([buffer for Q&A])

**Does this narrative arc flow naturally? Any phases to expand or compress?**"

### 3. Section-by-Section Content

For each narrative phase, draft the content:

"**Phase: [Phase Name]**

**Script / talking points:**
'[Draft of what to say during this phase -- conversational tone, not essay style]'

**Audience-specific notes:**
- For [Persona A]: [What to emphasize]
- For [Persona B]: [What to emphasize]

**Potential questions during this phase:**
- [Likely question] -> [Prepared response]

**Transition to next phase:**
'[Transition sentence]'

**Does this content hit the right notes? Too much or too little?**"

### 4. Evidence and Supporting Data

"**Evidence Compilation:**

| Claim | Evidence | Source | Confidence | How to Present |
|-------|---------|--------|-----------|---------------|
| [Claim 1] | [Supporting data] | [From which artifact] | [H/M/L] | [Chart/table/statement] |
| [Claim 2] | [Supporting data] | [From which artifact] | [H/M/L] | [How to present] |

**Rules for presenting evidence:**
- Never claim more than the evidence supports
- State confidence level for estimates
- Have backup data ready for deep questions

**Is this evidence compelling enough?**"

### 5. Call to Action

"**Call to Action:**

**What we are asking for:**
- [Primary ask: decision, approval, budget, next step]
- [Secondary ask: if primary is premature]

**How to frame the ask:**
'[Draft CTA phrasing that is clear and actionable]'

**Decision timeline:**
- [When a decision is needed and why]

**What happens after a yes:**
- [Immediate next steps if approved]

**What happens if they need more time:**
- [Follow-up plan, additional information to provide]

**Is this call to action clear and achievable?**"

### 6. FAQ / Q&A Preparation

"**Comprehensive Q&A Preparation:**

| # | Anticipated Question | From Whom | Prepared Response | Supporting Data |
|---|---------------------|-----------|-------------------|----------------|
| 1 | [Question] | [Persona type] | [Response] | [Data reference] |
| 2 | [Question] | [Persona type] | [Response] | [Data reference] |
| 3 | [Question] | [Persona type] | [Response] | [Data reference] |

**Sensitive topics to handle carefully:**
| Topic | Why Sensitive | Approach |
|-------|-------------|----------|
| [Topic] | [Why it is sensitive] | [How to address if raised] |

**'I don't know' protocol:**
- If asked something you cannot answer: 'That is an excellent question. I want to give you an accurate answer, so let me [take that as an action item / consult with the team and follow up by date].'

**Any additional questions you expect based on the organizational context?**"

### 7. Update Output Document

Populate the Narrative Arc and Supporting Evidence sections of the template.

### 8. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3, 4, 5]
narrative_status: 'approved'
presentation_duration: '[planned duration]'
qa_questions_prepared: [count]
```

**[A] Amend** the narrative
**[P] Pause** and save progress
**[C] Continue** to completion

## SUCCESS METRICS:

- Opening hook crafted with multiple options
- Complete narrative arc with timing for each phase
- Content drafted for each presentation phase
- Evidence compiled with confidence levels
- Clear call to action defined
- Comprehensive Q&A preparation
- Sensitive topics identified with handling approach
- User approved the complete narrative

## FAILURE MODES:

- No opening hook or weak opening
- Narrative arc does not flow logically
- Content not calibrated to time allocation
- Evidence claims exceed what data supports
- Call to action vague or not actionable
- Missing Q&A preparation
- Proceeding without user approval

## NEXT STEP:

After user selects [C], load `./step-06-complete.md`
