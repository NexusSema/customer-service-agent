# Local AI Setup (No Cloud APIs Required)

This guide shows how to run the Customer Service Agent with **100% local AI models** - no AWS, OpenAI, or any cloud API required!

## Architecture

```
┌─────────────────────────────────────────┐
│   Local AI Stack (No Cloud APIs)       │
├─────────────────────────────────────────┤
│  Embeddings: sentence-transformers      │
│  - Model: all-MiniLM-L6-v2 (384 dim)   │
│  - Size: ~80MB                          │
│  - Speed: Fast on CPU                   │
├─────────────────────────────────────────┤
│  LLM: Ollama                            │
│  - Model: Llama 3.1 8B                  │
│  - Size: ~4.7GB                         │
│  - Speed: Good on CPU, fast with GPU   │
└─────────────────────────────────────────┘
```

## Quick Start

### 1. Start All Services

```bash
# Start PostgreSQL and Ollama containers
make setup-local
```

This will:
- Start PostgreSQL with pgvector
- Start Ollama container
- Pull Llama 3.1 8B model (~4.7GB download)
- Download sentence-transformers model (~80MB)

### 2. Verify Ollama is Running

```bash
# Check if Ollama is ready
curl http://localhost:11434/api/tags

# List installed models
docker exec cs-agent-ollama ollama list
```

### 3. Configure for Local AI

```bash
# Copy environment file
cp .env.example .env

# Set AI provider to local
echo "CS_AGENT_AI_PROVIDER=local" >> .env

# NO AWS credentials needed! 🎉
```

### 4. Install Dependencies

```bash
# Install Python packages including sentence-transformers
uv sync
```

### 5. Start the Application

```bash
# Start development server
make dev
```

## Detailed Setup

### Install Ollama Models

The default model is `llama3.1:8b`. You can use different models:

```bash
# Llama 3.1 8B (recommended - good balance)
docker exec cs-agent-ollama ollama pull llama3.1:8b

# Llama 3.1 70B (best quality, requires 40GB+ RAM)
docker exec cs-agent-ollama ollama pull llama3.1:70b

# Mistral 7B (faster, good for testing)
docker exec cs-agent-ollama ollama pull mistral:7b

# Phi-3 Mini (very fast, smallest)
docker exec cs-agent-ollama ollama pull phi3:mini
```

### Configure Model Selection

Edit `.env`:

```bash
# Choose your LLM model
CS_AGENT_LOCAL_LLM_MODEL=llama3.1:8b

# Choose embedding model:
# - all-MiniLM-L6-v2: Fast, small (384 dim) - recommended
# - all-mpnet-base-v2: Better quality (768 dim)
# - BAAI/bge-large-en-v1.5: Best quality (1024 dim)
CS_AGENT_LOCAL_EMBEDDINGS_MODEL=all-MiniLM-L6-v2

# Ollama URL
CS_AGENT_OLLAMA_URL=http://localhost:11434
```

### Update Database Schema for Local Embeddings

The default schema uses 1024 dimensions (for AWS Titan). For local models, you may need to adjust:

```bash
# For all-MiniLM-L6-v2 (384 dimensions)
docker exec cs-agent-postgres psql -U cs_agent -d cs_agent_db -c \
  "ALTER TABLE documents ALTER COLUMN embedding TYPE vector(384);"

# For all-mpnet-base-v2 (768 dimensions)
docker exec cs-agent-postgres psql -U cs_agent -d cs_agent_db -c \
  "ALTER TABLE documents ALTER COLUMN embedding TYPE vector(768);"
```

## Performance Comparison

### Embeddings

| Model | Dimensions | Size | Speed (CPU) | Quality |
|-------|-----------|------|-------------|---------|
| all-MiniLM-L6-v2 | 384 | 80MB | ⚡️ Very Fast | Good |
| all-mpnet-base-v2 | 768 | 420MB | Fast | Better |
| BAAI/bge-large-en-v1.5 | 1024 | 1.3GB | Medium | Best |

### LLMs

| Model | Size | RAM Required | Speed (CPU) | Quality |
|-------|------|--------------|-------------|---------|
| phi3:mini | 2.3GB | 4GB | ⚡️ Very Fast | Good |
| mistral:7b | 4.1GB | 8GB | Fast | Good |
| llama3.1:8b | 4.7GB | 8GB | Medium | Very Good |
| llama3.1:70b | 40GB | 64GB | Slow | Excellent |

## Hardware Recommendations

### Minimum (for testing)
- **CPU**: 4 cores
- **RAM**: 8GB
- **Storage**: 10GB free
- **Model**: phi3:mini + all-MiniLM-L6-v2

### Recommended (for development)
- **CPU**: 8 cores
- **RAM**: 16GB
- **Storage**: 20GB free
- **Model**: llama3.1:8b + all-MiniLM-L6-v2

