# Step 4: Feasibility Check

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative review -- present findings for discussion
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on feasibility assessment only
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Use the FEAS-* checks from review-checklist.csv as your systematic guide
- Ground feasibility assessment in evidence, not opinion
- Update frontmatter `stepsCompleted: [1, 2, 3, 4]` before loading next step
- FORBIDDEN to load next step until user approves feasibility findings

## CONTEXT BOUNDARIES:

- Variables from workflow.md and previous steps are available in memory
- Completeness and consistency findings inform feasibility assessment
- Technology evaluation and trade-off analysis artifacts provide evidence
- User's knowledge of team capabilities is critical input

## YOUR TASK:

Assess whether the proposed architecture can be realistically implemented given the technology stack, team skills, timeline, and infrastructure constraints. Determine if the tech stack can deliver the stated NFRs, if integration patterns are proven, and if timelines are realistic.

## FEASIBILITY ASSESSMENT SEQUENCE:

### 1. Technology Feasibility

For each major technology choice in the architecture:
- **Technology:** [Name and version]
- **Purpose:** [What it's used for]
- **Maturity assessment:** Can it deliver the stated requirements at the required scale?
- **Evidence:** POC results, vendor references, community track record
- **Risk level:** Low / Medium / High

Key questions to explore with the user:
- "Has any POC or spike been done with [technology]?"
- "Are there production references at similar scale?"
- "What is the vendor's support model and roadmap?"

### 2. Integration Pattern Viability

For each integration pattern proposed:
- **Pattern:** [e.g., event-driven, REST API, batch sync]
- **Context:** [Where it's used]
- **Proven?** Has this pattern been used successfully in similar contexts?
- **Scale concern:** Can it handle the required throughput?
- **Failure handling:** Is the failure mode acceptable?

### 3. Skill Gap Assessment

Explore with the user:
- "Does the team have production experience with [each major technology]?"
- "What training or hiring would be needed?"
- "Are there single points of knowledge dependency?"
- "Is there a realistic timeline for skill acquisition?"

### 4. Timeline Realism

Assess against the proposed timeline:
- Is the scope achievable with the stated team size and duration?
- Are there sequential dependencies that constrain parallelism?
- Does the timeline account for learning curves with new technologies?
- Are external dependencies (vendor onboarding, infrastructure provisioning) factored in?

### 5. Infrastructure Readiness

Check infrastructure requirements:
- Can required infrastructure be provisioned within the timeline?
- Are there procurement or approval processes that add lead time?
- Are cloud service quotas or limits a concern?
- Is the operational team ready to support the proposed infrastructure?

### 6. Present Feasibility Findings

"Here are the feasibility assessment results:

**Feasibility Assessment Summary:**

| Dimension | Rating | Evidence | Concerns |
|-----------|--------|----------|----------|
| Technical Feasibility | L/M/H | [Evidence] | [Key concerns] |
| Resource Feasibility | L/M/H | [Evidence] | [Key concerns] |
| Timeline Feasibility | L/M/H | [Evidence] | [Key concerns] |
| Skill Availability | L/M/H | [Evidence] | [Key concerns] |
| Infrastructure Readiness | L/M/H | [Evidence] | [Key concerns] |

**Feasibility Findings:**

[For each finding:]
- **[FEAS-XX]:** [Description]
  - **Impact:** [What happens if this isn't addressed]
  - **Severity:** [critical/high/medium]
  - **Recommendation:** [What to do about it]

**Overall Feasibility Assessment:** [Summary statement]

**Do you agree with this assessment? Are there capabilities or plans I'm not aware of that would change any ratings?**"

### 7. Process User Feedback

- Adjust ratings based on user-provided evidence
- Factor in planned hires, training, or infrastructure changes
- Confirm final feasibility assessment

### 8. Update Output Document

Append the feasibility assessment to the output document:
- Populate the "Feasibility Assessment" section of the template
- Record each dimension rating with supporting evidence

### 9. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3, 4]
feasibility_overall: '[overall rating]'
feasibility_concerns_count: [count]
```

**[A] Amend** findings based on new information
**[P] Pause** and save progress
**[C] Continue** to alignment check

## SUCCESS METRICS:

- All FEAS-* checks from review checklist systematically evaluated
- Technology choices assessed against NFR requirements with evidence
- Integration patterns evaluated for proven viability at required scale
- Skill gaps identified with realistic assessment of acquisition timeline
- Timeline assessed against scope, dependencies, and team capacity
- Infrastructure readiness evaluated with provisioning lead times
- User confirmed agreement with feasibility findings
- Output document updated with feasibility assessment section

## FAILURE MODES:

- Making feasibility judgments without evidence or user input
- Not considering skill gaps or learning curves
- Ignoring infrastructure provisioning timelines
- Not factoring in sequential dependencies on timeline assessment
- Proceeding to step 5 without user approval of findings

## NEXT STEP:

After user selects [C], load `./step-05-alignment-check.md`
