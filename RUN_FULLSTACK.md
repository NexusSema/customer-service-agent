# Run Full-Stack Customer Service Agent

Complete guide to running both backend API and frontend React UI together.

## Quick Start

### Terminal 1: Backend API

```bash
cd /Users/hieutran/projects/customer-service-agent
make dev
```

**Output should show:**
```
INFO:     Application startup complete.
INFO:     Uvicorn running on http://localhost:8000
```

**Verify backend is running:**
```bash
curl http://localhost:8000/health
# Should return: {"status":"healthy"}
```

### Terminal 2: Frontend React UI

```bash
cd /Users/hieutran/projects/customer-service-agent/frontend
npm run dev
```

**Output should show:**
```
VITE v7.3.1  ready in 114 ms

➜  Local:   http://localhost:3000/
```

### Open Browser

Navigate to: **http://localhost:3000**

You should see the Customer Service Agent chat interface!

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         Browser                             │
│                  http://localhost:3000                      │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │           React Chat Interface                        │ │
│  │  - Send messages                                      │ │
│  │  - Receive streaming responses                        │ │
│  │  - Display citations and confidence                   │ │
│  │  - Handle escalations                                 │ │
│  └───────────────────────────────────────────────────────┘ │
│                           ↕                                 │
│                    SSE Streaming /                          │
│                    REST API calls                           │
└─────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────┐
│                   Vite Dev Server                           │
│                  http://localhost:3000                      │
│                                                             │
│  Proxy: /api → http://localhost:8000                       │
└─────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────┐
│                    FastAPI Backend                          │
│                  http://localhost:8000                      │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  Endpoints:                                           │ │
│  │  - POST /api/v1/query/stream  (SSE streaming)        │ │
│  │  - POST /api/v1/query         (non-streaming)        │ │
│  │  - GET  /api/v1/conversation/{id}                    │ │
│  │  - GET  /health                                       │ │
│  └───────────────────────────────────────────────────────┘ │
│                           ↕                                 │
│                    LangGraph Agent                          │
│                           ↕                                 │
│                  PostgreSQL Database                        │
└─────────────────────────────────────────────────────────────┘
```

## Test the Application

### 1. Basic Chat
1. Open http://localhost:3000
2. Type: "What is your return policy?"
3. Press Enter or click "Send"
4. Watch response stream word-by-word

### 2. View Sources
1. Ask a question that returns citations
2. Look for "X Sources" section below response
3. Click to expand and see document references
4. Each citation shows relevance score

### 3. Confidence Score
1. High-confidence responses show a green badge
2. Badge shows percentage (e.g., "92% confident")
3. Only shown if confidence ≥ 85%

### 4. Escalation
1. Ask a complex question that triggers escalation
2. Orange warning banner should appear
3. Message: "Connecting you with a specialist"

### 5. Cancel Streaming
1. Send a long query
2. While response is streaming, click "Cancel"
3. Streaming should stop immediately

### 6. New Conversation
1. Send several messages
2. Click "New Chat" button in header
3. Chat clears and starts fresh conversation

### 7. Persistence
1. Send some messages
2. Refresh browser page (F5 or Cmd+R)
3. Conversation should be restored from localStorage

## API Endpoints

### Backend (http://localhost:8000)

```bash
# Health check
curl http://localhost:8000/health

# Non-streaming query
curl -X POST http://localhost:8000/api/v1/query \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "demo-customer-001",
    "query": "What is your return policy?"
  }'

# Streaming query (SSE)
curl -N http://localhost:8000/api/v1/query/stream \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "demo-customer-001",
    "query": "What is your return policy?"
  }'

# Get conversation history
curl http://localhost:8000/api/v1/conversation/{conversation_id}
```

## Troubleshooting

### Backend not running
```bash
# Check backend status
curl http://localhost:8000/health

