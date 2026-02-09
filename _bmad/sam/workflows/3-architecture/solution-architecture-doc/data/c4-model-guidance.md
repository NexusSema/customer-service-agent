# C4 Model Reference Guide for Solution Architecture

## Overview

The C4 model provides a hierarchical set of abstractions for describing software architecture
at four levels of detail. Each level serves a different audience and purpose. This guide
provides practical guidance for creating C4 diagrams within solution architecture documents.

---

## Level 1: System Context Diagram

### Purpose
Show how the system fits into the world around it. This is the most zoomed-out view and
should be understandable by non-technical stakeholders.

### What to Include
- The system being designed (single box, centered)
- Users and personas that interact with the system
- External systems that the system integrates with
- Data flows with labeled arrows indicating what is exchanged (not how)

### What to Exclude
- Internal components or services
- Technology choices or protocols
- Database details
- Implementation specifics

### Boundaries
- Draw a clear boundary around your system
- Everything outside the boundary is an external actor or system
- Label external systems with their owner or team when useful

### Mermaid Example
```mermaid
C4Context
    title System Context Diagram - Order Management System

    Person(customer, "Customer", "Places and tracks orders")
    Person(ops, "Operations Staff", "Manages fulfillment")

    System(oms, "Order Management System", "Handles order lifecycle from placement to fulfillment")

    System_Ext(payment, "Payment Gateway", "Processes payments via Stripe")
    System_Ext(warehouse, "Warehouse System", "Manages inventory and shipping")
    System_Ext(email, "Email Service", "Sends transactional emails via SendGrid")
    System_Ext(erp, "ERP System", "Source of truth for product catalog and pricing")

    Rel(customer, oms, "Places orders, views status")
    Rel(ops, oms, "Manages orders, handles exceptions")
    Rel(oms, payment, "Processes payments")
    Rel(oms, warehouse, "Sends fulfillment requests")
    Rel(oms, email, "Triggers notifications")
    Rel(erp, oms, "Syncs product data")
```

### Common Anti-patterns
- Including too many external systems (keep to direct interactions)
- Showing internal components at this level
- Omitting user personas
- Unlabeled arrows (always describe what flows, not how)

---

## Level 2: Container Diagram

### Purpose
Zoom into the system boundary to show the high-level technical building blocks: applications,
services, data stores, and how they communicate.

### What to Include
- Web applications, mobile apps, desktop clients
- Backend services, APIs, microservices
- Databases, file stores, caches, message queues
- Communication protocols between containers (HTTP, gRPC, AMQP, etc.)
- External systems from Level 1 (shown as grey/dashed boxes outside boundary)

### Container Types
- **Web Application**: Server-side rendered UI (e.g., Next.js, Rails)
- **SPA**: Client-side single page application (e.g., React, Angular)
- **API Service**: Backend service exposing an API
- **Worker/Consumer**: Background processing service
- **Database**: Relational, document, graph, or key-value store
- **Message Broker**: Kafka, RabbitMQ, SQS
- **Cache**: Redis, Memcached
- **Object Store**: S3, GCS, Azure Blob

### Mermaid Example
```mermaid
C4Container
    title Container Diagram - Order Management System

    Person(customer, "Customer", "Places and tracks orders")

    System_Boundary(oms, "Order Management System") {
        Container(spa, "Web Application", "React, TypeScript", "Customer-facing order portal")
        Container(api, "API Gateway", "Kong", "Routes and authenticates API requests")
        Container(order_svc, "Order Service", "Node.js, Express", "Order lifecycle management")
        Container(inventory_svc, "Inventory Service", "Go", "Stock level management")
        Container(notification_svc, "Notification Service", "Python", "Email and push notifications")
        ContainerDb(order_db, "Order Database", "PostgreSQL", "Stores order data")
        ContainerDb(inventory_db, "Inventory Database", "PostgreSQL", "Stores stock levels")
        ContainerDb(cache, "Cache", "Redis", "Session and query caching")
        Container(queue, "Message Queue", "RabbitMQ", "Async event processing")
    }

    System_Ext(payment, "Payment Gateway", "Stripe")
    System_Ext(warehouse, "Warehouse System", "Third-party WMS")

    Rel(customer, spa, "Uses", "HTTPS")
    Rel(spa, api, "API calls", "HTTPS/JSON")
    Rel(api, order_svc, "Routes to", "HTTP/JSON")
    Rel(api, inventory_svc, "Routes to", "HTTP/JSON")
    Rel(order_svc, order_db, "Reads/writes", "SQL")
    Rel(order_svc, cache, "Caches queries", "Redis protocol")
    Rel(order_svc, queue, "Publishes events", "AMQP")
    Rel(queue, notification_svc, "Consumes events", "AMQP")
    Rel(order_svc, payment, "Processes payments", "HTTPS")
    Rel(inventory_svc, inventory_db, "Reads/writes", "SQL")
    Rel(inventory_svc, warehouse, "Syncs stock", "HTTPS")
```

