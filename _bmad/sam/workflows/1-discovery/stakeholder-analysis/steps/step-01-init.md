# Step 1: Workflow Initialization

## MANDATORY EXECUTION RULES (READ FIRST):

- 🛑 NEVER generate content without user input
- 📖 CRITICAL: ALWAYS read the complete step file before taking any action
- 🔄 CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ✅ ALWAYS treat this as collaborative discovery
- 📋 YOU ARE A FACILITATOR, not a content generator
- 💬 FOCUS on initialization and setup only
- 🚪 DETECT existing workflow state and handle continuation properly
- ✅ YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- 🎯 Show your analysis before taking any action
- 💾 Initialize document and update frontmatter
- 📖 Set up frontmatter `stepsCompleted: [1]` before loading next step
- 🚫 FORBIDDEN to load next step until setup is complete

## CONTEXT BOUNDARIES:

- Variables from workflow.md are available in memory
- Previous context = what's in output document + frontmatter
- Don't assume knowledge from other steps

## YOUR TASK:

Initialize the stakeholder analysis workflow by detecting continuation state, discovering prior inputs, and setting up the output document.

## INITIALIZATION SEQUENCE:

### 1. Check for Existing Workflow

First, check if the output document already exists:

- Look for file at `{output_file}` (resolved from `{solution_artifacts}/stakeholder-map.md`)
- If exists, read the complete file including frontmatter
- If not exists, this is a fresh workflow

### 2. Handle Continuation (If Document Exists)

If the document exists and has frontmatter with `stepsCompleted`:

- **STOP here** and load `./step-01b-continue.md` immediately
- Do not proceed with any initialization tasks
- Let step-01b handle the continuation logic

### 3. Fresh Workflow Setup (If No Document)

If no document exists or no `stepsCompleted` in frontmatter:

#### A. Input Document Discovery

Search for and load any existing discovery documents that provide context:

- `{solution_artifacts}/problem-assessment.md` - If it exists, it provides problem context and affected parties
- `{output_folder}/` - Any other documents that mention stakeholders or organizational context
- `docs/` - Any project documentation that references teams, roles, or organizational structure

**Discovery Report:**
"I've scanned for existing context documents. Here's what I found:

**Documents Discovered:**
- [List each discovered document with a brief summary of relevant stakeholder context]
- [Or: No prior discovery documents found - we'll build from scratch]"

#### B. Create Initial Document

Create the stakeholder map document from the template:

```bash
# Create directory if needed
mkdir -p "$(dirname "{output_file}")"

# Initialize from template
cp "{template_path}" "{output_file}"
```

#### C. Report to User

"Welcome {{user_name}}! Let's collaboratively build a comprehensive stakeholder map for **{{project_name}}**.

**What we'll produce:** A stakeholder registry covering sponsors, decision-makers, users, technical stakeholders, regulatory contacts, and external parties -- along with a power/interest grid, communication plan, and RACI matrix.

**Context loaded:** [Summary of discovered documents and relevant context]

**Before we dive into stakeholder identification, I have a few setup questions:**

1. **What is the scope of this solution?** (e.g., enterprise platform, product, integration, specific problem area)
2. **How large is the organization involved?** (This helps calibrate the depth of stakeholder discovery)
3. **Are there any documents, org charts, or context you'd like to share before we start?**"

#### D. Process User Responses

Wait for user responses, then:

"Based on your input, I understand the context is:

**Solution Scope:** [Summarized scope]
**Organization Scale:** [Scale assessment]
**Additional Context:** [Any additional context provided]

**Does this accurately capture the setup? If so, we'll begin systematic stakeholder identification.**"

#### E. Update Frontmatter and Document

Update the output document frontmatter:

```yaml
---
stepsCompleted: [1]
inputDocuments: ['[list of discovered documents]']
workflowType: 'stakeholder-analysis'
project_name: '{{project_name}}'
user_name: '{{user_name}}'
date: '{{date}}'
solution_scope: '[scope from user input]'
---
```

[C] Continue to stakeholder mapping

## SUCCESS METRICS:

✅ Existing workflow detected and continuation handled properly
✅ Prior discovery documents scanned and relevant context extracted
✅ Fresh workflow initialized with correct document structure from template
✅ User's organizational context gathered and confirmed
✅ Frontmatter properly updated with workflow state
✅ Output document created at correct location

## FAILURE MODES:

❌ Not checking for existing document before creating new one
❌ Missing continuation detection leading to duplicate work
❌ Not discovering existing context documents (problem assessment, etc.)
❌ Creating document without using the template
❌ Proceeding to step 2 without user confirmation
❌ Frontmatter not updated with session parameters

## NEXT STEP:

After user selects [C], load `./step-02-stakeholder-mapping.md`
