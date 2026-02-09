# Step 1b: Workflow Continuation

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- DETECT the last completed step from frontmatter
- RESUME from the correct point without re-doing completed work
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## YOUR TASK:

Handle continuation of a previously started risk assessment workflow.

## CONTINUATION SEQUENCE:

### 1. Read Existing Document State

From the output document at `{output_file}`:

- Read `stepsCompleted` from frontmatter to determine last completed step
- Read all existing content to understand current document state
- Count risks already identified and their analysis status

### 2. Reload Required Data

- Reload `{data_risk_categories}` (risk-categories.csv) into memory
- Reload `{data_impact_matrix}` (risk-impact-matrix.csv) into memory
- Re-scan for any architecture artifacts that may have been updated since last session

### 3. Present Continuation Options

"Welcome back {{user_name}}! I found an existing risk assessment for **{{project_name}}**.

**Last session state:**
- Steps completed: [list from frontmatter]
- Risks identified so far: [count]
- Risks analyzed: [count]
- Risks with mitigation plans: [count]
- Next step would be: [identify next step]

**Options:**
- [C] **Continue** from where we left off (step [next step number])
- [R] **Restart** a specific step to add or revise risks
- [S] **Start over** with a fresh assessment (will archive current document)

What would you like to do?"

### 4. Handle User Choice

- **Continue [C]:** Load the next uncompleted step file
- **Restart [R]:** Ask which step to restart, then load that step file
- **Start over [S]:** Archive current document with timestamp suffix, then restart from step-01-init.md fresh setup (section 3)

## NEXT STEP:

Load the appropriate step file based on user's continuation choice.