# If not running, start it
cd /Users/hieutran/projects/customer-service-agent
make dev
```

### Frontend not loading
```bash
# Check frontend dev server
curl http://localhost:3000

# If not running, start it
cd frontend
npm run dev
```

### CORS errors
- Backend has CORS enabled for all origins
- Check browser console (F12) for specific errors
- Verify both servers are running

### Streaming not working
1. Check network tab in browser (F12)
2. Look for `/api/v1/query/stream` request
3. Verify response type is `text/event-stream`
4. Check backend logs for errors

### Port conflicts
**Backend (port 8000):**
```bash
# Find process
lsof -i :8000
# Kill if needed
kill -9 <PID>
```

**Frontend (port 3000):**
```bash
# Find process
lsof -i :3000
# Kill if needed
kill -9 <PID>
```

## Development Workflow

### Making Backend Changes
1. Edit files in `src/`
2. FastAPI auto-reloads (no restart needed)
3. Test changes in frontend

### Making Frontend Changes
1. Edit files in `frontend/src/`
2. Vite HMR updates instantly
3. Browser automatically refreshes

### Stopping Services

**Backend:**
```bash
# In terminal running `make dev`
Press Ctrl+C
```

**Frontend:**
```bash
# In terminal running `npm run dev`
Press Ctrl+C
```

## Production Build

### Backend
```bash
make docker-build
make docker-run
```

### Frontend
```bash
cd frontend
npm run build
npm run preview  # Test production build
```

Deploy `frontend/dist/` to any static hosting:
- Vercel
- Netlify
- AWS S3 + CloudFront
- GitHub Pages

## Environment Variables

### Backend (.env)
```env
DATABASE_URL=postgresql://user:pass@localhost:5432/dbname
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama2
```

### Frontend (.env.local)
```env
VITE_API_BASE_URL=http://localhost:8000
VITE_DEFAULT_CUSTOMER_ID=demo-customer-001
```

## Monitoring

### Backend Logs
```bash
# Watch backend logs
cd /Users/hieutran/projects/customer-service-agent
make dev
# Logs appear in terminal
```

### Frontend Logs
```bash
# Watch Vite logs
cd frontend
npm run dev
# Logs appear in terminal

# Browser console (F12)
# Check for frontend errors
```

### Database
```bash
# Connect to PostgreSQL
psql -U <username> -d <database>

# View conversations
SELECT * FROM conversations LIMIT 10;
```

## Next Steps

1. ✅ Both services running
2. ✅ Chat interface loaded
3. ✅ Messages sending/receiving
4. 📚 Read full documentation:
   - `frontend/README.md` - Frontend details
   - `FRONTEND_IMPLEMENTATION.md` - Implementation notes
   - `README.md` - Project overview
5. 🧪 Run tests:
   - Backend: `make test`
   - Frontend: Add tests with Playwright
6. 🚀 Deploy to production

## Common Commands

```bash
# Backend
make dev          # Start dev server
make test         # Run tests
make lint         # Run linters
make format       # Format code

# Frontend
npm run dev       # Start dev server
npm run build     # Build for production
npm run preview   # Preview build
npm run lint      # Run ESLint
npm run type-check # TypeScript check

# Full stack
# Terminal 1: make dev
# Terminal 2: cd frontend && npm run dev
# Browser: http://localhost:3000
```

## Success Indicators

✅ **Backend**: `curl http://localhost:8000/health` returns `{"status":"healthy"}`
✅ **Frontend**: `curl http://localhost:3000` returns HTML
✅ **Chat Works**: Can send/receive messages in browser
✅ **Streaming Works**: Responses appear word-by-word
✅ **No Console Errors**: Browser console clean (F12)

---

**You're all set!** 🎉

The full-stack Customer Service Agent is now running with:
- Modern React chat UI with real-time streaming
- FastAPI backend with LangGraph orchestration
- PostgreSQL state persistence
- Complete SSE streaming support
- Citations, confidence scores, and escalation handling
