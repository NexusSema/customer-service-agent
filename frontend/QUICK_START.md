# Quick Start Guide

## Prerequisites

✅ Backend API is running on `http://localhost:8000`
✅ Node.js 18+ installed
✅ npm installed

## Setup (First Time Only)

```bash
cd frontend
npm install
```

## Start Development Server

```bash
npm run dev
```

The app will open at `http://localhost:3000`

## Test the Chat

### 1. Basic Query
- Type: "What is your return policy?"
- Press Enter or click Send
- Watch the response stream in real-time

### 2. Test Citations
- Ask a question that would return sources
- Click on "X Sources" to expand
- See relevance scores and document references

### 3. Test Cancellation
- Start typing a long query
- Click Send
- Click "Cancel" button while it's streaming
- Response should stop immediately

### 4. Test New Chat
- Send a few messages
- Click "New Chat" button
- Chat should clear and start fresh

### 5. Test Persistence
- Send some messages
- Refresh the page (F5 or Cmd+R)
- Your conversation should be restored

## Available Scripts

```bash
npm run dev        # Start dev server
npm run build      # Build for production
npm run preview    # Preview production build
npm run type-check # Check TypeScript types
npm run lint       # Run ESLint
```

## Troubleshooting

### "Failed to fetch"
- Make sure backend is running: `curl http://localhost:8000/health`
- Should return: `{"status":"healthy"}`

### Port 3000 already in use
- Stop other processes on port 3000
- Or change port in `vite.config.ts`

### Build errors
```bash
rm -rf node_modules package-lock.json
npm install
npm run build
```

## Project Structure

```
src/
├── api/          # Backend API integration
├── components/   # React components
├── hooks/        # Custom React hooks
├── store/        # Zustand state management
├── types/        # TypeScript types
└── utils/        # Utility functions
```

## Key Files

- **`src/App.tsx`** - Main application component
- **`src/components/chat/ChatContainer.tsx`** - Main chat UI
- **`src/hooks/useChat.ts`** - Chat logic and state
- **`src/api/streaming.ts`** - SSE streaming implementation
- **`src/store/chatStore.ts`** - State management

## Configuration

Edit `.env.local` to change:
```env
VITE_API_BASE_URL=http://localhost:8000
VITE_DEFAULT_CUSTOMER_ID=demo-customer-001
```

## Next Steps

1. Read the full README.md for detailed documentation
2. Explore the components in `src/components/`
3. Check the API integration in `src/api/`
4. Review state management in `src/store/`

## Getting Help

- Check browser console for errors (F12)
- Check network tab for API requests
- Review backend logs for API errors
- See README.md for full documentation
