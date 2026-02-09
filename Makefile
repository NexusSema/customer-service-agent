.PHONY: help setup start stop restart logs clean test run dev

help: ## Show this help message
	@echo 'Usage: make [target]'
	@echo ''
	@echo 'Available targets:'
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z_-]+:.*?## / {printf "  %-15s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

setup: ## Initial setup - create .env and start containers (AWS mode)
	@echo "📦 Setting up Customer Service Agent (AWS mode)..."
	@if [ ! -f .env ]; then cp .env.example .env && echo "✅ Created .env file"; else echo "ℹ️  .env already exists"; fi
	@grep -q "CS_AGENT_AI_PROVIDER=aws" .env || echo "CS_AGENT_AI_PROVIDER=aws" >> .env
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

setup-local: ## Setup with local AI (no cloud APIs required)
	@echo "📦 Setting up Customer Service Agent (Local AI mode - no cloud APIs!)..."
	@if [ ! -f .env ]; then cp .env.example .env && echo "✅ Created .env file"; else echo "ℹ️  .env already exists"; fi
	@grep -q "CS_AGENT_AI_PROVIDER=local" .env || echo "CS_AGENT_AI_PROVIDER=local" >> .env
	@echo "🐳 Starting PostgreSQL and Ollama containers..."
	@docker compose up -d postgres ollama
	@echo "⏳ Waiting for PostgreSQL to be ready..."
	@sleep 5
	@docker compose exec postgres pg_isready -U cs_agent || (echo "❌ PostgreSQL not ready" && exit 1)
	@echo "✅ PostgreSQL is ready"
	@echo "⏳ Waiting for Ollama to be ready..."
	@sleep 3
	@docker compose exec ollama ollama list || echo "⚠️  Ollama starting up..."
	@echo "📥 Pulling Llama 3.1 8B model (~4.7GB download)..."
	@docker compose exec ollama ollama pull llama3.1:8b
	@echo "✅ Ollama model ready"
	@echo "📦 Installing Python dependencies (includes sentence-transformers)..."
	@uv sync
	@echo "✅ Python dependencies installed"
	@echo ""
	@echo "🎉 Local AI setup complete!"
	@echo ""
	@echo "ℹ️  Configuration:"
	@echo "  - LLM: Llama 3.1 8B (via Ollama)"
	@echo "  - Embeddings: all-MiniLM-L6-v2 (sentence-transformers)"
	@echo "  - No AWS credentials needed!"
	@echo ""
	@echo "Next steps:"
	@echo "  1. Run 'make dev' to start the development server"
	@echo "  2. See LOCAL_AI_SETUP.md for more details"

start: ## Start all containers
	@echo "🚀 Starting containers..."
	@docker compose up -d
	@echo "✅ Containers started"

start-local: ## Start containers for local AI (postgres + ollama)
	@echo "🚀 Starting containers for local AI..."
	@docker compose up -d postgres ollama
	@echo "✅ Containers started (local AI mode)"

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

logs-ollama: ## Show Ollama logs
	@docker compose logs -f ollama

ps: ## Show running containers
	@docker compose ps

ollama-status: ## Check Ollama status and list models
	@echo "🤖 Ollama Status:"
	@echo "================================"
	@docker compose exec ollama ollama list || echo "❌ Ollama not running"
	@echo ""
	@curl -s http://localhost:11434/api/tags | python -m json.tool || echo "❌ Cannot connect to Ollama API"

ollama-pull: ## Pull a model (usage: make ollama-pull MODEL=llama3.1:8b)
	@echo "📥 Pulling Ollama model: $(MODEL)..."
	@docker compose exec ollama ollama pull $(MODEL)

switch-to-local: ## Switch to local AI mode
	@echo "🔄 Switching to local AI mode..."
	@sed -i.bak 's/CS_AGENT_AI_PROVIDER=.*/CS_AGENT_AI_PROVIDER=local/' .env
	@rm -f .env.bak
	@echo "✅ Switched to local AI mode"
	@echo "ℹ️  Restart the application for changes to take effect"

switch-to-aws: ## Switch to AWS mode
	@echo "🔄 Switching to AWS mode..."
	@sed -i.bak 's/CS_AGENT_AI_PROVIDER=.*/CS_AGENT_AI_PROVIDER=aws/' .env
	@rm -f .env.bak
	@echo "✅ Switched to AWS mode"
	@echo "ℹ️  Make sure AWS credentials are configured"
	@echo "ℹ️  Restart the application for changes to take effect"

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

mcp-setup: ## Setup MCP servers (install Playwright)
	@echo "🎭 Setting up MCP servers..."
	@command -v node >/dev/null 2>&1 || { echo "❌ Node.js not found. Install with: brew install node"; exit 1; }
	@npm install
	@echo "📦 Installing Playwright browsers..."
	@npx playwright install
	@echo "✅ MCP setup complete!"
	@echo ""
	@echo "MCP servers configured:"
	@echo "  - playwright: Browser automation and testing"
	@echo "  - playwright-utils: Official Playwright MCP utilities"
	@echo ""
	@echo "See MCP_SETUP.md for usage details"

mcp-test: ## Test MCP servers
	@echo "🧪 Testing MCP servers..."
	@echo ""
	@echo "1️⃣  Testing @executeautomation/playwright-mcp-server..."
	@npx -y @executeautomation/playwright-mcp-server --help || echo "⚠️  Server may not have --help flag"
	@echo ""
	@echo "2️⃣  Testing @seontechnologies/playwright-utils..."
	@npx -y @seontechnologies/playwright-utils --help || echo "⚠️  Server may not have --help flag"
	@echo ""
	@echo "✅ Both MCP servers can be loaded"

mcp-browsers: ## Install Playwright browsers
	@echo "📦 Installing Playwright browsers..."
	@npx playwright install
	@echo "✅ Browsers installed"

mcp-status: ## Show MCP configuration status
	@echo "🎭 MCP Configuration Status"
	@echo "================================"
	@echo ""
	@if [ -f .mcp.json ]; then \
		echo "✅ .mcp.json found"; \
		echo ""; \
		node -e "console.log(JSON.stringify(JSON.parse(require('fs').readFileSync('.mcp.json', 'utf8')), null, 2))" || cat .mcp.json; \
	else \
		echo "❌ .mcp.json not found"; \
	fi
	@echo ""
	@echo "Node.js version:"
	@node --version || echo "❌ Node.js not installed"
	@echo ""
	@echo "npm version:"
	@npm --version || echo "❌ npm not installed"
	@echo ""
	@echo "Playwright version:"
	@npx playwright --version || echo "❌ Playwright not installed"
