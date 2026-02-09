#!/bin/bash
export CS_AGENT_AI_PROVIDER=local
export CS_AGENT_CRM_BASE_URL=https://crm.example.com/api/v1
export CS_AGENT_KAFKA_BOOTSTRAP_SERVERS=localhost:9092
export CS_AGENT_DATABASE_URL=postgresql+asyncpg://cs_agent:cs_agent_dev_password@localhost:5432/cs_agent_db
export CS_AGENT_LOCAL_LLM_MODEL=llama3.1:8b
export CS_AGENT_LOCAL_EMBEDDINGS_MODEL=all-MiniLM-L6-v2
export CS_AGENT_OLLAMA_URL=http://localhost:11434

cd /Users/hieutran/projects/customer-service-agent
uv run uvicorn src.api.app:app --host 0.0.0.0 --port 8000
