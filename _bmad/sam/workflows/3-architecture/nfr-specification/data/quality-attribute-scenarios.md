# Quality Attribute Scenarios Reference

## Overview

Quality Attribute Scenarios provide a structured, testable way to specify non-functional
requirements. This format, developed by the Software Engineering Institute (SEI), ensures
NFRs are specific, measurable, and verifiable rather than vague aspirational statements.

## Scenario Structure

Every quality attribute scenario has six parts:

| Part | Description | Example |
|------|-------------|---------|
| **Source** | Who or what generates the stimulus | End user, external system, attacker, clock |
| **Stimulus** | The event or condition that arrives | Request, failure, attack, configuration change |
| **Environment** | The system conditions when the stimulus occurs | Normal operation, peak load, degraded mode, startup |
| **Artifact** | The system element that is stimulated | Web server, database, API endpoint, entire system |
| **Response** | How the artifact should behave | Process request, log event, switch to backup, notify |
| **Response Measure** | Testable, quantifiable criterion | Latency < 200ms, availability 99.95%, recovery < 5min |

## Example Scenarios

### 1. Performance - API Response Time
- **Source**: Authenticated end user
- **Stimulus**: Submits a product search request with filters
- **Environment**: Normal operation with up to 500 concurrent users
- **Artifact**: Product Search API endpoint
- **Response**: Returns matching products sorted by relevance
- **Response Measure**: 95th percentile response time is under 300ms; 99th percentile under 800ms

### 2. Reliability - Database Failover
- **Source**: Infrastructure failure (disk or network)
- **Stimulus**: Primary database instance becomes unreachable
- **Environment**: Normal production operation
- **Artifact**: Database cluster (PostgreSQL with streaming replication)
- **Response**: Replica is promoted to primary; application reconnects automatically
- **Response Measure**: Failover completes within 30 seconds; zero committed transactions lost; application returns to normal within 60 seconds

### 3. Security - Brute Force Protection
- **Source**: Malicious actor (external)
- **Stimulus**: Submits more than 10 failed login attempts for a single account within 5 minutes
- **Environment**: Normal operation, public-facing login endpoint
- **Artifact**: Authentication service
- **Response**: Temporarily locks the account; notifies the account owner via email; logs the event with source IP for security monitoring
- **Response Measure**: Account locked within 1 second of threshold breach; unlock after 30 minutes or manual admin action; all attempts logged with IP, timestamp, and user agent

### 4. Scalability - Traffic Spike Handling
- **Source**: Marketing campaign launch (anticipated event)
- **Stimulus**: Traffic increases from baseline 200 req/s to 2000 req/s over 10 minutes
- **Environment**: Production with auto-scaling enabled
- **Artifact**: Web application tier and API tier
- **Response**: Additional instances are provisioned automatically; load balancer distributes traffic; no requests are dropped
- **Response Measure**: Auto-scaling triggers within 2 minutes of threshold breach; new instances healthy within 3 minutes; error rate remains below 0.1% during scale-out; p95 latency does not exceed 2x normal

### 5. Usability - Accessibility Compliance
- **Source**: User with visual impairment using screen reader (JAWS or VoiceOver)
- **Stimulus**: Navigates the checkout flow to complete a purchase
- **Environment**: Production web application in latest Chrome or Safari
- **Artifact**: Checkout workflow (cart review, address entry, payment, confirmation)
- **Response**: All interactive elements are keyboard-navigable; form fields have associated labels; error messages are announced; progress is communicated
- **Response Measure**: WCAG 2.1 AA compliance verified; zero critical accessibility violations in automated scan (axe-core); task completable without mouse in under 5 minutes

### 6. Maintainability - Independent Deployability
- **Source**: Development team
- **Stimulus**: Deploys a new version of the Order Service with a bug fix
- **Environment**: Production with other services running at current versions
- **Artifact**: Order Service and its deployment pipeline
- **Response**: New version is deployed without requiring changes to or redeployment of any other service; backward-compatible API maintained
- **Response Measure**: Deployment completes in under 10 minutes; zero downtime (rolling deployment); no coordination required with other teams; automated contract tests pass before and after deployment

### 7. Reliability - Graceful Degradation
- **Source**: Third-party recommendation engine (external dependency)
- **Stimulus**: Recommendation service returns errors or times out (> 2 seconds)
- **Environment**: Normal production operation during peak shopping hours
- **Artifact**: Product detail page
- **Response**: Circuit breaker opens after 5 consecutive failures; page renders with fallback (trending products or empty recommendation section); circuit breaker half-opens after 30 seconds to test recovery
- **Response Measure**: Product detail page continues to load in under 500ms; fallback content displayed within 100ms of circuit breaker opening; no error visible to end user; alert raised to operations team within 1 minute

### 8. Portability - Multi-Cloud Deployment
- **Source**: Platform engineering team
- **Stimulus**: Decision to deploy the application to a second cloud provider (e.g., from AWS to GCP)
- **Environment**: Existing production deployment on AWS
- **Artifact**: Entire application stack (services, databases, networking, monitoring)
- **Response**: Application is deployed to GCP using existing infrastructure-as-code with provider-specific adapters; data synchronization established
- **Response Measure**: Second cloud deployment achieved within 4 weeks of engineering effort; no application code changes required; only infrastructure configuration adapters modified; feature parity verified by existing end-to-end test suite

## Making Scenarios Testable

### Checklist for a Good Scenario
1. **Specific source**: Name the actor or system, not just "a user"
2. **Measurable stimulus**: Quantify the event (e.g., "10 requests per second" not "high load")
3. **Defined environment**: State the conditions clearly (normal, peak, degraded, startup)
4. **Identified artifact**: Name the specific component, not "the system"
5. **Observable response**: Describe behavior that can be verified
6. **Quantified measure**: Include numbers with units (ms, %, count, duration)

### Common Pitfalls
- Vague measures: "The system should be fast" (no target)
- Missing environment: "API responds in 100ms" (under what load?)
- Untestable response: "The system is secure" (against what threat?)
- Unrealistic targets: "100% availability" (not achievable)
- Missing source: "Data is encrypted" (by whom, when, where?)

### From Scenario to Test
Each scenario should map directly to at least one automated or manual test:
- Performance scenarios become load test scripts (k6, Gatling, JMeter)
- Reliability scenarios become chaos engineering experiments (Gremlin, LitmusChaos)
- Security scenarios become penetration test cases or automated security scans
- Usability scenarios become user acceptance test scripts
- Scalability scenarios become capacity test plans with defined ramp-up profiles