### Common Anti-patterns
- Mixing containers with components (too much detail)
- Omitting data stores and message brokers
- Not specifying communication protocols on arrows
- Showing every microservice in a large system (group related ones)

---

## Level 3: Component Diagram

### Purpose
Zoom into a single container to show its internal components, their responsibilities, and
interactions. Create this only for architecturally significant containers.

### What to Include
- Major components/modules within the container
- Interfaces and contracts between components
- Dependencies on other containers (shown as external boxes)
- Design patterns used (e.g., repository, service, controller)

### When to Create
- For the most complex or critical container
- When team members need to understand internal structure
- When the container has many distinct responsibilities
- Do NOT create for simple CRUD services or thin wrappers

### Mermaid Example
```mermaid
C4Component
    title Component Diagram - Order Service

    Container_Boundary(order_svc, "Order Service") {
        Component(controller, "Order Controller", "Express Router", "Handles HTTP requests and responses")
        Component(service, "Order Service", "Business Logic", "Order lifecycle state machine")
        Component(validator, "Order Validator", "JSON Schema", "Validates order payloads")
        Component(pricing, "Pricing Engine", "Business Logic", "Calculates totals, taxes, discounts")
        Component(repo, "Order Repository", "Data Access", "Abstracts database operations")
        Component(publisher, "Event Publisher", "AMQP Client", "Publishes domain events")
        Component(payment_client, "Payment Client", "HTTP Client", "Integrates with payment gateway")
    }

    ContainerDb(order_db, "Order Database", "PostgreSQL")
    Container(queue, "Message Queue", "RabbitMQ")
    System_Ext(payment, "Payment Gateway", "Stripe")

    Rel(controller, validator, "Validates input")
    Rel(controller, service, "Delegates to")
    Rel(service, pricing, "Calculates pricing")
    Rel(service, repo, "Persists orders")
    Rel(service, publisher, "Emits events")
    Rel(service, payment_client, "Charges payment")
    Rel(repo, order_db, "SQL queries")
    Rel(publisher, queue, "Publishes", "AMQP")
    Rel(payment_client, payment, "HTTPS/JSON")
```

### Common Anti-patterns
- Creating component diagrams for every container
- Showing classes instead of logical components
- Including utility/cross-cutting concerns as components
- Not showing external dependencies of the container

---

## Level 4: Code Diagram

### Purpose
Zoom into a single component to show class-level or function-level detail. Typically a UML
class diagram, entity-relationship diagram, or similar.

### When to Use
- Almost never in solution architecture documents
- Only for the most critical or complex algorithm/data structures
- When a component implements a non-obvious design pattern
- For domain models that drive core business logic

### Guidance
- Prefer auto-generated diagrams from code (IDE exports, PlantUML from annotations)
- Keep manually maintained code-level diagrams to an absolute minimum
- If you need this level, the audience is developers working on that specific component
- Consider whether a sequence diagram would be more useful instead

### Mermaid Example (Class Diagram)
```mermaid
classDiagram
    class Order {
        +String orderId
        +OrderStatus status
        +List~LineItem~ items
        +Money totalAmount
        +place()
        +confirm()
        +cancel()
        +fulfill()
    }
    class LineItem {
        +String productId
        +int quantity
        +Money unitPrice
        +Money lineTotal()
    }
    class OrderStatus {
        <<enumeration>>
        DRAFT
        PLACED
        CONFIRMED
        FULFILLED
        CANCELLED
    }
    Order "1" --> "*" LineItem
    Order --> OrderStatus
```

---

## General Best Practices

### Diagram Hygiene
1. Every diagram needs a title and a key/legend
2. Use consistent color coding across all levels (e.g., blue for internal, grey for external)
3. Label every arrow with what flows (data/events) and optionally how (protocol)
4. Include a brief text description above or below each diagram explaining what it shows
5. Date your diagrams or link them to a versioned document

### Choosing the Right Level
| Audience              | Recommended Levels |
|-----------------------|--------------------|
| Executive sponsors    | Level 1 only       |
| Product managers      | Level 1 + Level 2  |
| Solution architects   | Level 1 + 2 + 3    |
| Development teams     | Level 2 + 3        |
| Code reviewers        | Level 3 + 4        |

### Iteration Strategy
- Start with Level 1 during discovery
- Add Level 2 when technology decisions are made
- Add Level 3 for complex containers during detailed design
- Revisit and update diagrams as the architecture evolves

### Notation Tips for Mermaid
- Use `System_Ext` for external systems to visually distinguish them
- Use `ContainerDb` for databases to show the database icon
- Group related elements with `System_Boundary` or `Container_Boundary`
- Keep diagrams to 8-12 elements maximum for readability
- If a diagram has more than 15 elements, consider splitting or grouping