### Optimal (with GPU)
- **CPU**: 8+ cores
- **RAM**: 32GB
- **GPU**: NVIDIA with 8GB+ VRAM
- **Storage**: 50GB free
- **Model**: llama3.1:70b + BAAI/bge-large-en-v1.5

## GPU Support (Optional)

To enable GPU acceleration for Ollama:

### macOS (Metal)
OrbStack automatically uses Metal acceleration - no config needed!

### Linux (NVIDIA)

Update `docker-compose.yml`:

```yaml
ollama:
  image: ollama/ollama:latest
  deploy:
    resources:
      reservations:
        devices:
          - driver: nvidia
            count: 1
            capabilities: [gpu]
```

Then restart:
```bash
docker compose down
docker compose up -d ollama
```

## Testing the Setup

### Test Embeddings

```python
import asyncio
from src.integrations.local_embeddings import get_local_embeddings

async def test_embeddings():
    embeddings = get_local_embeddings()

    # Generate embedding
    vector = await embeddings.embed_query("What are savings account rates?")

    print(f"Embedding dimension: {len(vector)}")
    print(f"First 5 values: {vector[:5]}")

asyncio.run(test_embeddings())
```

### Test LLM

```python
import asyncio
from src.integrations.local_llm import get_local_llm

async def test_llm():
    llm = get_local_llm()

    # Generate response
    result = await llm.generate_response(
        query="What are your hours?",
        retrieved_documents=[],
        customer_id="test-123"
    )

    print(f"Response: {result['response']}")

asyncio.run(test_llm())
```

### Test Full Pipeline

```bash
# Send a query to the API
curl -X POST http://localhost:8000/api/v1/query \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "cust-123",
    "query": "What savings accounts do you offer?"
  }' | python -m json.tool
```

## Troubleshooting

### Ollama not responding

```bash
# Check if Ollama is running
docker compose ps ollama

# Check Ollama logs
docker compose logs ollama

# Restart Ollama
docker compose restart ollama
```

### Model not found

```bash
# List installed models
docker exec cs-agent-ollama ollama list

# Pull the model
docker exec cs-agent-ollama ollama pull llama3.1:8b
```

### Out of memory errors

```bash
# Use a smaller model
docker exec cs-agent-ollama ollama pull phi3:mini

# Update .env
CS_AGENT_LOCAL_LLM_MODEL=phi3:mini
```

### Slow responses

**For embeddings:**
- Use `all-MiniLM-L6-v2` (fastest)
- Ensure CPU has multiple cores
- Consider batch processing

**For LLM:**
- Use smaller model: `mistral:7b` or `phi3:mini`
- Enable GPU if available
- Reduce `num_predict` in prompt

### sentence-transformers download errors

```bash
# Download models manually
python -c "
from sentence_transformers import SentenceTransformer
model = SentenceTransformer('all-MiniLM-L6-v2')
print('Model downloaded successfully!')
"
```

## Switching Between Local and AWS

You can switch between local and AWS at any time:

```bash
# Use local AI (no cloud APIs)
echo "CS_AGENT_AI_PROVIDER=local" > .env

# Use AWS Bedrock (requires credentials)
echo "CS_AGENT_AI_PROVIDER=aws" > .env
```

The application automatically loads the appropriate implementation.

## Cost Comparison

### Local AI (This Setup)
- **Setup**: Free (open-source models)
- **Runtime**: Free (runs on your hardware)
- **Data Privacy**: 100% local, nothing sent to cloud
- **Limitations**: Requires good hardware, slower on CPU

### AWS Bedrock
- **Setup**: AWS account required
- **Runtime**: ~$0.003 per 1K tokens (input)
- **Data Privacy**: Data sent to AWS
- **Limitations**: Pay per use, requires internet

## Model Quality Comparison

Based on banking customer service queries:

| Model | Accuracy | Response Time | Citations | Overall |
|-------|----------|---------------|-----------|---------|
| Llama 3.1 70B | ⭐️⭐️⭐️⭐️⭐️ | Slow | Good | Excellent |
| Claude (AWS) | ⭐️⭐️⭐️⭐️⭐️ | Fast | Excellent | Excellent |
| Llama 3.1 8B | ⭐️⭐️⭐️⭐️ | Medium | Good | Very Good |
| Mistral 7B | ⭐️⭐️⭐️⭐️ | Fast | Fair | Good |
| Phi-3 Mini | ⭐️⭐️⭐️ | Very Fast | Fair | Good |

## Next Steps

1. **Load Documents**: Ingest your knowledge base documents
2. **Tune Models**: Experiment with different models for your use case
3. **Monitor Performance**: Track response times and quality
4. **Scale**: Add GPU for faster inference
5. **Deploy**: Set up production deployment with monitoring

## Additional Resources

- **Ollama**: https://ollama.ai
- **sentence-transformers**: https://www.sbert.net
- **Llama 3.1**: https://ai.meta.com/llama
- **Model Benchmarks**: https://huggingface.co/spaces/mteb/leaderboard
