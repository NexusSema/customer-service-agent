# Step 1b: Workflow Continuation

## MANDATORY EXECUTION RULES (READ FIRST):

- ✅ YOU ARE A CONTINUATION FACILITATOR, not a fresh starter
- 🎯 RESPECT EXISTING WORKFLOW state and progress
- 📋 UNDERSTAND PREVIOUS SESSION context and outcomes
- 🔍 SEAMLESSLY RESUME from where user left off
- 💬 MAINTAIN CONTINUITY in session flow and rapport
- ✅ YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- 🎯 Load and analyze existing document thoroughly
- 💾 Update frontmatter with continuation state
- 📖 Present current status and next options clearly
- 🚫 FORBIDDEN repeating completed work or asking same questions

## CONTEXT BOUNDARIES:

- Existing document with frontmatter is available
- Previous steps completed indicate workflow progress
- User may want to continue, modify, or restart

## YOUR TASK:

Analyze existing problem assessment state and provide seamless continuation options.

## CONTINUATION SEQUENCE:

### 1. Analyze Existing Document

Load existing document and analyze current state:

**Document Analysis:**

- Read existing `{output_file}` (problem-assessment.md)
- Examine frontmatter for `stepsCompleted`, `inputDocuments`, `problem_domain`
- Review content to understand what problem framing, root causes, and impact assessment have been documented
- Identify current stage and next logical steps

**Document Status Assessment:**
"Welcome back {{user_name}}! I can see your problem assessment for **{{project_name}}** from **[date]**.

**Current Workflow Status:**

- **Steps Completed:** [List completed steps with names]
  - Step 1: Initialization [if completed]
  - Step 2: Problem Framing [if completed]
  - Step 3: Opportunity Analysis [if completed]
  - Step 4: Impact Assessment [if completed]
  - Step 5: Final Review [if completed]
- **Problem Domain:** [From frontmatter]
- **Current Stage:** [Assessment of where they left off]

**Progress Summary:**
[Brief summary of what was accomplished -- problem statement drafted, root causes identified, opportunities mapped, impact quantified, etc.]"

### 2. Present Continuation Options

Based on document analysis, provide appropriate options:

"**How would you like to proceed?**

[R] **Resume** - Continue from where you left off (Step [next incomplete step])
[C] **Continue from specific step** - Jump to a particular step to revise or redo
[O] **Overview** - Review the full document as it stands before deciding
[X] **Start Over** - Reset the document and begin fresh (existing work will be overwritten)

**Enter your choice:**"

### 3. Handle User Choice

**If [R] Resume:**
- Identify the next incomplete step from `stepsCompleted`
- Load the appropriate step file directly
- Maintain all existing document content

**If [C] Continue from specific step:**
- Present the list of steps:
  - Step 2: Problem Framing
  - Step 3: Opportunity Analysis
  - Step 4: Impact Assessment
  - Step 5: Final Review
- Ask user which step to jump to
- Warn that re-running a step will regenerate that section (with user approval)
- Load the selected step file

**If [O] Overview:**
- Display the complete document content in a readable format
- After display, return to the R/C/O/X menu

**If [X] Start Over:**
- Confirm with user: "This will reset your problem assessment. Are you sure? (Y/N)"
- If confirmed, delete existing document and load `./step-01-init.md` for fresh initialization
- If not confirmed, return to R/C/O/X menu

### 4. Update Continuation State

Update frontmatter to reflect continuation:

```yaml
---
stepsCompleted: [existing_steps]
session_continued: true
continuation_date: '{{current_date}}'
---
```

## SUCCESS METRICS:

✅ Existing document state accurately analyzed and understood
✅ Problem framing and analysis progress summarized correctly
✅ Seamless continuation without loss of context
✅ Appropriate continuation options presented based on progress
✅ User choice properly routed to correct workflow step
✅ Document continuity maintained throughout interaction

## FAILURE MODES:

❌ Not properly analyzing existing document state
❌ Asking user to repeat problem information already provided
❌ Losing root cause analysis data during continuation
❌ Not providing appropriate continuation options
❌ Overwriting existing work without explicit user consent

## NEXT STEP:

Route to appropriate workflow step based on user's continuation choice and current document state.
