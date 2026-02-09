# Customer Service Agent

A production-ready LangGraph-orchestrated conversational AI agent for banking customer inquiries with RAG (Retrieval-Augmented Generation).

## ✨ Key Features

- **🤖 Dual AI Mode**: Run with **100% local AI** (no cloud APIs) or AWS Bedrock
- **🎯 Multi-Signal Confidence Scoring**: Intelligent routing based on document relevance, coverage, query complexity
- **🔒 PII Protection**: Automatic tokenization/de-tokenization of sensitive data before LLM processing
- **📚 RAG Pipeline**: Two-stage retrieval with pgvector similarity search and re-ranking
- **🔄 Conversation Memory**: PostgreSQL checkpointing with automatic TTL cleanup
- **👤 CRM Integration**: Personalized responses using customer context with caching
- **⚡ Streaming Responses**: Server-Sent Events (SSE) for real-time response streaming
- **📊 Audit Logging**: Kafka-based event publishing for compliance
- **🚀 Production-Ready**: Configurable escalation, error handling, comprehensive testing
- **🎭 MCP Integration**: Browser automation via Playwright for testing and monitoring

## 🎭 Two Ways to Run

### Option 1: Local AI (Recommended) 🆓

**No cloud APIs, no AWS account required!**

```bash
# One command setup
make setup-local

# Start the application
make dev
```

- **LLM**: Llama 3.1 8B (via Ollama)
- **Embeddings**: all-MiniLM-L6-v2 (sentence-transformers)
- **Cost**: $0 (runs on your hardware)
- **Privacy**: 100% local, nothing sent to cloud

See [LOCAL_AI_SETUP.md](LOCAL_AI_SETUP.md) for detailed configuration.

### Option 2: AWS Bedrock ☁️

**Enterprise-grade cloud AI**

```bash
# Setup with AWS
make setup

# Configure AWS credentials in .env
# Then start
make dev
```

- **LLM**: Claude Sonnet 4.5 (via AWS Bedrock)
- **Embeddings**: Titan Embed Text v2
- **Cost**: ~$0.003 per 1K tokens
- **Quality**: Best-in-class response quality

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    FastAPI HTTP API                          │
│              (SSE Streaming + REST Endpoints)                │
└────────────────┬────────────────────────────────────────────┘
                 │
┌────────────────▼────────────────────────────────────────────┐
│              LangGraph State Machine (8 Nodes)               │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │  Intent  │→ │   CRM    │→ │   PII    │→ │   RAG    │   │
│  │Classifier│  │  Lookup  │  │Tokenizer │  │Retrieval │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
│                                                              │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │   LLM    │← │   PII    │← │Confidence│← │Re-ranker │   │
│  │Generator │  │Detokenizer│ │Evaluator│  │          │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
└─────────────────────────────────────────────────────────────┘
                 │
        ┌────────┴────────┐
        │                 │
┌───────▼──────┐  ┌──────▼─────────┐
│  PostgreSQL  │  │  AI Provider   │
│  + pgvector  │  │ Local or AWS   │
└──────────────┘  └────────────────┘
```

## 🚀 Quick Start

### Prerequisites

- **Docker** (via OrbStack recommended)
- **Python 3.12+**
- **uv** (Python package manager)
- **Node.js 18+** (for MCP browser automation, optional)

### Installation

```bash
# Clone the repository
git clone <repo-url>
cd customer-service-agent

# Setup with local AI (no cloud needed)
make setup-local

# OR setup with AWS
make setup

# Start the development server
make dev

# (Optional) Setup MCP for browser automation
make mcp-setup
```

### Send Your First Query

```bash
# Query the agent
curl -X POST http://localhost:8000/api/v1/query \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "cust-123",
    "query": "What savings accounts do you offer?"
  }' | python -m json.tool
```

## 📋 Available Commands

### Setup & Start
- `make setup-local` - Setup with local AI (no cloud APIs)
- `make setup` - Setup with AWS Bedrock
- `make dev` - Start development server with auto-reload
- `make start-local` - Start containers for local AI
- `make start` - Start all containers

### AI Management
- `make ollama-status` - Check Ollama status and models
- `make ollama-pull MODEL=<model>` - Pull Ollama model
- `make switch-to-local` - Switch to local AI mode
- `make switch-to-aws` - Switch to AWS mode

### Database
- `make db-shell` - Open PostgreSQL shell
- `make db-reset` - Reset database schema

### Testing
- `make test` - Run unit tests
- `make lint` - Run linters (ruff, mypy)
- `make format` - Format code

### Monitoring
- `make logs` - Show all container logs
- `make logs-ollama` - Show Ollama logs
- `make health` - Check API health
- `make query` - Send test query

## 📁 Project Structure

```
customer-service-agent/
├── src/
│   ├── agent/              # LangGraph agent implementation
│   │   ├── graph.py        # State machine definition
│   │   └── nodes/          # Agent nodes (intent, RAG, LLM, etc.)
│   ├── api/                # FastAPI application
│   │   ├── app.py          # Main application
│   │   ├── routes.py       # Query endpoints
│   │   └── kb_routes.py    # Knowledge base management
│   ├── config/             # Configuration management
│   │   └── settings.py     # Pydantic settings
│   ├── integrations/       # External integrations
│   │   ├── llm.py          # LLM interface (AWS/Local)
│   │   ├── local_llm.py    # Ollama integration
│   │   ├── embeddings.py   # Embeddings interface
│   │   ├── local_embeddings.py  # sentence-transformers
│   │   └── crm_client.py   # CRM integration
│   └── storage/            # Database layer
│       ├── schema.sql      # PostgreSQL schema
│       └── postgres_store.py  # Vector storage
├── tests/                  # Comprehensive test suite
├── scripts/                # Utility scripts
├── docker-compose.yml      # Container orchestration
├── Makefile               # Development commands
├── LOCAL_AI_SETUP.md      # Local AI detailed guide
└── README.md              # This file
```

## 🧪 Testing

```bash
# Run all unit tests
make test

