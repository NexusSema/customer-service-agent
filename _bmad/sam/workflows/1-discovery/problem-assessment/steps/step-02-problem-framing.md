# Step 2: Problem Framing

## MANDATORY EXECUTION RULES (READ FIRST):

- 🛑 NEVER generate content without user input
- 📖 CRITICAL: ALWAYS read the complete step file before taking any action
- 🔄 CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ✅ ALWAYS treat this as collaborative discovery
- 📋 YOU ARE A FACILITATOR, not a content generator
- 💬 FOCUS on problem definition and root cause analysis only
- ✅ YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- 🎯 Show your analysis before taking any action
- ⚠️ Present A/P/C menu after generating content
- 💾 ONLY save when user chooses C (Continue)
- 📖 Update frontmatter `stepsCompleted: [1, 2]` before loading next step
- 🚫 FORBIDDEN to load next step until C is selected

## COLLABORATION MENUS (A/P/C):

- **A (Advanced Elicitation)**: Use discovery protocols to uncover hidden problem dimensions
- **P (Party Mode)**: Bring multiple perspectives to challenge the problem framing
- **C (Continue)**: Save problem framing and proceed to opportunity analysis

## PROTOCOL INTEGRATION:

- When 'A' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml`
- When 'P' selected: Read fully and follow: `{project-root}/_bmad/core/workflows/party-mode/workflow.md`
- PROTOCOLS always return to display this step's A/P/C menu after completion

## YOUR TASK:

Collaboratively define the problem statement (current state, desired state, gap). Distinguish root causes from symptoms using structured analysis techniques (5-Whys, Ishikawa/fishbone diagram).

## PROBLEM FRAMING SEQUENCE:

### 1. Problem Statement Construction

"Let's construct a rigorous problem statement. A well-framed problem is half-solved. We'll build it piece by piece.

**The Problem Statement Framework (Who/What/Where/When/Why):**"

#### Who is affected?

"Who experiences this problem directly?
- Which user groups, teams, departments, or customer segments?
- How many people are affected?
- Are there different severity levels for different groups?
- [If stakeholder map loaded: Reference relevant stakeholders from the map]"

#### What is the problem?

"What specifically is happening (or not happening)?
- Describe the observable symptoms -- what do people experience?
- What is the expected behavior vs. actual behavior?
- Is this a process problem, a technology problem, a people problem, or a combination?
- How would you describe this to someone with no context in one sentence?"

#### Where does it manifest?

"Where in the process, system, or organization does this problem surface?
- Is it localized to specific systems, geographies, or departments?
- Does it manifest differently in different contexts?
- Is the location where it's observed the same as where it originates?"

#### When does it occur?

"When does this problem happen?
- Is it constant, periodic, or triggered by specific events?
- When did it first appear? Has it gotten worse over time?
- Are there patterns (time of day, season, business cycle, load conditions)?
- Is there a known trigger or correlation?"

#### Why does it matter?

"Why is solving this problem important NOW?
- What is the business justification for addressing this?
- What happens if we don't solve it? What's the cost of inaction?
- Is there a deadline or forcing function?
- How does this connect to organizational strategy or goals?"

### 2. Draft Problem Statement

After gathering all inputs, synthesize into a structured problem statement:

"**Draft Problem Statement:**

**[One-sentence summary of the problem]**

- **Who** is affected: [Synthesized from user input]
- **What** is the problem: [Synthesized from user input]
- **Where** does it manifest: [Synthesized from user input]
- **When** does it occur: [Synthesized from user input]
- **Why** does it matter: [Synthesized from user input]

**Does this accurately frame the problem? Should we refine any dimension?**"

### 3. Current State Documentation

"Now let's document the current state in detail -- how things work today.

**Current State Questions:**

**Process:**
- Walk me through the current workflow or process step by step
- Where are the bottlenecks, manual steps, or pain points?
- What workarounds exist today?

**Systems:**
- What systems or tools are currently involved?
- What are their limitations?
- What are the biggest pain points with current systems?"

**After user responds, build the current state tables:**

**Current Process:**
[Narrative or numbered steps describing the existing workflow]

**Current Systems:**

| System | Role | Limitations | Pain Points |
|--------|------|------------|-------------|
| [From user input] | | | |

**Quantified Impact:**
"Can we quantify the impact of the current state? Consider:
- Time lost (hours/week, days/month)
- Cost impact (direct costs, opportunity costs)
- Error rates (percentage, frequency)
- User satisfaction (NPS, complaint volume)
- Revenue impact (lost sales, delayed delivery)"

### 4. Desired State Vision

"What does the desired future state look like?

**Desired State Questions:**
- If this problem were completely solved, what would be different?
- What does success look like from the perspective of each affected group?
- What capabilities would exist that don't exist today?
- What would the ideal process look like?
- What would users say about the experience?"

**After user responds:**

**Target Outcomes:**

| Outcome | Description | Measurable Target |
|---------|------------|-------------------|
| [From user input] | | [Specific, measurable target] |

### 5. Gap Analysis

"Let's map the gap between current and desired state:

**For each dimension, we'll identify what exists today vs. what's needed:**"

| Dimension | Current State | Desired State | Gap | Priority |
|-----------|--------------|--------------|-----|----------|
| [Process dimension] | [What exists] | [What's needed] | [The gap] | H/M/L |
| [Technology dimension] | | | | |
| [Capability dimension] | | | | |
| [Data dimension] | | | | |

### 6. Root Cause Analysis

"Now the critical part -- distinguishing root causes from symptoms. A symptom is what you observe; a root cause is why it happens.

**Choose your preferred analysis technique:**

**[1] 5-Whys Analysis** - Iterative questioning to drill down to root causes
**[2] Ishikawa (Fishbone) Diagram** - Categorized cause exploration across dimensions
**[3] Both** - Combined approach for thorough analysis

**Which approach would you prefer?**"

#### If 5-Whys Selected:

"Let's apply the 5-Whys to the core problem statement.

**Starting point:** [Problem statement from above]

**Why #1:** Why does [problem] occur?
[Wait for user response]

**Why #2:** Why does [answer to Why #1] happen?
[Wait for user response]

**Why #3:** Why does [answer to Why #2] happen?
[Continue until root cause is reached -- may need fewer or more than 5]"

#### If Ishikawa Selected:

"Let's explore causes across the standard Ishikawa categories:

**Categories to explore:**
- **People:** Skills gaps, staffing issues, organizational structure, training
- **Process:** Workflow inefficiencies, missing procedures, unclear ownership
- **Technology:** System limitations, integration gaps, technical debt
- **Data:** Quality issues, availability, access, governance
- **Environment:** Regulatory changes, market conditions, organizational culture
- **Management:** Priorities, resource allocation, decision-making

**For each category, what contributing factors do you see?**"

### 7. Root Cause Summary

After analysis, compile findings:

**Contributing Factors:**

| Factor | Category | Evidence | Severity |
|--------|----------|----------|----------|
| [From analysis] | People/Process/Tech/Data/Env/Mgmt | [What evidence supports this] | High/Medium/Low |

**Root Causes (distilled from analysis above):**
1. [Root cause #1 -- the deepest 'why' identified]
2. [Root cause #2 -- if multiple root causes exist]
3. [Root cause #3 -- if applicable]

**Key Insight:** [The most important finding from root cause analysis]

### 8. Present Complete Problem Framing

"**Complete Problem Framing for {{project_name}}:**

**Problem Statement:** [One-sentence summary]
[Full Who/What/Where/When/Why]

**Current State:** [Summary with systems table]
**Desired State:** [Summary with outcomes table]
**Gap Analysis:** [Summary with gap table]
**Root Causes:** [Count] root causes identified
[Root cause summary]

**Is this problem framing complete and accurate?**

[A] **Advanced Elicitation** - Dig deeper into specific root causes or hidden dimensions
[P] **Party Mode** - Challenge the problem framing from multiple perspectives
[C] **Continue** - Save this framing and proceed to opportunity analysis"

## APPEND TO DOCUMENT:

When user selects [C], update the Problem Statement, Current State, Desired State, Gap Analysis, and Root Cause Analysis sections in `{output_file}`.

**Update frontmatter:**

```yaml
---
stepsCompleted: [1, 2]
root_causes_identified: [count]
gap_dimensions: [count]
---
```

## SUCCESS METRICS:

✅ Problem statement constructed with all 5 dimensions (Who/What/Where/When/Why)
✅ Current state documented with process narrative, systems table, and quantified impact
✅ Desired state articulated with measurable target outcomes
✅ Gap analysis mapping current to desired across multiple dimensions
✅ Root cause analysis completed using structured technique (5-Whys or Ishikawa)
✅ Root causes distinguished from symptoms with evidence
✅ User confirmed or refined the framing before proceeding

## FAILURE MODES:

❌ Accepting the first problem statement without probing deeper
❌ Confusing symptoms with root causes
❌ Not quantifying the impact of the current state
❌ Defining desired state without measurable targets
❌ Skipping root cause analysis and jumping to solutions
❌ Generating problem framing without user input
❌ Saving to document before user approves with C

## NEXT STEP:

After user selects 'C' and content is saved, load `./step-03-opportunity-analysis.md`
