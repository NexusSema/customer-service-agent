# ADR-004: RAG Chunking Strategy for Banking Documents

## Status
**Accepted** — 2026-02-08

**Deciders:** Data Engineering Lead, Platform Engineering Lead, Solution Architect

## Context
The RAG pipeline must chunk banking documents (lending policies, regulatory texts, product catalogs, compliance procedures) into segments suitable for embedding and retrieval. Chunking strategy directly impacts retrieval quality — chunks too small lose context, chunks too large dilute relevance. Banking documents have specific characteristics: regulatory texts have hierarchical section structure, policy documents have numbered clauses with cross-references, product catalogs have tabular data, and compliance procedures have step-by-step workflows.

## Decision Drivers
- Retrieval accuracy (>90% relevance target) depends heavily on chunk quality
- Banking documents are highly structured with section hierarchies and numbered clauses
- Cross-references between document sections must be preserved (e.g., "see Section 3.2")
- Chunks must be self-contained enough for LLM reasoning without requiring surrounding context
- Performance: embedding generation time and storage cost scale with chunk count
- Tables and structured data in banking documents need special handling

## Considered Options

### Option 1: Fixed-Size Chunking (Token-Based)
- **Description:** Split documents into fixed-size chunks (e.g., 512 tokens) with overlap (e.g., 50 tokens).
- **Pros:** Simple to implement; consistent chunk sizes; predictable embedding costs
- **Cons:** Breaks documents mid-sentence, mid-paragraph, mid-section; ignores document structure; regulatory clause may be split across chunks losing context

### Option 2: Semantic/Structure-Aware Chunking
- **Description:** Parse document structure (sections, subsections, paragraphs, tables) and chunk along natural boundaries. Target 512-1024 tokens per chunk but adjust to respect semantic boundaries. Preserve section hierarchy as metadata.
- **Pros:** Chunks align with document structure; regulatory clauses stay intact; section metadata enables filtered retrieval; table-aware chunking
- **Cons:** More complex to implement; requires document structure parsing per document type; variable chunk sizes may affect embedding quality

### Option 3: Parent-Child Chunking (Hierarchical)
- **Description:** Create two levels of chunks: large "parent" chunks (full sections) and small "child" chunks (paragraphs/clauses). Search against child chunks; retrieve parent chunk for context.
- **Pros:** Best retrieval accuracy in benchmarks; search on fine-grained chunks but present full context to LLM; maintains section coherence
- **Cons:** Most complex to implement; higher storage cost (both levels stored); retrieval logic more complex; higher latency

## Decision Outcome
**Chosen Option: Option 2 — Semantic/Structure-Aware Chunking, with Option 3 (Parent-Child) as Phase 2 Enhancement**

**Rationale:** Banking documents are too structured for naive fixed-size chunking — splitting a regulatory clause mid-sentence is unacceptable for accuracy. Structure-aware chunking respects document semantics (sections, clauses, tables) while keeping implementation manageable for Phase 1. Parent-child chunking offers the best accuracy but adds implementation and storage complexity that can be deferred to Phase 2 once the pipeline is stable.

**Implementation Details:**
- Parse document structure (headings, sections, numbered clauses, tables)
- Chunk at section/subsection boundaries; merge short sections to reach minimum 256 tokens
- Split long sections at paragraph boundaries (not mid-sentence); target 512-1024 tokens
- Preserve metadata: document ID, section path (e.g., "Chapter 3 > Section 3.2 > Clause 3.2.1"), page number, document type
- Table-aware: extract tables as separate chunks with tabular metadata
- Overlap: 50-token overlap at chunk boundaries for cross-boundary queries

## Consequences
- **Positive:** Banking document structure preserved in chunks; regulatory clauses stay intact; section metadata enables targeted retrieval; tables handled appropriately
- **Negative:** Requires document structure parser per document type (PDF, DOCX); variable chunk sizes; more complex ingestion pipeline
- **Neutral:** Need to build golden test set per document type to validate chunking quality

## Review Triggers

| Trigger | Condition | Reassessment Action |
|---------|-----------|-------------------|
| Retrieval accuracy <90% | Golden test set evaluation shows accuracy gap | Implement parent-child chunking (Option 3) for affected document types |
| New document type with unusual structure | Document type not handled by current parsers | Extend parser; evaluate if fixed-size with overlap is acceptable for that type |
| Embedding model change | Switch from Cohere to different model with different optimal chunk size | Re-evaluate chunk size targets; potentially re-index all documents |
