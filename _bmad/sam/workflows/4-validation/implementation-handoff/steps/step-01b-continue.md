# Step 1b: Workflow Continuation

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- DETECT the last completed step from frontmatter
- RESUME from the correct point without re-doing completed work
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## YOUR TASK:

Handle continuation of a previously started implementation handoff workflow.

## CONTINUATION SEQUENCE:

### 1. Read Existing Document State

From the output document at `{output_file}`:

- Read `stepsCompleted` from frontmatter to determine last completed step
- Read all existing content to understand current document state
- Identify what sections are populated vs. still template placeholders

### 2. Reload Required Data

- Re-scan for all solution artifacts (some may have been updated)
- Check for any new artifacts created since last session
- Re-verify architecture review status

### 3. Present Continuation Options

"Welcome back {{user_name}}! I found an existing implementation handoff for **{{project_name}}**.

**Last session state:**
- Steps completed: [list from frontmatter]
- Sections populated: [list populated sections]
- Next step would be: [identify next step]

**Options:**
- [C] **Continue** from where we left off (step [next step number])
- [R] **Restart** a specific step to revise content
- [S] **Start over** with a fresh handoff (will archive current document)

What would you like to do?"

### 4. Handle User Choice

- **Continue [C]:** Load the next uncompleted step file
- **Restart [R]:** Ask which step to restart, then load that step file
- **Start over [S]:** Archive current document with timestamp suffix, then restart from step-01-init.md fresh setup (section 3)

## NEXT STEP:

Load the appropriate step file based on user's continuation choice.
