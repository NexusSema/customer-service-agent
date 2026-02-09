.PHONY: help setup start stop restart logs clean test run dev

help: ## Show this help message
	@echo 'Usage: make [target]'
	@echo ''
	@echo 'Available targets:'
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z_-]+:.*?## / {printf "  %-15s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

setup: ## Initial setup - create .env and start containers
	@echo "📦 Setting up Customer Service Agent..."
	@if [ ! -f .env ]; then cp .env.example .env && echo "✅ Created .env file - please configure AWS credentials"; else echo "ℹ️  .env already exists"; fi
	@docker compose up -d postgres
	@echo "⏳ Waiting for PostgreSQL to be ready..."
	@sleep 5
	@docker compose exec postgres pg_isready -U cs_agent || (echo "❌ PostgreSQL not ready" && exit 1)
	@echo "✅ PostgreSQL is ready"
	@uv sync
	@echo "✅ Python dependencies installed"
	@echo ""
	@echo "🎉 Setup complete!"
	@echo "Next steps:"
	@echo "  1. Configure AWS credentials in .env"
	@echo "  2. Run 'make dev' to start the development server"

start: ## Start all containers
	@echo "🚀 Starting containers..."
	@docker compose up -d
	@echo "✅ Containers started"

start-kafka: ## Start containers with Kafka
	@echo "🚀 Starting containers with Kafka..."
	@docker compose --profile kafka up -d
	@echo "✅ Containers started with Kafka"

stop: ## Stop all containers
	@echo "🛑 Stopping containers..."
	@docker compose down
	@echo "✅ Containers stopped"

restart: stop start ## Restart all containers

logs: ## Show container logs
	@docker compose logs -f

logs-postgres: ## Show PostgreSQL logs
	@docker compose logs -f postgres

logs-kafka: ## Show Kafka logs
	@docker compose logs -f kafka

ps: ## Show running containers
	@docker compose ps

clean: ## Stop containers and remove volumes (WARNING: deletes data)
	@echo "⚠️  WARNING: This will delete all data!"
	@read -p "Are you sure? [y/N] " -n 1 -r; \
	echo; \
	if [[ $$REPLY =~ ^[Yy]$$ ]]; then \
		docker compose down -v; \
		echo "✅ Containers and volumes removed"; \
	else \
		echo "❌ Cancelled"; \
	fi

db-shell: ## Open PostgreSQL shell
	@docker compose exec postgres psql -U cs_agent -d cs_agent_db

db-reset: ## Reset database schema
	@echo "🔄 Resetting database..."
	@docker compose exec postgres psql -U cs_agent -d cs_agent_db -f /docker-entrypoint-initdb.d/01-schema.sql
	@echo "✅ Database reset complete"

test: ## Run tests
	@echo "🧪 Running tests..."
	@uv run pytest tests/unit -v

test-integration: ## Run integration tests
	@echo "🧪 Running integration tests..."
	@uv run pytest tests/integration -v

lint: ## Run code quality checks
	@echo "🔍 Running linters..."
	@uv run ruff check src tests
	@uv run mypy src

format: ## Format code
	@echo "✨ Formatting code..."
	@uv run ruff format src tests

run: ## Run the FastAPI application
	@echo "🚀 Starting FastAPI server..."
	@uv run uvicorn src.api.app:app --host 0.0.0.0 --port 8000

dev: ## Run the FastAPI application in development mode with auto-reload
	@echo "🔥 Starting FastAPI server in development mode..."
	@uv run uvicorn src.api.app:app --reload --host 0.0.0.0 --port 8000

query: ## Send a test query to the API
	@echo "📤 Sending test query..."
	@curl -X POST http://localhost:8000/api/v1/query \
		-H "Content-Type: application/json" \
		-d '{"customer_id": "cust-123", "query": "What savings accounts do you offer?"}' \
		| python -m json.tool

health: ## Check API health
	@curl -s http://localhost:8000/health | python -m json.tool

docs: ## Open API documentation in browser
	@echo "📚 Opening API docs..."
	@open http://localhost:8000/docs || xdg-open http://localhost:8000/docs

install: ## Install Python dependencies
	@echo "📦 Installing dependencies..."
	@uv sync

update: ## Update Python dependencies
	@echo "⬆️  Updating dependencies..."
	@uv sync --upgrade
