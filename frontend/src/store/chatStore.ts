import { create } from 'zustand';
import { persist } from 'zustand/middleware';
import type { ChatStore } from './types';
import type { Message } from '../types/message';

const defaultCustomerId = import.meta.env.VITE_DEFAULT_CUSTOMER_ID || 'demo-customer-001';

export const useChatStore = create<ChatStore>()(
  persist(
    (set) => ({
      // State
      conversationId: null,
      customerId: defaultCustomerId,
      messages: [],
      isStreaming: false,
      isLoading: false,
      error: null,

      // Actions
      addMessage: (message: Message) => {
        set((state) => ({
          messages: [...state.messages, message],
          error: null,
        }));
      },

      updateMessage: (id: string, updates: Partial<Message>) => {
        set((state) => ({
          messages: state.messages.map((msg) =>
            msg.id === id ? { ...msg, ...updates } : msg
          ),
        }));
      },

      appendToMessage: (id: string, content: string) => {
        set((state) => ({
          messages: state.messages.map((msg) =>
            msg.id === id ? { ...msg, content: msg.content + content } : msg
          ),
        }));
      },

      setIsStreaming: (isStreaming: boolean) => {
        set({ isStreaming });
      },

      setIsLoading: (isLoading: boolean) => {
        set({ isLoading });
      },

      setError: (error: string | null) => {
        set({ error });
      },

      setConversationId: (id: string) => {
        set({ conversationId: id });
      },

      clearMessages: () => {
        set({ messages: [] });
      },

      reset: () => {
        set({
          conversationId: null,
          messages: [],
          isStreaming: false,
          isLoading: false,
          error: null,
        });
      },
    }),
    {
      name: 'chat-storage',
      partialize: (state) => ({
        conversationId: state.conversationId,
        messages: state.messages,
        customerId: state.customerId,
      }),
    }
  )
);
