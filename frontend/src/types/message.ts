import type { Citation } from './api';

export type MessageRole = 'user' | 'assistant' | 'system';
export type MessageStatus = 'sending' | 'streaming' | 'complete' | 'error';

export interface Message {
  id: string;
  role: MessageRole;
  content: string;
  timestamp: Date;
  status?: MessageStatus;
  sources?: Citation[];
  confidence?: number;
  escalated?: boolean;
  metadata?: Record<string, any>;
}
