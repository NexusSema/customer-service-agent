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

Initialize the problem assessment workflow by detecting continuation state, discovering prior inputs, and setting up the output document.

## INITIALIZATION SEQUENCE:

### 1. Check for Existing Workflow

First, check if the output document already exists:

- Look for file at `{output_file}` (resolved from `{solution_artifacts}/problem-assessment.md`)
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

- `{solution_artifacts}/stakeholder-map.md` - If it exists, it provides stakeholder context, affected parties, and organizational dynamics
- `{output_folder}/` - Any other documents with problem or business context
- `docs/` - Any project documentation that references problems, pain points, or business goals

**Discovery Report:**
"I've scanned for existing context documents. Here's what I found:

**Documents Discovered:**
- [List each discovered document with a brief summary of relevant problem context]
- [If stakeholder map exists: Key stakeholders who can inform the problem space]
- [Or: No prior discovery documents found - we'll build from scratch]"

#### B. Create Initial Document

Create the problem assessment document from the template:

```bash
# Create directory if needed
mkdir -p "$(dirname "{output_file}")"

# Initialize from template
cp "{template_path}" "{output_file}"
```

#### C. Report to User

"Welcome {{user_name}}! Let's collaboratively build a thorough problem assessment for **{{project_name}}**.

**What we'll produce:** A structured problem assessment covering the problem statement (current state, desired state, gap), root cause analysis, opportunity assessment, business impact quantification, and success metrics.

**Context loaded:** [Summary of discovered documents and relevant context]

**Before we frame the problem, I have a few setup questions:**

1. **Can you describe the problem or challenge in your own words?** (A rough starting point -- we'll refine it together)
2. **Who is most affected by this problem?** (Users, teams, customers, the business?)
3. **How long has this problem existed, and what has been tried before?**"

#### D. Process User Responses

Wait for user responses, then:

"Based on your input, here's my initial understanding:

**Problem Domain:** [Summarized problem area]
**Primary Affected Parties:** [Who is impacted]
**Problem Duration & Prior Attempts:** [History summary]
**Stakeholder Context:** [If stakeholder map was loaded, reference relevant stakeholders]

**Does this capture the essence of what we're tackling? We'll dig much deeper in the next steps -- this is just our starting anchor.**"

#### E. Update Frontmatter and Document

Update the output document frontmatter:

```yaml
---
stepsCompleted: [1]
inputDocuments: ['[list of discovered documents]']
workflowType: 'problem-assessment'
project_name: '{{project_name}}'
user_name: '{{user_name}}'
date: '{{date}}'
problem_domain: '[initial problem domain from user input]'
---
```

[C] Continue to problem framing

## SUCCESS METRICS:

✅ Existing workflow detected and continuation handled properly
✅ Stakeholder map and other prior documents scanned for context
✅ Fresh workflow initialized with correct document structure from template
✅ User's initial problem description gathered and confirmed
✅ Frontmatter properly updated with workflow state
✅ Output document created at correct location

## FAILURE MODES:

❌ Not checking for existing document before creating new one
❌ Missing continuation detection leading to duplicate work
❌ Not discovering existing stakeholder map for cross-referencing
❌ Creating document without using the template
❌ Proceeding to step 2 without user confirmation
❌ Frontmatter not updated with session parameters

## NEXT STEP:

After user selects [C], load `./step-02-problem-framing.md`
