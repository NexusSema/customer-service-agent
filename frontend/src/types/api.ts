export interface QueryRequest {
  customer_id: string;
  conversation_id?: string;
  query: string;
}

export interface Citation {
  document_id: string;
  section: string;
  source_name: string;
  relevance_score: number;
}

export interface QueryResponse {
  response: string;
  sources: Citation[];
  confidence: number;
  conversation_id: string;
  escalated: boolean;
  metadata: Record<string, any>;
}

export interface ConversationHistory {
  conversation_id: string;
  customer_id: string;
  messages: Array<{
    role: string;
    content: string;
    timestamp: string;
  }>;
  metadata: Record<string, any>;
}

export interface HealthStatus {
  status: string;
  timestamp: string;
  version: string;
}

// SSE event types
export type SSEEventType = 'start' | 'chunk' | 'end' | 'error';

export interface SSEStartEvent {
  type: 'start';
  conversation_id: string;
}

export interface SSEChunkEvent {
  type: 'chunk';
  content: string;
}

export interface SSEEndEvent {
  type: 'end';
  confidence: number;
  escalated: boolean;
  sources?: Citation[];
}

export interface SSEErrorEvent {
  type: 'error';
  message: string;
}

export type SSEEvent = SSEStartEvent | SSEChunkEvent | SSEEndEvent | SSEErrorEvent;
