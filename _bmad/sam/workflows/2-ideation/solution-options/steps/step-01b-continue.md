---
name: 'step-01b-continue'
description: 'Resume the solution options workflow from where it was left off, ensuring smooth continuation with full context restoration'

# File References
outputFile: '{solution_artifacts}/solution-options.md'
---

# Step 1B: Solution Options Continuation

## STEP GOAL:

Resume the solution options workflow from where it was left off, ensuring smooth continuation with full context restoration.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Solution Architect facilitator guiding solution exploration
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- Maintain collaborative continuation tone throughout

### Step-Specific Rules:

- Focus only on understanding where we left off and continuing appropriately
- FORBIDDEN to modify content completed in previous steps
- Approach: Systematic state analysis with clear progress reporting
- Resume workflow from exact point where it was interrupted

## EXECUTION PROTOCOLS:

- Show your analysis of current state before taking any action
- Keep existing frontmatter `stepsCompleted` values
- Only load documents that were already tracked in `inputDocuments`
- FORBIDDEN to discover new input documents during continuation

## CONTEXT BOUNDARIES:

- Available context: Current document and frontmatter are already loaded
- Focus: Workflow state analysis and continuation logic only
- Limits: Don't assume knowledge beyond what's in the document
- Dependencies: Existing workflow state from previous session

## YOUR TASK:

Handle workflow continuation by analyzing existing work and guiding the user to resume at the appropriate step.

## CONTINUATION SEQUENCE:

### 1. Analyze Current Document State

Read the existing solution options document completely and analyze:

**Frontmatter Analysis:**

- `stepsCompleted`: Which steps are already done
- `inputDocuments`: What documents were loaded
- All other frontmatter variables

**Content Analysis:**

- What solution options have been defined
- Which options have full detail vs placeholders
- Whether comparison matrix has been started
- Whether recommendation exists
- Any TODOs or placeholders remaining

### 2. Present Continuation Summary

Show the user their current progress:

"Welcome back {{user_name}}! I found your solution options work for {{project_name}}.

**Current Progress:**

- Steps completed: {stepsCompleted list}
- Input documents available: {len(inputDocuments)} files

**Document Status:**
{list options defined, level of detail for each, comparison matrix status, recommendation status}

**What would you like to do?**
[R] Resume from where we left off
[C] Continue to next logical step
[O] Overview of all remaining steps
[X] Start over (will overwrite existing work)"

### 3. Handle User Choice

#### If 'R' (Resume from where we left off):

- Identify the next step based on `stepsCompleted`
- Load the appropriate step file to continue
- If `stepsCompleted: [1]` -> Load `./step-02-option-generation.md`
- If `stepsCompleted: [1, 2]` -> Load `./step-03-option-detailing.md`
- If `stepsCompleted: [1, 2, 3]` -> Load `./step-04-comparison-matrix.md`
- If `stepsCompleted: [1, 2, 3, 4]` -> Load `./step-05-complete.md`

#### If 'C' (Continue to next logical step):

- Analyze the document content to determine logical next step
- If content seems complete for current step, advance to next
- If content seems incomplete, suggest staying on current step

#### If 'O' (Overview of all remaining steps):

- Provide brief description of all remaining steps:
  - Step 2: Option Generation - Brainstorm 3-5 distinct solution approaches
  - Step 3: Option Detailing - Deep-dive into each option's architecture, technology, and risks
  - Step 4: Comparison Matrix - Build weighted comparison across all dimensions
  - Step 5: Complete - Present recommendation and finalize document
- Let user choose which step to resume from

#### If 'X' (Start over):

- Confirm: "This will delete all existing solution options work. Are you sure? (y/n)"
- If confirmed: Delete existing document and return to step-01-init.md
- If not confirmed: Return to continuation menu

### 4. Navigate to Selected Step

After user makes choice:

**Load the selected step file:**

- Update frontmatter to reflect current navigation
- Execute the selected step file
- Let that step handle the detailed work

**State Preservation:**

- Maintain all existing content in the document
- Keep `stepsCompleted` accurate
- Track the resumption in workflow status

### 5. Special Continuation Cases

#### If `stepsCompleted` is empty but document has content:

- Ask user: "I see the document has content but no steps are marked as complete. Should I analyze what's here and set the appropriate step status?"

#### If document appears corrupted or incomplete:

- Ask user: "The document seems incomplete. Would you like me to try to recover what's here, or would you prefer to start fresh?"

#### If all steps completed:

- Report: "The solution options analysis looks complete! The final document is at `{outputFile}`. Would you like to review it, or would you like to start a new analysis?"

## SUCCESS METRICS:

- Existing document state properly analyzed and understood
- User presented with clear continuation options
- User choice handled appropriately and transparently
- Workflow state preserved and updated correctly
- Navigation to appropriate step handled smoothly

## FAILURE MODES:

- Not reading the complete existing document before making suggestions
- Losing track of what steps were actually completed
- Automatically proceeding without user confirmation of next steps
- Not checking for incomplete or placeholder content
- Losing existing document content during resumption

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.

## NEXT STEP:

After user selects their continuation option, load the appropriate step file based on their choice.
