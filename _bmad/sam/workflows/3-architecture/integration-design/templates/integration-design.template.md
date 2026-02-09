---
stepsCompleted: []
inputDocuments: []
workflowType: 'integration-design'
project_name: '{{project_name}}'
user_name: '{{user_name}}'
date: '{{date}}'
---

# Integration Design

_This document builds collaboratively through step-by-step discovery. Sections are appended as we work through each step together._

## Integration Landscape

_Overview of all integration points, patterns, and the overall integration strategy._

- **Integration Style:** _e.g., API-first, event-driven, hybrid_
- **Key Integration Patterns:**
- **Governance Approach:**

### Integration Points Summary

| ID | Source | Target | Pattern | Protocol | Criticality |
|----|--------|--------|---------|----------|-------------|
| INT-001 | _To be defined_ | | | | |

## API Contracts

### API: _[Name]_

- **Style:** REST / GraphQL / gRPC
- **Base URL:** _To be defined_
- **Authentication:** _To be defined_
- **Versioning Strategy:** _To be defined_

#### Endpoints

| Method | Path | Description | Request Body | Response | Status Codes |
|--------|------|------------|-------------|----------|-------------|
| _To be defined_ | | | | | |

_Additional API contracts to be added as integrations are designed._

## Data Flows

_Description of how data moves between systems, including transformations and validations._

### Flow: _[Name]_

- **Trigger:**
- **Source:**
- **Target:**
- **Transformation Rules:**
- **Error Handling:**

| Step | Action | System | Data | Validation |
|------|--------|--------|------|-----------|
| 1 | _To be defined_ | | | |

_Additional data flows to be added as needed._

## Event Schemas

### Event: _[Name]_

- **Topic / Channel:**
- **Producer:**
- **Consumer(s):**
- **Delivery Guarantee:** _at-least-once / exactly-once / at-most-once_

```json
{
  "_comment": "Placeholder schema - to be defined during design",
  "eventType": "",
  "version": "",
  "timestamp": "",
  "payload": {}
}
```

_Additional event schemas to be added as needed._

## Sequence Diagrams

### Scenario: _[Name]_

_Description of the interaction scenario._

```
[Placeholder for sequence diagram - to be created during integration design]
```

_Additional sequence diagrams to be added for each key integration scenario._
