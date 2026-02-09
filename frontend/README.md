# Customer Service Agent - Frontend

Modern React + TypeScript chat interface for the Customer Service Agent API.

## Features

- 💬 **Real-time Streaming**: Typewriter effect for AI responses using Server-Sent Events (SSE)
- 📚 **Citations & Sources**: Display document references with relevance scores
- 🎯 **Confidence Scores**: Visual badges showing AI response confidence
- 🚀 **Smart Escalation**: Automatic detection and notification for specialist handoff
- 💾 **Persistent Conversations**: Automatically saves chat history to localStorage
- 📱 **Responsive Design**: Works on desktop, tablet, and mobile devices
- ⚡ **Modern Stack**: React 18, TypeScript, Vite, Tailwind CSS, Zustand

## Getting Started

### Prerequisites

- Node.js 18+ and npm
- Backend API running on `http://localhost:8000`

### Installation

```bash
# Install dependencies
npm install

# Copy environment variables
cp .env.example .env.local

# Start development server
npm run dev
```

The app will be available at `http://localhost:3000`.

### Environment Variables

Create a `.env.local` file with:

```env
VITE_API_BASE_URL=http://localhost:8000
VITE_DEFAULT_CUSTOMER_ID=demo-customer-001
```

## Available Scripts

- `npm run dev` - Start development server (port 3000)
- `npm run build` - Build for production
- `npm run preview` - Preview production build
- `npm run lint` - Run ESLint
- `npm run type-check` - Check TypeScript types

## Project Structure

```
src/
├── api/                 # API client and streaming logic
│   ├── client.ts        # Base fetch wrapper
│   ├── queries.ts       # REST API calls
│   └── streaming.ts     # SSE streaming implementation
├── components/
│   ├── chat/           # Chat UI components
│   ├── message/        # Message display components
│   └── ui/             # Reusable UI components
├── hooks/              # Custom React hooks
│   ├── useChat.ts      # Main chat hook
│   ├── useStreamingQuery.ts  # Streaming logic
│   └── useAutoScroll.ts      # Auto-scroll behavior
├── store/              # Zustand state management
│   ├── chatStore.ts    # Chat state and actions
│   └── types.ts        # Store type definitions
├── types/              # TypeScript type definitions
│   ├── api.ts          # API types
│   └── message.ts      # Message types
└── utils/              # Utility functions
    └── formatters.ts   # Date and number formatting
```

## Key Technologies

- **React 18.3+** - UI library
- **TypeScript** - Type safety
- **Vite 6.x** - Build tool and dev server
- **Tailwind CSS 3.x** - Utility-first CSS
- **Zustand** - Lightweight state management
- **React Query** - Data fetching and caching
- **Lucide React** - Icon library

## API Integration

The frontend integrates with backend API endpoints:

1. `POST /api/v1/query` - Send query (non-streaming)
2. `POST /api/v1/query/stream` - Send query with SSE streaming
3. `GET /api/v1/conversation/{id}` - Get conversation history
4. `GET /health` - Health check

### SSE Streaming Format

The backend sends events in this format:

```
data: {"type": "start", "conversation_id": "abc123"}

data: {"type": "chunk", "content": "Hello"}

data: {"type": "end", "confidence": 0.92, "escalated": false, "sources": [...]}
```

Event types:
- `start` - Conversation started, includes conversation_id
- `chunk` - Text chunk to append to response
- `end` - Response complete, includes metadata
- `error` - Error occurred

## Features in Detail

### Real-time Streaming

The `StreamingClient` class handles SSE connections and parses events. The `useStreamingQuery` hook manages the streaming state and updates messages in real-time.

### Auto-scroll

The chat automatically scrolls to the bottom when new messages arrive, but disables auto-scroll if the user manually scrolls up. It re-enables when scrolling near the bottom.

### Confidence Badges

Only responses with ≥85% confidence show a badge. Color-coded:
- Green: ≥85%
- Yellow: ≥70%
- Red: <70%

### Citations

Sources expand/collapse on click. Each citation shows:
- Source name and section
- Relevance score with progress bar
- Numbered badge for reference

### Escalation

When `escalated: true`, an orange warning banner appears suggesting specialist assistance.

## State Management

Zustand store persists:
- Conversation ID
- Message history
- Customer ID

This allows conversations to continue across page refreshes.

## Styling

Tailwind CSS with custom theme:
- Primary color: Blue (primary-600)
- Custom scrollbar styles
- Responsive breakpoints
- Smooth animations

## Browser Support

- Chrome/Edge 90+
- Firefox 88+
- Safari 14+

## Troubleshooting

### API Connection Issues

If you see connection errors:
1. Verify backend is running on port 8000
2. Check `.env.local` has correct API URL
3. Check browser console for CORS errors

### Streaming Not Working

1. Ensure backend supports SSE at `/api/v1/query/stream`
2. Check network tab for event stream
3. Verify content-type is `text/event-stream`

### Build Errors

```bash
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install

# Check TypeScript errors
npm run type-check
```

## Contributing

When adding new features:
1. Add types in `src/types/`
2. Create reusable components in `src/components/ui/`
3. Use Tailwind classes for styling
4. Follow existing patterns for state management

## License

Part of the Customer Service Agent project.
