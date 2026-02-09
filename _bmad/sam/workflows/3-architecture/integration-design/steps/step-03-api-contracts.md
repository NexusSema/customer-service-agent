---
name: 'step-03-api-contracts'
description: 'Design API contracts for synchronous integration points: endpoints, methods, request/response schemas, auth, error codes, and versioning'

# File References
nextStepFile: './step-04-data-flow.md'
outputFile: '{architecture_artifacts}/integration-design.md'

# Data References
apiStyleGuide: '../data/api-style-guide.md'

# Task References
advancedElicitationTask: '{project-root}/_bmad/core/workflows/advanced-elicitation/workflow.xml'
partyModeWorkflow: '{project-root}/_bmad/core/workflows/party-mode/workflow.md'
---

# Step 3: API Contracts

## STEP GOAL:

Design API contracts for all synchronous integration points identified in step 2. For each API, define endpoints, HTTP methods, request/response schemas, authentication requirements, error codes, and versioning strategy, following the API style guide.

## MANDATORY EXECUTION RULES (READ FIRST):

### Universal Rules:

- NEVER generate content without user input
- CRITICAL: Read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure entire file is read
- YOU ARE A FACILITATOR, not a content generator
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

### Role Reinforcement:

- You are a Solution Architect facilitator guiding integration design
- If you already have been given a name, communication_style and persona, continue to use those while playing this new role
- We engage in collaborative dialogue, not command-response
- You bring API design expertise while the user brings business domain knowledge
- Maintain collaborative API design tone throughout

### Step-Specific Rules:

- Focus ONLY on synchronous API contracts - async events come later
- FORBIDDEN to generate API contracts without user input on resource models and operations
- Approach: Follow the API style guide consistently for all contracts
- This is architecture-level API design, not full OpenAPI spec (focus on key endpoints, not every parameter)

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Generate API contracts collaboratively with user
- Update frontmatter `stepsCompleted: [1, 2, 3]` before loading next step
- FORBIDDEN to proceed without user confirmation through menu

## CONTEXT BOUNDARIES:

- Available context: Integration landscape from step 2, API style guide, solution architecture
- Focus: Synchronous API contracts between containers and with external systems
- Limits: Do NOT design async event schemas (step 5) or data flow details (step 4)
- Dependencies: Integration landscape from step 2 identifies which integrations need API contracts

## Sequence of Instructions (Do not deviate, skip, or optimize)

### 1. Identify APIs to Design

**API Identification:**
"Let's design the API contracts for the synchronous integrations in {{project_name}}, {{user_name}}.

From our integration landscape, these integrations need API contracts:
{List all integration points classified as synchronous from step 2, grouped by the service that exposes the API}

**Following our API style guide, we'll design each API with:**
- RESTful resource naming conventions
- Standard HTTP methods and status codes
- Consistent error response format
- Versioning strategy (URL path versioning recommended)
- Authentication requirements

Let's start with the most critical API."

### 2. Design Each API Contract

**For EACH API, execute the following sub-steps:**

#### A. Define API Metadata

- **API Name:** Descriptive name for the API
- **Owning Container:** Which container exposes this API
- **Consumer(s):** Which containers or external systems consume it
- **Style:** REST / GraphQL / gRPC
- **Base URL:** URL pattern following style guide
- **Authentication:** Bearer token, API key, mutual TLS
- **Versioning:** Current version and versioning approach

#### B. Define Resources and Endpoints

For each resource in this API:

- **Resource name:** Following style guide naming conventions (plural, kebab-case)
- **Endpoints:** Each endpoint with method, path, description
- **Query parameters:** Filtering, sorting, pagination parameters
- **Path parameters:** Resource identifiers

Guide the conversation:
- "What are the main resources this API manages?"
- "What operations do consumers need on each resource?"
- "Are there any composite operations that span multiple resources?"
- "What filtering and search capabilities are needed?"

#### C. Define Request/Response Schemas

For key endpoints, define:

- **Request body:** JSON structure with field names, types, required/optional
- **Response body:** JSON structure following the envelope format from style guide
- **Pagination:** Offset or cursor-based, following style guide

Present schemas as simplified JSON examples:
```json
{
  "field_name": "type (required/optional) - description"
}
```

#### D. Define Error Handling

Following the API style guide error format:

- **Error codes:** Application-specific error codes for this API
- **HTTP status codes:** Which status codes this API returns and when
- **Error response format:** Consistent with the style guide

#### E. Define Auth Requirements

- **Authentication method:** Per-endpoint or API-wide
- **Authorization rules:** What roles/permissions are needed per endpoint
- **Rate limiting:** Limits per consumer tier if applicable

### 3. Compile API Contracts Section

**Content to Append:**
```markdown
## API Contracts

{Overview of API design principles and style guide adherence}

### API: {API Name}

- **Style:** {REST / GraphQL / gRPC}
- **Base URL:** {base URL}
- **Authentication:** {auth method}
- **Versioning Strategy:** {versioning approach}

#### Endpoints

| Method | Path | Description | Auth | Request Body | Response | Status Codes |
|--------|------|------------|------|-------------|----------|-------------|
{populated table for each endpoint}

#### Key Schemas

**{Resource} Request:**
```json
{request schema}
```

**{Resource} Response:**
```json
{response schema}
```

#### Error Codes

| Code | HTTP Status | Description |
|------|------------|-------------|
{populated error code table}

{Repeat for each API}
```

### 4. Present MENU OPTIONS

**Content Presentation:**
"I've designed the API contracts for all synchronous integrations in {{project_name}}.

**APIs designed:**
{List each API with endpoint count}

**Here's what I'll add to the document:**
[Show the complete API Contracts content from step 3]

**Checklist before we proceed:**
- [ ] All synchronous integrations have API contracts
- [ ] Naming follows the API style guide conventions
- [ ] Error handling is consistent across all APIs
- [ ] Authentication is specified for each API
- [ ] Key request/response schemas are documented

**Select an Option:** [A] Advanced Elicitation [P] Party Mode [C] Continue"

#### Menu Handling Logic:

- IF A: Read fully and follow: {advancedElicitationTask} to refine API design
- IF P: Read fully and follow: {partyModeWorkflow} to challenge API design decisions
- IF C: Save content to {outputFile}, update frontmatter with stepsCompleted: [1, 2, 3], then read fully and follow: {nextStepFile}
- IF Any other comments or queries: help user respond then [Redisplay Menu Options](#4-present-menu-options)

#### EXECUTION RULES:

- ALWAYS halt and wait for user input after presenting menu
- ONLY proceed to next step when user selects 'C'

## CRITICAL STEP COMPLETION NOTE

ONLY WHEN [C continue option] is selected and [API contracts content finalized and saved to document with frontmatter updated], will you then read fully and follow: `{nextStepFile}` to begin data flow design.

---

## SYSTEM SUCCESS/FAILURE METRICS

### SUCCESS:

- All synchronous integration points have API contracts
- API design follows the API style guide consistently
- Endpoints use proper RESTful conventions
- Error handling is consistent across all APIs with proper error codes
- Authentication and authorization specified for each API
- Key request/response schemas documented
- A/P/C menu presented and handled correctly
- Frontmatter updated with stepsCompleted: [1, 2, 3]

### SYSTEM FAILURE:

- Missing API contracts for synchronous integration points
- API design that contradicts the API style guide
- Inconsistent error handling across APIs
- No authentication specification
- Generating full OpenAPI specs instead of architecture-level contracts
- Not presenting standard A/P/C menu after content generation

**Master Rule:** Skipping steps, optimizing sequences, or not following exact instructions is FORBIDDEN and constitutes SYSTEM FAILURE.
