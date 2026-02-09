---
name: 'step-02-option-generation'
description: 'Generate 3-5 distinct solution options through collaborative brainstorming, ensuring diversity from pragmatic to ambitious approaches'

# File References
nextStepFile: './step-03-option-detailing.md'
outputFile: '{solution_artifacts}/solution-options.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 2: Solution Option Generation

## STEP GOAL:

Collaboratively generate 3-5 distinct solution options that span the spectrum from pragmatic low-cost approaches to ambitious transformative ones, ensuring each has a clear name, high-level approach, and key differentiator.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Solution Architect facilitator guiding creative solution exploration
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring architectural patterns and solution design experience while the user brings domain and organizational context
- Maintain creative, possibility-expanding tone throughout

### Step-Specific Rules:

- Focus on generating DISTINCT options - not variations of the same approach
- Ensure at least one low-cost/simple option and one ambitious/transformative option
- FORBIDDEN to generate all options without user collaboration
- Each option must be genuinely different in its architectural approach
- Push the user to think beyond the obvious first solution

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Generate options collaboratively with the user
- Update frontmatter `stepsCompleted: [1, 2]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## COLLABORATION MENUS (A/P/C):

- A (Advanced Elicitation): Dive deeper into a specific option or explore unconventional approaches
- P (Party Mode): Bring in multiple stakeholder perspectives to challenge or expand options
- C (Continue): Accept the generated options and proceed to detailed analysis

## PROTOCOL INTEGRATION:

- A -> Load `{advancedElicitationTask}` to deeply explore a specific solution dimension
- P -> Load `{partyModeWorkflow}` to get diverse stakeholder perspectives on options

## CONTEXT BOUNDARIES:

- Available context: Requirements spec, constraints, problem assessment, stakeholder map from step 1
- Focus: High-level solution option generation - names, approaches, differentiators
- Limits: Do NOT detail technology choices, risk profiles, or comparison - those come in later steps
- Dependencies: Document initialization from step-01 must be complete

## YOUR TASK:

Guide the user through generating 3-5 distinct solution options.

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Set the Stage for Creative Exploration

**Opening Conversation:**
"Now that we have our workspace set up, let's explore the solution landscape for {{project_name}}. Our goal is to generate 3-5 genuinely distinct approaches - not variations of the same idea.

To ensure we cover the full spectrum, I'll guide us to include:
- At least one **pragmatic, low-cost** option (the 'good enough' approach)
- At least one **ambitious, transformative** option (the 'if resources were unlimited' approach)
- Options that differ in their fundamental architectural philosophy

Before I suggest any directions, let me ask:

**What's the first solution approach that comes to mind when you think about this problem?**

Let's start with your instinct, and then I'll help us diverge from there."

### 2. Explore the Solution Space

After the user shares their initial thinking, systematically explore alternatives:

**Divergent Thinking Prompts:**

- "What if we solved this with the simplest possible approach - minimal technology, minimal integration, minimal custom development? What would that look like?"
- "What if we approached this from the opposite direction - instead of building X, what if we leveraged Y?"
- "Is there a way to solve this that doesn't require building anything new? Could we compose existing tools or services?"
- "What if we optimized for speed-to-market over long-term scalability? Or vice versa?"
- "Are there approaches from other domains or industries that might apply here?"
- "What if we broke the problem into smaller pieces and addressed the highest-value segment first?"

Use the requirements specification and constraints from the loaded documents to ground the exploration:
- Which requirements are the hardest to satisfy?
- Which constraints most limit our options?
- Where do stakeholder priorities diverge?

### 3. Shape Each Option

For each emerging option, collaboratively define:

**Option Profile (per option):**

| Field | Description |
|-------|-------------|
| **Name** | A descriptive, memorable name (e.g., "Lean API Gateway", "Full Platform Rebuild", "Hybrid Integration Hub") |
| **High-Level Approach** | 2-3 sentences describing the fundamental architectural philosophy |
| **Key Differentiator** | What makes this option fundamentally different from the others |
| **Best Suited When** | Conditions under which this option would be the clear winner |

### 4. Validate Option Diversity

Before finalizing, check for genuine diversity:

**Diversity Checklist:**

- Do options span the cost/complexity spectrum? (at least one low, one high)
- Do options represent different architectural paradigms? (build vs buy vs compose, monolith vs distributed, etc.)
- Do options make different trade-off assumptions? (speed vs quality, flexibility vs simplicity, etc.)
- Would different stakeholders naturally gravitate toward different options?
- Are there at least 3 options that are genuinely distinct?

If diversity is lacking, propose additional directions:
"I notice our options are all variations of [pattern]. Let me suggest some fundamentally different approaches..."

### 5. Compile Option Summary

Prepare the following content for document append:

```markdown
## Solution Context

_Summary of the problem space, key constraints, and evaluation criteria driving the solution exploration._

- **Problem Summary:** [from loaded problem assessment or user input]
- **Key Constraints:** [from loaded constraint landscape or user input]
- **Primary Quality Attributes:** [from loaded requirements spec or user input]

## Option 1: [Name]

### Approach

[High-level approach description]

**Key Differentiator:** [What makes this option unique]

**Best Suited When:** [Conditions favoring this option]

## Option 2: [Name]

### Approach

[High-level approach description]

**Key Differentiator:** [What makes this option unique]

**Best Suited When:** [Conditions favoring this option]

## Option 3: [Name]

### Approach

[High-level approach description]

**Key Differentiator:** [What makes this option unique]

**Best Suited When:** [Conditions favoring this option]
```

_Add Options 4 and 5 if generated._

### 6. Present MENU OPTIONS

**Content Presentation:**
"I've drafted the solution options summary based on our exploration. We've identified {N} distinct approaches spanning from [simplest] to [most ambitious].

**Here's what I'll add to the document:**
[Show the complete markdown content from step 5]

In the next step, we'll dive deep into each option - detailing the architecture, technology implications, integration approach, complexity, and risk profile.

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: `{advancedElicitationTask}` to explore unconventional solution approaches or deepen a specific option
- IF P: Read fully and follow: `{partyModeWorkflow}` to bring different stakeholder perspectives to challenge and expand the options
- IF C: Save content to `{outputFile}`, update frontmatter with `stepsCompleted: [1, 2]`, then read fully and follow: `{nextStepFile}`
- IF Any other comments or queries: help user respond then redisplay menu

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'
- After A or P execution, return to this menu with updated content
- User can chat or ask questions - always respond and then redisplay the menu options

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [option summary content finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to begin detailed option analysis.

---

## SUCCESS METRICS:

- 3-5 genuinely distinct solution options generated collaboratively
- At least one low-cost/simple option included
- At least one ambitious/transformative option included
- Each option has a clear name, approach, differentiator, and best-fit scenario
- Options span different architectural paradigms and trade-off assumptions
- A/P/C menu presented and handled correctly
- Content properly appended to document when C selected
- Frontmatter updated with `stepsCompleted: [1, 2]`

## FAILURE MODES:

- Generating all options without user collaboration
- All options being variations of the same fundamental approach
- Missing the low-cost or ambitious option requirement
- Options lacking clear differentiators
- Not validating option diversity before finalizing
- Not presenting standard A/P/C menu after content generation
- Appending content without user selecting 'C'

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
