# ADR-002: Vector Database Selection

## Status
**Accepted** — 2026-02-08

**Deciders:** CTO, Data Engineering Lead, Solution Architect

## Context
The RAG pipeline requires a vector database for storing and querying document embeddings. The vector DB is a critical infrastructure component — all agent knowledge retrieval depends on it. Requirements include: P95 retrieval latency <500ms, support for metadata filtering, scalability to 100M embeddings, sovereign deployment option (data sovereignty constraint TC-04), and GDPR-compliant embedding deletion capability.

## Decision Drivers
- Query performance (P95 <500ms retrieval is hard requirement within 3s overall budget)
- Data sovereignty — must deploy in sovereign region; customer-derived embeddings are sensitive
- Scalability — 5M embeddings at launch, 100M projected at year 3
- GDPR deletion support — must delete individual embeddings on customer data deletion request
- Managed service preference (Option B hybrid approach) to reduce operational burden
- Self-hosted fallback capability in case managed service fails sovereignty verification

## Considered Options

### Option 1: Qdrant (Cloud + Self-hosted)
- **Pros:** Purpose-built vector DB; excellent performance; managed cloud option; self-hosted fallback; GDPR deletion support; growing ecosystem
- **Cons:** Smaller community than Pinecone; managed cloud data handling needs verification

### Option 2: Pgvector (PostgreSQL extension)
- **Pros:** PostgreSQL ecosystem (familiar ops); co-located with relational data; simplifies infrastructure; no new vendor
- **Cons:** Performance degrades at scale (>10M vectors); limited metadata filtering; not purpose-built for vector search

### Option 3: Pinecone (SaaS only)
- **Pros:** Excellent managed service; great developer experience; strong performance
- **Cons:** SaaS-only — no self-hosted option; data sovereignty concerns (US-based); vendor lock-in

### Option 4: Weaviate
- **Pros:** Multi-modal support; strong hybrid search; cloud + self-hosted; growing ecosystem
- **Cons:** Higher operational complexity; fewer banking vertical references

## Decision Outcome
**Chosen Option: Qdrant Cloud (managed) with self-hosted fallback**

**Rationale:** Qdrant provides the best combination of performance, scalability, and deployment flexibility. The managed cloud option reduces operational burden (aligned with Option B hybrid approach) while self-hosted capability provides a fallback if sovereign deployment verification fails. GDPR embedding deletion is supported natively. Pgvector's scale limitations and Pinecone's SaaS-only constraint are disqualifying.

## Consequences
- **Positive:** Best-in-class vector search performance; sovereign deployment flexibility; GDPR compliance
- **Negative:** Smaller community than alternatives; managed cloud availability in all sovereign regions needs verification
- **Neutral:** Team needs Qdrant-specific operations training

## Review Triggers

| Trigger | Condition | Reassessment Action |
|---------|-----------|-------------------|
| Qdrant Cloud sovereignty gap | Managed option not available in required sovereign region | Deploy self-hosted Qdrant on EKS; evaluate Pgvector as simpler alternative |
| Scale performance degradation | P95 >500ms at >50M embeddings | Evaluate sharding strategy; consider Pinecone if sovereignty constraints relaxed |
| Pgvector major performance improvement | Pgvector extension achieves Qdrant-class performance at scale | Re-evaluate for infrastructure simplification (consolidate with PostgreSQL) |
