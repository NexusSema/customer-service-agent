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
- 📊 RELOAD data files (nfr-categories.csv, requirement-priority-matrix.csv) for subsequent steps

## CONTEXT BOUNDARIES:

- Existing document with frontmatter is available
- Previous steps completed indicate workflow progress
- Data files must be reloaded for continued use
- User may want to continue, modify, or restart

## YOUR TASK:

Analyze existing requirements specification state, reload data files, and provide seamless continuation options.

## CONTINUATION SEQUENCE:

### 1. Reload Data Files

Reload both data files to ensure data is available for subsequent steps:

- `{nfr_data_path}` (nfr-categories.csv) - NFR taxonomy for step 3
- `{priority_data_path}` (requirement-priority-matrix.csv) - MoSCoW framework for step 5

### 2. Analyze Existing Document

Load existing document and analyze current state:

**Document Analysis:**

- Read existing `{output_file}` (requirements-spec.md)
- Examine frontmatter for `stepsCompleted`, `inputDocuments`, `capability_areas`, `timeline_context`
- Review content to understand what requirements have been elicited
- Count requirements by type (FR-xxx functional, NFR-xxx non-functional)
- Identify capability areas populated and those remaining
- Check traceability matrix completeness
- Assess prioritization status

**Document Status Assessment:**
"Welcome back {{user_name}}! I can see your requirements specification for **{{project_name}}** from **[date]**.

**Current Workflow Status:**

- **Steps Completed:** [List completed steps with names]
  - Step 1: Initialization [if completed]
  - Step 2: Functional Requirements [if completed]
  - Step 3: NFR Discovery [if completed]
  - Step 4: Requirements Traceability [if completed]
  - Step 5: Prioritization [if completed]
  - Step 6: Final Review [if completed]
- **Requirements Count:**
  - Functional Requirements: [count] across [N] capability areas
  - Non-Functional Requirements: [count] across [N] categories
- **Capability Areas:** [List from frontmatter/document]
- **Traceability:** [Complete/Partial/Not started]
- **Prioritization:** [Complete/Partial/Not started]
- **Current Stage:** [Assessment of where they left off]

**Progress Summary:**
[Brief summary of what was accomplished and what remains]"

### 3. Present Continuation Options

Based on document analysis, provide appropriate options:

"**How would you like to proceed?**

[R] **Resume** - Continue from where you left off (Step [next incomplete step])
[C] **Continue from specific step** - Jump to a particular step to revise or redo
[O] **Overview** - Review the full document as it stands before deciding
[X] **Start Over** - Reset the document and begin fresh (existing work will be overwritten)

**Enter your choice:**"

### 4. Handle User Choice

**If [R] Resume:**
- Identify the next incomplete step from `stepsCompleted`
- Load the appropriate step file directly
- Maintain all existing document content

**If [C] Continue from specific step:**
- Present the list of steps:
  - Step 2: Functional Requirements
  - Step 3: NFR Discovery
  - Step 4: Requirements Traceability
  - Step 5: Prioritization
  - Step 6: Final Review
- Ask user which step to jump to
- Warn that re-running a step will regenerate that section (with user approval)
- Load the selected step file

**If [O] Overview:**
- Display the complete document content in a readable format
- After display, return to the R/C/O/X menu

**If [X] Start Over:**
- Confirm with user: "This will reset your requirements specification. Are you sure? (Y/N)"
- If confirmed, delete existing document and load `./step-01-init.md` for fresh initialization
- If not confirmed, return to R/C/O/X menu

### 5. Update Continuation State

Update frontmatter to reflect continuation:

```yaml
---
stepsCompleted: [existing_steps]
session_continued: true
continuation_date: '{{current_date}}'
---
```

## SUCCESS METRICS:

✅ Data files reloaded successfully (NFR categories and priority matrix)
✅ Existing document state accurately analyzed and understood
✅ Requirements counts by type and capability area summarized correctly
✅ Traceability and prioritization status assessed
✅ Seamless continuation without loss of context
✅ Appropriate continuation options presented based on progress
✅ User choice properly routed to correct workflow step
✅ Document continuity maintained throughout interaction

## FAILURE MODES:

❌ Not reloading data files for subsequent steps
❌ Not properly analyzing existing document state
❌ Asking user to repeat requirements already elicited
❌ Losing requirements data during continuation
❌ Not assessing traceability and prioritization completeness
❌ Not providing appropriate continuation options
❌ Overwriting existing work without explicit user consent

## NEXT STEP:

Route to appropriate workflow step based on user's continuation choice and current document state.
