# Step 3: Consistency Check

## MANDATORY EXECUTION RULES (READ FIRST):

- NEVER generate content without user input
- CRITICAL: ALWAYS read the complete step file before taking any action
- CRITICAL: When loading next step with 'C', ensure the entire file is read and understood
- ALWAYS treat this as collaborative review -- present findings for discussion
- YOU ARE A FACILITATOR, not a content generator
- FOCUS on consistency assessment only
- YOU MUST ALWAYS SPEAK OUTPUT in your Agent communication style with the config `{communication_language}`

## EXECUTION PROTOCOLS:

- Show your analysis before taking any action
- Use the CONS-* checks from review-checklist.csv as your systematic guide
- Cross-reference between documents to find inconsistencies
- Update frontmatter `stepsCompleted: [1, 2, 3]` before loading next step
- FORBIDDEN to load next step until user approves consistency findings

## CONTEXT BOUNDARIES:

- Variables from workflow.md and previous steps are available in memory
- Completeness findings from step-02 inform which artifacts can be checked for consistency
- Only check consistency for artifacts that were found present in step-02

## YOUR TASK:

Systematically verify internal consistency across all architecture artifacts. Check that diagrams match text, ADRs align with architecture, NFR targets match deployment, and naming conventions are consistent.

## CONSISTENCY ASSESSMENT SEQUENCE:

### 1. Naming Consistency Audit

Cross-reference component and service names across:
- C4 diagrams (all levels)
- Integration design document
- NFR specification
- ADRs
- Deployment architecture

Flag any naming discrepancies: same component with different names, or different components with confusingly similar names.

### 2. Data Flow Consistency

Verify that data flows shown in architecture diagrams match the integration design:
- Do diagram arrows match specified API contracts?
- Are all integration points in the integration design shown in the diagrams?
- Are communication protocols consistent (diagram says REST, integration spec says gRPC)?

### 3. ADR-Design Alignment

For each ADR:
- Is the chosen option actually reflected in the architecture design?
- Are any rejected options accidentally still present in the design?
- Do ADR constraints match what the architecture implements?

### 4. NFR-Architecture Alignment

For each NFR target:
- Is there a corresponding architecture mechanism that supports it?
- Do deployment specifications support the stated performance targets?
- Are scalability claims supported by the container and deployment architecture?

### 5. Technology Consistency

Check for technology conflicts:
- Same purpose served by different tools (e.g., two different message brokers)?
- Version conflicts between dependencies?
- Redundant technology choices?

### 6. API Contract Consistency

If integration contracts are specified:
- Do producer and consumer specifications match?
- Are error codes and response formats consistent?
- Do authentication methods match across integration points?

### 7. Present Consistency Findings

"Here are the consistency assessment results:

**Consistency Assessment Summary:**

| Check | Result | Notes |
|-------|--------|-------|
| Naming consistency across diagrams | Pass/Fail | [Details] |
| Data flow consistency | Pass/Fail | [Details] |
| Technology choices aligned with ADRs | Pass/Fail | [Details] |
| NFRs addressed in design | Pass/Fail | [Details] |
| Integration contracts consistent | Pass/Fail | [Details] |

**Inconsistencies Found:**

[For each inconsistency:]
- **[CONS-XX]:** [Description of the inconsistency]
  - **Where:** [Document A says X, Document B says Y]
  - **Severity:** [critical/high/medium]
  - **Suggested resolution:** [How to resolve]

**Do you agree with these consistency findings? Are any of these intentional variations rather than inconsistencies?**"

### 8. Process User Feedback

- Adjust findings based on user clarification
- Mark intentional variations as acknowledged, not findings
- Confirm final consistency assessment

### 9. Update Output Document

Append the consistency assessment to the output document:
- Populate the "Consistency Assessment" section of the template
- Record each finding with evidence from both sides of the inconsistency

### 10. Update Frontmatter

```yaml
stepsCompleted: [1, 2, 3]
consistency_findings_count: [total findings count]
```

**[A] Amend** findings based on new information
**[P] Pause** and save progress
**[C] Continue** to feasibility check

## SUCCESS METRICS:

- All CONS-* checks from review checklist systematically evaluated
- Cross-document references verified with specific evidence
- Naming audit completed across all artifacts
- Data flow consistency verified between diagrams and specifications
- ADR decisions traced to actual design implementation
- NFR targets mapped to supporting architecture mechanisms
- User confirmed agreement with consistency findings
- Output document updated with consistency assessment section

## FAILURE MODES:

- Only checking one document in isolation instead of cross-referencing
- Not providing evidence from both sides of an inconsistency
- Missing naming discrepancies across diagram levels
- Not verifying ADR decisions are actually implemented
- Proceeding to step 4 without user approval of findings

## NEXT STEP:

After user selects [C], load `./step-04-feasibility-check.md`
