import { useRef, useCallback } from 'react';
import { v4 as uuidv4 } from 'uuid';
import { useChatStore } from '../store/chatStore';
import { StreamingClient } from '../api/streaming';
import type { Message } from '../types/message';

export function useStreamingQuery() {
  const streamingClient = useRef(new StreamingClient());
  const {
    conversationId,
    customerId,
    addMessage,
    updateMessage,
    appendToMessage,
    setIsStreaming,
    setConversationId,
    setError,
  } = useChatStore();

  const sendQuery = useCallback(
    async (query: string) => {
      if (!query.trim()) return;

      // Add user message
      const userMessage: Message = {
        id: uuidv4(),
        role: 'user',
        content: query,
        timestamp: new Date(),
        status: 'complete',
      };
      addMessage(userMessage);

      // Add assistant message placeholder
      const assistantMessageId = uuidv4();
      const assistantMessage: Message = {
        id: assistantMessageId,
        role: 'assistant',
        content: '',
        timestamp: new Date(),
        status: 'streaming',
      };
      addMessage(assistantMessage);

      setIsStreaming(true);
      setError(null);

      try {
        await streamingClient.current.streamQuery(
          {
            customer_id: customerId,
            conversation_id: conversationId || undefined,
            query,
          },
          {
            onStart: (newConversationId) => {
              if (!conversationId) {
                setConversationId(newConversationId);
              }
            },
            onChunk: (content) => {
              appendToMessage(assistantMessageId, content);
            },
            onEnd: (confidence, escalated, sources) => {
              updateMessage(assistantMessageId, {
                status: 'complete',
                confidence,
                escalated,
                sources,
              });
            },
            onError: (message) => {
              updateMessage(assistantMessageId, {
                status: 'error',
                content: `Error: ${message}`,
              });
              setError(message);
            },
            onComplete: () => {
              setIsStreaming(false);
            },
          }
        );
      } catch (error: any) {
        console.error('Query error:', error);
        updateMessage(assistantMessageId, {
          status: 'error',
          content: `Error: ${error.message || 'Failed to send message'}`,
        });
        setError(error.message || 'Failed to send message');
        setIsStreaming(false);
      }
    },
    [
      conversationId,
      customerId,
      addMessage,
      updateMessage,
      appendToMessage,
      setIsStreaming,
      setConversationId,
      setError,
    ]
  );

  const cancelStream = useCallback(() => {
    streamingClient.current.close();
    setIsStreaming(false);
  }, [setIsStreaming]);

  return {
    sendQuery,
    cancelStream,
  };
}
