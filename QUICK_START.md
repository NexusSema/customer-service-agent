# Quick Start Guide

## 🚀 Get Running in 60 Seconds

### Local AI (No Cloud Required)

```bash
# 1. Setup (one command - downloads ~5GB)
make setup-local

# 2. Start the server
make dev

# 3. Send a query
make query
```

Done! Your agent is running with 100% local AI.

---

## 📋 Essential Commands

### Setup & Start
```bash
make setup-local    # Setup with local AI (no AWS needed)
make setup          # Setup with AWS Bedrock
make dev            # Start development server
```

### Testing
```bash
make query          # Send test query
make health         # Check API health
make test           # Run tests
```

### AI Management
```bash
make ollama-status      # Check Ollama status
make switch-to-local    # Use local AI
make switch-to-aws      # Use AWS AI
```

### Containers
```bash
make start-local    # Start postgres + ollama
make stop           # Stop all containers
make logs           # View logs
make ps             # Show running containers
```

### Database
```bash
make db-shell       # Open PostgreSQL shell
make db-reset       # Reset database
```

### MCP (Browser Automation)
```bash
make mcp-setup      # Setup MCP servers
make mcp-status     # Check MCP configuration
make mcp-test       # Test MCP servers
make mcp-browsers   # Install Playwright browsers
```

---

## 🔧 Configuration Quick Reference

Edit `.env` file:

```bash
# AI Provider
CS_AGENT_AI_PROVIDER=local          # or "aws"

# Local AI (when provider=local)
CS_AGENT_LOCAL_LLM_MODEL=llama3.1:8b
CS_AGENT_LOCAL_EMBEDDINGS_MODEL=all-MiniLM-L6-v2
CS_AGENT_OLLAMA_URL=http://localhost:11434

# AWS (when provider=aws)
CS_AGENT_BEDROCK_MODEL_ID=anthropic.claude-sonnet-4-5-20250929-v2:0
CS_AGENT_BEDROCK_REGION=us-east-1
```

---

## 📡 API Quick Reference

### Query Endpoint
```bash
curl -X POST http://localhost:8000/api/v1/query \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "cust-123",
    "query": "What savings accounts do you offer?"
  }'
```

### Streaming Query
```bash
curl -X POST http://localhost:8000/api/v1/query \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "cust-123",
    "query": "Tell me about your services",
    "stream": true
  }'
```

### Health Check
```bash
curl http://localhost:8000/health
```

### API Documentation
- **Interactive**: http://localhost:8000/docs
- **OpenAPI**: http://localhost:8000/openapi.json

---

## 🐳 Docker Quick Reference

```bash
# Check services
docker compose ps

# View logs
docker compose logs -f ollama
docker compose logs -f postgres

# Restart a service
docker compose restart ollama

# Stop all
docker compose down

# Clean everything (WARNING: deletes data)
docker compose down -v
```

---

## 🔍 Troubleshooting

### Ollama not responding
```bash
make ollama-status          # Check status
make logs-ollama           # View logs
docker compose restart ollama
```

### Model not found
```bash
docker exec cs-agent-ollama ollama list
docker exec cs-agent-ollama ollama pull llama3.1:8b
```

### Database issues
```bash
make db-shell              # Open psql
make db-reset              # Reset schema
```

### Port already in use
```bash
# Change ports in docker-compose.yml
# Default ports: 5432 (postgres), 11434 (ollama), 8000 (api)
```

---

## 📊 Model Options

### LLM Models (via Ollama)
```bash
# Fast and small
make ollama-pull MODEL=phi3:mini         # 2.3GB, very fast

# Recommended
make ollama-pull MODEL=llama3.1:8b       # 4.7GB, balanced

# Best quality
make ollama-pull MODEL=llama3.1:70b      # 40GB, excellent
```

### Change LLM in .env
```bash
CS_AGENT_LOCAL_LLM_MODEL=phi3:mini       # Fast
CS_AGENT_LOCAL_LLM_MODEL=llama3.1:8b     # Balanced
CS_AGENT_LOCAL_LLM_MODEL=mistral:7b      # Alternative
```

### Embedding Models
```bash
# Fast (default)
CS_AGENT_LOCAL_EMBEDDINGS_MODEL=all-MiniLM-L6-v2     # 384 dim

# Better quality
CS_AGENT_LOCAL_EMBEDDINGS_MODEL=all-mpnet-base-v2    # 768 dim

# Best quality
CS_AGENT_LOCAL_EMBEDDINGS_MODEL=BAAI/bge-large-en-v1.5  # 1024 dim
```

---

## 📚 Documentation

- **This File**: Quick reference for common tasks
- **README.md**: Complete project overview
- **LOCAL_AI_SETUP.md**: Detailed local AI setup guide
- **INTEGRATION_COMPLETE.md**: What was implemented
- **API Docs**: http://localhost:8000/docs (when running)

---

## 💡 Common Workflows

### First Time Setup
```bash
make setup-local
make dev
make query          # Test it works
```

### Daily Development
```bash
make start-local    # Start containers
make dev            # Start app with auto-reload
# ... make changes ...
make test           # Run tests
```

### Switch AI Providers
```bash
# Try local AI
make switch-to-local
make dev

# Try AWS
make switch-to-aws
make dev
```

### Ingest Documents
```bash
# Via API
curl -X POST http://localhost:8000/api/v1/kb/documents \
  -H "Content-Type: multipart/form-data" \
  -F "file=@your-document.pdf" \
  -F "source_name=Company FAQ"
```

---

## 🎯 Performance Tips

### Local AI
- Use `phi3:mini` for fastest responses
- Use `llama3.1:8b` for balance
- Enable GPU for 10x faster inference
- Use smaller embedding models for speed

### AWS AI
- Claude Sonnet 4.5 for best quality
- Adjust `CS_AGENT_LLM_MAX_TOKENS` to control length
- Use `CS_AGENT_LLM_TEMPERATURE` for creativity

---

## 🔐 Security Notes

### Local AI
- ✅ No data sent to cloud
- ✅ No API keys needed
- ✅ Full privacy

### AWS AI
- ⚠️ Requires AWS credentials
- ⚠️ Data sent to AWS
- ✅ PII tokenization before sending

---

## 📞 Getting Help

1. Check **LOCAL_AI_SETUP.md** troubleshooting section
2. Run `make ollama-status` to diagnose
3. Check logs: `make logs-ollama`
4. Test setup: `uv run python scripts/test_local_ai.py`

---

**Need more details?** See `README.md` or `LOCAL_AI_SETUP.md`
