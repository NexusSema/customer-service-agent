import type { Message } from '../types/message';

export interface ChatState {
  conversationId: string | null;
  customerId: string;
  messages: Message[];
  isStreaming: boolean;
  isLoading: boolean;
  error: string | null;
}

export interface ChatActions {
  addMessage: (message: Message) => void;
  updateMessage: (id: string, updates: Partial<Message>) => void;
  appendToMessage: (id: string, content: string) => void;
  setIsStreaming: (isStreaming: boolean) => void;
  setIsLoading: (isLoading: boolean) => void;
  setError: (error: string | null) => void;
  setConversationId: (id: string) => void;
  clearMessages: () => void;
  reset: () => void;
}

export type ChatStore = ChatState & ChatActions;
