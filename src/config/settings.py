"""Agent configuration using Pydantic Settings with CS_AGENT_ prefix."""

from functools import lru_cache

from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict

# Load .env file
load_dotenv()


class AgentSettings(BaseSettings):
    """Configuration settings for Customer Service Agent.

    All settings use CS_AGENT_ environment variable prefix.
    Example: CS_AGENT_CONFIDENCE_THRESHOLD=0.70
    """

    # Confidence scoring
    confidence_threshold: float = 0.70

    # RAG configuration
    rag_top_k: int = 20
    rag_top_n: int = 5
    rag_similarity_threshold: float = 0.75

    # CRM integration
    crm_base_url: str  # Required
    crm_timeout_seconds: float = 2.0
    crm_cache_ttl_seconds: int = 300

    # AI Provider: "local" or "aws"
    ai_provider: str = "local"

    # Local AI Configuration (when ai_provider=local)
    local_llm_model: str = "llama3.1:8b"
    local_embeddings_model: str = "all-MiniLM-L6-v2"
    ollama_url: str = "http://localhost:11434"

    # AWS Bedrock Configuration (when ai_provider=aws)
    bedrock_model_id: str = "anthropic.claude-sonnet-4-5-20250929-v2:0"
    bedrock_region: str = "us-east-1"
    llm_max_tokens: int = 1024
    llm_temperature: float = 0.1

    # Kafka configuration
    kafka_bootstrap_servers: str  # Required
    kafka_audit_topic: str = "agent.audit.customer-service"

    # Database configuration
    database_url: str  # Required

    # State management
    conversation_ttl_minutes: int = 30

    model_config = SettingsConfigDict(env_prefix="CS_AGENT_")


@lru_cache
def get_settings() -> AgentSettings:
    """Get cached settings instance (singleton pattern).

    Note: This will raise ValidationError if required env vars are not set.
    Required vars: CS_AGENT_CRM_BASE_URL, CS_AGENT_KAFKA_BOOTSTRAP_SERVERS, CS_AGENT_DATABASE_URL
    """
    return AgentSettings()  # type: ignore[call-arg]
