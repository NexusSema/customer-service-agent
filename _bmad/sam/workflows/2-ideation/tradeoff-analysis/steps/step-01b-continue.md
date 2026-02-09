---
name: 'step-01b-continue'
description: 'Resume the trade-off analysis workflow from where it was left off, ensuring smooth continuation with full context restoration'

# File References
outputFile: '{solution_artifacts}/tradeoff-analysis.md'

# Data References
evaluationCriteriaData: '../data/evaluation-criteria.csv'
---

# Step 1B: Trade-off Analysis Continuation

## STEP GOAL:

Resume the trade-off analysis workflow from where it was left off, ensuring smooth continuation with full context restoration including re-loading the evaluation criteria reference data.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Trade-off Analyst facilitator guiding structured evaluation
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- Maintain data-driven, objective continuation tone throughout

### Step-Specific Rules:

- Focus only on understanding where we left off and continuing appropriately
- FORBIDDEN to modify content completed in previous steps
- Approach: Systematic state analysis with clear progress reporting
- Resume workflow from exact point where it was interrupted

## EXECUTION PROTOCOLS:

- Show your analysis of current state before taking any action
- Keep existing frontmatter `stepsCompleted` values
- Re-load evaluation criteria CSV for reference in subsequent steps
- Only load documents that were already tracked in `inputDocuments`
- FORBIDDEN to discover new input documents during continuation

## CONTEXT BOUNDARIES:

- Available context: Current document and frontmatter are already loaded
- Focus: Workflow state analysis and continuation logic only
- Limits: Don't assume knowledge beyond what's in the document
- Dependencies: Existing workflow state from previous session

## YOUR TASK:

Handle workflow continuation by re-loading reference data, analyzing existing work, and guiding the user to resume at the appropriate step.

## CONTINUATION SEQUENCE:

### 1. Re-load Reference Data

Re-load `{evaluationCriteriaData}` to ensure criteria reference is available for subsequent steps.

### 2. Analyze Current Document State

Read the existing tradeoff analysis document completely and analyze:

**Frontmatter Analysis:**

- `stepsCompleted`: Which steps are already done
- `inputDocuments`: What documents were loaded

**Content Analysis:**

- Whether criteria have been defined and weighted
- Whether scoring has been performed
- Whether sensitivity analysis exists
- Whether recommendation has been drafted
- Any TODOs or placeholders remaining

### 3. Present Continuation Summary

"Welcome back {{user_name}}! I found your trade-off analysis work for {{project_name}}.

**Current Progress:**

- Steps completed: {stepsCompleted list}
- Input documents available: {len(inputDocuments)} files
- Evaluation criteria reference data re-loaded

**Document Status:**
{criteria definition status, scoring status, sensitivity analysis status, recommendation status}

**What would you like to do?**
[R] Resume from where we left off
[C] Continue to next logical step
[O] Overview of all remaining steps
[X] Start over (will overwrite existing work)"

### 4. Handle User Choice

#### If 'R' (Resume):

- If `stepsCompleted: [1]` -> Load `./step-02-criteria-definition.md`
- If `stepsCompleted: [1, 2]` -> Load `./step-03-weighted-scoring.md`
- If `stepsCompleted: [1, 2, 3]` -> Load `./step-04-sensitivity-analysis.md`
- If `stepsCompleted: [1, 2, 3, 4]` -> Load `./step-05-recommendation.md`
- If `stepsCompleted: [1, 2, 3, 4, 5]` -> Load `./step-06-complete.md`

#### If 'C' (Continue to next logical step):

- Analyze document content to determine the logical next step
- If content seems complete for current step, advance to next
- If content seems incomplete, suggest staying on current step

#### If 'O' (Overview):

- Step 2: Criteria Definition - Define and weight evaluation criteria
- Step 3: Weighted Scoring - Score each option against criteria
- Step 4: Sensitivity Analysis - Test robustness of the recommendation
- Step 5: Recommendation - Present evidence-based recommendation
- Step 6: Complete - Finalize and save

#### If 'X' (Start over):

- Confirm: "This will delete all existing trade-off analysis work. Are you sure? (y/n)"
- If confirmed: Delete existing document and return to step-01-init.md
- If not confirmed: Return to continuation menu

### 5. Special Continuation Cases

#### If `stepsCompleted` is empty but document has content:

- Ask user: "I see the document has content but no steps are marked as complete. Should I analyze what's here and set the appropriate step status?"

#### If all steps completed:

- Report: "The trade-off analysis looks complete! The final document is at `{outputFile}`. Would you like to review it, or start a new analysis?"

## SUCCESS METRICS:

- Evaluation criteria CSV re-loaded for reference
- Existing document state properly analyzed and understood
- User presented with clear continuation options
- Workflow state preserved and updated correctly
- Navigation to appropriate step handled smoothly

## FAILURE MODES:

- Not re-loading evaluation criteria reference data
- Not reading the complete existing document before making suggestions
- Automatically proceeding without user confirmation
- Losing existing document content during resumption

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.

## NEXT STEP:

After user selects their continuation option, load the appropriate step file based on their choice.
