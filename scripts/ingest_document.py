#!/usr/bin/env python3
"""CLI tool for ingesting documents into the knowledge base.

Usage:
    python scripts/ingest_document.py <file_path> <source_document> <division> <document_type>

Example:
    python scripts/ingest_document.py docs/product_catalog.pdf "Product Catalog" retail catalog
"""

import asyncio
import sys
from pathlib import Path

from src.ingestion.document_loader import ingest_document_cli


def main() -> None:
    """Main CLI entry point."""
    if len(sys.argv) < 5:
        print(__doc__)
        print("\nError: Missing required arguments")
        print("\nRequired arguments:")
        print("  file_path       - Path to the document file")
        print("  source_document - Source document name/identifier")
        print("  division        - Division/department owning the document")
        print("  document_type   - Type of document (e.g., policy, faq, catalog)")
        print("\nOptional arguments:")
        print("  --chunk-size    - Tokens per chunk (default: 512)")
        print("  --chunk-overlap - Overlapping tokens (default: 50)")
        sys.exit(1)

    file_path = sys.argv[1]
    source_document = sys.argv[2]
    division = sys.argv[3]
    document_type = sys.argv[4]

    # Parse optional arguments
    chunk_size = 512
    chunk_overlap = 50

    for i, arg in enumerate(sys.argv[5:], start=5):
        if arg == "--chunk-size" and i + 1 < len(sys.argv):
            chunk_size = int(sys.argv[i + 1])
        elif arg == "--chunk-overlap" and i + 1 < len(sys.argv):
            chunk_overlap = int(sys.argv[i + 1])

    # Validate file exists
    if not Path(file_path).exists():
        print(f"Error: File not found: {file_path}")
        sys.exit(1)

    # Run ingestion
    try:
        asyncio.run(
            ingest_document_cli(
                file_path=file_path,
                source_document=source_document,
                division=division,
                document_type=document_type,
                chunk_size=chunk_size,
                chunk_overlap=chunk_overlap,
            )
        )
    except Exception as e:
        print(f"\nError: Ingestion failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