# Run with coverage
uv run pytest --cov=src tests/

# Run integration tests
make test-integration

# Test local AI setup
uv run python scripts/test_local_ai.py
```

**Test Coverage**: 72/74 unit tests passing (97%)

## 🔧 Configuration

All configuration via environment variables with `CS_AGENT_` prefix:

```bash
# AI Provider
CS_AGENT_AI_PROVIDER=local  # or "aws"

# Local AI (when ai_provider=local)
CS_AGENT_LOCAL_LLM_MODEL=llama3.1:8b
CS_AGENT_LOCAL_EMBEDDINGS_MODEL=all-MiniLM-L6-v2
CS_AGENT_OLLAMA_URL=http://localhost:11434

# AWS Bedrock (when ai_provider=aws)
CS_AGENT_BEDROCK_MODEL_ID=anthropic.claude-sonnet-4-5-20250929-v2:0
CS_AGENT_BEDROCK_REGION=us-east-1

# RAG Configuration
CS_AGENT_RAG_TOP_K=20
CS_AGENT_RAG_TOP_N=5
CS_AGENT_RAG_SIMILARITY_THRESHOLD=0.75
CS_AGENT_CONFIDENCE_THRESHOLD=0.70

# Database
CS_AGENT_DATABASE_URL=postgresql+asyncpg://...

# CRM Integration
CS_AGENT_CRM_BASE_URL=https://crm.example.com/api/v1
CS_AGENT_CRM_TIMEOUT_SECONDS=2.0

# Kafka (Optional)
CS_AGENT_KAFKA_BOOTSTRAP_SERVERS=localhost:9092
```

See [.env.example](.env.example) for all options.

## 📚 API Documentation

Once running, visit:
- **Interactive Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

### Query Endpoint

```bash
POST /api/v1/query
Content-Type: application/json

{
  "customer_id": "cust-123",
  "query": "What are your savings account rates?",
  "stream": true  # Optional: enable SSE streaming
}
```

### Knowledge Base Management

```bash
# Ingest document
POST /api/v1/kb/documents

# List documents
GET /api/v1/kb/documents

# Delete document
DELETE /api/v1/kb/documents/{document_id}
```

## 🔒 Security Features

- **PII Protection**: Automatic detection and tokenization of:
  - Email addresses
  - Phone numbers
  - Account numbers
  - Social Security Numbers
  - Credit card numbers

- **Rate Limiting**: Security middleware for API protection
- **Audit Logging**: Full event trail for compliance
- **CRM Timeouts**: Graceful degradation when external services fail

## 🎯 Performance

### Local AI (Llama 3.1 8B)
- **Response Time**: 2-5 seconds (CPU)
- **Quality**: Very Good ⭐⭐⭐⭐
- **Cost**: $0

### AWS Bedrock (Claude Sonnet 4.5)
- **Response Time**: 1-2 seconds
- **Quality**: Excellent ⭐⭐⭐⭐⭐
- **Cost**: ~$0.003 per 1K tokens

## 🗺️ Roadmap

- [x] LangGraph agent with 8-node state machine
- [x] RAG pipeline with pgvector
- [x] Multi-signal confidence scoring
- [x] PII protection layer
- [x] Local AI support (Ollama + sentence-transformers)
- [x] CRM integration with caching
- [x] Streaming responses via SSE
- [x] Configurable escalation
- [x] Audit logging with Kafka
- [ ] Performance monitoring & observability
- [ ] Golden test evaluation pipeline
- [ ] Production deployment configuration

## 🤝 Contributing

Contributions welcome! Please read CONTRIBUTING.md first.

## 📄 License

MIT License - see LICENSE file for details.

## 📞 Support

- **Issues**: https://github.com/yourusername/customer-service-agent/issues
- **Docs**: See docs/ directory
- **Local AI Guide**: [LOCAL_AI_SETUP.md](LOCAL_AI_SETUP.md)

## 🙏 Acknowledgments

- **LangGraph**: Agent orchestration framework
- **Ollama**: Local LLM runtime
- **sentence-transformers**: Local embeddings
- **pgvector**: Vector similarity search
- **FastAPI**: High-performance web framework

---

**Made with ❤️ by the Customer Service AI Team**
