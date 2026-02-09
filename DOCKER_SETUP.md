# Docker Setup with OrbStack

This guide shows how to run the Customer Service Agent using OrbStack for container orchestration.

## Prerequisites

- **OrbStack** installed (lightweight Docker Desktop alternative for macOS)
- **Python 3.12+** with `uv` package manager
- **AWS credentials** configured for Bedrock access

## Quick Start

### 1. Start PostgreSQL Container

```bash
# Start PostgreSQL with pgvector extension
docker compose up -d postgres

# Verify PostgreSQL is running
docker compose ps

# Check PostgreSQL logs
docker compose logs postgres
```

### 2. Set Up Environment Variables

```bash
# Copy environment template
cp .env.example .env

# Edit .env and configure:
# - AWS credentials (for Bedrock)
# - Database URL (already configured for Docker)
# - CRM URL (if using external CRM)
nano .env
```

Required environment variables:
```bash
# AWS Bedrock (REQUIRED)
AWS_ACCESS_KEY_ID=your_aws_access_key
AWS_SECRET_ACCESS_KEY=your_aws_secret_key
AWS_DEFAULT_REGION=us-east-1

# Database (already configured for Docker)
CS_AGENT_DATABASE_URL=postgresql+asyncpg://cs_agent:cs_agent_dev_password@localhost:5432/cs_agent_db

# CRM (mock URL for development)
CS_AGENT_CRM_BASE_URL=http://localhost:8001

# Kafka (already configured for Docker)
CS_AGENT_KAFKA_BOOTSTRAP_SERVERS=localhost:9092
```

### 3. Initialize Database Schema

```bash
# The schema is automatically loaded on first startup via docker-compose
# But you can manually run it if needed:
docker compose exec postgres psql -U cs_agent -d cs_agent_db -f /docker-entrypoint-initdb.d/01-schema.sql
```

### 4. Install Python Dependencies

```bash
# Install dependencies with uv
uv sync
```

### 5. Run the Application

```bash
# Start the FastAPI server
uv run uvicorn src.api.app:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- **API**: http://localhost:8000
- **Docs**: http://localhost:8000/docs
- **Health**: http://localhost:8000/health

### 6. Load Sample Documents (Optional)

```bash
# Create a sample document for testing
cat > sample_product_catalog.txt << 'EOF'
# Banking Products

## Savings Accounts
Our premium savings account offers competitive interest rates up to 2.5% APY.
Minimum balance: $1,000. No monthly fees.

## Credit Cards
Platinum Visa: 1.5% cashback on all purchases, no annual fee.
Premium Travel Card: 3x points on travel, $95 annual fee.

## Investment Products
Certificates of Deposit (CDs): Terms from 6 months to 5 years.
Money Market Accounts: Higher rates for balances over $10,000.
EOF

# Ingest the document (you'll need to create an ingestion script or use the API)
# Example using Python:
python -c "
import asyncio
from src.ingestion.document_loader import DocumentIngestionPipeline

async def ingest():
    pipeline = DocumentIngestionPipeline()
    result = await pipeline.ingest_document(
        file_path='sample_product_catalog.txt',
        source_document='Product Catalog 2024',
        division='retail',
        document_type='catalog'
    )
    print(f'Ingested: {result}')

asyncio.run(ingest())
"
```

### 7. Test the Agent

```bash
# Test query endpoint
curl -X POST http://localhost:8000/api/v1/query \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "cust-123",
    "query": "What savings accounts do you offer?"
  }'

# Test with conversation history
curl -X POST http://localhost:8000/api/v1/query \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "cust-123",
    "conversation_id": "conv-456",
    "query": "What are the interest rates?"
  }'
```

## Container Management

### View Running Containers

```bash
docker compose ps
```

### View Logs

```bash
# All services
docker compose logs -f

# Specific service
docker compose logs -f postgres
```

### Stop Containers

```bash
# Stop all services
docker compose down

# Stop and remove volumes (WARNING: deletes data)
docker compose down -v
```

### Restart Services

```bash
docker compose restart postgres
```

## Optional: Kafka Setup

To enable Kafka for audit event publishing:

```bash
# Start Kafka and Zookeeper
docker compose --profile kafka up -d

# Verify Kafka is running
docker compose ps

# Create audit topic
docker compose exec kafka kafka-topics --create \
  --topic agent.audit.customer-service \
  --bootstrap-server localhost:9092 \
  --partitions 3 \
  --replication-factor 1

# List topics
docker compose exec kafka kafka-topics --list \
  --bootstrap-server localhost:9092
```

## Database Access

### Connect to PostgreSQL

```bash
# Using docker exec
docker compose exec postgres psql -U cs_agent -d cs_agent_db

# Or using psql locally (if installed)
psql postgresql://cs_agent:cs_agent_dev_password@localhost:5432/cs_agent_db
```

### Useful SQL Commands

```sql
-- List all tables
\dt

-- Check documents count
SELECT division, COUNT(*) FROM documents GROUP BY division;

-- Check conversation checkpoints
SELECT * FROM checkpoints LIMIT 10;

-- View document embeddings (first 5 dimensions)
SELECT id, embedding[1:5] FROM documents LIMIT 5;
```

## Troubleshooting

### PostgreSQL won't start

```bash
# Check logs
docker compose logs postgres

# Remove volume and restart
docker compose down -v
docker compose up -d postgres
```

### Connection refused errors

```bash
# Ensure containers are running
docker compose ps

# Check container health
docker compose exec postgres pg_isready -U cs_agent

# Restart the container
docker compose restart postgres
```

### Port already in use

```bash
# Find what's using port 5432
lsof -i :5432

# Change port in docker-compose.yml if needed:
# ports:
#   - "5433:5432"  # Use different external port
```

### pgvector extension not available

```bash
# Verify extension is installed
docker compose exec postgres psql -U cs_agent -d cs_agent_db -c "SELECT * FROM pg_extension WHERE extname='vector';"

# If not installed, install it
docker compose exec postgres psql -U cs_agent -d cs_agent_db -c "CREATE EXTENSION IF NOT EXISTS vector;"
```

## Production Deployment

For production deployment:

1. **Use secure passwords**: Update `docker-compose.yml` with strong passwords
2. **Enable Kafka**: Use `--profile kafka` for audit trail
3. **Configure AWS**: Use IAM roles instead of access keys
4. **Set API keys**: Configure `CS_AGENT_API_KEYS` in `.env`
5. **Enable HTTPS**: Use reverse proxy (nginx, Traefik)
6. **Monitor**: Add Prometheus/Grafana for observability

## Architecture

```
┌─────────────┐
│   Client    │
└──────┬──────┘
       │
       ▼
┌─────────────────────────────────┐
│   FastAPI Application           │
│   (Port 8000)                   │
│   - REST API                    │
│   - SSE Streaming               │
│   - Security Middleware         │
└─────────┬───────────────────────┘
          │
          ├──────────────┐
          │              │
          ▼              ▼
┌──────────────┐  ┌──────────────┐
│  PostgreSQL  │  │  AWS Bedrock │
│  (pgvector)  │  │  - Claude    │
│  Port 5432   │  │  - Titan     │
└──────────────┘  └──────────────┘
          │
          ▼
┌──────────────┐
│    Kafka     │
│  (Optional)  │
│  Port 9092   │
└──────────────┘
```

## Next Steps

- Add sample knowledge base documents
- Configure CRM mock server for testing
- Set up monitoring and logging
- Configure CI/CD pipeline
- Add integration tests
