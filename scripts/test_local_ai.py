#!/usr/bin/env python3
"""Test script to verify local AI setup is working."""

import asyncio
import os
import sys

# Set to local mode for testing
os.environ["CS_AGENT_AI_PROVIDER"] = "local"
os.environ["CS_AGENT_LOCAL_LLM_MODEL"] = "llama3.1:8b"
os.environ["CS_AGENT_LOCAL_EMBEDDINGS_MODEL"] = "all-MiniLM-L6-v2"
os.environ["CS_AGENT_OLLAMA_URL"] = "http://localhost:11434"

# Required env vars (dummy values for testing)
os.environ["CS_AGENT_CRM_BASE_URL"] = "http://dummy"
os.environ["CS_AGENT_KAFKA_BOOTSTRAP_SERVERS"] = "localhost:9092"
os.environ["CS_AGENT_DATABASE_URL"] = "postgresql+asyncpg://cs_agent:pass@localhost:5432/cs_agent_db"


async def test_embeddings():
    """Test local embeddings."""
    print("\n" + "=" * 60)
    print("Testing Local Embeddings (sentence-transformers)")
    print("=" * 60)

    try:
        from src.integrations.embeddings import get_embeddings, get_embedding_dimension

        embeddings = get_embeddings()
        dimension = get_embedding_dimension()

        print(f"✅ Embeddings initialized")
        print(f"   Model: all-MiniLM-L6-v2")
        print(f"   Dimension: {dimension}")

        # Generate test embedding
        test_text = "What are your savings account rates?"
        print(f"\n📝 Test query: '{test_text}'")

        vector = await embeddings.embed_query(test_text)

        print(f"✅ Embedding generated")
        print(f"   Dimension: {len(vector)}")
        print(f"   First 5 values: {vector[:5]}")
        print(f"   Last 5 values: {vector[-5:]}")

        # Test batch embeddings
        test_docs = [
            "We offer high-yield savings accounts",
            "Checking accounts with no fees",
        ]
        print(f"\n📝 Test batch: {len(test_docs)} documents")

        vectors = await embeddings.embed_documents(test_docs)

        print(f"✅ Batch embeddings generated")
        print(f"   Count: {len(vectors)}")
        print(f"   Each dimension: {len(vectors[0])}")

        return True

    except Exception as e:
        print(f"❌ Embeddings test failed: {e}")
        import traceback

        traceback.print_exc()
        return False


async def test_llm():
    """Test local LLM."""
    print("\n" + "=" * 60)
    print("Testing Local LLM (Ollama)")
    print("=" * 60)

    try:
        from src.integrations.llm import get_llm

        llm = get_llm()

        print(f"✅ LLM initialized")
        print(f"   Model: llama3.1:8b")
        print(f"   Ollama URL: http://localhost:11434")

        # Test query with mock documents
        test_query = "What are your hours of operation?"
        test_docs = [
            {
                "document_id": "doc-1",
                "source_name": "FAQ",
                "section": "Hours",
                "content": "Our branches are open Monday-Friday 9am-5pm, Saturday 10am-2pm.",
                "relevance_score": 0.95,
            }
        ]

        print(f"\n📝 Test query: '{test_query}'")
        print(f"   Retrieved docs: {len(test_docs)}")

        result = await llm.generate_response(
            query=test_query,
            retrieved_documents=test_docs,
            customer_id="test-customer-123",
        )

        print(f"\n✅ Response generated")
        print(f"   Response length: {len(result['response'])} chars")
        print(f"   Citations: {len(result['citations'])}")
        print(f"\n   Response preview:")
        print(f"   {result['response'][:200]}...")

        return True

    except Exception as e:
        print(f"❌ LLM test failed: {e}")
        import traceback

        traceback.print_exc()
        return False


async def main():
    """Run all tests."""
    print("\n🧪 Testing Local AI Setup")
    print("=" * 60)
    print("This will test:")
    print("  1. Local embeddings (sentence-transformers)")
    print("  2. Local LLM (Ollama)")
    print("")
    print("Prerequisites:")
    print("  - Ollama container running (docker compose up -d ollama)")
    print("  - llama3.1:8b model pulled")
    print("=" * 60)

    # Test embeddings
    embeddings_ok = await test_embeddings()

    # Test LLM
    llm_ok = await test_llm()

    # Summary
    print("\n" + "=" * 60)
    print("Test Summary")
    print("=" * 60)
    print(f"Embeddings: {'✅ PASS' if embeddings_ok else '❌ FAIL'}")
    print(f"LLM:        {'✅ PASS' if llm_ok else '❌ FAIL'}")
    print("=" * 60)

    if embeddings_ok and llm_ok:
        print("\n🎉 All tests passed! Local AI is ready to use.")
        print("\nNext steps:")
        print("  1. Start the application: make dev")
        print("  2. Send a query: make query")
        print("  3. Check the logs for local AI usage")
        return 0
    else:
        print("\n❌ Some tests failed. Please check the errors above.")
        print("\nTroubleshooting:")
        print("  - Ensure Ollama is running: docker compose ps ollama")
        print("  - Check Ollama logs: docker compose logs ollama")
        print("  - Verify model is pulled: docker compose exec ollama ollama list")
        return 1


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
